#!/usr/bin/env python3
"""Precision overlay compositor for poster-generator skill.

Composites non-deformable exact-pixel assets (QR codes, mini-program codes,
barcodes, strict brand logos) onto a generated poster (`poster_raw.png`)
without passing them through generative image models.

Zero heavy dependencies: requires only Python 3.8+ and Pillow (PIL).
Optional: if OpenCV (`cv2`) is installed, automatically runs QR scannability
verification on composited QR codes.

Subcommands:
  inspect  Analyze a raw poster, detect reserved blank card slots, and
           optionally render a 0.0-1.0 coordinate grid image for visual check.
  paste    Composite a QR code or brand logo onto the poster with quiet-zone
           protection, optional auto-snap to a reserved card, rounded card
           backing, subtle shadow, and contrast/scannability checks.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import deque
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps
except ImportError as exc:
    sys.stderr.write(
        "ERROR: Pillow (PIL) is required. Install with: pip install Pillow\n"
    )
    raise SystemExit(1) from exc


# ---------------------------------------------------------------------------
# Color & geometry helpers
# ---------------------------------------------------------------------------

def parse_hex_color(value: str) -> Tuple[int, int, int, int]:
    """Parse #RGB, #RRGGBB, #RRGGBBAA, or 'transparent' into RGBA tuple."""
    s = value.strip().lower()
    if s in ("none", "transparent"):
        return (0, 0, 0, 0)
    if s.startswith("#"):
        s = s[1:]
    if len(s) == 3:
        r, g, b = (int(c * 2, 16) for c in s)
        return (r, g, b, 255)
    if len(s) == 6:
        return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)
    if len(s) == 8:
        return (
            int(s[0:2], 16),
            int(s[2:4], 16),
            int(s[4:6], 16),
            int(s[6:8], 16),
        )
    raise ValueError(f"Unsupported color format: {value!r}")


def rgb_luminance(rgb: Tuple[int, int, int]) -> float:
    r, g, b = rgb[:3]
    return 0.299 * r + 0.587 * g + 0.114 * b


def color_dist(c1: Tuple[int, int, int], c2: Tuple[int, int, int]) -> float:
    return math.sqrt(
        (c1[0] - c2[0]) ** 2 + (c1[1] - c2[1]) ** 2 + (c1[2] - c2[2]) ** 2
    )


def parse_region_norm(spec: str, width: int, height: int) -> Tuple[int, int, int, int]:
    """Parse normalized 'x1,y1,x2,y2' (0..1) into pixel (x1, y1, x2, y2)."""
    parts = [float(p.strip()) for p in spec.split(",")]
    if len(parts) != 4:
        raise ValueError(f"--region must have 4 comma-separated floats, got: {spec!r}")
    x1, y1, x2, y2 = parts
    if not (0.0 <= x1 < x2 <= 1.0 and 0.0 <= y1 < y2 <= 1.0):
        raise ValueError(
            f"--region values must satisfy 0 <= x1 < x2 <= 1 and 0 <= y1 < y2 <= 1, got: {spec!r}"
        )
    return (
        int(round(x1 * width)),
        int(round(y1 * height)),
        int(round(x2 * width)),
        int(round(y2 * height)),
    )


def parse_box_px(spec: str, width: int, height: int) -> Tuple[int, int, int, int]:
    """Parse pixel 'x,y,w,h' into clamped (x1, y1, x2, y2)."""
    parts = [int(round(float(p.strip()))) for p in spec.split(",")]
    if len(parts) != 4:
        raise ValueError(f"--box must have 4 comma-separated ints 'x,y,w,h', got: {spec!r}")
    x, y, w, h = parts
    if w <= 0 or h <= 0:
        raise ValueError(f"--box width/height must be positive, got: {spec!r}")
    x1 = max(0, min(width - 1, x))
    y1 = max(0, min(height - 1, y))
    x2 = max(x1 + 1, min(width, x + w))
    y2 = max(y1 + 1, min(height, y + h))
    return (x1, y1, x2, y2)


def anchor_default_box(
    anchor: str,
    width: int,
    height: int,
    size_ratio: float,
    margin_ratio: float,
    aspect: float = 1.0,
) -> Tuple[int, int, int, int]:
    """Compute a clean default placement box from an anchor name."""
    short_side = min(width, height)
    box_w = max(32, int(round(short_side * size_ratio)))
    box_h = max(32, int(round(box_w / max(0.2, aspect))))
    margin_x = int(round(width * margin_ratio))
    margin_y = int(round(height * margin_ratio))

    a = anchor.strip().lower().replace("_", "-")
    if a == "bottom-right":
        x1, y1 = width - margin_x - box_w, height - margin_y - box_h
    elif a == "bottom-left":
        x1, y1 = margin_x, height - margin_y - box_h
    elif a == "bottom-center":
        x1, y1 = (width - box_w) // 2, height - margin_y - box_h
    elif a == "top-right":
        x1, y1 = width - margin_x - box_w, margin_y
    elif a == "top-left":
        x1, y1 = margin_x, margin_y
    elif a == "top-center":
        x1, y1 = (width - box_w) // 2, margin_y
    elif a == "center":
        x1, y1 = (width - box_w) // 2, (height - box_h) // 2
    else:
        raise ValueError(
            f"Unsupported anchor {anchor!r}. Use top-left, top-center, top-right, "
            "bottom-left, bottom-center, bottom-right, or center."
        )
    x1 = max(0, min(width - box_w, x1))
    y1 = max(0, min(height - box_h, y1))
    return (x1, y1, x1 + box_w, y1 + box_h)


# ---------------------------------------------------------------------------
# Reserved blank-card detector (pure Pillow, fast)
# ---------------------------------------------------------------------------

def detect_reserved_slots(
    img: Image.Image,
    search_box: Optional[Tuple[int, int, int, int]] = None,
    prefer_square: bool = True,
    max_candidates: int = 5,
) -> List[Dict]:
    """Detect uniform rectangular/square reserved card slots in a poster.

    Works by downscaling the image, identifying locally smooth pixels (low
    3x3 gradient), grouping connected smooth pixels of similar color via BFS,
    and scoring bounding boxes by rectangular fill, interior uniformity,
    contrast against the immediate outside border ring, and size/squareness.
    """
    orig_w, orig_h = img.size
    rgb_full = img.convert("RGB")

    # Downscale to ~220px wide for fast pure-Python processing (< 80ms)
    scale = min(1.0, 220.0 / float(max(orig_w, 1)))
    sw = max(32, int(round(orig_w * scale)))
    sh = max(32, int(round(orig_h * scale)))
    small = rgb_full.resize((sw, sh), Image.Resampling.BILINEAR)
    px = small.load()

    if search_box is not None:
        sx1 = max(0, int(math.floor(search_box[0] * scale)))
        sy1 = max(0, int(math.floor(search_box[1] * scale)))
        sx2 = min(sw, int(math.ceil(search_box[2] * scale)))
        sy2 = min(sh, int(math.ceil(search_box[3] * scale)))
    else:
        sx1, sy1, sx2, sy2 = 0, 0, sw, sh

    # Step 1: Identify locally smooth pixels (max neighbor diff <= 14)
    smooth = [[False] * sw for _ in range(sh)]
    for y in range(max(1, sy1), min(sh - 1, sy2)):
        for x in range(max(1, sx1), min(sw - 1, sx2)):
            c = px[x, y]
            c_r = px[x + 1, y]
            c_l = px[x - 1, y]
            c_d = px[x, y + 1]
            c_u = px[x, y - 1]
            if (
                abs(c[0] - c_r[0]) + abs(c[1] - c_r[1]) + abs(c[2] - c_r[2]) <= 24
                and abs(c[0] - c_l[0]) + abs(c[1] - c_l[1]) + abs(c[2] - c_l[2]) <= 24
                and abs(c[0] - c_d[0]) + abs(c[1] - c_d[1]) + abs(c[2] - c_d[2]) <= 24
                and abs(c[0] - c_u[0]) + abs(c[1] - c_u[1]) + abs(c[2] - c_u[2]) <= 24
            ):
                smooth[y][x] = True

    # Step 2: Connected components of smooth pixels with similar RGB
    visited = [[False] * sw for _ in range(sh)]
    min_dim_s = max(10, int(round(min(sw, sh) * 0.08)))
    max_dim_s = int(round(min(sw, sh) * 0.45))

    candidates: List[Dict] = []

    for y in range(max(1, sy1), min(sh - 1, sy2)):
        for x in range(max(1, sx1), min(sw - 1, sx2)):
            if not smooth[y][x] or visited[y][x]:
                continue
            seed_c = px[x, y]
            q = deque([(x, y)])
            visited[y][x] = True
            count = 0
            min_x = max_x = x
            min_y = max_y = y
            sum_r = sum_g = sum_b = 0

            while q:
                cx, cy = q.popleft()
                c = px[cx, cy]
                count += 1
                sum_r += c[0]
                sum_g += c[1]
                sum_b += c[2]
                if cx < min_x:
                    min_x = cx
                if cx > max_x:
                    max_x = cx
                if cy < min_y:
                    min_y = cy
                if cy > max_y:
                    max_y = cy

                for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                    if sx1 <= nx < sx2 and sy1 <= ny < sy2:
                        if smooth[ny][nx] and not visited[ny][nx]:
                            nc = px[nx, ny]
                            if (
                                abs(nc[0] - seed_c[0]) <= 18
                                and abs(nc[1] - seed_c[1]) <= 18
                                and abs(nc[2] - seed_c[2]) <= 18
                            ):
                                visited[ny][nx] = True
                                q.append((nx, ny))

            bw = max_x - min_x + 1
            bh = max_y - min_y + 1
            if bw < min_dim_s or bh < min_dim_s:
                continue
            if bw > max_dim_s or bh > max_dim_s:
                continue

            bbox_area = bw * bh
            fill_ratio = count / float(bbox_area)
            if fill_ratio < 0.78:
                continue

            squareness = min(bw, bh) / float(max(bw, bh))
            if prefer_square and squareness < 0.72:
                continue

            mean_rgb = (
                int(round(sum_r / count)),
                int(round(sum_g / count)),
                int(round(sum_b / count)),
            )

            # Check contrast against the immediate 1..3px outside rim on all 4 sides.
            # Taking per-point max across offsets 1..3px detects BOTH solid contrasting
            # cards (white box on dark/colored ground) AND thin-bordered frames on light ground.
            ring_diffs: List[float] = []
            for rx in range(min_x, max_x + 1, 2):
                top_d = [
                    color_dist(mean_rgb, px[rx, min_y - off])
                    for off in (1, 2, 3)
                    if min_y - off >= 0
                ]
                bot_d = [
                    color_dist(mean_rgb, px[rx, max_y + off])
                    for off in (1, 2, 3)
                    if max_y + off < sh
                ]
                if top_d:
                    ring_diffs.append(max(top_d))
                if bot_d:
                    ring_diffs.append(max(bot_d))
            for ry in range(min_y, max_y + 1, 2):
                left_d = [
                    color_dist(mean_rgb, px[min_x - off, ry])
                    for off in (1, 2, 3)
                    if min_x - off >= 0
                ]
                right_d = [
                    color_dist(mean_rgb, px[max_x + off, ry])
                    for off in (1, 2, 3)
                    if max_x + off < sw
                ]
                if left_d:
                    ring_diffs.append(max(left_d))
                if right_d:
                    ring_diffs.append(max(right_d))

            if not ring_diffs:
                continue
            border_contrast = sum(ring_diffs) / len(ring_diffs)
            if border_contrast < 16.0:
                continue

            # Map back to original pixel coordinates (expand 1px in small space
            # because smooth-pixel mask erodes the exact boundary by ~1px)
            ox1 = max(0, int(round((min_x - 1) / scale)))
            oy1 = max(0, int(round((min_y - 1) / scale)))
            ox2 = min(orig_w, int(round((max_x + 2) / scale)))
            oy2 = min(orig_h, int(round((max_y + 2) / scale)))
            ow = ox2 - ox1
            oh = oy2 - oy1

            # Verify interior uniformity on original image crop (central 80%)
            ix1 = ox1 + int(ow * 0.1)
            iy1 = oy1 + int(oh * 0.1)
            ix2 = ox2 - int(ow * 0.1)
            iy2 = oy2 - int(oh * 0.1)
            if ix2 <= ix1 + 4 or iy2 <= iy1 + 4:
                continue
            crop = rgb_full.crop((ix1, iy1, ix2, iy2))
            # Sample up to 256 points
            cw, ch = crop.size
            cpx = crop.load()
            step_x = max(1, cw // 16)
            step_y = max(1, ch // 16)
            diffs = []
            for yy in range(0, ch, step_y):
                for xx in range(0, cw, step_x):
                    diffs.append(color_dist(mean_rgb, cpx[xx, yy]))
            interior_dev = sum(diffs) / max(1, len(diffs))
            if interior_dev > 16.0:
                continue

            lum = rgb_luminance(mean_rgb)
            # Scoring: favor clean fill, squareness, brightness (QR cards are
            # typically light), crisp border contrast, and typical QR card size
            width_frac = ow / float(orig_w)
            size_score = 1.0 - min(1.0, abs(width_frac - 0.18) / 0.18)
            bright_bonus = 0.15 if lum >= 200 else (0.05 if lum >= 150 else 0.0)
            contrast_score = min(1.0, border_contrast / 60.0)
            uniform_score = max(0.0, 1.0 - interior_dev / 20.0)

            confidence = (
                0.30 * fill_ratio
                + 0.25 * (squareness if prefer_square else 0.85)
                + 0.20 * contrast_score
                + 0.15 * uniform_score
                + 0.10 * size_score
                + bright_bonus
            )
            confidence = round(min(0.99, confidence), 3)

            candidates.append(
                {
                    "box_px": [ox1, oy1, ow, oh],
                    "region_norm": [
                        round(ox1 / orig_w, 4),
                        round(oy1 / orig_h, 4),
                        round(ox2 / orig_w, 4),
                        round(oy2 / orig_h, 4),
                    ],
                    "mean_rgb": list(mean_rgb),
                    "brightness": round(lum, 1),
                    "fill_ratio": round(fill_ratio, 3),
                    "squareness": round(squareness, 3),
                    "border_contrast": round(border_contrast, 1),
                    "interior_dev": round(interior_dev, 2),
                    "confidence": confidence,
                }
            )

    candidates.sort(key=lambda c: c["confidence"], reverse=True)
    return candidates[:max_candidates]


def render_grid_overlay(img: Image.Image, candidates: List[Dict], out_path: Path) -> None:
    """Save a visual inspection copy with 0.1 normalized grid lines & candidates."""
    vis = img.convert("RGBA")
    w, h = vis.size
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    # 10x10 normalized grid
    for i in range(1, 10):
        x = int(round(w * i / 10.0))
        y = int(round(h * i / 10.0))
        draw.line([(x, 0), (x, h)], fill=(0, 220, 255, 110), width=max(1, w // 700))
        draw.line([(0, y), (w, y)], fill=(0, 220, 255, 110), width=max(1, w // 700))
        label = f"0.{i}"
        draw.rectangle([x + 2, 4, x + 36, 22], fill=(0, 0, 0, 170))
        draw.text((x + 6, 6), label, fill=(0, 255, 255, 255))
        draw.rectangle([4, y + 2, 38, y + 20], fill=(0, 0, 0, 170))
        draw.text((8, y + 4), label, fill=(0, 255, 255, 255))

    # Draw detected candidate boxes
    for idx, c in enumerate(candidates, start=1):
        bx, by, bw, bh = c["box_px"]
        draw.rectangle(
            [bx, by, bx + bw, by + bh],
            outline=(255, 45, 85, 240),
            width=max(3, w // 250),
        )
        tag = f"#{idx} ({c['confidence']:.2f})"
        draw.rectangle([bx, max(0, by - 22), bx + 110, by], fill=(255, 45, 85, 220))
        draw.text((bx + 5, max(0, by - 19)), tag, fill=(255, 255, 255, 255))

    out = Image.alpha_composite(vis, overlay).convert("RGB")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out.save(out_path)


# ---------------------------------------------------------------------------
# Overlay preprocessing (QR & Logo)
# ---------------------------------------------------------------------------

def trim_uniform_margin(img: Image.Image, tolerance: int = 18) -> Image.Image:
    """Trim excess uniform background around a QR code or solid-bg image."""
    rgba = img.convert("RGBA")
    # If image has meaningful transparency, trim by alpha channel first
    alpha = rgba.getchannel("A")
    alpha_bbox = alpha.getbbox()
    if alpha_bbox is None:
        return rgba
    alpha_extrema = alpha.getextrema()
    if alpha_extrema[0] < 10:
        # Transparent edges exist
        rgba = rgba.crop(alpha_bbox)

    # Check if all 4 corners share roughly the same opaque color (e.g. white QR margin)
    w, h = rgba.size
    if w < 4 or h < 4:
        return rgba
    corners = [
        rgba.getpixel((0, 0)),
        rgba.getpixel((w - 1, 0)),
        rgba.getpixel((0, h - 1)),
        rgba.getpixel((w - 1, h - 1)),
    ]
    if all(c[3] > 240 for c in corners):
        ref = corners[0][:3]
        if all(color_dist(c[:3], ref) <= tolerance for c in corners[1:]):
            rgb = rgba.convert("RGB")
            bg = Image.new("RGB", rgb.size, ref)
            diff = ImageChops.difference(rgb, bg).convert("L")
            mask = diff.point(lambda p: 255 if p > tolerance else 0)
            bbox = mask.getbbox()
            if bbox:
                return rgba.crop(bbox)
    return rgba


def is_binary_monochrome(img: Image.Image) -> bool:
    """Heuristic check for sharp pixel-grid black-and-white QR codes."""
    gray = img.convert("L")
    hist = gray.histogram()
    total = sum(hist)
    if total == 0:
        return False
    extremes = sum(hist[:35]) + sum(hist[220:])
    return (extremes / float(total)) > 0.90


def prepare_qr_card(
    qr_img: Image.Image,
    target_w: int,
    target_h: int,
    quiet_zone: float,
    card_bg: Tuple[int, int, int, int],
    radius: int,
    border_color: Optional[Tuple[int, int, int, int]],
    border_width: int,
    trim: bool = True,
) -> Image.Image:
    """Build a crisp, scannable QR card ready to composite onto the poster."""
    # Force square card centered inside target box
    side = min(target_w, target_h)
    qr = trim_uniform_margin(qr_img) if trim else qr_img.convert("RGBA")

    # Preserve aspect ratio of the QR artwork (usually 1:1)
    pad = max(4, int(round(side * quiet_zone)))
    inner_max = max(16, side - 2 * pad)
    qw, qh = qr.size
    scale = min(inner_max / float(qw), inner_max / float(qh))
    new_w = max(16, int(round(qw * scale)))
    new_h = max(16, int(round(qh * scale)))

    # Use NEAREST when upscaling crisp B&W QR codes so module edges stay razor-sharp;
    # use LANCZOS for downscaling or colored/circular mini-program codes.
    if scale >= 1.0 and is_binary_monochrome(qr):
        resample = Image.Resampling.NEAREST
    else:
        resample = Image.Resampling.LANCZOS
    qr_resized = qr.resize((new_w, new_h), resample)

    # Create solid card background (defaults to pure white for maximum scan reliability)
    bg_rgba = card_bg if card_bg[3] > 0 else (255, 255, 255, 255)
    card = Image.new("RGBA", (side, side), bg_rgba)
    ox = (side - new_w) // 2
    oy = (side - new_h) // 2
    card.alpha_composite(qr_resized, (ox, oy))

    # Apply rounded corners if requested
    eff_radius = max(0, min(radius, side // 4))
    if eff_radius > 0:
        mask = Image.new("L", (side, side), 0)
        mdraw = ImageDraw.Draw(mask)
        mdraw.rounded_rectangle([0, 0, side - 1, side - 1], radius=eff_radius, fill=255)
        card.putalpha(ImageChops.multiply(card.getchannel("A"), mask))

    # Optional crisp subtle border
    if border_color is not None and border_color[3] > 0 and border_width > 0:
        bdraw = ImageDraw.Draw(card)
        inset = border_width // 2
        bdraw.rounded_rectangle(
            [inset, inset, side - 1 - inset, side - 1 - inset],
            radius=eff_radius,
            outline=border_color,
            width=border_width,
        )

    return card


def remove_solid_bg_to_alpha(img: Image.Image, tolerance: int = 24) -> Image.Image:
    """Convert flood-filled solid outer background color (e.g. white box) to alpha."""
    rgba = img.convert("RGBA")
    w, h = rgba.size
    if w < 4 or h < 4:
        return rgba
    px = rgba.load()
    corners = [px[0, 0], px[w - 1, 0], px[0, h - 1], px[w - 1, h - 1]]
    if not all(c[3] > 240 for c in corners):
        return rgba  # Already transparent
    ref = corners[0][:3]
    if not all(color_dist(c[:3], ref) <= tolerance for c in corners[1:]):
        return rgba  # Non-uniform corners

    visited = [[False] * w for _ in range(h)]
    q = deque()
    for sx, sy in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        visited[sy][sx] = True
        q.append((sx, sy))

    while q:
        cx, cy = q.popleft()
        c = px[cx, cy]
        d = color_dist(c[:3], ref)
        if d <= tolerance:
            px[cx, cy] = (c[0], c[1], c[2], 0)
            for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                if 0 <= nx < w and 0 <= ny < h and not visited[ny][nx]:
                    visited[ny][nx] = True
                    q.append((nx, ny))
        elif d <= tolerance * 1.8:
            # Soft anti-aliased edge feathering
            alpha = int(round(255 * (d - tolerance) / (tolerance * 0.8)))
            px[cx, cy] = (c[0], c[1], c[2], min(c[3], max(0, min(255, alpha))))
    return rgba


def prepare_logo_overlay(
    logo_img: Image.Image,
    target_w: int,
    target_h: int,
    padding_ratio: float,
    card_bg: Tuple[int, int, int, int],
    radius: int,
    remove_bg: bool,
    trim: bool = True,
) -> Image.Image:
    """Prepare a strict-fidelity brand logo preserving exact aspect ratio."""
    logo = logo_img.convert("RGBA")
    if remove_bg:
        logo = remove_solid_bg_to_alpha(logo)

    if trim:
        alpha = logo.getchannel("A")
        bbox = alpha.getbbox()
        if bbox:
            logo = logo.crop(bbox)

    pad_x = int(round(target_w * padding_ratio)) if card_bg[3] > 0 else 0
    pad_y = int(round(target_h * padding_ratio)) if card_bg[3] > 0 else 0
    avail_w = max(8, target_w - 2 * pad_x)
    avail_h = max(8, target_h - 2 * pad_y)

    lw, lh = logo.size
    scale = min(avail_w / float(lw), avail_h / float(lh))
    new_w = max(8, int(round(lw * scale)))
    new_h = max(8, int(round(lh * scale)))
    logo_resized = logo.resize((new_w, new_h), Image.Resampling.LANCZOS)

    if card_bg[3] > 0:
        cw = new_w + 2 * pad_x
        ch = new_h + 2 * pad_y
        canvas = Image.new("RGBA", (cw, ch), card_bg)
        canvas.alpha_composite(logo_resized, (pad_x, pad_y))
        eff_radius = max(0, min(radius, min(cw, ch) // 2))
        if eff_radius > 0:
            mask = Image.new("L", (cw, ch), 0)
            ImageDraw.Draw(mask).rounded_rectangle(
                [0, 0, cw - 1, ch - 1], radius=eff_radius, fill=255
            )
            canvas.putalpha(ImageChops.multiply(canvas.getchannel("A"), mask))
        return canvas

    return logo_resized


def composite_with_optional_shadow(
    base: Image.Image,
    overlay: Image.Image,
    pos_x: int,
    pos_y: int,
    shadow: bool,
) -> Image.Image:
    """Alpha-composite overlay onto base with optional soft drop shadow."""
    out = base.convert("RGBA")
    if shadow:
        ow, oh = overlay.size
        blur_r = max(4, min(14, min(ow, oh) // 18))
        offset_y = max(2, blur_r // 3)
        pad = blur_r * 3
        sh_layer = Image.new("RGBA", (ow + 2 * pad, oh + 2 * pad), (0, 0, 0, 0))
        alpha = overlay.getchannel("A").point(lambda p: int(p * 0.28))
        black = Image.new("RGBA", (ow, oh), (0, 0, 0, 255))
        black.putalpha(alpha)
        sh_layer.paste(black, (pad, pad + offset_y))
        sh_layer = sh_layer.filter(ImageFilter.GaussianBlur(radius=blur_r))
        out.alpha_composite(sh_layer, (pos_x - pad, pos_y - pad))

    out.alpha_composite(overlay, (pos_x, pos_y))
    return out


def verify_qr_scannable(poster_img: Image.Image, box: Tuple[int, int, int, int]) -> Dict:
    """Optional QR scannability check using OpenCV if installed."""
    try:
        import cv2  # type: ignore
        import numpy as np  # type: ignore
    except ImportError:
        return {"checked": False, "reason": "cv2 not installed"}

    x1, y1, x2, y2 = box
    w, h = poster_img.size
    pad = max(12, int(round(min(x2 - x1, y2 - y1) * 0.15)))
    crop = poster_img.crop(
        (max(0, x1 - pad), max(0, y1 - pad), min(w, x2 + pad), min(h, y2 + pad))
    ).convert("RGB")
    arr = np.array(crop)[:, :, ::-1]  # RGB -> BGR
    detector = cv2.QRCodeDetector()
    data, points, _ = detector.detectAndDecode(arr)
    if data:
        return {"checked": True, "scannable": True, "decoded": data}
    # Retry with grayscale + threshold in case of slight background contrast
    gray = cv2.cvtColor(arr, cv2.COLOR_BGR2GRAY)
    data2, _, _ = detector.detectAndDecode(gray)
    if data2:
        return {"checked": True, "scannable": True, "decoded": data2}
    return {
        "checked": True,
        "scannable": False,
        "decoded": "",
        "note": "Standard QR decoder returned empty (normal for circular WeChat mini-program codes; verify visually).",
    }


def check_logo_contrast(
    base_img: Image.Image,
    overlay: Image.Image,
    x: int,
    y: int,
) -> Dict:
    """Compare average foreground luminance of logo against local background."""
    ow, oh = overlay.size
    bw, bh = base_img.size
    crop_bg = base_img.crop(
        (max(0, x), max(0, y), min(bw, x + ow), min(bh, y + oh))
    ).convert("RGB")
    # Downscale for quick mean luminance
    bg_small = crop_bg.resize((16, 16), Image.Resampling.BILINEAR)
    bg_lums = [rgb_luminance(p) for p in bg_small.getdata()]
    bg_lum = sum(bg_lums) / max(1, len(bg_lums))

    ov_small = overlay.resize((24, 24), Image.Resampling.BILINEAR)
    fg_lums = [rgb_luminance(p[:3]) for p in ov_small.getdata() if p[3] > 128]
    if not fg_lums:
        return {"bg_luminance": round(bg_lum, 1), "fg_luminance": None, "contrast_diff": None}
    fg_lum = sum(fg_lums) / len(fg_lums)
    diff = abs(fg_lum - bg_lum)
    return {
        "bg_luminance": round(bg_lum, 1),
        "fg_luminance": round(fg_lum, 1),
        "contrast_diff": round(diff, 1),
        "low_contrast_warning": diff < 55.0,
    }


# ---------------------------------------------------------------------------
# CLI subcommands
# ---------------------------------------------------------------------------

def cmd_inspect(args: argparse.Namespace) -> int:
    poster_path = Path(args.poster)
    if not poster_path.is_file():
        sys.stderr.write(f"ERROR: poster not found: {poster_path}\n")
        return 1

    img = Image.open(poster_path)
    w, h = img.size
    search_box = None
    if args.region:
        search_box = parse_region_norm(args.region, w, h)

    candidates = detect_reserved_slots(
        img,
        search_box=search_box,
        prefer_square=not args.any_aspect,
        max_candidates=args.top_k,
    )

    if args.grid:
        render_grid_overlay(img, candidates, Path(args.grid))

    report = {
        "poster": str(poster_path),
        "size": [w, h],
        "grid_image": str(args.grid) if args.grid else None,
        "candidates": candidates,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


def cmd_paste(args: argparse.Namespace) -> int:
    poster_path = Path(args.poster)
    overlay_path = Path(args.overlay)
    out_path = Path(args.out)

    if not poster_path.is_file():
        sys.stderr.write(f"ERROR: poster not found: {poster_path}\n")
        return 1
    if not overlay_path.is_file():
        sys.stderr.write(f"ERROR: overlay asset not found: {overlay_path}\n")
        return 1

    base = Image.open(poster_path).convert("RGBA")
    ov_raw = Image.open(overlay_path)
    w, h = base.size

    # Determine target bounding box (x1, y1, x2, y2)
    snapped_candidate = None
    if args.box:
        target = parse_box_px(args.box, w, h)
    elif args.region:
        region_px = parse_region_norm(args.region, w, h)
        if args.type == "qr" and args.auto_snap:
            cands = detect_reserved_slots(base, search_box=region_px, prefer_square=True, max_candidates=1)
            if cands and cands[0]["confidence"] >= 0.65:
                bx, by, bw, bh = cands[0]["box_px"]
                target = (bx, by, bx + bw, by + bh)
                snapped_candidate = cands[0]
            else:
                target = region_px
        else:
            target = region_px
    else:
        # Anchor-based placement
        if args.type == "qr" and args.auto_snap:
            # Search quadrant corresponding to anchor
            a = args.anchor.lower().replace("_", "-")
            qx1 = 0 if "left" in a else (w // 4 if "center" in a else w // 2)
            qx2 = w // 2 if "left" in a else (3 * w // 4 if "center" in a else w)
            qy1 = 0 if "top" in a else (h // 4 if a == "center" else h // 2)
            qy2 = h // 2 if "top" in a else (3 * h // 4 if a == "center" else h)
            cands = detect_reserved_slots(
                base, search_box=(qx1, qy1, qx2, qy2), prefer_square=True, max_candidates=1
            )
            if cands and cands[0]["confidence"] >= 0.72:
                bx, by, bw, bh = cands[0]["box_px"]
                target = (bx, by, bx + bw, by + bh)
                snapped_candidate = cands[0]
            else:
                target = anchor_default_box(
                    args.anchor, w, h, args.size_ratio, args.margin_ratio, aspect=1.0
                )
        else:
            aspect = ov_raw.width / float(max(1, ov_raw.height)) if args.type == "logo" else 1.0
            target = anchor_default_box(
                args.anchor, w, h, args.size_ratio, args.margin_ratio, aspect=aspect
            )

    tx1, ty1, tx2, ty2 = target
    tw, th = tx2 - tx1, ty2 - ty1

    # Slightly expand target by 2% when snapped so any faint AI placeholder border/tint is cleanly covered
    if snapped_candidate is not None and args.cover_expand > 0:
        exp = max(1, int(round(min(tw, th) * args.cover_expand)))
        tx1 = max(0, tx1 - exp)
        ty1 = max(0, ty1 - exp)
        tx2 = min(w, tx2 + exp)
        ty2 = min(h, ty2 + exp)
        tw, th = tx2 - tx1, ty2 - ty1

    if args.type == "qr":
        card_bg = parse_hex_color(args.card_bg or "#FFFFFF")
        border_c = parse_hex_color(args.border_color) if args.border_color else None
        radius = args.radius if args.radius is not None else max(4, int(round(min(tw, th) * 0.06)))
        card = prepare_qr_card(
            ov_raw,
            target_w=tw,
            target_h=th,
            quiet_zone=args.quiet_zone,
            card_bg=card_bg,
            radius=radius,
            border_color=border_c,
            border_width=args.border_width,
            trim=not args.no_trim,
        )
        # Center square card within target box
        px_x = tx1 + (tw - card.width) // 2
        px_y = ty1 + (th - card.height) // 2
        # Default shadow only when not snapped onto an already-drawn card
        use_shadow = args.shadow if args.shadow is not None else (snapped_candidate is None)
        result = composite_with_optional_shadow(base, card, px_x, px_y, shadow=use_shadow)
        placed_box = (px_x, px_y, px_x + card.width, px_y + card.height)
    else:
        card_bg = parse_hex_color(args.card_bg or "transparent")
        radius = args.radius if args.radius is not None else 12
        logo_ov = prepare_logo_overlay(
            ov_raw,
            target_w=tw,
            target_h=th,
            padding_ratio=args.padding,
            card_bg=card_bg,
            radius=radius,
            remove_bg=args.remove_bg,
            trim=not args.no_trim,
        )
        # Align inside target box according to anchor horizontally/vertically
        a = (args.anchor or "center").lower().replace("_", "-")
        if "left" in a:
            px_x = tx1
        elif "right" in a:
            px_x = tx2 - logo_ov.width
        else:
            px_x = tx1 + (tw - logo_ov.width) // 2

        if "top" in a:
            px_y = ty1
        elif "bottom" in a:
            px_y = ty2 - logo_ov.height
        else:
            px_y = ty1 + (th - logo_ov.height) // 2

        use_shadow = bool(args.shadow)
        result = composite_with_optional_shadow(base, logo_ov, px_x, px_y, shadow=use_shadow)
        placed_box = (px_x, px_y, px_x + logo_ov.width, px_y + logo_ov.height)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    if out_path.suffix.lower() in (".jpg", ".jpeg"):
        result.convert("RGB").save(out_path, quality=95)
    else:
        result.save(out_path)

    report: Dict = {
        "ok": True,
        "type": args.type,
        "out": str(out_path),
        "poster_size": [w, h],
        "placed_box_px": [
            placed_box[0],
            placed_box[1],
            placed_box[2] - placed_box[0],
            placed_box[3] - placed_box[1],
        ],
        "placed_region_norm": [
            round(placed_box[0] / w, 4),
            round(placed_box[1] / h, 4),
            round(placed_box[2] / w, 4),
            round(placed_box[3] / h, 4),
        ],
        "auto_snapped": snapped_candidate is not None,
    }
    if snapped_candidate is not None:
        report["snapped_confidence"] = snapped_candidate["confidence"]

    if args.type == "qr":
        report["qr_verify"] = verify_qr_scannable(result, placed_box)
    else:
        report["contrast"] = check_logo_contrast(base, logo_ov, placed_box[0], placed_box[1])

    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Inspect reserved slots and composite QR codes or brand logos onto posters."
    )
    sub = p.add_subparsers(dest="cmd", required=True)

    # inspect
    p_ins = sub.add_parser("inspect", help="Detect reserved blank card slots & optionally render coordinate grid.")
    p_ins.add_argument("poster", help="Path to raw poster PNG/JPG.")
    p_ins.add_argument("--region", help="Optional normalized search region 'x1,y1,x2,y2' (0..1).")
    p_ins.add_argument("--grid", help="Optional output path to save a 0.0-1.0 coordinate grid preview image.")
    p_ins.add_argument("--any-aspect", action="store_true", help="Also include non-square rectangular blank zones.")
    p_ins.add_argument("--top-k", type=int, default=5, help="Max candidate slots to return (default 5).")
    p_ins.set_defaults(func=cmd_inspect)

    # paste
    p_pa = sub.add_parser("paste", help="Composite a QR code or brand logo onto the poster.")
    p_pa.add_argument("--poster", required=True, help="Path to source poster (e.g. poster_raw.png).")
    p_pa.add_argument("--overlay", required=True, help="Path to QR code or brand logo image.")
    p_pa.add_argument("--out", required=True, help="Output poster path (e.g. poster.png).")
    p_pa.add_argument("--type", choices=["qr", "logo"], required=True, help="Overlay asset type.")

    # Target location (priority: --box > --region > --anchor)
    p_pa.add_argument("--box", help="Exact pixel target 'x,y,w,h'.")
    p_pa.add_argument("--region", help="Normalized target 'x1,y1,x2,y2' (0..1).")
    p_pa.add_argument(
        "--anchor",
        default="bottom-right",
        help="Fallback or alignment anchor: top-left, top-center, top-right, bottom-left, bottom-center, bottom-right, center.",
    )
    p_pa.add_argument(
        "--size-ratio",
        type=float,
        default=0.18,
        help="Overlay width as fraction of poster short side when using --anchor without snap (default 0.18).",
    )
    p_pa.add_argument(
        "--margin-ratio",
        type=float,
        default=0.055,
        help="Safe outer margin as fraction of poster width/height when using --anchor (default 0.055).",
    )

    # QR & Logo styling options
    p_pa.add_argument(
        "--auto-snap",
        dest="auto_snap",
        action="store_true",
        default=True,
        help="Auto-snap QR code to a detected reserved blank card inside --region or anchor quadrant (default on).",
    )
    p_pa.add_argument(
        "--no-snap",
        dest="auto_snap",
        action="store_false",
        help="Disable auto-snap and paste strictly at --region / --anchor.",
    )
    p_pa.add_argument(
        "--cover-expand",
        type=float,
        default=0.02,
        help="Slight outward expansion ratio when snapped to cover faint placeholder edges (default 0.02).",
    )
    p_pa.add_argument(
        "--quiet-zone",
        type=float,
        default=0.08,
        help="QR quiet-zone white margin fraction on each side (default 0.08).",
    )
    p_pa.add_argument(
        "--padding",
        type=float,
        default=0.14,
        help="Logo internal padding when --card-bg is non-transparent (default 0.14).",
    )
    p_pa.add_argument(
        "--card-bg",
        help="Card backing hex color (QR defaults to #FFFFFF; logo defaults to transparent).",
    )
    p_pa.add_argument("--radius", type=int, help="Corner radius in pixels.")
    p_pa.add_argument("--border-color", help="Optional card border hex color (e.g. #E5E5E5).")
    p_pa.add_argument("--border-width", type=int, default=2, help="Card border width in px (default 2).")
    p_pa.add_argument(
        "--shadow",
        dest="shadow",
        action="store_true",
        default=None,
        help="Add soft drop shadow behind card/overlay.",
    )
    p_pa.add_argument(
        "--no-shadow",
        dest="shadow",
        action="store_false",
        help="Disable drop shadow.",
    )
    p_pa.add_argument(
        "--remove-bg",
        action="store_true",
        help="(Logo only) Flood-fill remove uniform solid background color to alpha.",
    )
    p_pa.add_argument(
        "--no-trim",
        action="store_true",
        help="Do not auto-trim outer margins of the overlay image.",
    )
    p_pa.set_defaults(func=cmd_paste)
    return p


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Objective visual DNA & spatial layout analyzer for reference posters.

Extracts factual measurements from a user-supplied reference image so an agent
can accurately preserve its palette, surface craft, typography alignment,
silhouette balance, edge bleed, and negative space without hallucination.

Dependencies: Python 3.8+ and Pillow (PIL) only.

Usage:
  python3 scripts/analyze_reference.py ref.jpg
  python3 scripts/analyze_reference.py ref.jpg --grid poster/slug/ref1_grid.png
"""

from __future__ import annotations

import argparse
import colorsys
import json
import math
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

try:
    from PIL import Image, ImageDraw, ImageFilter, ImageFont
except ImportError as exc:
    sys.stderr.write("ERROR: Pillow (PIL) is required. Install with: pip install Pillow\n")
    raise SystemExit(1) from exc


STANDARD_ASPECTS: List[Tuple[str, float]] = [
    ("9:16", 9 / 16),
    ("2:3", 2 / 3),
    ("3:4", 3 / 4),
    ("4:5", 4 / 5),
    ("1:1", 1.0),
    ("5:4", 5 / 4),
    ("4:3", 4 / 3),
    ("3:2", 3 / 2),
    ("16:9", 16 / 9),
]


def closest_aspect(width: int, height: int) -> str:
    ratio = width / max(height, 1)
    best_label, best_val = min(STANDARD_ASPECTS, key=lambda kv: abs(kv[1] - ratio))
    if abs(best_val - ratio) / best_val <= 0.08:
        return best_label
    g = math.gcd(width, height)
    return f"{width // g}:{height // g}"


def rgb_to_hex(rgb: Tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def rgb_dist(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def rgb_luminance(rgb: Tuple[int, int, int]) -> float:
    return 0.299 * rgb[0] + 0.587 * rgb[1] + 0.114 * rgb[2]


def median_rgb(samples: List[Tuple[int, int, int]]) -> Tuple[int, int, int]:
    if not samples:
        return (245, 245, 245)
    rs = sorted(c[0] for c in samples)
    gs = sorted(c[1] for c in samples)
    bs = sorted(c[2] for c in samples)
    m = len(samples) // 2
    return (rs[m], gs[m], bs[m])


def describe_color(rgb: Tuple[int, int, int]) -> str:
    """Return a concise semantic color family name from RGB."""
    r, g, b = rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    hue_deg = h * 360.0

    if v < 0.13:
        return "near-black"
    if s < 0.08:
        if v > 0.93:
            return "pure white"
        if v > 0.80:
            return "off-white / light gray"
        if v > 0.45:
            return "mid gray"
        return "charcoal gray"
    if s < 0.18 and v > 0.84:
        if 15 <= hue_deg <= 65:
            return "warm cream / paper white"
        if 170 <= hue_deg <= 260:
            return "cool pale white"
        return "tinted off-white"

    if hue_deg < 14 or hue_deg >= 342:
        base = "red"
    elif hue_deg < 36:
        base = "orange" if v > 0.55 and s > 0.45 else "brown / terracotta"
    elif hue_deg < 48:
        base = "amber / gold" if s > 0.45 else "warm tan / beige"
    elif hue_deg < 70:
        base = "yellow" if v > 0.70 else "olive"
    elif hue_deg < 105:
        base = "lime / chartreuse" if s > 0.55 and v > 0.65 else "olive green"
    elif hue_deg < 162:
        base = "green"
    elif hue_deg < 198:
        base = "teal / cyan"
    elif hue_deg < 224:
        base = "sky / slate blue"
    elif hue_deg < 252:
        base = "blue / navy"
    elif hue_deg < 292:
        base = "purple / indigo"
    else:
        base = "magenta / pink"

    prefix = ""
    if v < 0.34:
        prefix = "deep dark "
    elif v > 0.84 and s < 0.42:
        prefix = "pale "
    elif s > 0.72 and v > 0.72:
        prefix = "vivid "
    elif s < 0.35:
        prefix = "muted "

    return f"{prefix}{base}".strip()


def extract_palette(img_small: Image.Image) -> List[Dict[str, object]]:
    """Extract dominant colors plus small high-saturation accent colors."""
    w, h = img_small.size
    total = max(w * h, 1)

    quant = img_small.quantize(colors=24, method=Image.Quantize.MEDIANCUT)
    raw_palette = quant.getpalette() or []
    counts = quant.getcolors(maxcolors=32) or []

    clusters: List[Dict[str, object]] = []
    for count, idx in sorted(counts, reverse=True):
        rgb = (
            raw_palette[idx * 3],
            raw_palette[idx * 3 + 1],
            raw_palette[idx * 3 + 2],
        )
        merged = False
        for c in clusters:
            if rgb_dist(rgb, c["rgb"]) < 36:
                tot = c["count"] + count
                c["rgb"] = tuple(
                    int(round((c["rgb"][k] * c["count"] + rgb[k] * count) / tot))
                    for k in range(3)
                )
                c["count"] = tot
                merged = True
                break
        if not merged:
            clusters.append({"rgb": rgb, "count": count})

    clusters.sort(key=lambda c: c["count"], reverse=True)

    selected: List[Dict[str, object]] = []
    for c in clusters:
        pct = 100.0 * c["count"] / total
        if len(selected) < 4 and pct >= 2.0:
            selected.append(c)

    # Capture small vivid accent colors (e.g., bright yellow detail, orange switch, neon tape)
    # and high-contrast ink/headline colors (e.g., pure white text on a dark ground).
    ground_lum = rgb_luminance(selected[0]["rgb"]) if selected else 128.0
    for c in clusters:
        if c in selected:
            continue
        pct = 100.0 * c["count"] / total
        if pct < 0.12:
            continue
        r, g, b = (x / 255.0 for x in c["rgb"])
        _, s, v = colorsys.rgb_to_hsv(r, g, b)
        is_vivid_accent = s >= 0.50 and v >= 0.40 and all(rgb_dist(c["rgb"], ex["rgb"]) >= 50 for ex in selected)
        is_contrast_ink = pct >= 0.8 and abs(rgb_luminance(c["rgb"]) - ground_lum) >= 140 and all(
            rgb_dist(c["rgb"], ex["rgb"]) >= 65 for ex in selected
        )
        if is_vivid_accent or is_contrast_ink:
            selected.append(c)
            if len(selected) >= 6:
                break

    if not selected and clusters:
        selected = clusters[:4]

    results: List[Dict[str, object]] = []
    for i, c in enumerate(selected):
        rgb = c["rgb"]
        pct = round(100.0 * c["count"] / total, 1)
        r, g, b = (x / 255.0 for x in rgb)
        _, s, _ = colorsys.rgb_to_hsv(r, g, b)
        role = "ground" if i == 0 else ("primary" if i == 1 else ("secondary" if pct >= 6.0 else "accent"))
        results.append(
            {
                "hex": rgb_to_hex(rgb),
                "area_pct": pct,
                "name": describe_color(rgb),
                "role_hint": role,
                "luminance": round(rgb_luminance(rgb), 1),
                "saturation": round(s, 2),
            }
        )
    return results


def estimate_ground_and_border(img_small: Image.Image) -> Tuple[Tuple[int, int, int], bool, Optional[str]]:
    """Estimate background color from perimeter bands and detect thin worn/framed borders."""
    w, h = img_small.size
    px = img_small.load()

    def sample_ring(margin_lo: float, margin_hi: float) -> List[Tuple[int, int, int]]:
        x1, x2 = int(w * margin_lo), max(int(w * margin_hi), int(w * margin_lo) + 1)
        y1, y2 = int(h * margin_lo), max(int(h * margin_hi), int(h * margin_lo) + 1)
        samples: List[Tuple[int, int, int]] = []
        for x in range(w):
            for y in range(y1, min(y2, h)):
                samples.append(px[x, y])
            for y in range(max(h - y2, 0), h - y1):
                samples.append(px[x, y])
        for y in range(y2, max(h - y2, y2)):
            for x in range(x1, min(x2, w)):
                samples.append(px[x, y])
            for x in range(max(w - x2, 0), w - x1):
                samples.append(px[x, y])
        return samples

    outer = sample_ring(0.0, 0.015)
    inner = sample_ring(0.03, 0.075)
    outer_med = median_rgb(outer)
    inner_med = median_rgb(inner)

    has_border = False
    border_hex: Optional[str] = None
    if rgb_dist(outer_med, inner_med) >= 42:
        edge_checks = [
            [px[x, 0] for x in range(w)],
            [px[x, h - 1] for x in range(w)],
            [px[0, y] for y in range(h)],
            [px[w - 1, y] for y in range(h)],
        ]
        matching_edges = sum(
            1 for edge in edge_checks
            if sum(1 for c in edge if rgb_dist(c, outer_med) < 40) / max(len(edge), 1) >= 0.55
        )
        if matching_edges >= 3:
            has_border = True
            border_hex = rgb_to_hex(outer_med)

    clusters: List[List[Tuple[int, int, int]]] = []
    step = max(1, len(inner) // 400)
    for c in inner[::step]:
        placed = False
        for cl in clusters:
            if rgb_dist(c, cl[0]) < 34:
                cl.append(c)
                placed = True
                break
        if not placed:
            clusters.append([c])
    clusters.sort(key=len, reverse=True)
    ground = median_rgb(clusters[0]) if clusters else inner_med
    return ground, has_border, border_hex


def estimate_surface_texture(img_med: Image.Image, ground_rgb: Tuple[int, int, int]) -> Dict[str, object]:
    """Estimate background surface grain / paper texture vs clean digital flat finish."""
    w, h = img_med.size
    px = img_med.load()
    diffs: List[float] = []
    step_x = max(1, w // 120)
    step_y = max(1, h // 120)
    for y in range(2, h - 2, step_y):
        for x in range(2, w - 2, step_x):
            c = px[x, y]
            if rgb_dist(c, ground_rgb) < 55:
                d1 = abs(c[0] - px[x + 1, y][0]) + abs(c[1] - px[x + 1, y][1]) + abs(c[2] - px[x + 1, y][2])
                d2 = abs(c[0] - px[x, y + 1][0]) + abs(c[1] - px[x, y + 1][1]) + abs(c[2] - px[x, y + 1][2])
                diffs.append((d1 + d2) / 6.0)

    if len(diffs) < 25:
        return {"texture_level": "full_bleed_scene", "grain_score": None}

    diffs.sort()
    p50 = diffs[len(diffs) // 2]
    p80 = diffs[int(len(diffs) * 0.80)]
    score = round((p50 + p80) / 2.0, 2)
    if score < 1.3:
        level = "flat_clean"
    elif score < 4.5:
        level = "subtle_paper_or_matte_grain"
    else:
        level = "rich_print_paper_or_photo_texture"
    return {"texture_level": level, "grain_score": score}


def _build_local_gradient_model(
    img_small: Image.Image,
    ground_rgb: Tuple[int, int, int],
    pad_x: int,
    pad_y: int,
) -> Tuple[Tuple[int, int, int], Tuple[int, int, int], Tuple[int, int, int], Tuple[int, int, int]]:
    """Estimate 4-corner background colors (falling back to global ground if a corner has foreground)."""
    w, h = img_small.size
    px = img_small.load()
    bw = max(6, int(w * 0.14))
    bh = max(6, int(h * 0.14))

    boxes = [
        (pad_x, pad_y, min(w - pad_x, pad_x + bw), min(h - pad_y, pad_y + bh)),  # TL
        (max(pad_x, w - pad_x - bw), pad_y, w - pad_x, min(h - pad_y, pad_y + bh)),  # TR
        (pad_x, max(pad_y, h - pad_y - bh), min(w - pad_x, pad_x + bw), h - pad_y),  # BL
        (max(pad_x, w - pad_x - bw), max(pad_y, h - pad_y - bh), w - pad_x, h - pad_y),  # BR
    ]
    corners: List[Tuple[int, int, int]] = []
    for x1, y1, x2, y2 in boxes:
        samples = [px[x, y] for y in range(y1, y2) for x in range(x1, x2)]
        med = median_rgb(samples)
        # Only adapt a corner if it is a smooth lighting/gradient shift of the ground color,
        # not a distinct foreground silhouette/object touching that corner.
        if rgb_dist(med, ground_rgb) <= 70:
            corners.append(med)
        else:
            corners.append(ground_rgb)
    return corners[0], corners[1], corners[2], corners[3]


def analyze_spatial_layout(
    img_small: Image.Image,
    ground_rgb: Tuple[int, int, int],
    has_border: bool,
) -> Dict[str, object]:
    """Compute 3x3 visual mass map, band alignment hints, open space zones, and hero bbox."""
    w, h = img_small.size
    px = img_small.load()
    gray = img_small.convert("L").load()

    pad_x = max(2, int(w * 0.03) if has_border else 2)
    pad_y = max(2, int(h * 0.03) if has_border else 2)

    tl, tr, bl, br = _build_local_gradient_model(img_small, ground_rgb, pad_x, pad_y)

    # Foreground binary grid (1 = ink/text/subject, 0 = quiet/gradient ground)
    fg = [[0] * w for _ in range(h)]
    for y in range(pad_y, h - pad_y):
        ty = (y - pad_y) / max(h - 2 * pad_y - 1, 1)
        for x in range(pad_x, w - pad_x):
            tx = (x - pad_x) / max(w - 2 * pad_x - 1, 1)
            # Bilinear background estimate at (x, y)
            bg = (
                int((1 - tx) * (1 - ty) * tl[0] + tx * (1 - ty) * tr[0] + (1 - tx) * ty * bl[0] + tx * ty * br[0]),
                int((1 - tx) * (1 - ty) * tl[1] + tx * (1 - ty) * tr[1] + (1 - tx) * ty * bl[1] + tx * ty * br[1]),
                int((1 - tx) * (1 - ty) * tl[2] + tx * (1 - ty) * tr[2] + (1 - tx) * ty * bl[2] + tx * ty * br[2]),
            )
            cd_local = rgb_dist(px[x, y], bg)
            cd_global = rgb_dist(px[x, y], ground_rgb)
            # Interior Sobel-like gradient magnitude (no border artifacts)
            gx = abs(gray[x + 1, y] - gray[x - 1, y])
            gy = abs(gray[x, y + 1] - gray[x, y - 1])
            grad = gx + gy
            if (cd_local >= 32 and cd_global >= 24) or grad >= 38:
                fg[y][x] = 1

    def region_density(x1: int, y1: int, x2: int, y2: int) -> float:
        x1, x2 = max(pad_x, x1), min(w - pad_x, x2)
        y1, y2 = max(pad_y, y1), min(h - pad_y, y2)
        area = max((x2 - x1) * (y2 - y1), 1)
        ones = sum(fg[y][x] for y in range(y1, y2) for x in range(x1, x2))
        return round(100.0 * ones / area, 1)

    rows = [("top", 0, h // 3), ("middle", h // 3, (2 * h) // 3), ("bottom", (2 * h) // 3, h)]
    cols = [("left", 0, w // 3), ("center", w // 3, (2 * w) // 3), ("right", (2 * w) // 3, w)]

    grid_3x3: Dict[str, Dict[str, float]] = {}
    open_zones: List[str] = []
    for rname, y1, y2 in rows:
        grid_3x3[rname] = {}
        for cname, x1, x2 in cols:
            d = region_density(x1, y1, x2, y2)
            grid_3x3[rname][cname] = d
            if d < 12.0:
                open_zones.append(f"{rname}-{cname}")

    def band_summary(y1: int, y2: int) -> Dict[str, object]:
        ys_lo, ys_hi = max(pad_y, y1), min(h - pad_y, y2)
        left_d = region_density(0, y1, w // 3, y2)
        center_d = region_density(w // 3, y1, (2 * w) // 3, y2)
        right_d = region_density((2 * w) // 3, y1, w, y2)
        total_d = region_density(0, y1, w, y2)
        if total_d < 3.0:
            return {
                "density_pct": total_d,
                "balance_hint": "open-void",
                "left_center_right_pct": [left_d, center_d, right_d],
            }

        band_h = max(ys_hi - ys_lo, 1)
        col_counts = [sum(fg[y][x] for y in range(ys_lo, ys_hi)) for x in range(w)]
        active_xs = [x for x in range(pad_x, w - pad_x) if col_counts[x] >= max(2, int(band_h * 0.08))]
        if not active_xs:
            active_xs = [x for x in range(pad_x, w - pad_x) if col_counts[x] > 0]

        xs = [x for y in range(ys_lo, ys_hi) for x in range(pad_x, w - pad_x) if fg[y][x]]
        x_min_pct = round(100.0 * min(active_xs) / w, 1) if active_xs else 0.0
        x_max_pct = round(100.0 * max(active_xs) / w, 1) if active_xs else 0.0
        x_com_pct = round(100.0 * (sum(xs) / len(xs)) / w, 1) if xs else 50.0
        span_pct = round(x_max_pct - x_min_pct, 1)
        left_margin = x_min_pct
        right_margin = round(100.0 - x_max_pct, 1)

        if abs(left_margin - right_margin) <= 9.0 and 43.0 <= x_com_pct <= 57.0:
            hint = "full-width-balanced" if span_pct >= 88.0 else "centered"
        elif left_d > right_d + 12 and x_com_pct < 45:
            hint = "left-weighted"
        elif right_d > left_d + 12 and x_com_pct > 55:
            hint = "right-weighted"
        elif x_com_pct < 45:
            hint = "left-leaning"
        elif x_com_pct > 55:
            hint = "right-leaning"
        else:
            hint = "balanced"

        return {
            "density_pct": total_d,
            "balance_hint": hint,
            "horizontal_span_pct": [x_min_pct, x_max_pct],
            "center_of_mass_x_pct": x_com_pct,
            "left_center_right_pct": [left_d, center_d, right_d],
        }

    row_counts = [sum(fg[y][x] for x in range(pad_x, w - pad_x)) for y in range(h)]
    col_counts = [sum(fg[y][x] for y in range(pad_y, h - pad_y)) for x in range(w)]
    active_rows = [y for y in range(pad_y, h - pad_y) if row_counts[y] >= max(2, int(w * 0.025))]
    active_cols = [x for x in range(pad_x, w - pad_x) if col_counts[x] >= max(2, int(h * 0.025))]

    if active_rows and active_cols:
        bbox = {
            "left_pct": round(100.0 * min(active_cols) / w, 1),
            "top_pct": round(100.0 * min(active_rows) / h, 1),
            "right_pct": round(100.0 * max(active_cols) / w, 1),
            "bottom_pct": round(100.0 * max(active_rows) / h, 1),
        }
        bbox["width_pct"] = round(bbox["right_pct"] - bbox["left_pct"], 1)
        bbox["height_pct"] = round(bbox["bottom_pct"] - bbox["top_pct"], 1)
    else:
        bbox = None

    bleeds: List[str] = []
    strip_y = max(3, int(h * 0.03))
    strip_x = max(3, int(w * 0.03))
    if region_density(pad_x, pad_y, w - pad_x, pad_y + strip_y) >= 28.0:
        bleeds.append("top")
    if region_density(pad_x, h - pad_y - strip_y, w - pad_x, h - pad_y) >= 28.0:
        bleeds.append("bottom")
    if region_density(pad_x, pad_y, pad_x + strip_x, h - pad_y) >= 28.0:
        bleeds.append("left")
    if region_density(w - pad_x - strip_x, pad_y, w - pad_x, h - pad_y) >= 28.0:
        bleeds.append("right")

    return {
        "grid_3x3_ink_pct": grid_3x3,
        "top_third": band_summary(0, h // 3),
        "middle_third": band_summary(h // 3, (2 * h) // 3),
        "bottom_third": band_summary((2 * h) // 3, h),
        "lower_two_thirds": band_summary(h // 3, h),
        "foreground_bbox_pct": bbox,
        "edge_bleeds": bleeds,
        "open_space_zones": open_zones,
    }


def render_grid_overlay(img: Image.Image, out_path: Path) -> None:
    """Save a crisp 10%-step coordinate grid overlay for visual inspection."""
    canvas = img.convert("RGBA")
    w, h = canvas.size
    if max(w, h) < 700:
        scale = 700 / max(w, h)
        canvas = canvas.resize((int(round(w * scale)), int(round(h * scale))), Image.Resampling.LANCZOS)
        w, h = canvas.size

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    font = ImageFont.load_default()

    for step in range(1, 10):
        frac = step / 10.0
        is_mid = step == 5
        color = (0, 220, 210, 215) if is_mid else (255, 90, 40, 145)
        width = 2 if is_mid else 1
        x = int(round(w * frac))
        y = int(round(h * frac))
        draw.line([(x, 0), (x, h)], fill=color, width=width)
        draw.line([(0, y), (w, y)], fill=color, width=width)

        label = f"{step * 10}%"
        draw.rectangle([x - 14, 3, x + 16, 17], fill=(15, 23, 36, 205))
        draw.text((x - 11, 5), label, fill=(255, 255, 255, 245), font=font)
        draw.rectangle([3, y - 7, 33, y + 7], fill=(15, 23, 36, 205))
        draw.text((6, y - 5), label, fill=(255, 255, 255, 245), font=font)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    Image.alpha_composite(canvas, overlay).convert("RGB").save(out_path)


def analyze_reference(image_path: Path, grid_out: Optional[Path] = None) -> Dict[str, object]:
    img = Image.open(image_path)
    orig_w, orig_h = img.size
    has_alpha = img.mode in ("RGBA", "LA") or (img.mode == "P" and "transparency" in img.info)
    alpha_transparent_pct = 0.0
    if has_alpha:
        alpha = img.convert("RGBA").getchannel("A")
        hist = alpha.histogram()
        transparent = sum(hist[:250])
        alpha_transparent_pct = round(100.0 * transparent / max(orig_w * orig_h, 1), 1)

    rgb_img = img.convert("RGB")
    img_small = rgb_img.copy()
    img_small.thumbnail((220, 220), Image.Resampling.BILINEAR)

    img_med = rgb_img.copy()
    img_med.thumbnail((480, 480), Image.Resampling.BILINEAR)

    ground_rgb, has_border, border_hex = estimate_ground_and_border(img_small)
    palette = extract_palette(img_small)
    texture = estimate_surface_texture(img_med, ground_rgb)
    layout = analyze_spatial_layout(img_small, ground_rgb, has_border)

    if grid_out is not None:
        render_grid_overlay(rgb_img, grid_out)

    orientation = "square" if abs(orig_w - orig_h) / max(orig_w, orig_h, 1) <= 0.08 else (
        "portrait" if orig_h > orig_w else "landscape"
    )

    result: Dict[str, object] = {
        "file": str(image_path),
        "dimensions": {"width": orig_w, "height": orig_h, "aspect": closest_aspect(orig_w, orig_h), "orientation": orientation},
        "transparency": {"has_alpha": has_alpha, "transparent_pct": alpha_transparent_pct},
        "ground": {
            "hex": rgb_to_hex(ground_rgb),
            "name": describe_color(ground_rgb),
            "luminance": round(rgb_luminance(ground_rgb), 1),
            "tone": "dark" if rgb_luminance(ground_rgb) < 95 else ("mid" if rgb_luminance(ground_rgb) < 175 else "light"),
            "has_thin_border": has_border,
            "border_hex": border_hex,
            **texture,
        },
        "palette": palette,
        "layout": layout,
    }
    if grid_out is not None:
        result["grid_image"] = str(grid_out)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path, help="Path to reference image")
    parser.add_argument("--grid", type=Path, default=None, help="Optional output path for 10%-step coordinate grid overlay PNG")
    args = parser.parse_args()
    if not args.image.is_file():
        sys.stderr.write(f"ERROR: image not found: {args.image}\n")
        return 1
    report = analyze_reference(args.image, args.grid)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

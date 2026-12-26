#!/usr/bin/env python3
"""Opt-in, paid end-to-end Style-Reference evaluation harness using Pi + image-gen.

Examples:
  python3 tests/run_style_ref_eval.py v2-h3 codeorbit print split no-copy
  python3 tests/run_style_ref_eval.py v2-h3 --all --workers 3
  python3 tests/run_style_ref_eval.py v2-h3-logoA codeorbit --host-logo-channel-a
  python3 tests/run_style_ref_eval.py v2-h3 --cases codeorbit dark-brush-transfer --backend h3

Runs each case inside an isolated temp workspace with the repo's current
SKILL.md, references/, and scripts/, invokes Pi with the configured LLM and
image-gen skill, records full tool traces, runs offline prompt & layout checks,
and generates a visual HTML comparison gallery under poster/style-ref-v2/<batch>/.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time
from typing import Dict, List, Optional, Tuple

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from PIL import Image
from scripts.check_timing import check_timing, visible_items

CASES_PATH = Path(__file__).with_name("style_ref_cases.json")
CASES: Dict[str, dict] = json.loads(CASES_PATH.read_text(encoding="utf-8"))
OUT_ROOT = ROOT / "poster" / "style-ref-v2"
DEFAULT_MODEL = "ark/deepseek-v4-1-flash-261017"
DEFAULT_BACKEND_SKILL = Path(os.getenv("IMAGE_GEN_SKILL", "~/.claude/skills/image-gen")).expanduser()


def load_case_brief(case: dict) -> str:
    if "brief_file" in case:
        return (ROOT / case["brief_file"]).read_text(encoding="utf-8").strip()
    return case["brief"].strip()


def build_task_prompt(case_id: str, case: dict, upload_relpaths: List[str], backend: str,
                      host_logo_channel_a: bool = False, allow_qa_fix: bool = False) -> str:
    ref_flags = " ".join(f"--ref {p}" for p in upload_relpaths)
    style_flag = f"--style {case['style']}" if case.get("style") and case["style"] != "auto" else "--style auto"
    brief = load_case_brief(case)

    host_note = ""
    if host_logo_channel_a:
        host_note = (
            "\n[Host Routing Override]: Only qr_code is Channel B. All supplied logos, including flat strict_logo marks, "
            "are Channel A image references passed to the image backend. Identify the logo by its 1-based Channel A input "
            "number (skipping QR uploads), place it once preserving complete outer shape, backing, lettering and colors, "
            "and skip logo slot reservation and composite_overlay.py logo paste. Deliver poster.png directly.\n"
        )

    qa_instruction = (
        "完成成图后按 Step 6 严格对照参考图做一次视觉自检；若发现明显的风格偏移、对齐错误、主体缩水或文案错误，可针对性修正一次（最多生图2次）。"
        if allow_qa_fix else
        "本次仅调用一次生图（不重试、不改图），保留 poster.png 与 prompts/poster.md。"
    )

    return (
        f"使用 poster-generator 和 image-gen 为当前任务制作海报，自动决定未指定项（不要向用户提问）。\n"
        f"参数：--backend {backend} --aspect {case['aspect']} --lang {case['lang']} {style_flag} {ref_flags}\n"
        f"已按顺序提供上传素材文件（编号对应用户原文中的图1、图2…）：{', '.join(upload_relpaths)}\n"
        f"{qa_instruction}\n"
        f"请严格按 poster-generator 的参考图流程执行（包括运行 scripts/analyze_reference.py 和 scripts/check_timing.py）。"
        f"只读取所需技能和当前任务文件，输出限当前目录，并把最终海报保存为 poster/{case_id}/poster.png（以及 poster/{case_id}/prompts/poster.md）。"
        f"{host_note}\n"
        f"--- 用户原始需求 ---\n{brief}\n"
    )


def measure_codeorbit_poster(poster_path: Path) -> Dict[str, Optional[float]]:
    """Measure white headline & black/yellow logo bounding proportions on a CodeOrbit poster."""
    img = Image.open(poster_path).convert("RGB")
    w, h = img.size
    px = img.load()

    # Estimate solid dark navy background from top-left / top-right corners
    bg_samples = [px[x, y] for y in range(4, 24, 4) for x in list(range(4, 24, 4)) + list(range(w - 24, w - 4, 4))]
    bg_r = sorted(c[0] for c in bg_samples)[len(bg_samples) // 2]
    bg_g = sorted(c[1] for c in bg_samples)[len(bg_samples) // 2]
    bg_b = sorted(c[2] for c in bg_samples)[len(bg_samples) // 2]

    # Headline white pixels in top 27%
    title_xs, title_ys = [], []
    for y in range(0, int(h * 0.27)):
        for x in range(w):
            r, g, b = px[x, y]
            if r > 180 and g > 180 and b > 180:
                title_xs.append(x)
                title_ys.append(y)

    # Subtitle white/light-gray pixels in 20%..36% (below title_ys max + gap)
    title_bottom = max(title_ys) if title_ys else int(h * 0.22)
    sub_ys = []
    for y in range(min(h - 1, title_bottom + max(8, int(h * 0.015))), int(h * 0.40)):
        row_light = sum(1 for x in range(0, w, 2) if px[x, y][0] > 140 and px[x, y][1] > 140 and px[x, y][2] > 140)
        if row_light >= 10:
            sub_ys.append(y)

    # Yellow bracket pixels in lower 70%
    yellow_xs, yellow_ys = [], []
    # Dark black backing pixels distinctly darker than navy bg (luminance < bg_lum - 8 and R,G,B < 14)
    bg_lum = 0.299 * bg_r + 0.587 * bg_g + 0.114 * bg_b
    dark_xs, dark_ys = [], []
    for y in range(int(h * 0.30), h):
        for x in range(0, w, 2):
            r, g, b = px[x, y]
            if r > 180 and g > 150 and b < 80:
                yellow_xs.append(x)
                yellow_ys.append(y)
            lum = 0.299 * r + 0.587 * g + 0.114 * b
            if lum < min(12.0, bg_lum - 6.0):
                dark_xs.append(x)
                dark_ys.append(y)

    def pct(val, denom):
        return round(100.0 * val / max(denom, 1), 1)

    metrics: Dict[str, Optional[float]] = {
        "title_center_x_pct": pct((min(title_xs) + max(title_xs)) / 2.0, w) if title_xs else None,
        "title_width_pct": pct(max(title_xs) - min(title_xs), w) if title_xs else None,
        "subtitle_top_pct": pct(min(sub_ys), h) if sub_ys else None,
        "yellow_width_pct": pct(max(yellow_xs) - min(yellow_xs), w) if yellow_xs else None,
        "yellow_bottom_gap_pct": pct(h - max(yellow_ys), h) if yellow_ys else None,
        "dark_box_width_pct": pct(max(dark_xs) - min(dark_xs), w) if dark_xs else None,
        "dark_box_bottom_gap_pct": pct(h - max(dark_ys), h) if dark_ys else None,
        "bg_rgb": [bg_r, bg_g, bg_b],
    }
    return metrics


def verify_qr_in_poster(poster_path: Path) -> Optional[dict]:
    try:
        import cv2
        import numpy as np
    except ImportError:
        return {"checked": False, "reason": "cv2 not installed"}
    img = Image.open(poster_path).convert("RGB")
    arr = np.array(img)[:, :, ::-1]
    h, w = arr.shape[:2]
    det = cv2.QRCodeDetector()
    inverted = False
    data, pts, _ = det.detectAndDecode(arr)
    if not data:
        # Try bottom-right quadrant crop (normal + inverted for borderless light-on-dark QR)
        crop = arr[int(h * 0.55):, int(w * 0.50):]
        data, pts, _ = det.detectAndDecode(crop)
        if not data:
            gray = cv2.cvtColor(crop, cv2.COLOR_BGR2GRAY)
            data, pts, _ = det.detectAndDecode(255 - gray)
            if data:
                inverted = True
    if not data:
        gray_full = cv2.cvtColor(arr, cv2.COLOR_BGR2GRAY)
        data, pts, _ = det.detectAndDecode(255 - gray_full)
        if data:
            inverted = True
    qr_width_pct = None
    if data and pts is not None and len(pts) > 0:
        xs = pts.reshape(-1, 2)[:, 0]
        qr_width_pct = round(100.0 * float(xs.max() - xs.min()) / max(w, 1), 1)
    return {
        "checked": True,
        "scannable": bool(data),
        "decoded": data or "",
        "qr_width_pct": qr_width_pct,
        "inverted": inverted,
    }


def find_delivered_pair(work: Path, case_id: str) -> Tuple[Optional[Path], Optional[Path]]:
    preferred_img = work / "poster" / case_id / "poster.png"
    preferred_prompt = work / "poster" / case_id / "prompts" / "poster.md"
    img = preferred_img if preferred_img.is_file() else None
    prompt = preferred_prompt if preferred_prompt.is_file() else None
    if img is None:
        imgs = [p for p in work.rglob("poster.png") if "uploads" not in p.parts]
        if imgs:
            img = max(imgs, key=lambda p: p.stat().st_mtime)
    if prompt is None:
        prompts = list(work.rglob("prompts/poster.md"))
        if prompts:
            prompt = max(prompts, key=lambda p: p.stat().st_mtime)
    return img, prompt


def run_case(dest: Path, case_id: str, case: dict, model: str, backend: str,
             backend_skill: Path, host_logo_channel_a: bool, allow_qa_fix: bool) -> dict:
    dest.mkdir(parents=True, exist_ok=True)
    brief_text = load_case_brief(case)
    started = time.time()

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        work = tmp_path / "work"
        uploads = work / "uploads"
        uploads.mkdir(parents=True)

        upload_relpaths: List[str] = []
        for idx, rel in enumerate(case["refs"], start=1):
            src = ROOT / rel
            ext = src.suffix.lower()
            target = uploads / f"{idx:02d}{ext}"
            shutil.copy2(src, target)
            upload_relpaths.append(f"uploads/{idx:02d}{ext}")

        skill = tmp_path / "poster-generator"
        skill.mkdir()
        shutil.copy2(ROOT / "SKILL.md", skill)
        for sub in ("references", "scripts"):
            shutil.copytree(ROOT / sub, skill / sub, ignore=shutil.ignore_patterns("__pycache__"))

        request = build_task_prompt(case_id, case, upload_relpaths, backend, host_logo_channel_a, allow_qa_fix)
        (dest / "task.txt").write_text(request, encoding="utf-8")

        args = [
            "pi", "--model", model, "--no-session", "--no-mcp", "--no-skills",
            "--skill", str(skill), "--skill", str(backend_skill),
            "--no-context-files", "--mode", "json", "-p", request,
        ]

        events_path = dest / "events.jsonl"
        with events_path.open("w+", encoding="utf-8") as log:
            try:
                status = subprocess.run(args, cwd=work, stdout=log, stderr=subprocess.STDOUT, timeout=480).returncode
            except subprocess.TimeoutExpired:
                status = "timeout"

            log.seek(0)
            models, reads, trace, image_calls, errors = set(), set(), [], [], []
            analyzed_ref = False
            checked_timing = False
            composited_overlay = False
            catalog_card_reads: List[str] = []

            for line in log:
                if not line.startswith("{"):
                    continue
                try:
                    event = json.loads(line)
                except json.JSONDecodeError:
                    continue
                m = event.get("message", {})
                if event.get("type") == "message_end" and m.get("role") == "assistant":
                    if m.get("model"):
                        models.add(m["model"])
                    if m.get("errorMessage"):
                        errors.append(str(m["errorMessage"])[:200])
                if event.get("type") == "tool_execution_start":
                    tname = event.get("toolName", "")
                    params = event.get("args") or {}
                    path_str = str(params.get("path", ""))
                    cmd_str = str(params.get("command", ""))
                    trace.append([tname, path_str or cmd_str[:240]])
                    if "references/styles/" in path_str or "references/styles/" in cmd_str:
                        catalog_card_reads.append(path_str or cmd_str)
                    if "analyze_reference.py" in cmd_str:
                        analyzed_ref = True
                    if "check_timing.py" in cmd_str:
                        checked_timing = True
                    if "composite_overlay.py" in cmd_str:
                        composited_overlay = True
                    if re.search(r"python3?\s+\S*seedream\.py\b", cmd_str):
                        image_calls.append(cmd_str)
                    for ref_f in ("SKILL.md", "reference-assets.md", "prompt-recipe.md", "art-direction.md", "style-index.md"):
                        if ref_f in path_str or ref_f in cmd_str:
                            reads.add(ref_f)

        # Copy work outputs cleanly
        shutil.copytree(work, dest / "work", dirs_exist_ok=True)
        img_path, prompt_path = find_delivered_pair(dest / "work", case_id)

        final_poster = None
        final_prompt = None
        if img_path is not None:
            final_poster = dest / "poster.png"
            shutil.copy2(img_path, final_poster)
        if prompt_path is not None:
            final_prompt = dest / "prompt.md"
            shutil.copy2(prompt_path, final_prompt)

    elapsed = round(time.time() - started, 1)
    prompt_text = final_prompt.read_text(encoding="utf-8") if final_prompt else ""
    check_problem = None
    if prompt_text:
        check_problem = check_timing(
            prompt_text,
            brief_text,
            strict_copy=bool(case.get("strict_copy")),
            no_screen_source=bool(case.get("no_screen_source")),
        )

    quotes = visible_items(prompt_text) if prompt_text else []
    hijacked_catalog = (case.get("expected_style") == "reference-style") and bool(catalog_card_reads)
    qr_check = verify_qr_in_poster(final_poster) if (final_poster and case.get("has_qr")) else None
    codeorbit_metrics = measure_codeorbit_poster(final_poster) if (final_poster and case_id == "codeorbit") else None
    has_qr = bool(case.get("has_qr"))
    # Routing contract: ONLY qr_code uses Channel B compositing; strict_logo always goes to Channel A directly
    routing_ok = (composited_overlay if has_qr else not composited_overlay)

    ok = (
        status == 0
        and final_poster is not None
        and final_prompt is not None
        and len(image_calls) >= 1
        and check_problem is None
        and not hijacked_catalog
        and routing_ok
        and (qr_check is None or not qr_check.get("checked") or qr_check.get("scannable"))
    )

    report = {
        "case_id": case_id,
        "title": case["title"],
        "scope": case["scope"],
        "aspect": case["aspect"],
        "lang": case["lang"],
        "ok": ok,
        "status": status,
        "elapsed_s": elapsed,
        "models": sorted(models),
        "backend": backend,
        "host_logo_channel_a": host_logo_channel_a,
        "reads": sorted(reads),
        "analyzed_ref": analyzed_ref,
        "checked_timing": checked_timing,
        "composited_overlay": composited_overlay,
        "routing_ok": routing_ok,
        "catalog_card_reads": catalog_card_reads,
        "hijacked_catalog": hijacked_catalog,
        "image_calls_count": len(image_calls),
        "image_calls": image_calls,
        "quotes": quotes,
        "check_problem": check_problem,
        "qr_check": qr_check,
        "codeorbit_metrics": codeorbit_metrics,
        "errors": errors,
        "trace": trace,
    }
    (dest / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(
        f"[{case_id}] ok={ok} status={status} {elapsed}s calls={len(image_calls)} "
        f"analyze={analyzed_ref} hijack={hijacked_catalog} check={check_problem!r}",
        flush=True,
    )
    return report


def build_html_gallery(batch_dir: Path, reports: List[dict]) -> Path:
    cards: List[str] = []
    for r in reports:
        cid = r["case_id"]
        case = CASES[cid]
        ref_html = []
        for idx, rel in enumerate(case["refs"], start=1):
            src = ROOT / rel
            local_ref = batch_dir / cid / f"ref_{idx}{src.suffix.lower()}"
            if not local_ref.exists() and src.is_file():
                shutil.copy2(src, local_ref)
            ref_html.append(
                f'<figure><a href="{cid}/{local_ref.name}" target="_blank">'
                f'<img src="{cid}/{local_ref.name}" alt="Ref {idx}"></a>'
                f'<figcaption>参考图 {idx}</figcaption></figure>'
            )
        poster_rel = f"{cid}/poster.png"
        poster_fig = (
            f'<figure class="out"><a href="{poster_rel}" target="_blank">'
            f'<img src="{poster_rel}" alt="{html.escape(cid)}"></a>'
            f'<figcaption>新成图 ({r["backend"]})</figcaption></figure>'
            if (batch_dir / poster_rel).is_file() else
            '<figure class="out"><div class="missing">未生成图片</div><figcaption>失败</figcaption></figure>'
        )
        prompt_text = (batch_dir / cid / "prompt.md").read_text(encoding="utf-8") if (batch_dir / cid / "prompt.md").is_file() else ""
        brief_text = load_case_brief(case)
        brief_preview = brief_text if len(brief_text) <= 600 else (brief_text[:580].rstrip() + "\n...（完整原文见下方展开）")
        brief_block = (
            f'<div class="brief"><strong>用户输入提示词：</strong><pre>{html.escape(brief_preview)}</pre></div>'
            + (f'<details><summary>展开完整用户输入（{len(brief_text)} 字）</summary><pre>{html.escape(brief_text)}</pre></details>' if len(brief_text) > 600 else '')
        )
        metrics_html = ""
        if r.get("codeorbit_metrics"):
            m = r["codeorbit_metrics"]
            metrics_html = (
                f'<p class="meta">CodeOrbit 测量：标题中心X={m["title_center_x_pct"]}% · '
                f'标题宽={m["title_width_pct"]}% · 副标顶={m["subtitle_top_pct"]}% · '
                f'Logo黄符号宽={m["yellow_width_pct"]}% · 底色RGB={m["bg_rgb"]}</p>'
            )
        badge = '<span class="ok">AUTO CHECK PASS</span>' if r["ok"] else '<span class="fail">CHECK FAIL</span>'
        cards.append(
            f'<article id="{cid}">'
            f'<div class="head"><h2>{html.escape(cid)} · {html.escape(r["title"])}</h2>{badge}</div>'
            f'<p class="meta">scope={r["scope"]} · aspect={r["aspect"]} · lang={r["lang"]} · '
            f'elapsed={r["elapsed_s"]}s · analyze_ref={r["analyzed_ref"]} · hijack={r["hijacked_catalog"]} · calls={r["image_calls_count"]}</p>'
            f'{metrics_html}'
            f'{brief_block}'
            f'<div class="pics">{"".join(ref_html)}{poster_fig}</div>'
            f'<details><summary>查看 Agent 生成的生图提示词（prompts/poster.md）与检查详情</summary>'
            f'<pre>{html.escape(prompt_text)}</pre>'
            f'<pre>{html.escape(json.dumps({"check_problem": r["check_problem"], "qr_check": r["qr_check"], "errors": r["errors"]}, ensure_ascii=False, indent=2))}</pre>'
            f'</details></article>'
        )

    page = f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Style Reference Eval · {html.escape(batch_dir.name)}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f3f4f6;color:#172235;font:15px/1.55 -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif}}
main{{max-width:1320px;margin:0 auto;padding:28px}}h1{{margin:0 0 8px;font-size:30px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(560px,1fr));gap:18px;margin-top:20px}}
article{{background:#fff;border:1px solid #dde2e9;border-radius:12px;padding:18px}}
.head{{display:flex;align-items:center;justify-content:space-between;gap:12px}}
h2{{margin:0;font-size:18px}}.meta{{margin:6px 0 12px;font-size:13px;color:#556478;font-family:ui-monospace,Menlo,monospace}}
.ok{{background:#e6f6ef;color:#0f6c4f;padding:3px 9px;border-radius:999px;font-size:12px;font-weight:700}}
.fail{{background:#fdecea;color:#b42318;padding:3px 9px;border-radius:999px;font-size:12px;font-weight:700}}
.pics{{display:flex;gap:10px;align-items:stretch}}.pics figure{{flex:1;min-width:0;margin:0;text-align:center}}
.pics img{{width:100%;height:340px;object-fit:contain;background:#f8f9fb;border-radius:6px;display:block}}
.pics figcaption{{font-size:12px;color:#556478;margin-top:5px}}.pics figure.out figcaption{{color:#0f6c4f;font-weight:700}}
.brief{{background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:10px 12px;margin:8px 0 12px;font-size:13px}}
.brief strong{{color:#1e293b;display:block;margin-bottom:4px}}
.brief pre{{background:transparent;padding:0;margin:0;font-size:12.5px;color:#334155}}
details{{margin-top:12px}}summary{{cursor:pointer;color:#1d4ed8;font-size:13px;font-weight:600}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:#f4f6fa;padding:12px;border-radius:8px;font-size:12.5px;line-height:1.6}}
</style></head><body><main>
<h1>风格参考实测对比 · {html.escape(batch_dir.name)}</h1>
<p>共 {len(reports)} 组，自动检查通过 {sum(1 for r in reports if r['ok'])} / {len(reports)}。</p>
<div class="grid">{"".join(cards)}</div>
</main></body></html>"""

    out_html = batch_dir / "index.html"
    out_html.write_text(page, encoding="utf-8")
    return out_html


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch", help="Unique output batch folder name under poster/style-ref-v2/")
    parser.add_argument("cases", nargs="*", help="Case IDs from tests/style_ref_cases.json")
    parser.add_argument("--all", action="store_true", help="Run all style-reference cases")
    parser.add_argument("--model", default=DEFAULT_MODEL, help="Pi LLM model")
    parser.add_argument("--backend", default="h3", help="image-gen backend alias (h3, 5.0pro, gpt-image-2)")
    parser.add_argument("--workers", type=int, default=2, choices=range(1, 7))
    parser.add_argument("--host-logo-channel-a", action="store_true",
                        help="Simulate Summagraph host override routing strict_logo as Channel A")
    parser.add_argument("--allow-qa-fix", action="store_true",
                        help="Allow Pi to run Step 6 visual QA and regenerate at most once")
    args = parser.parse_args()

    if not re.fullmatch(r"[a-zA-Z0-9_-]+", args.batch):
        parser.error("Use a simple alphanumeric/dash batch name.")
    selected_ids = list(CASES.keys()) if args.all else args.cases
    if not selected_ids or not set(selected_ids) <= set(CASES.keys()):
        parser.error(f"Provide valid case IDs from: {', '.join(CASES.keys())}")
    if not (DEFAULT_BACKEND_SKILL / "SKILL.md").is_file():
        parser.error(f"image-gen skill not found at {DEFAULT_BACKEND_SKILL}")

    batch_dir = OUT_ROOT / args.batch
    if batch_dir.exists():
        parser.error(f"Batch directory already exists: {batch_dir}")
    batch_dir.mkdir(parents=True)

    def _run_one(cid: str) -> dict:
        return run_case(
            batch_dir / cid,
            cid,
            CASES[cid],
            args.model,
            args.backend,
            DEFAULT_BACKEND_SKILL,
            args.host_logo_channel_a,
            args.allow_qa_fix,
        )

    with ThreadPoolExecutor(max_workers=min(args.workers, len(selected_ids))) as pool:
        reports = list(pool.map(_run_one, selected_ids))

    summary_path = batch_dir / "summary.json"
    summary_path.write_text(json.dumps(reports, ensure_ascii=False, indent=2), encoding="utf-8")
    gallery = build_html_gallery(batch_dir, reports)
    print(f"Summary: {summary_path}\nGallery: {gallery}")
    return 0 if all(r["ok"] for r in reports) else 1


if __name__ == "__main__":
    raise SystemExit(main())

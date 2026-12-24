"""Opt-in, paid evaluation. Run from the repo with a batch name and one or more case IDs.

python3 tests/run_poster_eval.py baseline kinetic-action-type
python3 tests/run_poster_eval.py revision kinetic-action-type --repeat 3 --compare baseline
python3 tests/run_poster_eval.py gallery --all-styles --workers 5

IDs select information-only briefs. Default runs hide the IDs from Pi.
--all-styles pairs each brief with its style, one call per case. No prompt or image edits.
Only use trusted local fixtures. Pi needs its configured Ark provider and image-gen skill.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "poster" / "brief-eval"
CASES = json.loads(Path(__file__).with_name("briefs_zh.json").read_text(encoding="utf-8"))
MODEL = "ark/deepseek-v4-1-flash-261017"
BACKEND = Path(os.getenv("IMAGE_GEN_SKILL", "~/.claude/skills/image-gen")).expanduser()


def task(brief, style=None):
    selection = f" --style {style}" if style else ""
    return (f"使用 poster-generator 和 image-gen，自动决定未指定项。--backend h3 --aspect 9:16{selection}\n"
            "本次仅生成一张，不重试、不改图。保留 poster.png 与 prompts/poster.md。"
            "只读取所需技能和当前任务文件，输出限当前目录。\n" + brief)


def single_output(work):
    # Pi can also copy the delivered pair to the working directory root.
    images = list(work.rglob("*.png"))
    prompts = list(work.rglob("prompts/poster.md"))
    return (all(p.name == "poster.png" for p in images)
            and len({hashlib.sha256(p.read_bytes()).digest() for p in images}) == 1
            and len({p.read_bytes() for p in prompts}) == 1)


def run(dest, request):
    dest.mkdir(parents=True)
    (dest / "task.txt").write_text(request, encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "work"
        work.mkdir()
        skill = Path(tmp) / "poster-generator"
        skill.mkdir()
        shutil.copy2(ROOT / "SKILL.md", skill)
        for sub in ("references", "scripts"):
            shutil.copytree(ROOT / sub, skill / sub, ignore=shutil.ignore_patterns("__pycache__"))
        files = {str(p.relative_to(skill)): hashlib.sha256(p.read_bytes()).hexdigest()
                 for p in skill.rglob("*") if p.is_file()}
        args = ["pi", "--model", MODEL, "--no-session", "--no-mcp", "--no-skills",
                "--skill", str(skill), "--skill", str(BACKEND), "--no-context-files",
                "--mode", "json", "-p", request]
        with (Path(tmp) / "events").open("w+") as log:
            try:
                status = subprocess.run(args, cwd=work, stdout=log, timeout=420).returncode
            except subprocess.TimeoutExpired:
                status = "timeout"
            log.seek(0)
            models, reads, calls, errors = set(), set(), [], []
            for line in log:
                if not line.startswith("{"):
                    continue
                event = json.loads(line)
                m = event.get("message", {})
                if event["type"] == "message_end" and m.get("role") == "assistant":
                    models.add(m["model"])
                    if m.get("errorMessage"):
                        errors.append(m["errorMessage"][:160])
                if event["type"] == "tool_execution_start":
                    params = event["args"]
                    cmd = params.get("command", "")
                    reads.update(f for f in files if f in params.get("path", "") + cmd)
                    if "seedream.py" in cmd:
                        calls.extend(re.findall(r"""(?:-m|--model)[ =]+['"]?([\w.-]+)""", cmd))
        shutil.copytree(work, dest / "work")
        ok = (status == 0 and models == {MODEL.split("/")[1]} and len(calls) == 1
              and calls[0] in {"h3", "minimax", "MiniMax-H3-Image"}
              and single_output(work))
        report = dict(ok=ok, status=status, models=sorted(models), calls=calls,
                      reads=sorted(reads), errors=errors, sources=files)
        (dest / "run.json").write_text(json.dumps(report, ensure_ascii=False, indent=2))
        print(dest.relative_to(ROOT), ok, sorted(models), calls, errors, flush=True)
        return ok


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("batch")
    parser.add_argument("cases", nargs="*")
    parser.add_argument("--all-styles", action="store_true",
                        help="Run all 30 fixed-style briefs once. Uses paid image calls.")
    parser.add_argument("--workers", type=int, default=1, choices=range(1, 9))
    parser.add_argument("--repeat", type=int, default=1, choices=range(1, 4))
    parser.add_argument("--compare")
    args = parser.parse_args()
    if args.all_styles:
        if args.cases or args.repeat != 1:
            parser.error("Use --all-styles without case IDs or repetitions.")
    elif not args.cases or not set(args.cases) <= CASES.keys() or args.workers != 1:
        parser.error("Provide valid case IDs, or use --all-styles for the fixed-style suite.")
    for name in (args.batch, args.compare):
        if name is not None and not re.fullmatch(r"[a-zA-Z0-9_-]+", name):
            parser.error("Use a simple batch name.")
    if not (BACKEND / "SKILL.md").is_file():
        parser.error("Set IMAGE_GEN_SKILL to the installed image-gen skill directory.")
    jobs = {}
    for case in (CASES if args.all_styles else args.cases):
        request = task(CASES[case], case if args.all_styles else None)
        if args.compare:
            original = OUT / args.compare / case / "1" / "task.txt"
            if request.encode() != original.read_bytes():
                parser.error(f"Input differs from {original}")
        targets = [OUT / args.batch / case / str(i) for i in range(1, args.repeat + 1)]
        if any(target.exists() for target in targets):
            parser.error("Choose a new batch name. Existing runs are immutable.")
        jobs.update({target: request for target in targets})
    with ThreadPoolExecutor(max_workers=max(args.workers, args.repeat)) as pool:
        results = list(pool.map(run, jobs.keys(), jobs.values()))
    if not all(results):
        raise SystemExit(1)

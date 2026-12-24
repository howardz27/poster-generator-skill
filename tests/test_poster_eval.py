"""Offline checks. These tests never start Pi or access an image backend."""
import re
import unittest
from scripts.check_timing import check_timing
from tempfile import TemporaryDirectory
from pathlib import Path
from tests.run_poster_eval import CASES, ROOT, task, single_output


class PosterEvaluationTests(unittest.TestCase):
    def test_gallery_only_adds_the_style_option(self):
        for style, brief in CASES.items():
            with self.subTest(style=style):
                request = task(brief, style)
                self.assertEqual(request.count("--style"), 1)
                self.assertEqual(request.replace(" --style " + style, ""), task(brief))

    def test_duplicate_delivery_is_not_a_second_render(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            self.assertFalse(single_output(folder))
            for path in (folder, folder / "poster" / "sample"):
                (path / "prompts").mkdir(parents=True)
                (path / "prompts/poster.md").write_text("brief")
                (path / "poster.png").write_bytes(b"same bytes")
            self.assertTrue(single_output(folder))
            (folder / "poster.png").write_bytes(b"changed")
            self.assertFalse(single_output(folder))
            (folder / "poster.png").write_bytes(b"same bytes")
            (folder / "prompts/poster.md").write_text("changed")
            self.assertFalse(single_output(folder))

    def test_auto_style_fixtures(self):
        styles = {p.stem for p in (ROOT / "references/styles").glob("*.md")}
        self.assertEqual(styles, set(CASES))
        prefix = task("")
        self.assertNotIn("--style", prefix)
        for key, brief in CASES.items():
            with self.subTest(case=key):
                self.assertEqual(task(brief), prefix + brief)
                self.assertNotIn(key, task(brief))
                self.assertNotIn("--style", brief)
                self.assertTrue(re.findall("「[^」]+」", brief))

    def test_event_only_input(self):
        self.assertEqual(CASES["kinetic-action-type"],
                         "制作「2026 脉冲之夜 · 独立电子音乐与现代舞现场」海报，活动信息"
                         "「2026.11.28 20:00 · 上海万代南梦宫梦想剧场」「电子音乐 · 先锋现代舞 · 早鸟票 ¥180」。")

    def test_guardrails_do_not_trigger_timing_errors(self):
        recipe = (ROOT / "references/prompt-recipe.md").read_text(encoding="utf-8")
        footers = [line for line in recipe.splitlines() if line.startswith(("画面文字仅使用", "画面中所有可见文字"))]
        self.assertGreaterEqual(len(footers), 2)
        for footer in footers:
            self.assertIsNone(check_timing(footer, "无日期海报"))
            self.assertIsNotNone(check_timing("底部预留日期栏。\n" + footer, "Hello"))

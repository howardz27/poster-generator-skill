import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.check_timing import check_timing

ROOT = Path(__file__).resolve().parents[1]


class PosterTimingTests(unittest.TestCase):
    def test_cinematic_quote_without_a_date(self):
        brief = 'Create a quote poster "Silence has a price"'
        prompt = '深夜的旧车站月台。3:4 竖幅。\n暗部大字：“Silence has a price”'
        self.assertIsNone(check_timing(prompt, brief))
        for extra in (
            "日期信息单独加重，用等宽数字紧排在短句下方。",
            "白色无衬线体特别加重日期", "时间地点分行", "场次单独排一行", "底部预留时间栏",
            "时间戳放在右下角", "bold release date", "print the time below the quote",
            "片尾印上2024.12.21", "底部印上 12.21", "开场 9:16", "右下角印上20:00", "“2024.12.21”", "“2024”", "“12月21日”",
            "“12.21”", "“Dec 21”", "“Friday”", "“周五”", "“8 pm”", "“晚上8点”", "“９：１６”",
        ):
            with self.subTest(extra=extra):
                self.assertIsNotNone(check_timing(prompt + "\n" + extra, brief))

    def test_negation_scene_and_layout_are_not_events(self):
        prompt = ('清晨，时间线沿路延伸，9:16 竖幅，标题排2-3行，行距1.5倍。标题：“Time”\n'
                  '不自行补写日期、年份、星期、时刻或落款，不添加二维码、水印、伪造标志或额外按钮。')
        self.assertIsNone(check_timing(prompt, "Time"))
        self.assertIsNone(check_timing("一张无字画面，不加日期。", "无字海报"))
        self.assertIsNotNone(check_timing("底部预留日期栏", "无字海报"))

    def test_date_cannot_authorize_a_showtime_or_an_empty_slot(self):
        brief = "Open night, 2024年12月21日"
        self.assertIsNone(check_timing('日期加重：“2024.12.21”', brief))
        for prompt in ('日期加重：“Open night”', '“2024-12-21 20:30”', '“2024-12-21” 开场时间另起一行'):
            with self.subTest(prompt=prompt):
                self.assertIsNotNone(check_timing(prompt, brief))
        self.assertIsNone(check_timing('时间地点分行：“Dec 21 · 8PM”', "Dec 21 · 8 p.m."))

    def test_greeting_exemption_is_only_for_the_resolved_year(self):
        self.assertIsNone(check_timing('年款：“2027”', "New Year", 2027))
        for prompt in ('日期放大。“2027”', '“2027.01.01”', '“2026”', '“2027” “00:00”'):
            with self.subTest(prompt=prompt):
                self.assertIsNotNone(check_timing(prompt, "New Year", 2027))
        self.assertIsNotNone(check_timing('“2027”', "New Year, no year", 2027))
        self.assertIsNotNone(check_timing('“2027”', "春节不印年份", 2027))
        self.assertIsNone(check_timing('年款：“2029” 活动：“2028-12-31 Countdown”', "2028-12-31 Countdown", 2029))

    def test_cli_only_uses_explicitly_retained_reference_copy(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "source.md").write_text("保留原图文字，换背景", encoding="utf-8")
            (folder / "poster.md").write_text('日期加重：“12月21日” 开场时间：“18:30”', encoding="utf-8")
            (folder / "copy.md").write_text("12月21日 18:30", encoding="utf-8")
            cmd = [sys.executable, str(ROOT / "scripts/check_timing.py"), "source.md", "poster.md"]
            rejected = subprocess.run(cmd, cwd=folder, capture_output=True)
            self.assertEqual(rejected.returncode, 1)
            subprocess.run(cmd + ["--retained-copy", "copy.md"], cwd=folder, check=True, capture_output=True)


if __name__ == "__main__":
    unittest.main()

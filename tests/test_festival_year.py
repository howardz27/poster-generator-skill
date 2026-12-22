import re
import unittest
from datetime import date, timedelta
from pathlib import Path

from scripts.festival_year import resolve


class FestivalYearTests(unittest.TestCase):
    def test_new_year(self):
        for today, year in [("2026-12-31", 2027), ("2027-01-01", 2027),
                            ("2027-01-03", 2027), ("2027-01-04", 2028)]:
            with self.subTest(today=today):
                self.assertEqual(resolve("new-year", date.fromisoformat(today)), {"year": year})

    def test_separate_campaigns(self):
        day = date(2027, 1, 24)
        self.assertEqual(resolve("new-year", day)["year"], 2028)
        self.assertEqual(resolve("spring-festival", day), {"year": 2027, "zodiac": "羊"})

    def test_lantern_festival_boundary(self):
        # Check changes of month, including leap years.
        for first, animal, following in [(date(2026, 2, 17), "马", "羊"),
                                         (date(2027, 2, 6), "羊", "猴"),
                                         (date(2028, 1, 26), "猴", "鸡"),
                                         (date(2033, 1, 31), "牛", "虎"),
                                         (date(2048, 2, 14), "龙", "蛇")]:
            for offset in (-1, 0, 14, 15):
                with self.subTest(first=first, offset=offset):
                    actual = resolve("spring-festival", first + timedelta(days=offset))
                    self.assertEqual(actual, {"year": first.year + int(offset == 15),
                                              "zodiac": following if offset == 15 else animal})

    def test_explicit_choices(self):
        today = date(2026, 12, 22)
        self.assertEqual(resolve("new-year", today, 2020), {"year": 2020})
        self.assertEqual(resolve("spring-festival", today, zodiac="龙"), {"year": None, "zodiac": "龙"})
        self.assertEqual(resolve("spring-festival", today, 2024, "龙"), {"year": 2024, "zodiac": "龙"})
        with self.assertRaises(ValueError):
            resolve("spring-festival", today, 2027, "龙")

    def test_year_boundary(self):
        for day in (date(2026, 12, 31), date(2027, 1, 1), date(2027, 2, 4)):
            self.assertEqual(resolve("spring-festival", day), {"year": 2027, "zodiac": "羊"})

    def test_cycle(self):
        today = date(2027, 2, 1)
        for i, animal in enumerate("鼠牛虎兔龙蛇马羊猴鸡狗猪"):
            for base in (2008, 2020, 2032):
                self.assertEqual(resolve("spring-festival", today, base+i)["zodiac"], animal)

    def test_missing_calendar_never_guesses(self):
        day = date(2051, 2, 19)
        with self.assertRaises(ValueError):
            resolve("spring-festival", day)
        self.assertEqual(resolve("spring-festival", day, 2051)["zodiac"], "羊")

    def test_catalog(self):
        packs = Path(__file__).resolve().parents[1] / "references" / "festivals"
        index = (packs / "index.md").read_text(encoding="utf-8")
        listed = re.findall(r"^\| `([a-z-]+)`", index, re.M)
        actual = []
        for name, count in [("spring-festival", 14), ("new-year", 10),
                            ("christmas", 10), ("valentine", 10)]:
            text = (packs / (name+".md")).read_text(encoding="utf-8")
            styles = re.findall(r"^## `([a-z-]+)`", text, re.M)
            self.assertEqual(len(styles), count)
            actual.extend(styles)
        self.assertEqual(len(set(actual)), len(actual))
        self.assertCountEqual(actual, listed)


if __name__ == "__main__":
    unittest.main()

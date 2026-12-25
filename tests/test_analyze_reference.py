"""Offline unit tests for scripts/analyze_reference.py."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image
from scripts.analyze_reference import analyze_reference

ROOT = Path(__file__).resolve().parents[1]


class AnalyzeReferenceTests(unittest.TestCase):
    def test_codeorbit_layout_reference_is_centered_and_bottom_reaching(self):
        ref = ROOT / "tests/fixtures/codeorbit/layout_ref.png"
        report = analyze_reference(ref)
        self.assertEqual(report["dimensions"]["aspect"], "3:4")
        self.assertEqual(report["ground"]["texture_level"], "flat_clean")
        self.assertEqual(report["layout"]["top_third"]["balance_hint"], "centered")
        com_x = report["layout"]["top_third"]["center_of_mass_x_pct"]
        self.assertGreaterEqual(com_x, 44.0)
        self.assertLessEqual(com_x, 56.0)
        self.assertGreaterEqual(report["layout"]["foreground_bbox_pct"]["bottom_pct"], 94.0)
        self.assertIn("bottom", report["layout"]["edge_bleeds"])

    def test_quiet_window_luxury_detects_left_weighted_asymmetry(self):
        ref = ROOT / "examples/en/quiet-window-luxury.jpg"
        report = analyze_reference(ref)
        self.assertEqual(report["dimensions"]["aspect"], "9:16")
        self.assertEqual(report["layout"]["top_third"]["balance_hint"], "left-weighted")
        self.assertEqual(report["layout"]["bottom_third"]["balance_hint"], "left-weighted")

    def test_risograph_captures_small_vivid_yellow_accent(self):
        ref = ROOT / "examples/en/risograph-zine.jpg"
        report = analyze_reference(ref)
        self.assertEqual(report["ground"]["texture_level"], "rich_print_paper_or_photo_texture")
        names = " ".join(c["name"] for c in report["palette"])
        self.assertIn("blue", names)
        self.assertTrue("pink" in names or "magenta" in names)
        self.assertTrue("yellow" in names or "gold" in names)

    def test_japanese_ma_minimal_detects_right_top_and_left_bottom_voids(self):
        ref = ROOT / "examples/en/japanese-ma-minimal.jpg"
        report = analyze_reference(ref)
        self.assertEqual(report["layout"]["top_third"]["balance_hint"], "right-weighted")
        self.assertEqual(report["layout"]["bottom_third"]["balance_hint"], "left-weighted")
        self.assertIn("top-center", report["layout"]["open_space_zones"])
        self.assertIn("bottom-right", report["layout"]["open_space_zones"])

    def test_retro_futurism_detects_thin_border_and_three_colors(self):
        ref = ROOT / "examples/en/retro-futurism.jpg"
        report = analyze_reference(ref)
        self.assertTrue(report["ground"]["has_thin_border"])
        names = " ".join(c["name"] for c in report["palette"])
        self.assertIn("teal", names)
        self.assertIn("orange", names)

    def test_cli_generates_coordinate_grid_and_valid_json(self):
        ref = ROOT / "tests/fixtures/codeorbit/layout_ref.png"
        with tempfile.TemporaryDirectory() as tmp:
            grid = Path(tmp) / "ref_grid.png"
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts/analyze_reference.py"), str(ref), "--grid", str(grid)],
                capture_output=True,
                text=True,
                check=True,
            )
            data = json.loads(proc.stdout)
            self.assertEqual(data["grid_image"], str(grid))
            self.assertTrue(grid.is_file())
            with Image.open(grid) as img:
                self.assertGreaterEqual(max(img.size), 700)


if __name__ == "__main__":
    unittest.main()

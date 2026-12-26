"""Offline contract & regression tests for Style Reference workflow and test suite."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from scripts.check_timing import check_timing

ROOT = Path(__file__).resolve().parents[1]
CASES = json.loads((ROOT / "tests/style_ref_cases.json").read_text(encoding="utf-8"))


class StyleReferenceContractTests(unittest.TestCase):
    def test_all_style_ref_cases_and_fixtures_exist(self):
        self.assertGreaterEqual(len(CASES), 14)
        self.assertIn("codeorbit", CASES)
        valid_roles = {"style_layout", "product", "portrait", "scene", "qr_code", "strict_logo"}
        for case_id, case in CASES.items():
            with self.subTest(case=case_id):
                self.assertTrue(case["refs"])
                self.assertEqual(len(case["refs"]), len(case["expected_roles"]))
                for rel in case["refs"]:
                    self.assertTrue((ROOT / rel).is_file(), f"Missing fixture {rel}")
                for role in case["expected_roles"]:
                    self.assertIn(role, valid_roles)
                if "brief_file" in case:
                    self.assertTrue((ROOT / case["brief_file"]).is_file())
                else:
                    self.assertTrue(case.get("brief", "").strip())

    def test_strict_copy_allows_clean_line_break_splits_but_catches_leaks_and_case_drift(self):
        brief = "借这张图的版式做海报。只用以下文案。\n主标题：一纸一折，飞向春天\n副标题：社区折纸工作坊"
        # Breaking a comma-joined headline into two vertical columns omitting the dangling comma is valid!
        clean_split = '右列“一纸一折”、左列“飞向春天”，底部“社区折纸工作坊”'
        self.assertIsNone(check_timing(clean_split, brief, strict_copy=True))

        # Splitting a multi-word headline across top/bottom separated display zones is also valid
        brut_brief = "Use only the supplied text.\nHeadline: OPEN SOURCE LAB\n"
        brut_split = '顶部巨字：“OPEN”\n下半幅两行巨字：“SOURCE LAB”'
        self.assertIsNone(check_timing(brut_split, brut_brief, strict_copy=True))

        leaked_ref = '右列“一针一线”、左列“万物生长”，底部“社区折纸工作坊”'
        self.assertIsNotNone(check_timing(leaked_ref, brief, strict_copy=True))

        # Historical CodeOrbit bug: invented slogan "Track your orbit."
        co_brief = (ROOT / "tests/fixtures/codeorbit/brief.md").read_text(encoding="utf-8")
        co_good = '顶部居中：“CodeOrbit”\n副标居中：“Coding practice tracker with a daily habit orbit.”'
        self.assertIsNone(check_timing(co_good, co_brief, strict_copy=True, no_screen_source=True))

        co_invented = co_good + '\n标语：“Track your orbit.”'
        self.assertIsNotNone(check_timing(co_invented, co_brief, strict_copy=True, no_screen_source=True))

        co_case_drift = '顶部居中：“CODEORBIT”\n副标居中：“Coding practice tracker with a daily habit orbit.”'
        self.assertIsNotNone(check_timing(co_case_drift, co_brief, strict_copy=True, no_screen_source=True))

    def test_no_screen_source_catches_fabricated_ui_but_allows_clean_solid_splash_frame(self):
        co_brief = (ROOT / "tests/fixtures/codeorbit/brief.md").read_text(encoding="utf-8")
        bad_screen = '画面中央放置一台手机，屏幕上显示应用界面与搜索栏和气泡卡片。顶部居中：“CodeOrbit”'
        self.assertIsNotNone(check_timing(bad_screen, co_brief, strict_copy=True, no_screen_source=True))

        clean_splash = '画面中下部手持一台极简深色手机，屏幕为纯深藏蓝纯色启动屏，不画任何搜索栏、按钮或应用界面。顶部居中：“CodeOrbit”'
        self.assertIsNone(check_timing(clean_splash, co_brief, strict_copy=True, no_screen_source=True))

    def test_no_text_and_no_mark_catches_leaked_copy_and_red_stamp(self):
        brief = "请完全沿用参考海报的画面风格和留白，把主体换成一只青瓷茶盏。不要任何文字，不保留标记。"
        clean = "左下角水墨屋檐与青瓷茶盏，右上大片宣纸留白，整幅画面不含任何文字、印章或色块标记。"
        self.assertIsNone(check_timing(clean, brief, strict_copy=True))

        with_text = clean + ' 右上竖排：“冬日静谧”'
        self.assertIsNotNone(check_timing(with_text, brief, strict_copy=True))

        with_stamp = "左下角水墨青瓷茶盏。点缀：右上角保留一枚极小的暗红色方形色块。"
        self.assertIsNotNone(check_timing(with_stamp, brief, strict_copy=True))

    def test_cli_flags_strict_copy_and_no_screen_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            (folder / "source.md").write_text("Use only the supplied text.\nHeadline: CodeOrbit\n", encoding="utf-8")
            (folder / "bad.md").write_text('中央放一台手机，内含模拟界面与搜索栏。标题：“CodeOrbit”', encoding="utf-8")
            (folder / "good.md").write_text('深藏蓝纯色底，手持深色手机展示纯色启动屏。顶部居中：“CodeOrbit”', encoding="utf-8")
            base = [sys.executable, str(ROOT / "scripts/check_timing.py"), "source.md"]
            bad = subprocess.run(base + ["bad.md", "--strict-copy", "--no-screen-source"], cwd=folder, capture_output=True)
            self.assertEqual(bad.returncode, 1)
            good = subprocess.run(base + ["good.md", "--strict-copy", "--no-screen-source"], cwd=folder, capture_output=True)
            self.assertEqual(good.returncode, 0)

    def test_zero_hint_style_transfer_briefs_do_not_leak_visual_dna(self):
        zero_hint_ids = (
            "dark-brush-transfer",
            "pop-comic-transfer",
            "clay-diorama-transfer",
            "cross-lang-brutalism",
            "cross-aspect-retro",
            "portrait-magazine-layer",
            "logo-with-style-ref",
        )
        forbidden_hints = (
            "丝网", "荧光绿", "波普", "放射网点", "粗黑硬影", "黏土", "立体书",
            "做旧纸纹", "粗野主义", "半调", "斜射窗光", "高对比衬线", "笔刷",
            "monochrome", "halftone", "brutalism", "plaster", "neon green", "masthead",
        )
        for cid in zero_hint_ids:
            brief = CASES[cid]["brief"].lower()
            for token in forbidden_hints:
                self.assertNotIn(token.lower(), brief, f"Case {cid} leaks style hint {token!r}")

    def test_skill_docs_encode_reference_style_anti_hijack_and_dna_workflow(self):
        skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        ref_doc = (ROOT / "references/reference-assets.md").read_text(encoding="utf-8")
        recipe = (ROOT / "references/prompt-recipe.md").read_text(encoding="utf-8")

        self.assertIn("reference-style", skill)
        self.assertIn("analyze_reference.py", skill)
        self.assertIn("Anti-Hijack", skill)
        self.assertIn("Logo ≠ Main Visual", skill)
        self.assertIn("analyze_reference.py", ref_doc)
        self.assertIn("Default Scope & Palette Lock Rule", ref_doc)
        self.assertIn("6 Reference Scope Modes", ref_doc)
        self.assertIn("Side-by-Side Reference Visual QA", ref_doc)
        self.assertIn("Reference-Style Prompt Blueprint", recipe)
        self.assertIn("整幅画面不含任何文字", recipe)
        self.assertIn("NO AI-Drawn White Box", ref_doc)
        self.assertIn("Channel B: Clean Corner Reservation & Precision Compositing (`qr_code` ONLY)", ref_doc)
        self.assertIn("Only `qr_code` uses Channel B.", ref_doc)
        self.assertIn("Channel A (Img2Img: `product`, `portrait`, `scene`, `style_layout`, `strict_logo`)", skill)
        self.assertIn("Channel B (Exact-Pixel Overlay: `qr_code` ONLY)", skill)

    def test_composite_overlay_default_white_quiet_zone_and_auto_slot_suggestion(self):
        from PIL import Image, ImageDraw

        qr_path = ROOT / "examples/ref-cases/assets/qr-summagraph.png"
        script = ROOT / "scripts/composite_overlay.py"
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            # 1. Create a poster with a busy obstacle right in the very bottom-right edge,
            #    leaving clean open space slightly above it; verify inspect suggests an unobstructed slot!
            raw = folder / "raw.png"
            im = Image.new("RGB", (900, 1600), (218, 206, 192))
            draw = ImageDraw.Draw(im)
            # Obstacle occupying bottom-rightmost strip (x=680..900, y=1400..1600)
            for k in range(0, 220, 14):
                draw.rectangle([680 + k, 1400, 686 + k, 1595], fill=(30, 25, 22))
            im.save(raw)

            grid = folder / "grid.png"
            ins = subprocess.run(
                [sys.executable, str(script), "inspect", str(raw),
                 "--anchor", "bottom-right", "--size-ratio", "0.165", "--grid", str(grid)],
                capture_output=True, text=True, check=True,
            )
            ins_j = json.loads(ins.stdout)
            self.assertTrue(grid.is_file())
            self.assertTrue(ins_j["suggested_qr_slots"])
            best = ins_j["suggested_qr_slots"][0]
            # Best slot should avoid the y=1400..1600 obstacle (its bottom y2 should stay <= 1410)
            bx, by, bw, bh = best["box_px"]
            self.assertLessEqual(by + bh, 1420)
            self.assertGreaterEqual(best["clarity_score"], 0.85)

            # 2. Default paste --type qr adds a single crisp #FFFFFF quiet zone (no shadow, no double frame)
            out_default = folder / "out_default.png"
            reg = ",".join(str(v) for v in best["region_norm"])
            r_def = subprocess.run(
                [sys.executable, str(script), "paste", "--poster", str(raw),
                 "--overlay", str(qr_path), "--out", str(out_default), "--type", "qr",
                 "--region", reg],
                capture_output=True, text=True, check=True,
            )
            j_def = json.loads(r_def.stdout)
            self.assertEqual(j_def["qr_style"], "solid-card")
            self.assertLessEqual(j_def["qr_width_ratio"], 0.20)
            self.assertNotIn("oversized_qr_warning", j_def)
            if j_def["qr_verify"].get("checked"):
                self.assertTrue(j_def["qr_verify"]["scannable"])
            # Crisp white quiet zone inside corner, untouched poster surface immediately outside (zero drop shadow!)
            im_def = Image.open(out_default).convert("RGB")
            px_x, px_y, px_w, px_h = j_def["placed_box_px"]
            self.assertEqual(im_def.getpixel((px_x + 4, px_y + px_h // 2)), (255, 255, 255))
            self.assertEqual(im_def.getpixel((max(0, px_x - 3), px_y + px_h // 2)), (218, 206, 192))

            # 3. Opt-in --card-bg transparent still works cleanly on dark ground
            dark_bg = folder / "dark.png"
            Image.new("RGB", (900, 1600), (24, 28, 34)).save(dark_bg)
            out_trans = folder / "out_trans.png"
            r_tr = subprocess.run(
                [sys.executable, str(script), "paste", "--poster", str(dark_bg),
                 "--overlay", str(qr_path), "--out", str(out_trans), "--type", "qr",
                 "--region", "0.76,0.85,0.94,0.95", "--card-bg", "transparent"],
                capture_output=True, text=True, check=True,
            )
            j_tr = json.loads(r_tr.stdout)
            self.assertEqual(j_tr["qr_style"], "borderless-light")
            if j_tr["qr_verify"].get("checked"):
                self.assertTrue(j_tr["qr_verify"]["scannable"])


if __name__ == "__main__":
    unittest.main()

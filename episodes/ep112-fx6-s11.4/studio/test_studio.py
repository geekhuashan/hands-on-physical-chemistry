"""Offline model, practice, caption, chapter, and rendering checks for EP112 (§11.4)."""

import os
from pathlib import Path
import sys
import unittest

import model

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT / "pipeline").is_dir() else ROOT.parent
sys.path.insert(0, str(SHARED / "pipeline"))
from thermotest import studio_suite  # noqa: E402

Studio = studio_suite(ROOT, model)


class OrderChecks(unittest.TestCase):
    def test_all_three_share_the_first_half(self):
        self.assertEqual([model.amount(n, 1) for n in (0, 1, 2)], [.5, .5, .5])

    def test_doubling_the_start(self):
        # rate = k c^n with the same k: half-life scales as c^(1-n)
        scale = [2**(1-n) for n in (0, 1, 2)]
        self.assertEqual(scale, [2, 1, .5])

    def test_textbook_ninety_percent(self):
        self.assertAlmostEqual(model.practice_calc(137, 10), 455.1, places=1)

    def test_sample_illustrations_if_cairo_available(self):
        try:
            import cairo
        except ImportError:
            self.skipTest("只在安装 Pycairo 和项目字体时渲染预览")
        prev = Path.cwd()
        try:
            os.chdir(ROOT)
            if str(ROOT / "studio") not in sys.path:
                sys.path.insert(0, str(ROOT / "studio"))
            import json
            import art

            rows = json.loads((ROOT / "timeline/beats-silent.json").read_text(encoding="utf-8"))
            for row in rows[::4]:
                mid = (row["cues"][0][0] + row["cues"][-1][1]) / 2
                surf = art.frame(row, mid)
                self.assertIsInstance(surf, cairo.ImageSurface)
        finally:
            os.chdir(prev)


if __name__ == "__main__":
    unittest.main()

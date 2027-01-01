"""Offline model, practice, caption, chapter, and rendering checks for EP090 (§8.1)."""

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


class FaradayChecks(unittest.TestCase):
    def test_twice_the_charge_twice_the_metal(self):
        for hours in (1, 5, 19.6):
            self.assertAlmostEqual(model.gold(25, 2 * hours), 2 * model.gold(25, hours))

    def test_wasted_current_leaves_less_metal(self):
        self.assertAlmostEqual(model.gold(25, 10, .96), .96 * model.gold(25, 10))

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

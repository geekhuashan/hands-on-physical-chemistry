"""Offline model, practice, caption, chapter, and rendering checks for EP110 (§11.2)."""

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


class RateChecks(unittest.TestCase):
    def test_two_cups_in_one_basin(self):
        self.assertEqual(model.rate(4, 1, 1, 2), model.rate(2, 1, 1, 1))

    def test_zoomed_curve_becomes_straight(self):
        from math import exp
        def gas(t):
            return 1-exp(-t)
        wide = (gas(2)-gas(0))/2
        tight = (gas(1.001)-gas(.999))/.002
        self.assertAlmostEqual(tight, exp(-1), places=6)
        self.assertNotAlmostEqual(wide, exp(-1), places=2)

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

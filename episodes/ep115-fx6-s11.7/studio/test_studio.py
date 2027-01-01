"""Offline model, practice, caption, chapter, and rendering checks for EP115 (§11.7)."""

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


class TemperatureChecks(unittest.TestCase):
    def test_textbook_line_doubles_twice(self):
        from math import log
        ea = log(2)*model.R/(1/376-1/463)/1000
        self.assertAlmostEqual(model.ratio(ea, 1000, 2000), 2, delta=.04)

    def test_cooling_always_helps_more_with_a_higher_barrier(self):
        self.assertGreater(model.shelf(5, 100, 4), model.shelf(5, 60, 4))
        self.assertAlmostEqual(model.shelf(5, 0, 4), 5)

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

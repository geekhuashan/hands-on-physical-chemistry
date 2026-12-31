"""Offline model, practice, caption, chapter, and rendering checks for §14.13."""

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


class NanoparticleChecks(unittest.TestCase):
    def test_shell_and_kubo_values(self):
        exact_30, thin_30, diff_30, area_30 = model.practice_calc(30.0, 0.30, 4.0)
        exact_15, thin_15, diff_15, area_15 = model.practice_calc(15.0, 0.30, 4.0)
        self.assertAlmostEqual(exact_30, 2.9701, places=4)
        self.assertAlmostEqual(thin_30, 3.0, places=4)
        self.assertAlmostEqual(diff_30, 0.0299, places=4)
        self.assertAlmostEqual(exact_15, 5.8808, places=4)
        self.assertAlmostEqual(thin_15, 6.0, places=4)
        self.assertAlmostEqual(diff_15, 0.1192, places=4)
        self.assertAlmostEqual(area_30, 25.0, places=4)
        self.assertAlmostEqual(area_15, 50.0, places=4)
        with self.assertRaises(ValueError):
            model.shell_fraction(0.25, 0.30)
        with self.assertRaises(ValueError):
            model.specific_surface_area(-1.0, 4.0)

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
            for row in (rows[0], rows[2], rows[9], rows[-1]):
                mid = (row["cues"][0][0] + row["cues"][-1][1]) / 2
                surf = art.frame(row, mid)
                self.assertIsInstance(surf, cairo.ImageSurface)
        finally:
            os.chdir(prev)


if __name__ == "__main__":
    unittest.main()

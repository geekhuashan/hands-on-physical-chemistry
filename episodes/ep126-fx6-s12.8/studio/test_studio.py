"""Offline model, practice, caption, chapter, and rendering checks for EP126 (§12.8)."""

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


class LaserChecks(unittest.TestCase):
    def test_gain_needs_more_molecules_upstairs(self):
        self.assertGreater(model.beam(10, 6), 10)
        self.assertAlmostEqual(model.beam(10, 5), 10)
        self.assertLess(model.beam(10, 4), 10)
        self.assertAlmostEqual(model.beam(20, 6)-20, 2*(model.beam(10, 6)-10))

    def test_heating_never_passes_half(self):
        self.assertLess(model.share(50), model.share(1))
        self.assertAlmostEqual(model.share(0), .5)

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

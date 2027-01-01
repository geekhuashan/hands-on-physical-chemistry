"""Offline model, practice, caption, chapter, and rendering checks for EP140 (§14.4)."""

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


class ScatteringChecks(unittest.TestCase):
    def test_size_colour_and_count(self):
        self.assertEqual(model.single(1), 1)
        self.assertAlmostEqual(model.total(3), 27)
        self.assertGreater(model.colour_ratio(400, 700), model.colour_ratio(450, 650))
        self.assertAlmostEqual(model.radius_nm(50, 80, 19.3)*2, model.radius_nm(50, 10, 19.3))
        self.assertAlmostEqual(model.transmitted(1, 2), model.transmitted(2, 1))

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

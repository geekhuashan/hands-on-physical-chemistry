"""Offline model, practice, caption, chapter, and rendering checks for EP142 (§14.6)."""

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


class DoubleLayerChecks(unittest.TestCase):
    def test_cloud_and_slip_plane(self):
        self.assertAlmostEqual(model.debye_nm(4)*2, model.debye_nm(1))
        self.assertEqual(model.left(0, 10), 1)
        self.assertLess(model.left(1, 100), model.left(1, 1))
        self.assertAlmostEqual(model.travel_mm(20), 2*model.travel_mm(10))
        with self.assertRaises(ValueError):
            model.left(-1, 1)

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

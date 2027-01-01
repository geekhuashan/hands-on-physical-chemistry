"""Offline model, practice, caption, chapter, and rendering checks for EP114 (§11.6)."""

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


class BalanceChecks(unittest.TestCase):
    def test_steady_ring_is_not_balanced_door_by_door(self):
        flow = model.loop_flux(((1, 0), (1, 0), (1, 0)), (4, 4, 4))
        self.assertEqual(flow, (4, 4, 4))
        self.assertEqual(model.loop_flux(((1, 1), (1, 1), (1, 1)), (4, 4, 4)), (0, 0, 0))

    def test_both_ways_carry_the_same(self):
        a, b, flux = model.balance(.02, .06, 300)
        self.assertAlmostEqual(flux, .06*b)
        self.assertAlmostEqual(a+b, 300)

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

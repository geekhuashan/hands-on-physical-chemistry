"""Offline model, practice, caption, chapter, and rendering checks for EP148 (*§14.12)."""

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


class RheologyChecks(unittest.TestCase):
    def test_newton_powerlaw_and_bingham_values(self):
        d_slow, tau_h1, f_h1, eta_h1 = model.practice_calc(2.0, 0.50, 1.0)
        d_fast, tau_h2, f_h2, eta_h2 = model.practice_calc(8.0, 0.50, 1.0)
        _, tau_l2, f_l2, eta_l2 = model.practice_calc(8.0, 0.50, 0.5)
        self.assertEqual((d_slow, tau_h1, f_h1, eta_h1), (4.0, 20.0, 0.2, 5.0))
        self.assertEqual((d_fast, tau_h2, f_h2, eta_h2), (16.0, 80.0, 0.8, 5.0))
        self.assertEqual((tau_l2, f_l2, eta_l2), (40.0, 0.4, 2.5))
        # Thin spacer check (0.25 mm at 2.0 mm/s -> D = 8.0 s^-1, F = 0.40 N, η = 5.0 Pa·s)
        d_thin, tau_thin, f_thin, eta_thin = model.practice_calc(2.0, 0.25, 1.0)
        self.assertEqual((d_thin, tau_thin, f_thin, eta_thin), (8.0, 40.0, 0.4, 5.0))
        # Bingham yield threshold check (Eq. 14.36)
        self.assertEqual(model.bingham_rate(25.0, 30.0, 2.5), 0.0)
        self.assertAlmostEqual(model.bingham_rate(70.0, 30.0, 2.5), 16.0, places=6)
        # Thixotropic hysteresis loop direction: up-ramp requires higher stress than down-ramp at mid D
        up, down = model.thixotropy_loop(20.0, 20)
        mid_up = dict((round(d, 3), t) for t, d in up)[10.0]
        mid_down = dict((round(d, 3), t) for t, d in down)[10.0]
        self.assertGreater(mid_up, mid_down)
        # Abnormal / invalid boundary inputs must raise ValueError
        with self.assertRaises(ValueError):
            model.shear_rate(2.0, 0.0)
        with self.assertRaises(ValueError):
            model.apparent_viscosity(20.0, 0.0)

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
            for row in (rows[0], rows[2], rows[9], rows[18], rows[-1]):
                mid = (row["cues"][0][0] + row["cues"][-1][1]) / 2
                surf = art.frame(row, mid)
                self.assertIsInstance(surf, cairo.ImageSurface)
        finally:
            os.chdir(prev)


if __name__ == "__main__":
    unittest.main()

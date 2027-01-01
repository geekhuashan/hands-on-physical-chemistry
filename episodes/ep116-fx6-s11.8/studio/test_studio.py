"""Offline model, practice, caption, chapter, and rendering checks for EP116 (§11.8)."""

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


class BarrierChecks(unittest.TestCase):
    def test_measured_value_is_the_slope_of_the_line(self):
        from math import log
        def lnk(t):
            return .5*log(t) - 103000/(model.R*t)
        t, d = 600., .01
        slope = (lnk(t+d)-lnk(t-d))/(1/(t+d)-1/(t-d))
        self.assertAlmostEqual(-slope*model.R/1000, model.measured(103, .5, 600), places=3)

    def test_both_exam_means_rise(self):
        a, b = model.exam_gap(model.HARD), model.exam_gap(model.EASY)
        self.assertGreater(b[0], a[0])
        self.assertGreater(b[1], a[1])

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

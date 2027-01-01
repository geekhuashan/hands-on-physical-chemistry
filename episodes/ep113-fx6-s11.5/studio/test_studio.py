"""Offline model, practice, caption, chapter, and rendering checks for EP113 (§11.5)."""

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


class ComplexChecks(unittest.TestCase):
    def test_halving_both_keeps_the_end_but_arrives_later(self):
        fast = model.opposing(1, 3, 1., .5)
        slow = model.opposing(.5, 1.5, 1., .5)
        self.assertGreater(slow, fast)
        self.assertAlmostEqual(model.opposing(.5, 1.5, 1., 1.), fast)

    def test_the_peak_is_really_the_highest(self):
        t, y = model.peak(1, .4)
        self.assertGreater(y, model.chain(1, .4, t*.9)[1])
        self.assertGreater(y, model.chain(1, .4, t*1.1)[1])
        self.assertAlmostEqual(sum(model.chain(1, .4, t)), 1)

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

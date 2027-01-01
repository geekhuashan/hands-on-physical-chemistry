"""Offline model, practice, caption, chapter, and rendering checks for EP127 (§12.9)."""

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


class CatalystChecks(unittest.TestCase):
    def test_iron_changes_speed_not_end(self):
        self.assertGreater(model.approach(.5, 2), model.approach(.5, 1))
        self.assertAlmostEqual(model.approach(40, 2), model.approach(40, 1))
        self.assertAlmostEqual(model.approach(1, 2), model.approach(2, 1))

    def test_both_directions_gain_equally(self):
        drop = 92.
        self.assertAlmostEqual(model.speedup(334.7, 167.4, 773)/model.speedup(334.7+drop, 167.4+drop, 773), 1)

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

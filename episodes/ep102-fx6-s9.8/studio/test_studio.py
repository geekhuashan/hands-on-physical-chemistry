"""Offline model, practice, caption, chapter, and rendering checks for EP102 (§9.8)."""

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


class LayerChecks(unittest.TestCase):
    def test_jump_doubles_with_gap_or_charge(self):
        one = model.jump(.01, .1)
        self.assertAlmostEqual(model.jump(.02, .1), 2*one)
        self.assertAlmostEqual(model.jump(.01, .2), 2*one)

    def test_shared_water_offset_never_shows(self):
        for hidden in (-3., 0., 5.):
            self.assertAlmostEqual(model.reading(-.76+hidden, .34+hidden), 1.1)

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

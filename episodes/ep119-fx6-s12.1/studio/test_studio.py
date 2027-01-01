"""Offline model, practice, caption, chapter, and rendering checks for EP119 (§12.1)."""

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


class CollisionChecks(unittest.TestCase):
    def test_textbook_example(self):
        self.assertAlmostEqual(model.rate_constant(600, 103, 2.83e-10, 65.5e-3), 50.9, delta=.5)

    def test_heat_helps_the_tail_more_than_the_count(self):
        hits = model.hits_per_second(620, 1e5*620/600, 3e-10, .0655)/model.hits_per_second(600, 1e5, 3e-10, .0655)
        self.assertLess(hits, 1.02)
        self.assertGreater(model.share(620, 103)/model.share(600, 103), 1.9)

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

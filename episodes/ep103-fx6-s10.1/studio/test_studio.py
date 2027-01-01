"""Offline model, practice, caption, chapter, and rendering checks for EP103 (§10.1)."""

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


class ThresholdChecks(unittest.TestCase):
    def test_nothing_flows_until_the_threshold(self):
        self.assertEqual([model.current(.5*k, 10) for k in range(4)], [0]*4)
        self.assertGreater(model.current(2, 10), 0)

    def test_straight_line_above_it(self):
        a, b, c = (model.current(v, 10) for v in (2, 2.5, 3))
        self.assertAlmostEqual(b-a, c-b)

    def test_squeezed_gas_asks_for_a_little_more(self):
        self.assertGreater(model.floor(2), model.floor(1))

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

"""Offline model, practice, caption, chapter, and rendering checks for EP108 (§10.6)."""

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


class AnilineChecks(unittest.TestCase):
    def test_four_electrons_do_not_balance(self):
        left = [(1, model.NITRO, 0), (4, {"H": 1}, 1), (4, {}, -1)]
        self.assertFalse(model.balance(left, [(1, model.AMINE, 0), (2, model.WATER, 0)]))

    def test_kolbe_coupling_balances(self):
        acetate = {"C": 2, "H": 3, "O": 2}
        right = [(1, {"C": 2, "H": 6}, 0), (2, {"C": 1, "O": 2}, 0), (2, {}, -1)]
        self.assertTrue(model.balance([(2, acetate, -1)], right))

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

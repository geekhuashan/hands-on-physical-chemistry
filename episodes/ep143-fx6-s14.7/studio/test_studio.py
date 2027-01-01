"""Offline model, practice, caption, chapter, and rendering checks for EP143 (§14.7)."""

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


class StabilityChecks(unittest.TestCase):
    def test_barrier_and_valence(self):
        self.assertLess(model.energy(1), model.energy(5))
        self.assertLess(model.energy(40), 0)
        self.assertLess(model.barrier(.19)[1], model.barrier(.15)[1])
        for name, z, value in model.TABLE_14_3[1:]:
            self.assertLess(abs(model.coagulation_value(51, z)/value-1), .3, name)
        self.assertEqual([r[0] for r in model.TABLE_14_6 if r[1] == 0], [6.1])
        with self.assertRaises(ValueError):
            model.energy(0)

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

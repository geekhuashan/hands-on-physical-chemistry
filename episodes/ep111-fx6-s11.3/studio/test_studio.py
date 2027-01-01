"""Offline model, practice, caption, chapter, and rendering checks for EP111 (§11.3)."""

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


class RateLawChecks(unittest.TestCase):
    def test_atoms_follow_the_square_root(self):
        # Cl2 = 2 Cl with fixed K: [Cl] = sqrt(K [Cl2])
        atoms = [(1e-6*c)**.5 for c in (1, 2, 4)]
        self.assertAlmostEqual(atoms[1]/atoms[0], model.speed_up(1, 2, 1, .5))
        self.assertAlmostEqual(atoms[2]/atoms[0], 2)

    def test_two_step_iodine_looks_like_one_step(self):
        # r = k5 [H2][I]^2 with [I]^2 = K [I2]
        def rate(h2, i2):
            return 3*h2*(.2*i2)
        self.assertAlmostEqual(rate(2, 1)/rate(1, 1), 2)
        self.assertAlmostEqual(rate(1, 2)/rate(1, 1), 2)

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

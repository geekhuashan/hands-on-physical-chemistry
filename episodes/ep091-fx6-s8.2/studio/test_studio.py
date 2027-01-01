"""Offline model, practice, caption, chapter, and rendering checks for EP091 (§8.2)."""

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


class MigrationChecks(unittest.TestCase):
    def test_twice_as_thick_halves_the_speed(self):
        for field in (1, 5, 20):
            self.assertAlmostEqual(model.speed(field, 2), model.speed(field) / 2)

    def test_shares_do_not_depend_on_viscosity(self):
        thin = model.share(model.speed(1), model.speed(1, ion='Cl'))
        thick = model.share(model.speed(1, 3), model.speed(1, 3, 'Cl'))
        self.assertAlmostEqual(thin, thick)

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

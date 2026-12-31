"""Offline model, practice, caption, chapter, and rendering checks for EP147 (§14.11)."""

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


class DonnanChecks(unittest.TestCase):
    def test_donnan_equilibrium_and_osmotic_limits(self):
        # Neutral macromolecule (Eq. 14.29): NaCl splits 7.5 : 7.5 mM, Π1 = 2.48 kPa
        self.assertEqual(model.practice_calc(15.0, 1.0, 0.0), (7.5, 7.5, 7.5, 7.5, 2.48, 20.0))
        # Salt-free polyelectrolyte (Eq. 14.30): Π2 = 16 * Π1 = 39.66 kPa, M_app = 20/16 = 1.25 kg/mol
        self.assertEqual(model.practice_calc(0.0, 1.0, 15.0), (0.0, 0.0, 0.0, 15.0, 39.66, 1.25))
        # Baseline Fig. 14.29 (c1 = 15 mM, c2 = 1 mM, z = 15): x = 5.0 mM, Cl 5 vs 10, Na 20 vs 10
        st = model.equal_volume_state(15.0, 1.0, 15.0)
        self.assertAlmostEqual(st["x"], 5.0, places=6)
        self.assertAlmostEqual(st["prod_left"], st["prod_right"], places=6)
        self.assertAlmostEqual(st["delta_c"], 6.0, places=6)
        # Low-salt limit (Eq. 14.32) vs High-salt swamping limit (Eq. 14.33)
        st_low = model.equal_volume_state(0.01, 1.0, 15.0)
        st_high = model.equal_volume_state(1500.0, 1.0, 15.0)
        self.assertGreater(st_low["ratio_to_pi1"], 15.9)
        self.assertLess(st_high["ratio_to_pi1"], 1.08)
        # Abnormal / invalid boundary inputs must raise ValueError
        with self.assertRaises(ValueError):
            model.donnan_transfer_x(-5.0, 1.0, 15.0)
        with self.assertRaises(ValueError):
            model.pi1_neutral_kpa(1.0, 0.0)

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
            for row in (rows[0], rows[4], rows[7], rows[10], rows[14], rows[-1]):
                mid = (row["cues"][0][0] + row["cues"][-1][1]) / 2
                surf = art.frame(row, mid)
                self.assertIsInstance(surf, cairo.ImageSurface)
        finally:
            os.chdir(prev)


if __name__ == "__main__":
    unittest.main()

"""Offline model, practice, caption, chapter, and rendering checks for EP146 (§14.10)."""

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


class MacromoleculeChecks(unittest.TestCase):
    def test_example_14_2_and_colligative_models(self):
        # Pure monodisperse baseline: M_n = M_m = M_Z = M_eta = 100.0 kg/mol, PDI = 1.00
        self.assertEqual(model.practice_calc(0.0, 100.0, 0.70), (100.0, 100.0, 100.0, 100.0, 1.0, 24.79))
        # Example 14.2(1): +1.0 g of 1.0 kg/mol -> M_n=50.5, M_m=99.02, M_Z=99.99, PDI=1.96
        c1 = model.practice_calc(1.0, 1.0, 0.70)
        self.assertEqual(c1, (50.5, 99.02, 99.99, 98.64, 1.96, 49.09))
        # Example 14.2(2): +1.0 g of 10^4 kg/mol -> M_n=100.99, M_m=198.02, M_Z=5050.0, PDI=1.96
        c2 = model.practice_calc(1.0, 10000.0, 0.70)
        self.assertEqual(c2, (100.99, 198.02, 5050.0, 135.79, 1.96, 24.55))
        # Twin PDI paradox (p. 485): opposite contaminations yield identical M_m / M_n!
        st1 = model.binary_blend_state(1.0, 1.0, 0.70)
        st2 = model.binary_blend_state(1.0, 10000.0, 0.70)
        self.assertAlmostEqual(st1["pdi"], st2["pdi"], places=6)
        # Strict inequality M_Z > M_m > M_eta > M_n
        self.assertTrue(st1["mz"] > st1["mm"] > st1["meta"] > st1["mn"])
        self.assertTrue(st2["mz"] > st2["mm"] > st2["meta"] > st2["mn"])
        # pcx-766 chain-head mixing entropy per segment: 10-segment chain is 10x higher than 100-segment chain
        s10 = model.chain_mixing_entropy_per_seg_kb(0.10, 10)
        s100 = model.chain_mixing_entropy_per_seg_kb(0.10, 100)
        self.assertAlmostEqual(s10 / s100, 10.0, places=9)
        # Eq. (14.28) single-point non-extrapolated bias vs rho -> 0 intercept
        pi_rho_10 = model.reduced_osmotic_pi_over_rho(10.0, 100.0, a2_slope=1.20)
        self.assertAlmostEqual(model.RT_J_PER_MOL / pi_rho_10, 67.38, places=2)
        # Abnormal / invalid boundary inputs must raise ValueError
        with self.assertRaises(ValueError):
            model.binary_blend_state(-1.0, 1.0, 0.70)
        with self.assertRaises(ValueError):
            model.chain_mixing_entropy_per_seg_kb(1.5, 10)
        with self.assertRaises(ValueError):
            model.viscosity_table_quantities(0.8, 1.0, 0.5)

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
            for row in (rows[0], rows[4], rows[9], rows[14], rows[16], rows[-1]):
                mid = (row["cues"][0][0] + row["cues"][-1][1]) / 2
                surf = art.frame(row, mid)
                self.assertIsInstance(surf, cairo.ImageSurface)
        finally:
            os.chdir(prev)


if __name__ == "__main__":
    unittest.main()

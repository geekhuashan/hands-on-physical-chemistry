"""Offline model, practice, caption, chapter, and rendering checks for EP145 (§14.9)."""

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


class GelNetworkChecks(unittest.TestCase):
    def test_flory_stockmayer_hofmeister_and_liesegang_models(self):
        # pcx-759 f=4 gelled case: p_c=1/3=0.333, p=0.40 -> B=1.20 > 1, B^5=2.49, 54.2% gel, 45.0 deg
        self.assertEqual(model.practice_calc(4, 0.40, 5), (0.333, 1.2, 2.49, 54.2, 45.0))
        # pcx-759 f=4 diluted/melted case: p=0.30 -> B=0.90 < 1, B^5=0.59, 0.0% gel, 0.0 deg
        self.assertEqual(model.practice_calc(4, 0.30, 5), (0.333, 0.9, 0.59, 0.0, 0.0))
        # Exact threshold p = p_c = 1 / (f - 1) must not form an infinite spanning gel
        self.assertEqual(model.practice_calc(3, 0.50, 4), (0.5, 1.0, 1.0, 0.0, 0.0))
        self.assertGreater(model.gel_spanning_fraction(3, 0.65), 0.5)
        # Textbook p. 478 full 9-ion Hofmeister series with Cl^- at index 3
        self.assertEqual(len(model.HOFMEISTER_ANIONS), 9)
        self.assertEqual(model.HOFMEISTER_ANIONS[3], "Cl⁻")
        # Textbook p. 478 Ba(SCN)2 + MgSO4 -> BaSO4 concentration tiers
        self.assertEqual(model.baso4_reaction_regime(5.0e-5), "sol")
        self.assertEqual(model.baso4_reaction_regime(0.05), "crystal")
        self.assertEqual(model.baso4_reaction_regime(2.5), "gel")
        # Textbook p. 480 Fig. 14.27 Liesegang rings: outward spacing and band width strictly increase
        rings = model.liesegang_rings(6.0, 0.28, 5)
        self.assertEqual(len(rings), 5)
        for i in range(1, len(rings) - 1):
            self.assertLess(rings[i]["gap_mm"], rings[i + 1]["gap_mm"])
            self.assertLess(rings[i]["width_mm"], rings[i + 1]["width_mm"])
        # Abnormal / invalid domain inputs must raise ValueError
        with self.assertRaises(ValueError):
            model.tree_gel_state(2, 0.5, 4)
        with self.assertRaises(ValueError):
            model.tree_gel_state(4, -0.1, 4)
        with self.assertRaises(ValueError):
            model.baso4_reaction_regime(0.0)
        with self.assertRaises(ValueError):
            model.liesegang_rings(-3.0, 0.2, 5)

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
            for row in (rows[0], rows[2], rows[5], rows[11], rows[13], rows[-1]):
                mid = (row["cues"][0][0] + row["cues"][-1][1]) / 2
                surf = art.frame(row, mid)
                self.assertIsInstance(surf, cairo.ImageSurface)
        finally:
            os.chdir(prev)


if __name__ == "__main__":
    unittest.main()

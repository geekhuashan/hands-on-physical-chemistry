"""Offline model, practice, caption and chapter checks for episode 006."""
from pathlib import Path
import sys
import unittest

import model

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT/"pipeline").is_dir() else ROOT.parent
sys.path.insert(0,str(SHARED/"pipeline"))
from gastest import studio_suite

Studio = studio_suite(ROOT,model)

class TestZeroPressure(unittest.TestCase):
    def test_low_pressure(self):
        import lowpressure as lp
        for gas in lp.PARAMETERS:
            for temp in lp.TEMPERATURES:
                self.assertEqual(lp.low(gas, temp, 0), lp.R)
                self.assertAlmostEqual(lp.low(gas, temp, 50)-lp.R,
                                       (lp.low(gas, temp, 500)-lp.R)/10)
        self.assertEqual([round(lp.low("CO₂", t, 500), 3) for t in lp.TEMPERATURES],
                         [8.183, 8.238, 8.278])
        self.assertEqual([round(lp.low(s, 300, 500), 3) for s in ("CO₂","N₂","H₂")],
                         [8.145, 8.289, 8.342])

    def test_drop_one(self):
        from lowpressure import fit
        rows=[(p, model.demo(p)) for p in (8,13,20,27,35,40,52,65,74,80)]
        self.assertEqual([round(fit(d)[0],3) for d in (rows, rows[:-1])], [8.342,8.335])


if __name__ == "__main__":
    unittest.main()

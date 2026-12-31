"""Offline model, practice, caption and chapter checks for episode 014."""
from pathlib import Path
import sys
import unittest

import model
import scaled

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT/"pipeline").is_dir() else ROOT.parent
sys.path.insert(0,str(SHARED/"pipeline"))
from gastest import studio_suite

Studio = studio_suite(ROOT,model)

class ReducedChart(unittest.TestCase):
    def test_readings(self):
        self.assertAlmostEqual(scaled.reduced_z(1.5, 1.5), 0.840, places=3)
        self.assertAlmostEqual(scaled.reduced_z(0.2, 1.5), 0.979, places=3)
        self.assertEqual(scaled.reduced_z(0, 1.5), 1)
        with self.assertRaises(ValueError):
            scaled.reduced_z(1, 1)

    def test_isotherms(self):
        for p in (0.1, 0.2, 1.5, 4):
            for t in (1.2, 1.5, 2.0):
                vr = 8*t*scaled.reduced_z(p,t)/(3*p)
                self.assertAlmostEqual((p+3/vr**2)*(3*vr-1),8*t)


if __name__ == "__main__":
    unittest.main()

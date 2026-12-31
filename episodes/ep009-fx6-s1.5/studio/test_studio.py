"""Offline model, practice, caption and chapter checks for episode 009."""
from pathlib import Path
import sys
import unittest

import model

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT/"pipeline").is_dir() else ROOT.parent
sys.path.insert(0,str(SHARED/"pipeline"))
from gastest import studio_suite

Studio = studio_suite(ROOT,model)

class Threshold(unittest.TestCase):
    def test_area(self):
        for t in (300,600):
            self.assertEqual(model.tail(0,t),1)
            # Independent midpoint rule on the finite interval to the left.
            h=8.28/10000
            low=h*sum(model.fe((i+.5)*h,t) for i in range(10000))
            self.assertAlmostEqual(low+model.tail(8.28,t),1,places=6)
            self.assertGreater(model.tail(8.28,t),model.tail(8.28,t,2))

    def test_domain(self):
        for args in [(-1,), (float("inf"),), (8,0), (8,300,1)]:
            with self.assertRaises(ValueError):
                model.tail(*args)

if __name__ == "__main__":
    unittest.main()

"""Offline model, practice, caption and chapter checks for episode 042."""
from pathlib import Path
import sys
import unittest

import model

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT/"pipeline").is_dir() else ROOT.parent
sys.path.insert(0,str(SHARED/"pipeline"))
from thermotest import studio_suite

Studio = studio_suite(ROOT,model)

if __name__ == "__main__":
    unittest.main()

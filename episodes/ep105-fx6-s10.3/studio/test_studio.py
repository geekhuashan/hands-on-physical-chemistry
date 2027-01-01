"""Offline model, practice, caption, chapter, and rendering checks for EP105 (§10.3)."""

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


class QueueChecks(unittest.TestCase):
    def test_slow_hydrogen_lets_zinc_pass(self):
        before, after = model.order(7, 0), model.order(7, .7)
        self.assertLess(before.index("hydrogen"), before.index("zinc"))
        self.assertLess(after.index("zinc"), after.index("hydrogen"))

    def test_copper_is_gone_long_before_zinc(self):
        self.assertGreater(.3419-model.drop(2, 1e7), -.7618)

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

"""Offline checks for short-time heat exchange, the selected shot list and reference subtitles."""
import json
import math
import os
import sys
import unittest
from pathlib import Path

from model import CASES, COLD, EVEN, GAIN, HOT, PREHEAT, WARM, Flask, thin

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT / "pipeline").is_dir() else ROOT.parent
sys.path.insert(0, str(SHARED / "pipeline"))
from contract import validate_timing


class ModelTests(unittest.TestCase):
    def test_two_cups_zero_flow_and_reversal(self):
        self.assertEqual(COLD.tea_capacity, 840)
        self.assertEqual(COLD.total, 900)
        self.assertEqual(COLD.tea_capacity / COLD.capacity, 14)
        self.assertEqual([f.common for f in CASES], [67, 69, 70, 71])
        self.assertEqual([f.drop for f in CASES], [3, 1, 0, -1])
        self.assertEqual([f.heat for f in CASES], [2520, 840, 0, -840])
        self.assertEqual(EVEN.at(.3), (70, 70, 0))
        self.assertEqual(HOT.at(.5), (70.5, 78, -420))

    def test_equal_energy_steps_are_not_a_time_model(self):
        for j, expected in enumerate([(70, 25), (69, 39), (68, 53), (67, 67)]):
            a, b, heat = COLD.at(j/3)
            self.assertEqual((a, b), expected)
            self.assertEqual(a-b, 45-15*j)
            self.assertEqual(heat, j*840)
        self.assertEqual(WARM.at(1), (69, 69, 840))

    def test_why_two_degrees(self):
        self.assertEqual(GAIN, 2)
        self.assertEqual(PREHEAT, 1800)
        self.assertEqual(COLD.heat-WARM.heat, 1680)
        self.assertEqual(PREHEAT, GAIN*COLD.total)
        self.assertEqual(PREHEAT-(COLD.heat-WARM.heat), 120)

    def test_energy_conservation_and_bounds(self):
        for m in (40, 100, 200, 500):
            for t in (15, 25, 55, 70, 82.4, 85):
                for c in (.001, 6, 30, 60, 840, 1200):
                    f = Flask(t, mass=m, capacity=c)
                    self.assertAlmostEqual(f.common, (4.2*m*70+c*t)/(4.2*m+c))
                    self.assertLessEqual(abs(f.common-70), abs(t-70))
                    for i in range(11):
                        a, b, q = f.at(i/10)
                        self.assertAlmostEqual((70-a)*4.2*m, q)
                        self.assertAlmostEqual((b-t)*c, q)
                        self.assertAlmostEqual(a-b, (70-t)*(1-i/10))
                    self.assertAlmostEqual(Flask(t+5, tea=75, mass=m, capacity=c).common,
                                           f.common+5)
        self.assertEqual(thin(840), 47.5)
        self.assertEqual(thin(60), 67)
        self.assertEqual(round(thin(6), 2), 69.68)
        self.assertLess(thin(6), thin(.001))
        self.assertAlmostEqual(thin(1e-7), thin(0))
        self.assertEqual(thin(0), 70)

    def test_invalid_values(self):
        for key in ("capacity", "specific_heat", "mass"):
            for value in (0, -1, math.nan, math.inf):
                with self.assertRaises(ValueError):
                    Flask(25, **{key: value})
        for value in (math.nan, math.inf):
            with self.assertRaises(ValueError):
                Flask(value)
            with self.assertRaises(ValueError):
                Flask(25, tea=value)
        for value in (-1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                thin(value)
        for value in (-1, 1.1, math.nan, math.inf):
            with self.assertRaises(ValueError):
                COLD.at(value)


class TimingTests(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((ROOT / "timeline/beats.json").read_text(encoding="utf-8"))
        self.plan = json.loads((ROOT / "studio/production.json").read_text(encoding="utf-8"))
        self.chapters = self.plan["chapters"]
        self.script = [line.split("\t") for line in
                       (ROOT / "studio/script.tsv").read_text(encoding="utf-8").splitlines()]

    def check(self):
        return validate_timing(self.rows, self.script, 30, self.chapters)

    def test_cut(self):
        frames = self.check()
        marks = json.loads((ROOT / "timeline/chapters.json").read_text(encoding="utf-8"))
        proof = json.loads((ROOT / "timeline/revisions.json").read_text(encoding="utf-8"))
        self.assertEqual(round(frames * 1000 / 30), marks["durationMs"])
        self.assertEqual(len(self.script), len(proof["order"]))
        self.assertEqual([str(r["id"]) for r in self.rows], proof["order"])
        self.assertEqual(len(self.chapters), len(marks["chapters"]))
        self.assertEqual(self.plan["slug"], "pcx-005")

    def test_stale_cue(self):
        self.rows[20]["cues"][-1][2] = "只要保温，茶就会越来越热。"
        with self.assertRaisesRegex(ValueError, "beat-21"):
            self.check()

    def test_moved_cut_and_empty_chapters(self):
        self.rows[2]["start"] += 1/30
        with self.assertRaisesRegex(ValueError, "beat-03"):
            self.check()
        self.chapters.clear()
        with self.assertRaisesRegex(ValueError, "章节"):
            self.check()

    def test_all_illustrations_if_cairo_available(self):
        try:
            import cairo
        except ImportError:
            self.skipTest("只在安装 Pycairo 和项目字体时渲染预览")
        original = Path.cwd()
        try:
            os.chdir(ROOT)
            import art
            art.g.W, art.g.H = 320, 180
            for row in self.rows:
                for start, end, _ in row["cues"]:
                    self.assertIsInstance(art.frame(row, (start+end)/2), cairo.ImageSurface)
        finally:
            os.chdir(original)


if __name__ == "__main__":
    unittest.main()

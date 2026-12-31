"""Offline checks for the cooling model, the selected shot list and reference subtitles."""
import json
import math
import os
import sys
import unittest
from pathlib import Path

from model import A, B, EXAMPLE, Cooling, switch

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT / "pipeline").is_dir() else ROOT.parent
sys.path.insert(0, str(SHARED / "pipeline"))
from contract import validate_timing


class ModelTests(unittest.TestCase):
    def test_first_two_points_do_not_choose_a_law(self):
        for m, q, prediction in [(A, .7, 49.4), (B, .6, 41.6)]:
            for f in (m.tea, m.straight):
                self.assertAlmostEqual(f(0), 80)
                self.assertAlmostEqual(f(5), m.first)
            self.assertAlmostEqual(m.prediction, prediction)
            self.assertAlmostEqual(m.tea(10), prediction)
            self.assertAlmostEqual(m.ratio, q)
        self.assertEqual(A.straight(10), 44)
        self.assertEqual(A.straight(20), 8)
        self.assertGreater(A.tea(20), A.room)
        self.assertAlmostEqual(A.tea(1000), A.room)

    def test_room_offset_and_time_units(self):
        shifted = Cooling(293.15, 353.15, 335.15, 300)
        self.assertAlmostEqual(shifted.ratio, A.ratio)
        self.assertAlmostEqual(shifted.rate*60, A.rate)
        self.assertAlmostEqual(shifted.prediction-273.15, A.prediction)
        self.assertAlmostEqual(A.tea(10)-A.room, .6*49)

    def test_local_slope_and_equal_intervals(self):
        half = math.log(2)/A.rate
        self.assertAlmostEqual(A.slope(half), A.slope(0)/2)
        self.assertEqual(round(A.slope(half), 2), -2.14)
        for model in (A, B):
            for i in range(101):
                t = i/10
                a, b = model.tea(t), model.tea(t+5)
                self.assertLess(b, a)
                self.assertAlmostEqual((b-model.room)/(a-model.room), model.ratio)
                self.assertAlmostEqual((model.tea(t+.000001)-a)/.000001, model.slope(t), 5)

    def test_separate_check_never_changes_forecast(self):
        for check, expected in [(EXAMPLE, [6, .6]), (44, [0, -5.4]), (41, [-3, -8.4])]:
            self.assertEqual([round(x, 1) for x in A.residuals(check)], expected)
            self.assertAlmostEqual(A.prediction, 49.4)

    def test_continuous_lid_change(self):
        self.assertAlmostEqual(switch(5), 62)
        self.assertAlmostEqual(switch(10), 45.2)
        self.assertAlmostEqual(switch(10, at=0), B.prediction)
        self.assertAlmostEqual(switch(10, at=10), A.prediction)
        self.assertAlmostEqual(switch(10, at=12), A.prediction)
        for i in range(101):
            at = i/10
            self.assertAlmostEqual(switch(at+.00000001, at=at), A.tea(at), 6)
            expected = 20 + 60*.7**(at/5)*.6**((10-at)/5)
            self.assertAlmostEqual(switch(10, at=at), expected)
        # The right slope changes even though the value at the join does not.
        self.assertAlmostEqual((switch(5+.000001)-62)/.000001, -B.rate*42, 5)
        self.assertNotAlmostEqual(A.slope(5), -B.rate*42)

    def test_invalid_values(self):
        for args in [(20, 80, 80), (20, 80, 20), (20, 10, 12), (18, 70, 40, 0),
                     (math.nan, 80, 62), (20, math.inf, 62), (20, 80, 62, -5)]:
            with self.assertRaises(ValueError):
                Cooling(*args)
        for v in (-1, math.inf, math.nan):
            for f in (A.tea, A.straight, switch):
                with self.assertRaises(ValueError):
                    f(v)
            with self.assertRaises(ValueError):
                switch(10, at=v)
        with self.assertRaises(ValueError):
            A.residuals(math.nan)
        with self.assertRaises(ValueError):
            switch(10, b=Cooling(21, 80, 56))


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
        self.assertEqual(frames, sum(row["frames"] for row in self.rows))
        self.assertEqual(round(frames * 1000 / 30), marks["durationMs"])
        self.assertEqual(len(self.script), len(proof["order"]))
        self.assertEqual([str(r["id"]) for r in self.rows], proof["order"])
        self.assertEqual(len(self.chapters), len(marks["chapters"]))
        self.assertTrue(all(row["cues"] for row in self.rows))
        self.assertEqual(self.plan["slug"], "pcx-004")

    def test_stale_cue(self):
        self.rows[20]["cues"][-1][2] = "五分钟以后，降到五十五度。"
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

"""Offline checks for the syrup model, the selected shot list and reference subtitles."""
import json
import math
import os
import sys
import unittest
from pathlib import Path

from model import ADDED, ADVANTAGE, CAPACITY, C0, CS, FAST, GAP, SLOW, STOP, VOLUME, state

ROOT = Path(__file__).resolve().parents[1]
SHARED = ROOT if (ROOT / "pipeline").is_dir() else ROOT.parent
sys.path.insert(0, str(SHARED / "pipeline"))
from contract import validate_timing


class ModelTests(unittest.TestCase):
    def test_units(self):
        self.assertAlmostEqual((CS-C0)*VOLUME, 2)
        self.assertEqual((SLOW*GAP, FAST*GAP), (4, 8))
        self.assertAlmostEqual(state(SLOW, math.log(2)/SLOW).gap*SLOW, 2)

    def test_readings_in_the_article(self):
        for k, expected in [(SLOW, [7.36, 1.26, .74, 1.74]), (FAST, [2.71, 1.73, .27, 1.27])]:
            self.assertEqual([round(x, 2) for x in state(k, STOP)], expected)
        self.assertAlmostEqual(ADVANTAGE, .46508831586966)
        self.assertEqual(round(ADVANTAGE, 2), .47)

    def test_conservation_and_order_at_every_slider_position(self):
        for j in range(101):
            t = j/100
            minutes = 10*t + 15*max(0, 2*t - 1)**2
            self.assertEqual(minutes, {0: 0, 50: 5, 100: 25}.get(j, minutes))
            slow, fast = (state(k, minutes) for k in (SLOW, FAST))
            self.assertGreaterEqual(fast.dissolved, slow.dissolved)
            for row in (slow, fast):
                self.assertAlmostEqual(row.dissolved+row.room, CAPACITY)
                self.assertAlmostEqual(row.dissolved+row.solid, ADDED)
                self.assertAlmostEqual(row.gap*VOLUME, row.room)
                self.assertAlmostEqual(row.solid-row.room, 1)

    def test_finite_time_is_not_equilibrium(self):
        for k in [SLOW, FAST]:
            self.assertGreater(state(k, 25).room, 0)
            self.assertEqual(state(k, None), (0, 2, 0, 1))
            self.assertEqual(state(k, None, 1), (10, 1, 1, 0))
            self.assertEqual(state(k, None, 0), (20, 0, 2, 0))
            with self.assertRaises(ValueError):
                state(k, 25, added=1)

    def test_invalid_values(self):
        for args in [(0, 1), (-1, 5), (FAST, -1), (SLOW, None, -1),
                     (SLOW, float("nan")), (math.inf, None), (SLOW, None, math.inf)]:
            with self.assertRaises(ValueError):
                state(*args)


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
        self.assertEqual(self.plan["slug"], "pcx-003")

    def test_stale_cue(self):
        self.rows[20]["cues"][-1][2] = "杯底只有零点二七克"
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

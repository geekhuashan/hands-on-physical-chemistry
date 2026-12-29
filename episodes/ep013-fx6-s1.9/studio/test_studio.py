"""Portable timing and physics checks. No credentials, audio or rendering libraries required."""
from math import log
import unittest

import model
import release


def fixture():
    rows = release.read_source()[2]
    pos = 0
    for row in rows:
        row["start"] = pos / release.FPS
        row["frames"] += 6
        pos += row["frames"]
    return rows


class StudioTest(unittest.TestCase):
    def test_nitrogen(self):
        model.verify()
        with self.assertRaises(ValueError):
            model.coexistence(298)

    def test_examples_and_units(self):
        # Raw model pressures use MPa, reduced volumes are in units of b.
        vl, vg, ps = model.coexistence(110)
        b, gas_constant = model.B, model.R
        lhs = ps * 1e6 * (vg-vl) * b
        rhs = gas_constant*110*log((vg-1)/(vl-1)) + model.A/b*(1/vg-1/vl)
        self.assertAlmostEqual(lhs, rhs, places=7)
        case = release.load(release.STUDIO / "practice.json")
        self.assertEqual([case["example"], case["alternate"]], [[50], [25]])
        for x, volume, percent in [(0, 320.53, 0), (.25, 257.03, 6.47),
                                   (.5, 193.53, 17.19), (1, 66.52, 100)]:
            v = x*vl + (1-x)*vg
            p, amount, fraction = model.state(v)
            self.assertAlmostEqual(p, ps)
            self.assertAlmostEqual(amount, x)
            self.assertEqual(round(1e6*b*v, 2), volume)
            self.assertEqual(round(100*fraction, 2), percent)
        self.assertEqual(round(100*vg/(vl+vg), 2), 82.81)

    def test_reference_data_separate_from_model(self):
        # NIST WebBook, N2, Antoine in bar, 63.14–126 K. R32 table in bar absolute.
        p_n2 = 10**(3.7362 - 264.651/(110-6.788)) / 10
        self.assertEqual(round(p_n2, 2), 1.49)
        self.assertEqual(round(model.PSAT, 2), 1.91)
        self.assertEqual(round(27.948/1.01325, 1), 27.6)
        self.assertEqual([round(t-273.15) for t in (126.19, 154.58)], [-147, -119])
        tc, pc = 126.2, 3.398e6
        b = model.R*tc/(8*pc)
        self.assertEqual(round(b*1e5, 2), 3.86)
        self.assertEqual(round(27*pc*b*b, 3), .137)
        self.assertGreater(298, tc)

    def test_script_and_triggers(self):
        plan, script, rows, phrases, tails = release.read_source()
        self.assertEqual([a for a, _ in plan["chapters"]], [1, 4, 10, 12, 14, 17])
        self.assertEqual(sum(r["frames"] for r in rows), 7331)
        for row, (_, text, _) in zip(rows, script, strict=True):
            pieces = phrases[str(row["id"])]
            self.assertEqual("".join(pieces), text)
            self.assertEqual([s.rstrip("，。") for s in pieces], [c[2] for c in row["cues"]])
        for n, hold in [(2, 1.5), (5, .7), (6, 1.2), (11, 1.5)]:
            self.assertGreaterEqual(tails[str(n)] - .55 + .001, hold)

    def test_partial_render_preserves_order(self):
        rows = fixture()
        before = repr(rows)
        self.assertEqual([r["id"] for r in release.choose(rows, [13, 8])], [8, 13])
        self.assertEqual(repr(rows), before)
        for bad in ([], [0], [1, 1], [20]):
            with self.assertRaises(ValueError):
                release.choose(rows, bad)

    def test_retiming(self):
        rows = fixture()
        data = release.check(rows)
        self.assertEqual(data["durationMs"], round((7331 + 19 * 6) / 30 * 1000))
        for ch in data["chapters"]:
            self.assertEqual(ch["startMs"], round(1000 * rows[ch["beat"] - 1]["start"]))

    def test_reject_moved_break_even_if_the_words_match(self):
        rows = fixture()
        one, two = rows[0]["cues"][:2]
        one[2], two[2] = one[2] + two[2][:1], two[2][1:]
        with self.assertRaisesRegex(ValueError, "分句"):
            release.check(rows)

    def test_reject_lost_hold(self):
        rows = fixture()
        rows[1]["cues"][-1][1] = rows[1]["frames"] / 30 - .12
        with self.assertRaisesRegex(ValueError, "停顿"):
            release.check(rows)

    def test_actual_cut_if_present(self):
        beats = release.TIMES / "beats.json"
        chapters = release.TIMES / "chapters.json"
        self.assertEqual(beats.exists(), chapters.exists())
        if beats.is_file():
            self.assertEqual(release.check(release.load(beats)), release.load(chapters))


if __name__ == "__main__":
    unittest.main()

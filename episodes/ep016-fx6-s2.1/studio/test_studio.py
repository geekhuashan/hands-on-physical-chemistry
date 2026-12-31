"""Offline unit checks, including out-of-domain cases and the voice retiming guard."""

from copy import deepcopy
import json
import math
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parent
previous = Path.cwd()
try:
    os.chdir(HERE.parent)
    import cut
    import model as m
    import proof
    import release
    import verify
finally:
    os.chdir(previous)


class Water(unittest.TestCase):
    def test_opening(self):
        self.assertAlmostEqual(m.A, 110 / 3)
        self.assertAlmostEqual(m.B, 85 / 3)
        self.assertAlmostEqual(m.A - m.B, 25 / 3)
        self.assertNotAlmostEqual(round(m.A, 1) - round(m.B, 1), m.A - m.B)
        self.assertEqual([m.fixed_total(x) for x in (0, 1.5, 3)], [20, 32.5, 45])

    def test_levels(self):
        for hot in (1, 2):
            for k in range(1001):
                levels = m.levels(hot, k / 1000)
                self.assertAlmostEqual(sum(levels), hot * 45 + (3 - hot) * 20)
                self.assertTrue(20 <= min(levels) <= max(levels) <= 45)
                self.assertGreaterEqual(levels[0] + 1e-9, levels[2])
        self.assertEqual(m.levels(2, 0.12), (44, 44, 22))
        self.assertEqual(m.levels(1, 0.12), (43, 21, 21))

    def test_article(self):
        self.assertAlmostEqual(m.HEAVY, 35.625)
        self.assertAlmostEqual(m.BOWL / m.CP, 0.20)
        for cold in (0, 1, 1.25, 4 / 3, 5):
            for capacity in (0, 0.836, 4.18):
                for initial in (0, 20, 45, 60):
                    t = m.final(2, cold, basin=capacity, initial=initial)
                    self.assertAlmostEqual(
                        8.36 * (t - 45) + cold * 4.18 * (t - 20) + capacity * (t - initial), 0
                    )
        self.assertAlmostEqual(m.final(2, 1.25), 460 / 13)
        self.assertAlmostEqual(m.required_cold(35) - 1.25, 1 / 12)
        self.assertAlmostEqual(m.final(2, m.required_cold(35)), 35)
        self.assertAlmostEqual(2 * m.CP * (45 - m.A), 209 / 3)

    def test_invalid(self):
        for f, args in [
            (m.final, (0, 0)),
            (m.final, (-1, 2)),
            (m.final, (math.inf, 2)),
            (m.required_cold, (20,)),
            (m.required_cold, (45,)),
            (m.fixed_total, (3.1,)),
            (m.levels, (2, 1.001)),
        ]:
            with self.assertRaises(ValueError):
                f(*args)


class Proof(unittest.TestCase):
    def test_shot_list(self):
        rows = cut.estimated()
        self.assertEqual(len(rows), len(proof.SAMPLE))
        self.assertEqual([i for page in proof.PAGES for i in page], list(range(len(rows))))
        self.assertEqual(len(proof.PAGES), len(proof.TIPS))
        self.assertIn("18a", proof.span(len(proof.PAGES) - 1))
        self.assertEqual(proof.clock(59.9999), "01:00.000")
        self.assertAlmostEqual(rows[8]["start"], sum(r["frames"] for r in rows[:8]) / cut.FPS)
        self.assertEqual(proof.IDS[17:21], ["18", "18a", "19", "20"])
        for row in rows:
            delta = (proof.sample_time(row) - row["start"]) * cut.FPS
            self.assertTrue(0 <= delta < row["frames"])
            self.assertAlmostEqual(delta, round(delta))
        panels = [f"<span>镜{n}</span>" for n in proof.IDS]
        pages = "".join(proof.page_html(j, panels, {}) for j in range(len(proof.PAGES)))
        self.assertNotIn("href", pages)
        for panel in panels:
            self.assertEqual(pages.count(panel), 1)

    def test_private_links_are_optional_and_distinct(self):
        self.assertEqual(proof.get_links(None), {})
        good = {k: "https://example.org/" + k for k in ("film", "pdf", "html")}
        with TemporaryDirectory() as tmp:
            f = Path(tmp) / "links.json"
            f.write_text(json.dumps(good), encoding="utf8")
            self.assertEqual(proof.get_links(f), good)
            for bad in (
                {},
                good | {"extra": "unused"},
                good | {"pdf": good["film"]},
                good | {"pdf": "file:///example.pdf"},
                good | {"html": good["html"] + "?signature=example"},
                good | {"html": 'https://example.org/"'},
            ):
                f.write_text(json.dumps(bad), encoding="utf8")
                with self.assertRaises(ValueError):
                    proof.get_links(f)


class Timeline(unittest.TestCase):
    def test_silent(self):
        rows = cut.estimated()
        chapters = cut.checked(rows)
        self.assertEqual(rows, json.loads(cut.REF.read_text(encoding="utf8")))
        self.assertEqual(chapters, json.loads(cut.CHAPTERS.read_text(encoding="utf8")))
        self.assertEqual([s["heading"] for s in chapters["chapters"]], cut.PLAN["headings"])
        self.assertEqual([r["id"] for r in rows], list(range(1, len(proof.IDS) + 1)))
        self.assertEqual(sum(len(r["cues"]) for r in rows), sum(map(len, release.read_source()[3].values())))
        self.assertLess(rows[0]["cues"][-1][1], 15)
        self.assertLess(rows[1]["start"] + rows[1]["cues"][1][0], 15)
        self.assertAlmostEqual(rows[1]["frames"] / cut.FPS - rows[1]["cues"][-1][1], 1.7)
        for r in rows:
            for a, b, text in r["cues"]:
                self.assertGreaterEqual(b - a, 0.7)
                self.assertLessEqual(len(text), 28)
                self.assertLessEqual(b, r["frames"] / cut.FPS)

    def test_both_cuts(self):
        _, script, silent, phrases, tails = release.read_source()
        rows = release.load(release.TIMES / "beats.json")
        self.assertEqual(release.check(rows), release.load(release.TIMES / "chapters.json"))
        self.assertEqual(round(1000 * sum(r["frames"] for r in rows) / cut.FPS), release.check(rows)["durationMs"])
        self.assertEqual(silent, cut.estimated())
        self.assertEqual(round(1000 * sum(r["frames"] for r in silent) / cut.FPS), cut.checked(silent)["durationMs"])
        self.assertEqual(release.load(release.OVERRIDES)["phrases"], phrases)
        self.assertEqual(release.load(release.OVERRIDES)["tail_seconds"], tails)
        self.assertEqual(["".join(p) for p in phrases.values()], [r[1] for r in script])
        self.assertEqual(len(set(map(str, phrases.values()))), len(rows))
        self.assertLess(rows[1]["start"] + rows[1]["cues"][1][1], 15)
        self.assertAlmostEqual(rows[1]["frames"] / cut.FPS - rows[1]["cues"][-1][1], 1.7)
        self.assertEqual(release.choose(rows, ["19", "10", "18a"]), [rows[9], rows[18], rows[19]])
        for bad in ([], [2, 2], [0], ["18b"], [21]):
            with self.assertRaises(ValueError):
                release.choose(rows, bad)
        broken = deepcopy(rows)
        broken[1]["cues"][-1][1] += 0.2
        with self.assertRaisesRegex(ValueError, "停顿"):
            release.check(broken)
        # Preserve displayed text while attempting to join the first two cues.
        broken = deepcopy(rows)
        first, second = broken[0]["cues"][:2]
        broken[0]["cues"][:2] = [[first[0], second[1], first[2] + second[2]]]
        with self.assertRaisesRegex(ValueError, "分句"):
            release.check(broken)

    def test_subframe_onsets_and_edition_labels(self):
        rows = release.load(release.TIMES / "beats.json")
        for row in rows + cut.estimated():
            for a, b, _ in row["cues"]:
                for t in (a, b):
                    k = verify.first_visible(t)
                    self.assertLess((k - 1) / cut.FPS, t)
                    self.assertGreaterEqual(k / cut.FPS, t)
        pages = [proof.page_html(0, [], {}, voiced=v) for v in (True, False)]
        self.assertIn("配音审听版", pages[0])
        self.assertNotIn("待录", pages[0])
        self.assertNotIn("-rc.", pages[0])
        self.assertIn("无声校读版", pages[1])
        self.assertIn(cut.PLAN["version"] + "-rc.1", pages[1])

    def test_revision(self):
        rows = release.load(release.TIMES / "beats.json")
        lock = release.load(release.TIMES / "revisions.json")
        self.assertEqual(lock["order"], proof.IDS)
        self.assertEqual(lock["version"], cut.PLAN["version"])
        self.assertEqual(len(rows), len(set(proof.IDS)))
        if lock["version"] in ("v2.1.0", "v2.1.1"):
            self.assertEqual([i for i in proof.IDS if lock["shots"][i]["from"]["recording"] == "v2.1.0"], ["10", "18a"])
            self.assertTrue(10 <= rows[18]["frames"] / cut.FPS <= 14)
            self.assertEqual([part[2] for part in rows[9]["cues"][1:3]], ["热的往下走一段", "冷的就往上走两段"])
            self.assertEqual([round(x, 2) for x in m.levels(1, .12)], [43, 21, 21])
            self.assertEqual([round(x, 2) for x in m.levels(2, .12)], [44, 44, 22])

    def test_retiming(self):
        rows = cut.estimated()
        shifted = deepcopy(rows)
        shifted[0]["cues"][0][0] += 0.03
        cut.checked(shifted)
        shifted[0]["cues"][0][-1] += "。"
        with self.assertRaisesRegex(ValueError, "分句"):
            cut.checked(shifted)
        rows[4]["start"] += 1 / cut.FPS
        with self.assertRaisesRegex(ValueError, "起点"):
            cut.checked(rows)


if __name__ == "__main__":
    unittest.main()

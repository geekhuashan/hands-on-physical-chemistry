"""Public regression tests. No recorded voice, keys, fonts or encoder required."""

from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import wave

import revise
from revision import (
    baseline,
    chapters,
    check_sources,
    load,
    load_sources,
    reflow,
    restructure,
    seal,
    stem,
    verify_media,
    write,
    SAMPLES,
)
from shotfinish import compare
from shotvoice import estimate, quiet_gaps


class Fixture(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory()
        self.addCleanup(scratch.cleanup)
        self.ep = ep = Path(scratch.name) / "ep016-fx6-s2.1"
        self.base = base = ep / "renders"
        for d in (ep / "studio/shots", ep / "timeline", base / "voice", base / "master"):
            d.mkdir(parents=True)
        self.plan = dict(episode=ep.name, version="v2.0.0", slug="pcx-037", chapters=[[1, "猜"], [3, "答"]])
        write(ep / "studio/production.json", self.plan)
        self.script = [["1", s, "图"] for s in ("甲。", "乙。", "丙。")]
        (ep / "studio/script.tsv").write_text(
            "".join("\t".join(s) + "\n" for s in self.script), encoding="utf8"
        )
        self.rows = [dict(frames=30, cues=[[0.1, 0.7, s[1][0]]]) for s in self.script]
        reflow(self.rows)
        write(ep / "timeline/beats.json", self.rows)
        write(base / "master/timeline.json", self.rows)
        (ep / "studio/art.py").write_text(
            "def a(): return 1\ndef b(): return 2\ndef c(): return 3\nSHOTS=[a,b,c]\n"
        )
        self.gains = dict.fromkeys(("1", "2", "3"), None)
        with wave.open(str(base / "master/voice.wav"), "wb") as w:
            w.setparams((1, 2, 48000, 0, "NONE", "NONE"))
            for i in self.gains:
                (base / "voice" / (stem(i) + ".wav")).write_bytes(("raw" + i).encode())
                (base / "master" / (stem(i) + ".mp4")).write_bytes(("video" + i).encode())
                w.writeframesraw(int(i).to_bytes(2, "little") * (30 * SAMPLES))
        self.lock = baseline(ep, base)

    def validate(self, actions):
        return check_sources(self.ep, self.lock, self.plan, self.script, self.rows, actions)

    def test_silent_cut_has_no_fictitious_voice_and_detects_changed_segments(self):
        plan = dict(self.plan, version="v2.0.0-rc.9")
        lock = seal(self.ep, plan, self.script, self.rows, self.base, None)
        self.assertTrue(lock["silent"])
        self.assertFalse({"recording", "pcm", "gain"} & lock["shots"]["1"].keys())
        verify_media(self.base, lock, self.rows)
        verify = self.base / "master/02.mp4"
        verify.write_bytes(b"other")
        with self.assertRaisesRegex(ValueError, "镜 2"):
            verify_media(self.base, lock, self.rows)
        updated = seal(self.ep, dict(plan, version="v2.0.0-rc.10"), self.script, self.rows,
                       self.base, None, lock, ("2",))
        same = revise.compare(lock, updated, self.rows, self.rows, {"2": {"picture"}})["identical"]
        self.assertEqual(same, dict(segment=["1", "3"], timing=["1", "2", "3"]))
        with self.assertRaises(ValueError):
            revise.compare(lock, updated, self.rows, self.rows, {})

    def test_cut_order(self):
        order = ["v1.0.0-rc.2", "v1.0.0-rc.10", "v1.0.0", "v1.0.1-rc.1"]
        self.assertEqual(sorted(reversed(order), key=revise.cut_order), order)
        for invalid in ("v1.0.0-rc.0", "v1.0.0-rc.01", "v1.0.0-rc."):
            with self.assertRaises(ValueError):
                revise.cut_order(invalid)

    def test_repair_only_two_short_pauses(self):
        pcm = b"\x10\x27" * 48000
        out = quiet_gaps(pcm, [[0.2, 0.4], [0.8, 0.97]])
        self.assertEqual(len(out), len(pcm))
        self.assertEqual(out[:19200], pcm[:19200])
        self.assertEqual(out[38400:76800], pcm[38400:76800])
        self.assertEqual(out[93120:], pcm[93120:])
        self.assertEqual(int.from_bytes(out[28800:28802], "little"), 100)
        for bad in ([], [[-0.4, 0]], [[0.2, 0.4], [0.39, 0.5]], [[0.8, 1.2]], [[0.4, 0.41]]):
            with self.assertRaises(ValueError):
                quiet_gaps(pcm, bad)

    def test_unnamed_or_wrong_field_must_fail(self):
        self.script[1][1] = "另。"
        with self.assertRaisesRegex(ValueError, "镜 2 spoken"):
            self.validate({"1": {"voice"}})
        with self.assertRaisesRegex(ValueError, "镜 2 spoken"):
            self.validate({"2": {"picture"}})
        self.validate({"2": {"voice"}})
        (self.ep / "studio/shots/03.json").write_text('{"hot": 2}')
        with self.assertRaisesRegex(ValueError, "镜 3 numbers"):
            self.validate({"2": {"voice"}})

    def test_dispatch_local_and_helper_provenance(self):
        f = self.ep / "studio/art.py"
        f.write_text(f.read_text().replace("return 2", "return 7") + "\ndef helper(): return 5\n")
        with self.assertRaisesRegex(ValueError, "镜 2 picture"):
            self.validate({"3": {"picture"}})
        changes, drift = self.validate({"2": {"picture"}})
        self.assertEqual(changes, {"2": ["picture"]})
        self.assertEqual(drift, ["1", "2", "3"])
        self.plan["version"] = "v2.0.1"
        (self.base / "master/02.mp4").write_bytes(b"new")
        new = seal(self.ep, self.plan, self.script, self.rows, self.base, self.gains, self.lock, {"2"})
        diff = compare(self.lock, new, self.rows, self.rows, {"2": {"picture"}})
        self.assertEqual(diff["identical"]["segment"], ["1", "3"])
        self.assertEqual(new["shots"]["3"], self.lock["shots"]["3"])
        self.assertEqual(new["shots"]["2"]["from"]["segment"], "v2.0.1")
        self.assertEqual(new["shots"]["2"]["from"]["recording"], "v2.0.0")
        self.assertEqual(new["shots"]["2"]["from"]["shared"], "v2.0.1")

    def test_caption_never_authorizes_audio(self):
        self.script[1][1] = "移。"
        self.rows[1]["cues"][0][2] = "移"
        self.validate({"2": {"caption"}})
        corrupted = deepcopy(self.lock)
        corrupted["shots"]["2"]["pcm"] = "changed"
        with self.assertRaisesRegex(ValueError, "pcm"):
            compare(self.lock, corrupted, self.rows, self.rows, {"2": {"caption"}})
        corrupted = deepcopy(self.lock)
        corrupted["shots"]["3"]["gain"] = 2
        with self.assertRaisesRegex(ValueError, "gain"):
            compare(self.lock, corrupted, self.rows, self.rows, {"2": {"voice"}})

    def test_moved_chapter_and_delete_preserve_ids(self):
        sample = dict(title="过渡", seconds=5, spoken="问题。", drawing="装置")
        order = restructure(self.plan, self.script, self.rows, ("2", "2a", sample))
        self.rows[2] = estimate(self.script[2], 0.5, False)
        reflow(self.rows)
        self.assertEqual(order, ["1", "2", "2a", "3"])
        self.assertEqual(stem(order[2]), "02a")
        self.assertEqual(stem(order[3]), "03")
        self.assertEqual(
            chapters(self.plan, self.script, self.rows, self.ep)["chapters"][1]["startMs"], 7000
        )
        with self.assertRaisesRegex(ValueError, "占用"):
            restructure(self.plan, self.script, self.rows, ("1", "2a", sample))
        self.assertEqual(restructure(self.plan, self.script, self.rows, remove="2"), ["1", "2a", "3"])
        self.assertEqual(self.plan["chapters"][1][0], 3)
        with self.assertRaisesRegex(ValueError, "章首"):
            restructure(self.plan, self.script, self.rows, remove="3")

    def test_corrupt_original(self):
        (self.base / "voice/03.wav").write_bytes(b"bad")
        with self.assertRaisesRegex(ValueError, "镜 3"):
            verify_media(self.base, self.lock, self.rows)
        with self.assertRaisesRegex(ValueError, "覆盖"):
            baseline(self.ep, self.base)

    def test_path_ids_and_recycling(self):
        for value in ("01", "-2", "../secret", "foo", "3.wav", "1/2", "2a1"):
            with self.assertRaises(ValueError):
                stem(value)
        self.lock["retired"] = ["2a"]
        with self.assertRaisesRegex(ValueError, "停用"):
            revise.selection(revise.parse(["16", "--insert-after", "2", "--id", "2a"]), self.lock)


class Ledger(unittest.TestCase):
    def test_all_committed_shot_locks_match(self):
        for ep in sorted((revise.ROOT / "episodes").glob("ep[0-9][0-9][0-9]-*")):
            suffix = "" if (ep / "timeline/beats.json").is_file() else "-silent"
            with self.subTest(ep=ep.name):
                plan, script, order = load_sources(ep)
                rows = load(ep / f"timeline/beats{suffix}.json")
                lock = load(ep / f"timeline/revisions{suffix}.json")
                self.assertEqual(lock.get("silent", False), bool(suffix))
                self.assertEqual(check_sources(ep, lock, plan, script, rows, {})[0], {})
                self.assertEqual(list(lock["shots"]), order)
                self.assertTrue(set(order).isdisjoint(lock["retired"]))
                chapters(plan, script, rows, ep)


if __name__ == "__main__":
    unittest.main()

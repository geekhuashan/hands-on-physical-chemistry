"""Compare against the actual public cut, plus errors that must not reach the ledger."""
import json
import re
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import series_status as series

sys.path.insert(0, str(series.ROOT / "episodes"))
from pipeline.contract import chapter_map


class LedgerTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(series.DATA.read_text(encoding="utf8"))

    def test_numbering(self):
        series.validate(self.data)
        self.assertIn("EP001 的补充稿", series.query(self.data, "pcx-002"))
        self.assertEqual(series.query(self.data, "2"), series.query(self.data, "pcx-003"))
        self.assertIn("EP015 · §1.11 · pcx-036", series.query(self.data, "ep15"))
        self.assertIn("EP016 · §2.1 · pcx-037", series.query(self.data, "16"))
        with self.assertRaises(ValueError):
            series.query(self.data, "pcx-000")

    def test_released_and_review_editions_stay_separate(self):
        row = self.data["episodes"][0]
        self.assertEqual(row["releasedVersion"], "v1.0.0")
        line = next(s for s in series.markdown(self.data).splitlines() if s.startswith("| EP001 |"))
        self.assertIn("/releases/tag/ep001-v1.0.0)", line)
        self.assertIn("私有审读 " + row["version"], line)
        self.assertNotIn("/releases/tag/ep001-" + row["version"], line)
        for bad in (row["version"], "v1.0.0?x", "unlisted"):
            with self.assertRaises(ValueError):
                series.validate(self.data | {"episodes": [row | {"releasedVersion": bad},
                                                         *self.data["episodes"][1:]]})

    def test_prevent_wrong_links_and_leaks(self):
        row = self.data["episodes"][1]
        for change in (dict(article="pcx-002"), dict(stage="production"), dict(episode="EP003"),
                       dict(private_link="example"), dict(frames=-1), dict(title="https://example.org")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                series.validate(self.data | {"episodes": [self.data["episodes"][0], row | change,
                                                         *self.data["episodes"][2:]]})

    def test_sixth_edition(self):
        self.assertEqual(len(self.data["episodes"]), 149)
        for n, section, slug in ((34, "3.1", "pcx-093"), (66, "5.1", "pcx-264"),
                                 (74, "6.1", "pcx-198"), (90, "8.1", "pcx-357"),
                                 (149, "14.13", "pcx-787")):
            result = series.query(self.data, str(n))
            self.assertEqual(result, series.query(self.data, "§" + section))
            self.assertEqual(result, series.query(self.data, section))
            self.assertEqual(result, series.query(self.data, slug))
        with self.assertRaises(ValueError):
            series.query(self.data, "14.14")

    def test_planning_never_counts_a_cut(self):
        rows = self.data["episodes"]
        plan = {k: rows[-1][k] for k in series.BASE} | {"stage": "planned"}
        data = self.data | {"episodes": rows[:-1] + [plan]}
        series.validate(data)
        self.assertIn("已登记 · —", series.query(data, "149"))
        for extra in ({"frames": 510}, {"version": "v1.0.0"}, {"releasedVersion": "v1.0.0"}):
            with self.assertRaises(ValueError):
                series.validate(data | {"episodes": rows[:-1] + [plan | extra]})

    def test_silent_proof_is_not_a_release(self):
        row = self.data["episodes"][1]
        row.update(stage="silent", version="v2.0.0-rc.1")
        series.validate(self.data)
        self.assertIn("无声校读", series.query(self.data, "EP002"))
        line = next(s for s in series.markdown(self.data).splitlines() if s.startswith("| EP002 "))
        self.assertIn("无声校读 v2.0.0-rc.1", line)
        self.assertNotIn("https://", line)
        for stage, version in (("released", "v2.0.0-rc.1"), ("review", "v2.0.0-rc.1"),
                               ("silent", "v2.0.0"), ("silent", "v2.0.0-rc.0"), ("silent", None)):
            row["stage"] = stage
            if version is None:
                row.pop("version")
            else:
                row["version"] = version
            with self.subTest(stage=stage, version=version), self.assertRaises(ValueError):
                series.validate(self.data)

    def test_reviewed_cuts_and_ledger(self):
        for row in self.data["episodes"]:
            if row["stage"] not in series.UNCUT:
                with self.subTest(episode=row["episode"]):
                    series.check_studio(row, self.data["fps"])

    def test_missing_studio_and_mismatched_counts(self):
        row = self.data["episodes"][4]
        fps = self.data["fps"]
        with TemporaryDirectory() as blank:
            with self.assertRaisesRegex(ValueError, "art.py"):
                series.check_studio(row, fps, Path(blank))
        for field in ("frames", "shots", "captions", "chapters"):
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "与主线不符"):
                series.check_studio(row | {field: row[field] + 1}, fps)
        with self.assertRaisesRegex(ValueError, "版本"):
            series.check_studio(row | {"version": "v999.0.0"}, fps)

    def test_silent_and_voiced_timing_are_distinct(self):
        row = self.data["episodes"][15]
        fps = self.data["fps"]
        ep = series.ROOT / "episodes/ep016-fx6-s2.1"
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            copy = root / "episodes" / ep.name
            for key in ("studio/production.json", "studio/script.tsv", "studio/art.py", "studio/test_studio.py",
                        "timeline/beats-silent.json", "timeline/chapters-silent.json"):
                (copy / key).parent.mkdir(parents=True, exist_ok=True)
                (copy / key).write_bytes((ep / key).read_bytes())
            plan = copy / "studio/production.json"
            data = json.loads(plan.read_text(encoding="utf8"))
            data["version"] = row["version"] + "-rc.1"
            plan.write_text(json.dumps(data), encoding="utf8")
            beats = json.loads((copy / "timeline/beats-silent.json").read_text(encoding="utf8"))
            frames = sum(beat["frames"] for beat in beats)
            self.assertNotEqual(frames, row["frames"])
            silent = row | dict(stage="silent", version=data["version"], frames=frames)
            series.check_studio(silent, fps, root)
            with self.assertRaises(FileNotFoundError):
                series.check_studio(silent | {"stage": "review"}, fps, root)
            script = copy / "studio/script.tsv"
            script.write_text("1\t漏了画面\n", encoding="utf8")
            with self.assertRaisesRegex(ValueError, "画面"):
                series.check_studio(silent, fps, root)

    def test_published_cut(self):
        ep = series.ROOT / "episodes/ep001-fx6-s0.1"
        editorial = series.ROOT / "editorial/physical-chemistry"
        plan = json.loads((ep / "studio/production.json").read_text(encoding="utf8"))
        script = [s.split("\t") for s in (ep / "studio/script.tsv").read_text(encoding="utf8").splitlines()]
        beats = json.loads((ep / "timeline/beats.json").read_text(encoding="utf8"))
        article = (editorial / "articles/pcx-001.mdx").read_text(encoding="utf8")
        headings = re.findall(r"^## (.+)$", article, re.M)
        public = json.loads((editorial / "videos/pcx-001.json").read_text(encoding="utf8"))
        self.assertEqual(chapter_map(plan, headings, beats, script, self.data["fps"]), public)
        row = self.data["episodes"][0]
        self.assertEqual((row["article"], row["title"], row["section"]),
                         (plan["slug"], plan["title"], plan["section"]))
        self.assertEqual((row["frames"], row["shots"], row["captions"], row["chapters"]),
                         (sum(b["frames"] for b in beats), len(beats),
                          sum(len(b["cues"]) for b in beats), len(headings)))
        beats[1]["start"] += 1
        with self.assertRaises(ValueError):
            chapter_map(plan, headings, beats, script, self.data["fps"])


if __name__ == "__main__":
    unittest.main()

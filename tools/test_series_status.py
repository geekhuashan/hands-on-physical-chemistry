"""Compare against the actual public cut, plus errors that must not reach the ledger."""
import json
import re
import sys
import unittest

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

    def test_prevent_wrong_links_and_leaks(self):
        row = self.data["episodes"][1]
        for change in (dict(article="pcx-002"), dict(stage="production"), dict(episode="EP003"),
                       dict(private_link="example"), dict(frames=-1), dict(title="https://example.org")):
            with self.subTest(change=change), self.assertRaises(ValueError):
                series.validate(self.data | {"episodes": [self.data["episodes"][0], row | change,
                                                         *self.data["episodes"][2:]]})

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

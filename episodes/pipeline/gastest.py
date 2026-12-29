"""One common contract for the eleven studios. Also works from an extracted studio ZIP."""
import copy
import json
from pathlib import Path
import re
import unittest

from contract import chapter_map, validate_timing


def studio_suite(folder, model):
    ep = Path(folder)
    shared = ep if (ep/"pipeline").is_dir() else ep.parent

    def data(file):
        return json.loads(file.read_text(encoding="utf8"))

    studio = ep/"studio"
    plan = data(studio/"production.json")
    settings = data(studio/"overrides.json")
    lab = data(studio/"practice.json")
    script = [s.split("\t") for s in (studio/"script.tsv").read_text(encoding="utf8").splitlines()]
    rows = data(ep/"timeline/beats.json")
    style = data(shared/"style.json")
    fps = style["video"]["fps"]
    lead = style["narration"]["lead_seconds"]

    class Studio(unittest.TestCase):
        def test_values_and_limits(self):
            model.verify()

        def test_invalid_condition(self):
            with self.assertRaises(ValueError):
                model.invalid()

        def test_script(self):
            n = int(plan["episode"][2:5])
            self.assertRegex(plan["version"],r"^v\d+\.\d+\.\d+$")
            self.assertEqual(plan["episode"],f"ep{n:03}-fx6-s1.{n-4}")
            self.assertEqual(plan["section"],f"1.{n-4}")
            self.assertEqual(len(plan["shots"]),len(rows))
            self.assertEqual(len(script),len(rows))
            self.assertEqual(len(plan["headings"]),len(plan["chapters"]))
            self.assertEqual(len(plan["cover"]),3)
            self.assertEqual(list(settings["phrases"]),list(map(str,range(1,len(rows)+1))))
            self.assertTrue(re.fullmatch(r"[a-f0-9]{64}",settings["reference_list_sha256"]))
            for j,(duration,text,direction) in enumerate(script,1):
                self.assertTrue(duration.isnumeric() and int(duration)>0 and direction.strip())
                self.assertNotRegex(text,r"[A-Za-z\d]")
                parts = settings["phrases"][str(j)]
                self.assertEqual("".join(parts),text)
                self.assertTrue(all(1<=len(s)<=26 for s in parts))
                self.assertEqual(len(plan["shots"][j-1]),3)
                self.assertTrue(all(v.strip() for v in plan["shots"][j-1]))

        def test_timing_and_overrides(self):
            chapters=plan["chapters"]
            count=validate_timing(rows,script,fps,chapters)
            self.assertEqual(fps,30)
            self.assertEqual(sum(r["frames"] for r in rows),count)
            for r in rows:
                key=str(r["id"])
                parts=settings["phrases"][key]
                self.assertEqual([s.rstrip("，。") for s in parts],[v[2] for v in r["cues"]])
                self.assertAlmostEqual(r["cues"][0][0],lead if r["id"]>1 else
                                       style["narration"]["opening_lead_seconds"],places=6)
                for (a,b,line),cut in zip(r["cues"][1:],settings["cuts_seconds"][key],strict=True):
                    self.assertAlmostEqual(a,cut,places=5)
                    self.assertGreater(b-a,.4)
                self.assertGreaterEqual(settings["tail_seconds"][key],.45)
                self.assertTrue(.8<=settings["tempo"].get(key,1)<=1.15)
            mapping=chapter_map(plan,plan["headings"],rows,script,fps)
            self.assertEqual(mapping,data(ep/"timeline/chapters.json"))

        def test_breakage_is_detected(self):
            for error in ("clock","caption","overlap"):
                bad=copy.deepcopy(rows)
                if error=="clock":
                    bad[1]["start"]+=1/fps
                elif error=="caption":
                    bad[0]["cues"][0][2]="错误示例"
                else:
                    bad[0]["cues"][1][0]=bad[0]["cues"][0][1]-.02
                with self.assertRaises(ValueError):
                    validate_timing(bad,script,fps,plan["chapters"])

        def test_practice(self):
            self.assertEqual(len(lab["prompts"]),3)
            self.assertEqual(len(lab["solutions"]),3)
            self.assertTrue(1<=lab["focus"]<=len(rows))
            self.assertNotEqual(lab["example"],lab["alternate"])
            for values in (lab["example"],lab["alternate"]):
                self.assertEqual(len(values),len(lab["fields"]))
                for v,desc in zip(values,lab["fields"]):
                    self.assertTrue(desc["min"]<=v<=desc["max"])

    return Studio

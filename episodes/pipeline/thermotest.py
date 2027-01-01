"""Contract for new lessons. Keep original drawing slots independent of display order."""
import ast
import json
import re
import unittest
from pathlib import Path

from contract import chapter_map, validate_timing
from revision import DrawSources, check_sources, load_sources, parts, cut_order


def studio_suite(folder, model):
    root = Path(folder)
    studio = root / "studio"
    plan, script, order = load_sources(root)
    timeline = root / "timeline"
    suffix = "" if (timeline / "revisions.json").exists() else "-silent"
    rows = json.loads((timeline / f"beats{suffix}.json").read_text(encoding="utf-8"))
    proof = json.loads((timeline / f"revisions{suffix}.json").read_text(encoding="utf-8"))
    practice = json.loads((studio / "practice.json").read_text(encoding="utf-8"))

    class Studio(unittest.TestCase):
        def test_examples_and_domain(self):
            model.verify()
            with self.assertRaises(ValueError):
                model.invalid()

        def test_bookkeeping(self):
            self.assertEqual(plan["episode"], root.name)
            self.assertEqual(root.name.split("-s")[-1], plan["section"])
            self.assertRegex(plan["slug"], r"^pcx-\d{3}$")
            self.assertEqual(len(plan["cover"]), 3)
            self.assertEqual(len(plan["headings"]), len(plan["chapters"]))
            self.assertEqual(len(set(plan["headings"])), len(plan["headings"]))
            self.assertEqual(len(plan["shots"]), len(order))
            self.assertEqual(cut_order(plan["version"]), cut_order(proof["version"]))
            self.assertEqual(bool(suffix), proof.get("silent", False))
            self.assertEqual(order, proof["order"])
            self.assertEqual(set(order), set(proof["shots"]))
            self.assertEqual(len(rows), len(script))
            for row, (seconds, text, action) in zip(rows, script, strict=True):
                self.assertTrue(seconds.isdecimal() and int(seconds) > 0 and action.strip())
                self.assertNotRegex(text, r"[0-9A-Za-z]")
                self.assertEqual("".join(parts(text, row["cues"])), text)
                for a, b, cue in row["cues"]:
                    self.assertGreater(b-a, .4)
                    self.assertTrue(0 < len(cue) <= 26)

        def test_speech_rate(self):
            # The author speaks about 3.8 characters a second. Faster scripts overrun once voiced.
            for name, (seconds, text, _) in zip(order, script, strict=True):
                self.assertLessEqual(len(re.findall(r"\w", text)) / int(seconds), 5, f"镜 {name} 念不完")

        def test_time_and_chapters(self):
            frames = validate_timing(rows, script, 30, plan["chapters"])
            self.assertEqual(frames, sum(r["frames"] for r in rows))
            chapters = json.loads((timeline / f"chapters{suffix}.json").read_text(encoding="utf-8"))
            self.assertEqual(chapters, chapter_map(plan, plan["headings"], rows, script, 30))
            self.assertEqual(chapters["durationMs"], round(1000 * frames / 30))

        def test_illustrations(self):
            drawing = DrawSources(root)
            tree = ast.parse((studio / "art.py").read_text(encoding="utf-8"))
            functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
            for identifier in order:
                if identifier.isdigit():
                    self.assertIn(drawing.names[identifier], functions)
            self.assertEqual(len(drawing.names), len(set(drawing.names.values())))
            changes, _ = check_sources(root, proof, plan, script, rows, {})
            self.assertFalse(changes)
            altered = [line.copy() for line in script]
            altered[-1][2] += "移开读数"
            with self.assertRaises(ValueError):
                check_sources(root, proof, plan, altered, rows, {})

        def test_practice(self):
            self.assertEqual(len(practice["prompts"]), 3)
            self.assertEqual(len(practice["solutions"]), 3)
            self.assertIn(str(practice["focus"]), order)
            self.assertNotEqual(practice["example"], practice["alternate"])
            for key in ("example", "alternate"):
                for val, field in zip(practice[key], practice["fields"], strict=True):
                    self.assertTrue(field["min"] <= val <= field["max"])

    return Studio

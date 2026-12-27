"""Offline checks. These need neither recordings, Google credentials nor the SDK."""

import base64
import hashlib
import importlib.util
import io
import json
import re
import os
import unittest
import wave
from contextlib import redirect_stdout
from types import SimpleNamespace
from unittest.mock import Mock, patch

import gemini_tts
from settings import CHAPTERS, COUNT, FPS, REFERENCE, ROOT, STYLE, read_script
from timeline import captions, load, stamp, validate


class TimelineTests(unittest.TestCase):
    def setUp(self):
        self.rows = load(REFERENCE)

    def test_first_cut(self):
        self.assertEqual((COUNT, FPS, validate(self.rows)), (39, 30, 13968))
        self.assertEqual(len(CHAPTERS), 9)
        self.assertEqual(sum(len(r["cues"]) for r in self.rows), 163)
        self.assertTrue(
            all(
                len(x) == 6 and int(x, 16) >= 0
                for c in STYLE["palette"].values()
                for x in (c if isinstance(c, list) else [c])
            )
        )

    def test_published_chapters_and_interactions(self):
        directory = ROOT.parents[1] / "editorial" / "physical-chemistry"
        if not directory.exists():
            self.skipTest("The stand-alone studio archive has no editorial tree")
        lesson = json.loads((directory / "videos/pcx-001.json").read_text(encoding="utf-8"))
        article = (directory / "articles/pcx-001.mdx").read_text(encoding="utf-8")
        board = (directory / "storyboards/pcx-001.md").read_text(encoding="utf-8")
        self.assertEqual(lesson["episode"], ROOT.name)
        self.assertEqual(lesson["slug"], "pcx-001")
        self.assertEqual(lesson["durationMs"], round(1000 * validate(self.rows) / FPS))
        headings = re.findall(r"^## (.+)$", article, flags=re.M)
        self.assertEqual(headings, re.findall(r"^\*\*正文\*\*　(.+)$", board, flags=re.M))
        self.assertEqual(len(headings), len(CHAPTERS))
        self.assertEqual(len(lesson["chapters"]), len(CHAPTERS))
        for j, ((beat, title), section) in enumerate(zip(CHAPTERS, lesson["chapters"])):
            seconds = self.rows[beat - 1]["start"]
            self.assertEqual(section, dict(beat=beat, title=title, heading=headings[j],
                                           startMs=round(1000 * seconds)))
            last = CHAPTERS[j + 1][0] - 1 if j + 1 < len(CHAPTERS) else COUNT
            self.assertIn(f"## {stamp(seconds)[3:]}　{title}　beat-{beat:02}–{last:02}", board)
        scenes = re.findall(r'<(?:Experiment|StepFigure) name="([^"]+)" revision="([a-f0-9]+)"', article)
        self.assertEqual(len(scenes), 4)
        for name, revision in scenes:
            text = (directory / f"scenes/{name}.txt").read_text(encoding="utf-8")
            self.assertEqual(hashlib.sha256(text.encode()).hexdigest()[:16], revision)

    def test_article_numbers_by_chapter(self):
        source = ROOT.parents[1] / "editorial/physical-chemistry/articles/pcx-001.mdx"
        if not source.exists():
            self.skipTest("The stand-alone studio archive has no editorial tree")
        sections = re.split(r"^## .+\n", source.read_text(encoding="utf-8"), flags=re.M)[1:]
        self.assertIn("敞口", sections[0])  # beat 04, before the history of combustion
        syringe = sections[3]
        self.assertIn("20 mL 压到 10 mL", syringe)
        self.assertIn("100 kPa 升到约 200 kPa", syringe)
        self.assertIn(r"p_1V_1=p_2V_2=2.0\ \mathrm{J}", syringe)
        self.assertIn("1927 年", syringe)
        self.assertIn("1887 年", sections[4])  # the film then rewinds to the journal

        # Reconstruct the article's mass table from one mmol of C25H52.
        mass, pressure = sections[7:9]
        carbon, hydrogen = 25, 52
        water = hydrogen // 2
        oxygen = carbon + water // 2
        amounts = [1, oxygen, carbon, water]
        weights = [12 * carbon + hydrogen, 32, 44, 18]
        grams = [a * w / 1000 for a, w in zip(amounts, weights)]
        rows = re.findall(r"\| ([0-9.]+) mmol \| ([0-9.]+) g \|", mass)
        self.assertEqual([(float(a), float(g)) for a, g in rows], list(zip(amounts, grams)))
        self.assertAlmostEqual(sum(grams[:2]), sum(grams[2:]))
        self.assertIn(f"{sum(grams[:2]):.3f} 克是参与反应的质量", mass)
        self.assertIn(r"\Delta m=0", mass)

        # Equal saturated water vapour at the two endpoints cancels in the gas balance.
        self.assertIn("10.0 L", mass)
        self.assertIn("298 K，水蒸气都达到饱和", pressure)
        change = carbon - oxygen
        self.assertIn(f"={change:.1f}" + r"\ \mathrm{mmol}", pressure)
        dp = change / 1000 * 8.314 * 298 / 10.0
        self.assertIn(r"\approx" + f"{dp:.2f}" + r"\ \mathrm{kPa}", pressure)

    def test_caption_formats(self):
        srt = captions(self.rows, "srt")
        vtt = captions(self.rows, "vtt")
        self.assertEqual(vtt, "WEBVTT\n\n" + srt.replace(",", "."))
        self.assertIn("00:00:00,380 --> 00:00:02,600", srt)
        self.assertEqual(stamp(59.9998), "00:01:00.000")

    def test_rejects_missing_or_overlapping_shots(self):
        with self.assertRaises(ValueError):
            validate(self.rows[1:])
        self.rows[1]["start"] -= 1 / FPS
        with self.assertRaises(ValueError):
            validate(self.rows)

    def test_rejects_stale_caption(self):
        self.rows[-1]["cues"][0][2] = "旧文案"
        with self.assertRaises(ValueError):
            validate(self.rows)

    def test_rejects_overlap(self):
        self.rows[0]["cues"][1][0] = 1
        with self.assertRaises(ValueError):
            validate(self.rows)


@unittest.skipUnless(
    importlib.util.find_spec("cairo"), "Pycairo is optional for timeline checks"
)
class TypographyTests(unittest.TestCase):
    def test_mixed_chemical_and_math_labels(self):
        import art

        for label in (
            "消耗 O₂",
            "生成 CO₂",
            "气相   ·   忽略 CO₂ 溶解和凝聚相体积变化",
            "pV = ⅓ Nm⟨v²⟩",
        ):
            with self.subTest(label=label):
                runs = art.font_runs(label, art.fonts["body"], 0)
                self.assertEqual("".join(t for t, _ in runs), label)
                for text, family in runs:
                    glyphs = art.scaled_font(family, 0).text_to_glyphs(
                        0, 0, text, False
                    )
                    self.assertTrue(all(g.index for g in glyphs))
                if "CO₂" in label:
                    self.assertTrue(any("CO₂" in t for t, _ in runs))

    def test_missing_character_is_reported(self):
        import art

        with self.assertRaises(ValueError):
            art.font_runs(chr(0x10FFFF), art.fonts["body"], 0)


class SynthesisTests(unittest.TestCase):
    def test_offline_without_opt_in(self):
        with (
            patch.dict(os.environ, {}, clear=True),
            patch("sys.argv", ["gemini_tts.py"]),
            redirect_stdout(io.StringIO()),
        ):
            self.assertEqual(gemini_tts.main(), 2)
        with (
            patch.dict(
                os.environ,
                {"GEMINI_API_KEY": "placeholder", "GEMINI_VOICE_NAME": "example"},
                clear=True,
            ),
            patch("sys.argv", ["gemini_tts.py"]),
            redirect_stdout(io.StringIO()) as output,
        ):
            self.assertEqual(gemini_tts.main(), 0)
            self.assertNotIn("placeholder", output.getvalue())
            self.assertNotIn("example", output.getvalue())

    def test_paginated_lookup(self):
        client = Mock()
        client.voices.list.side_effect = [
            SimpleNamespace(voices=[], next_page_token="next"),
            SimpleNamespace(
                voices=[SimpleNamespace(display_name="example", id="selected")]
            ),
        ]
        with patch.dict(os.environ, {"GEMINI_VOICE_NAME": "example"}, clear=True):
            self.assertEqual(gemini_tts.resolve(client), "selected")
        client.voices.list.assert_called_with(type_=["replicated"], page_token="next")

    def test_audio_and_request(self):
        client = Mock()
        raw = bytes(24000)
        audio = SimpleNamespace(
            data=base64.b64encode(raw).decode(),
            mime_type="audio/pcm",
            sample_rate=24000,
            channels=1,
        )
        client.interactions.create.return_value = SimpleNamespace(output_audio=audio)
        text = read_script()[0][1]
        data = gemini_tts.synth(client, "selected", text)
        request = client.interactions.create.call_args.kwargs
        self.assertEqual(request["input"], text)
        self.assertFalse(request["store"])
        self.assertEqual(
            request["generation_config"], {"speech_config": [{"voice": "selected"}]}
        )
        with wave.open(io.BytesIO(data)) as w:
            self.assertEqual(w.getframerate(), 24000)
            self.assertEqual(w.getnframes(), 12000)


if __name__ == "__main__":
    unittest.main()

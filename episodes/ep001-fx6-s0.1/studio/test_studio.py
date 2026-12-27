"""Offline checks. These need neither recordings, Google credentials nor the SDK."""

import base64
import io
import os
import unittest
import wave
from contextlib import redirect_stdout
from types import SimpleNamespace
from unittest.mock import Mock, patch

import gemini_tts
from settings import CHAPTERS, COUNT, FPS, REFERENCE, STYLE, read_script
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

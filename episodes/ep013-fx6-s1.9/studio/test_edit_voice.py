"""Exercise private editing with generated sample buffers only. No voice or credentials needed."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
import wave

import numpy as np

import edit_voice as edit


class EditTest(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        mock = patch.object(edit, "RAW", Path(self.folder.name))
        mock.start()
        self.addCleanup(mock.stop)
        self.script = [("1", "甲，乙。", "两段")]
        self.parts = {"1": ["甲，", "乙。"]}
        self.spec = {"take": 3, "parts": []}
        text = sha256("甲，乙。".encode()).hexdigest()
        for j in (1, 2):
            path = edit.RAW/f"01-01-{text[:12]}-t{j:02}.wav"
            samples = np.full(16000, j*200, dtype="<i2")
            with wave.open(str(path), "wb") as w:
                w.setparams((1, 2, 16000, 0, "NONE", "NONE"))
                w.writeframes(samples.tobytes())
            code = sha256(path.read_bytes()).hexdigest()
            meta = dict(episode=edit.release.EP.name, scripts={"1": text},
                        take=j, file_sha256=code, model="fixture")
            path.with_suffix(".json").write_text(json.dumps(meta), encoding="utf8")
            self.spec["parts"].append(dict(name=path.name, samples=[500, 8500],
                                          captions=[j, j], sha256=code))

    def build(self):
        return edit.compose("1", self.spec, self.script, self.parts)

    def test_join_preserves_lengths_and_sources(self):
        _, payload, meta = self.build()
        with wave.open(BytesIO(payload)) as w:
            self.assertEqual(w.getnframes(), 16000)
            x = np.frombuffer(w.readframes(16000), dtype="<i2")
        self.assertEqual(x[[0, 300, 7999, 8000, 8800, -1]].tolist(), [0, 200, 0, 0, 400, 0])
        self.assertEqual(meta["edit"], self.spec)
        self.assertEqual(meta["file_sha256"], sha256(payload).hexdigest())

    def test_wrong_file_and_omitted_cue(self):
        second = self.spec["parts"].pop()
        with self.assertRaisesRegex(ValueError, "未覆盖"):
            self.build()
        self.spec["parts"].append(second)
        second["sha256"] = "0"*64
        with self.assertRaisesRegex(ValueError, "原始录音"):
            self.build()

    def test_duplicate_cue(self):
        self.spec["parts"][1]["captions"] = [1, 2]
        with self.assertRaisesRegex(ValueError, "重叠"):
            self.build()

    def test_only_attenuate_inside_range(self):
        samples = np.ones(200)
        edit.attenuate(samples, 20, 180, -10, 10)
        self.assertTrue((samples[:21] == 1).all() and (samples[179:] == 1).all())
        self.assertAlmostEqual(samples[100], 10**-.5)
        with self.assertRaises(ValueError):
            edit.attenuate(samples, -1, 100, -6, 10)


if __name__ == "__main__":
    unittest.main()

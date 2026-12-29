"""Tests with synthetic signals only. No credentials, real recordings or model files."""
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import numpy as np
import gas_listen as listen


def segment():
    return [dict(id=1, start=0, frames=60, cues=[[.2, 1, "两千克"], [1, 1.85, "三十度"]])]


class IsolatedCues(unittest.TestCase):
    def test_number_sign_and_homophone(self):
        r = listen.compare("负八百零二千焦", ["八百零二千焦", "八百零二千焦"])
        self.assertIn("数值", r["flags"])
        self.assertEqual(r["shared"], [0])
        self.assertEqual(listen.compare("反应焓", ["反应含", "反应焓"])["flags"], [])
        self.assertEqual(listen.compare("二十度", ["二十度", "三十度"])["flags"], [])
        self.assertIn("单位或术语", listen.compare("六秒", ["六克", "六克"])["flags"])

    def test_intervals(self):
        script = {1: "两千克，三十度。"}
        grid = list(listen.windows(segment(), script, 96000))
        self.assertEqual([x[2:4] for x in grid], [(3200, 16000), (16000, 29600)])
        for bad in [
            dict(start=.5), dict(id=2), dict(frames=59),
            dict(cues=[[0, 1.1, "两千克"], [1, 1.7, "三十度"]]),
            dict(cues=[[.2, 1, "两千克"], [1, 1.7, "三十五度"]]),
            dict(cues=[[.2, 1, "两千克"], [1, 2.1, "三十度"]]),
        ]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                list(listen.windows([segment()[0] | bad], script, 96000))

    def test_silence(self):
        for n in (0, 2, 20000):
            with self.assertRaises(ValueError):
                listen.signal(np.zeros(n))

    def test_unchanged_source_and_closed_edges(self):
        with tempfile.TemporaryDirectory() as name:
            ep = Path(name)
            master = ep/"renders/master"
            master.mkdir(parents=True)
            (ep/"studio").mkdir()
            (ep/"studio/script.tsv").write_text("02\t两千克，三十度。\t图\n", encoding="utf8")
            listen.align.save_json(master/"timeline.json", segment())
            x = np.sin(2*np.pi*np.arange(96000)/120)*.2
            wav = listen.align.wave_bytes(x, 48000)
            (master/"voice.wav").write_bytes(wav)
            recognized = []

            def mock(samples, rate, cache, model, **kwargs):
                self.assertEqual(rate, 16000)
                length = len(samples)-8000
                self.assertIn(length, [12800, 13600])
                self.assertFalse(samples[:4000].any())
                self.assertFalse(samples[-4000:].any())
                recognized.append((length, kwargs["kind"]))
                text = "两千克" if length==12800 else "三十度"
                return dict(text=text, tokens=list(text), times=[])

            with patch.object(listen.align, "recognize", mock):
                report = listen.check(ep, [("sense", None, "a"), ("para", None, "b")])
            self.assertEqual(len(recognized), 4)
            self.assertEqual(report["voice"], sha256(wav).hexdigest())
            self.assertEqual((master/"voice.wav").read_bytes(), wav)
            self.assertEqual(report, json.loads((ep/"renders/editing/cue-checks/inspection.json").read_text()))
            self.assertEqual([x["flags"] for x in report["cues"]], [[], []])


if __name__ == "__main__":
    unittest.main()

"""Offline pickup and sample-boundary tests. Uses synthetic noise only, never a speech service."""
import hashlib
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import numpy as np

import gas_align as cut
import gas_record as recorder


class AudioEditor(unittest.TestCase):
    def setUp(self):
        tmp=TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root=Path(tmp.name)
        self.ep=root/"episodes"/"ep005-fx6-s1.1"
        (self.ep/"studio").mkdir(parents=True)
        self.out=self.ep/"renders"
        self.script=self.ep/"studio/script.tsv"
        self.texts={1:"看看篮球。",2:"量量气压。",3:"写下结果。"}
        cut.save_json(self.ep/"studio/production.json",{"episode":self.ep.name,"slug":"pcx-006","chapters":[[1,"练习"]]})
        self.write_texts()
        self.rate=24000
        rnd=np.random.default_rng(412)
        chunks=rnd.normal(0,.1,(3,self.rate)).astype("float32")
        chunks[:,:2100]=0
        chunks[:,-5300:]=0
        self.wave=chunks.ravel()
        self.anchors={"tokens":list("看看篮球量量气压写下结果"),
                      "times":[j+dt for j in range(3) for dt in (.1,.26,.44,.62)]}
        scope=patch.object(recorder,"ROOT",root)
        scope.start()
        self.addCleanup(scope.stop)

    def write_texts(self):
        self.script.write_text("".join(f"1\t{v}\t示意\n" for v in self.texts.values()),encoding="utf8")

    def record(self,expected,signal=None,**opts):
        jobs=list(recorder.requests(5,**opts))
        self.assertEqual([j[1] for j in jobs],expected)
        data=cut.wave_bytes(self.wave if signal is None else signal,self.rate)
        sent=[]
        def fake(client,voice,text):
            sent.append(text)
            return data
        recorder.record(None,None,fake,jobs)
        self.assertEqual(sent,["\n\n".join(self.texts[j] for j in group) for group in expected])
        return jobs[0][3]

    def candidates(self,anchor=False):
        with patch.object(cut,"recognize",return_value=self.anchors) as local:
            files=cut.sources(self.ep,self.texts,None,None,1)
            self.assertEqual(local.call_count,int(anchor))
        return files

    def original(self):
        src=self.record([[1,2,3]])
        first=cut.write_shots(self.ep,self.candidates(True))
        self.assertEqual(list(recorder.requests(5)),[])
        audio=np.concatenate([cut.load_wav(self.out/f"voice/{j:02}.wav")[0] for j in self.texts])
        np.testing.assert_array_equal(audio,cut.load_wav(src)[0])
        self.assertTrue(all(not item["flags"] for item in first.values()))
        # Recognition logs are not present in the delivered archive.
        (self.out/"editing"/(src.stem+".json")).unlink()
        return first

    def test_one_word_changed_in_a_group(self):
        before=self.original()
        self.texts[2]="再看气压。"
        self.write_texts()
        saved=self.candidates()
        self.assertFalse(saved[2])
        self.record([[2]],signal=self.wave[self.rate:2*self.rate]*.75,take=2)
        picks=self.candidates()
        with self.assertRaises(ValueError):
            cut.write_shots(self.ep,picks)
        chosen=cut.write_shots(self.ep,picks,update=True)
        self.assertEqual([j for j in chosen if chosen[j]!=before[j]],["2"])
        self.assertEqual(chosen["2"]["take"],2)
        backup=list((self.out/"previous").glob("02-*.wav"))
        self.assertEqual(len(backup),1)
        self.assertEqual(hashlib.sha256(backup[0].read_bytes()).hexdigest(),before["2"]["sha256"])
        self.assertEqual(list(recorder.requests(5)),[])
        self.assertEqual(cut.write_shots(self.ep,self.candidates()),chosen)

    def test_same_words_new_take_and_manual_cuts(self):
        before=self.original()
        cut.save_json(self.out/"editing/selection.json",{"1":{"stop":before["1"]["stop"]-24}})
        edit=cut.write_shots(self.ep,self.candidates(),update=True)
        self.assertEqual(edit["1"]["stop"],before["1"]["stop"]-24)
        (self.out/"editing/selection.json").unlink()
        self.assertEqual(cut.write_shots(self.ep,self.candidates()),edit)
        self.record([[3]],signal=self.wave[self.rate:2*self.rate],shots=[3],take=2)
        result=cut.write_shots(self.ep,self.candidates(),update=True)
        self.assertEqual([j for j in edit if edit[j]!=result[j]],["3"])
        self.assertEqual(cut.write_shots(self.ep,self.candidates()),result)
        cut.save_json(self.out/"editing/selection.json",{"3":{"path":"missing.wav"}})
        with self.assertRaises(ValueError):
            cut.write_shots(self.ep,self.candidates(),update=True)

    def test_only_requested_nonadjacent_shots(self):
        first=self.original()
        opts=dict(shots=[3,1],take=2,batch_pickups=True)
        self.assertEqual([j[1] for j in recorder.requests(5,shots=[1,3],take=2)],[[1],[3]])
        for kw in ({"shots":[1,3]},{"take":2}):
            with self.assertRaises(ValueError):
                list(recorder.requests(5,batch_pickups=True,**kw))
        new=np.concatenate([self.wave[:self.rate],self.wave[-self.rate:]])*.7
        pickup=self.record([[1,3]],signal=new,**opts)
        self.assertEqual(list(cut.read_json(pickup.with_suffix(".json"))["scripts"]),["1","3"])
        anchors={"tokens":list("看看篮球写下结果"),"times":self.anchors["times"][:8]}
        with patch.object(cut,"recognize",return_value=anchors):
            chosen=cut.write_shots(self.ep,cut.sources(self.ep,self.texts,None,None,1),update=True)
            self.assertEqual(chosen["2"],first["2"])
            self.assertEqual([i for i in chosen if chosen[i]["take"]==2],["1","3"])
        # Explicitly select one earlier take even when all of its neighbours have been
        # approved. An older source may require reconstructing its own split report.
        cut.save_json(self.out/"editing/selection.json",{"1":{"path":first["1"]["path"]}})
        reverted=cut.write_shots(self.ep,self.candidates(True),update=True)
        self.assertEqual(reverted["1"],first["1"])
        self.assertEqual(reverted["2"],first["2"])
        self.assertEqual(reverted["3"],chosen["3"])

    def test_corrupted_recording_rejected(self):
        path=self.record([[1,2,3]])
        path.write_bytes(path.read_bytes()[:-2])
        for config in ({},{"shots":[1,2,3]}):
            with self.assertRaises(ValueError):
                list(recorder.requests(5,**config))
        with self.assertRaises(ValueError):
            self.candidates()

    def test_old_line_without_saved_range(self):
        self.record([[1,2,3]])
        self.texts[2]="换个读数。"
        self.write_texts()
        self.assertEqual([j[1] for j in recorder.requests(5)],[[1,2,3]])
        self.assertFalse(any(self.candidates().values()))

    def test_damage_to_saved_range_rejected(self):
        before=self.original()
        before["3"]["stop"]+=1
        cut.save_json(self.out/"editing/selected.json",before)
        with self.assertRaises(ValueError):
            self.candidates()

    def test_anchors_silence_and_digits(self):
        with self.assertRaises(ValueError):
            cut.align(np.zeros_like(self.wave),self.rate,list(self.texts.values()),self.anchors)
        with self.assertRaises(ValueError):
            cut.align(self.wave,self.rate,list(self.texts.values()),dict(tokens=[],times=[]))
        chars,marks=cut.characters({"tokens":["三","05","毫升"],"times":[0,.2,.6]})
        self.assertEqual(chars,"三零五毫升")
        self.assertEqual(len(marks),len(chars))
        _,issues,score=cut.match("一百二十千帕","一百三十千帕")
        self.assertLess(score,1)
        self.assertEqual(issues,[[2,"二","三",False]])


if __name__=="__main__":
    unittest.main()

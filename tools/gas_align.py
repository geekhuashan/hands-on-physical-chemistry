"""Local-only Mandarin alignment for one episode, then per-shot and per-cue checks.

Inputs are the original WAVs in renders/recordings and renders/synthesized. Never import cloud
clients. All recognizer caches and diagnostic records stay in renders/. The final build path
uses the approved WAVs and the explicit cuts in overrides.json; no ASR model is needed for it.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import re
import sys
import wave

import numpy as np
from pypinyin import lazy_pinyin

from gas_record import MODEL, episode, read as read_script, sha


def read_json(path):
    return json.loads(path.read_text(encoding="utf8"))


def save_json(path, value):
    path.parent.mkdir(exist_ok=True, parents=True)
    tmp = path.with_suffix(".partial")
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    tmp.replace(path)


def load_wav(path):
    with wave.open(str(path)) as w:
        assert w.getnchannels()==1 and w.getsampwidth()==2
        data = np.frombuffer(w.readframes(w.getnframes()),"<i2")
        assert w.getnframes()==len(data)
        return data.astype("float32")/32768, w.getframerate()


def wave_bytes(data, sr):
    import io
    out = io.BytesIO()
    with wave.open(out,"wb") as w:
        w.setparams((1,2,sr,0,"NONE","NONE"))
        w.writeframes(np.rint(data*32768).clip(-32768,32767).astype("<i2").tobytes())
    return out.getvalue()


def chinese(s):
    return "".join(re.findall("[一-鿿]",s))


@lru_cache(maxsize=2)
def recognizer(path, kind, threads):
    import sherpa_onnx
    root = Path(path)
    model = str(root/"model.int8.onnx")
    tokens = str(root/"tokens.txt")
    if kind=="sense":
        return sherpa_onnx.OfflineRecognizer.from_sense_voice(
            model=model, tokens=tokens, use_itn=False, language="zh", num_threads=threads)
    return sherpa_onnx.OfflineRecognizer.from_paraformer(
        paraformer=model,tokens=tokens,num_threads=threads)


def recognize(x, sr, cache, model, kind="sense", threads=1):
    if sr==48000:
        buf = x[::3].copy()
    elif sr==16000:
        buf = x.copy()
    else:
        z = np.arange(0, len(x)-1, sr/16000)
        i = z.astype(int)
        buf = (x[i]*(1-(z-i))+x[i+1]*(z-i)).astype("float32")
    file = cache / f"{kind}-{sha256(buf.tobytes()).hexdigest()[:20]}.json"
    if file.is_file():
        return read_json(file)
    engine = recognizer(str(model), kind, threads)
    stream = engine.create_stream()
    stream.accept_waveform(16000, buf)
    engine.decode_stream(stream)
    result = stream.result
    record = dict(text=result.text,times=[round(float(t),4) for t in result.timestamps],tokens=list(result.tokens))
    save_json(file,record)
    return record


@lru_cache(maxsize=1024)
def loose(s):
    # Used for alignment, never substituted into the transcript or the subtitle.
    return re.sub(r"([zcs])h",r"\1", re.sub("ng$","n",s)).replace("ü","v")


def syllables(text):
    return lazy_pinyin(text,errors=lambda x:list(x))


def characters(transcript):
    chars, times = [], []
    for i,(token,stamp) in enumerate(zip(transcript["tokens"],transcript["times"],strict=True)):
        token = token.translate(str.maketrans("0123456789","零一二三四五六七八九"))
        part = chinese(token)
        if not part:
            continue
        nxt = transcript["times"][i+1] if i+1<len(transcript["times"]) else stamp+.14*len(part)
        for j,c in enumerate(part):
            chars.append(c)
            times.append(stamp+(nxt-stamp)*j/len(part))
    return "".join(chars),times


def match(text, observed):
    """Weighted global sequence alignment. Preserve explicit insertions and elisions for review."""
    a,b = syllables(text), syllables(observed)
    assert len(a)==len(text) and len(b)==len(observed)
    m,n = len(a),len(b)
    path = [bytearray([2]*(n+1))]
    old = list(range(n+1))
    for i,(word,left) in enumerate(zip(text,a),1):
        row = [i]
        actions = bytearray([1]*(n+1))
        for j,(char,right) in enumerate(zip(observed,b),1):
            if word==char:
                cost = 0
            elif left==right:
                cost = .035
            elif loose(left)==loose(right):
                cost = .3
            else:
                cost = 1.22
            keep = cost+old[j-1]
            drop = 1+old[j]
            add = 1+row[j-1]
            if keep<=min(drop,add):
                row.append(keep)
                actions[j]=0
            elif add<drop:
                row.append(add)
                actions[j]=2
            else:
                row.append(drop)
        old = row
        path.append(actions)
    entries,issues = [None]*m,[]
    i,j = m,n
    while i or j:
        action = path[i][j]
        if action==0:
            i-=1
            j-=1
            entries[i]=j
            if text[i]!=observed[j] and a[i]!=b[j]:
                issues.append([i,text[i],observed[j],loose(a[i])==loose(b[j])])
        elif action==1:
            i-=1
            issues.append([i,text[i],"",False])
        else:
            j-=1
            issues.append([i,"",observed[j],False])
    return entries,list(reversed(issues)),round(1-old[-1]/max(1,m,n),4)


def rms(x, sr, hz=200):
    k = sr//hz
    volume = np.sqrt(np.mean(x[:len(x)//k*k].reshape(-1,k)**2,axis=1))
    scale = np.percentile(volume,90)
    if not scale>1.e-5:
        raise ValueError("没有检测到有效旁白")
    return volume/scale


def voiced_seconds(x, sr):
    v = rms(x,sr)
    active = np.flatnonzero(v>.12)
    return (active[-1]-active[0]+1)/200


def boundary(envelope, left, right, physical):
    """Locate a pause close to two recognizer anchors. No samples are deleted here."""
    step = 200
    pos = (left+right)*.5+.055
    a = max(0,round((left+.025)*step))
    b = min(len(envelope),round((right+.095)*step))
    # The onset estimate can be slightly early on a fricative or unstressed stop.
    if b-a<2:
        return round(pos,3),0,1.
    segment = envelope[a:b]
    candidates = []
    for threshold in (.025,.07,.13):
        quiet = np.flatnonzero(np.diff(np.r_[False,segment<threshold,False]))
        for i,j in zip(quiet[::2],quiet[1::2]):
            duration = (j-i)/step
            mid = (a+(i+j)*.5)/step
            if duration<.016 or mid<left+.05 or mid>right+.065:
                continue
            strength = float(np.mean(segment[i:j]))
            score = min(duration,.7) - .57*abs(pos-mid) - 1.1*strength
            # Subtitle switches can be nearer to the onset. Physical cuts need headroom on both sides.
            switch = mid if physical else max(mid,min(mid+.105,(a+j)/step-.052))
            candidates.append((score,round(switch,3),round(duration,3),round(strength,5)))
    if candidates:
        return max(candidates)[1:]
    # For continuous speech leave timing intact and flag any questionable join.
    i = int(np.argmin(segment+.006*np.abs(np.arange(a,b)-pos*step)))
    return round((a+i+.5)/step,3),0,round(float(segment[i]),5)


def align(x, sr, groups, transcript, physical=False):
    strings = [chinese(s) for s in groups]
    expected = "".join(strings)
    observed, times = characters(transcript)
    mapping, issues, quality = match(expected,observed)
    known = [(i,times[j]) for i,j in enumerate(mapping) if j is not None]
    if len(known)<2:
        raise ValueError("识别锚点不足")
    anchors = np.interp(np.arange(len(expected)),*[v for v in zip(*known)])
    e = rms(x,sr)
    cuts = []
    for idx in np.cumsum(list(map(len,strings)))[:-1]:
        left,right = float(anchors[idx-1]),float(anchors[idx])
        t, gap, strength = boundary(e, left,right,physical)
        cuts.append(dict(time=t, gap=gap, signal=strength, left=round(left,3), right=round(right,3),
                         words=expected[max(0,idx-3):idx]+" / "+expected[idx:idx+3]))
    times = [0.]+[p["time"] for p in cuts]+[len(x)/sr]
    if not all(a<b for a,b in zip(times,times[1:])):
        raise ValueError("断句时间倒置，请复核原始录音")
    return {"score":quality,"cuts":cuts,"differences":issues,"recognition":observed}


def pitch(x,sr):
    # Autocorrelation in overlapping 50 ms frames; for flagging abrupt changes only.
    windows = np.lib.stride_tricks.sliding_window_view(x,sr//20)[::sr//50]
    energy = np.mean(windows**2,axis=1)
    voiced = windows[energy>np.percentile(energy,90)*.18]
    if len(voiced)<3:
        return None
    spectrum = np.fft.rfft(voiced,n=2*voiced.shape[1],axis=1)
    ac = np.fft.irfft(np.abs(spectrum)**2,axis=1)[:,:sr//75]
    ac /= np.maximum(1e-6,ac[:,:1])
    peaks = ac[:,sr//290:]
    idx = peaks.argmax(axis=1)+sr//290
    good = idx[peaks.max(axis=1)>.35]
    return round(float(np.median(sr/good)),1) if len(good) else None


def sources(ep, texts, cache, model, threads):
    """Index complete and valid recordings by beat ID. Save sample-exact split decisions."""
    private = ep/"renders"
    found = {j:[] for j in texts}
    history = private/"editing"/"selected.json"
    prior = read_json(history) if history.exists() else {}
    preferences = private/"editing/selection.json"
    chosen = read_json(preferences) if preferences.exists() else {}
    for j, text in texts.items():
        raw = private/"synthesized"/f"{j:02}.wav"
        if raw.exists() and raw.with_suffix(".txt").read_text().strip()==sha(text):
            x,sr = load_wav(raw)
            found[j].append(dict(path=str(raw.relative_to(private)),take=1,start=0,
                                 stop=len(x),rate=sr,flags=[]))
    for f in sorted((private/"recordings").glob("*.json")):
        wav = f.with_suffix(".wav")
        if not wav.exists():
            continue
        meta = read_json(f)
        ids = list(map(int,meta["scripts"]))
        if meta["episode"]!=ep.name or meta["model"]!=MODEL:
            raise ValueError("录音批次与本集或模型不符")
        digest = sha256(wav.read_bytes()).hexdigest()
        if digest!=meta["file_sha256"]:
            raise ValueError("原录音校验失败 "+wav.name)
        valid = [j for j in ids if j in texts and sha(texts[j])==meta["scripts"][str(j)]]
        # Preserve approved sample ranges after unpacking a studio backup. In particular a
        # single pickup never requires an ASR pass over the unaffected neighbours of that shot.
        selected = {j:prior[str(j)] for j in valid
                    if prior.get(str(j),{}).get("path")==str(wav.relative_to(private))}
        x,sr = load_wav(wav)
        for j,previous in selected.items():
            start,stop=previous["start"],previous["stop"]
            if not (0<=start<stop<=len(x) and sr==previous["rate"]):
                raise ValueError(f"第 {j} 镜选段超出原录音")
            content=wav.read_bytes() if (start,stop)==(0,len(x)) else wave_bytes(x[start:stop],sr)
            if sha256(content).hexdigest()!=previous["sha256"]:
                raise ValueError(f"第 {j} 镜原录音切点与原件不符")
            found[j].append(dict(previous))
        if len(valid)!=len(ids) or len(selected)==len(ids):
            continue
        if all(j in selected or (prior.get(str(j),{}).get("take",0)>meta["take"] and
                chosen.get(str(j),{}).get("path")!=str(wav.relative_to(private))) for j in ids):
            continue
        output = private/"editing"/(wav.stem+".json")
        if output.exists():
            report = read_json(output)
            if report["recording"]!=digest or report["spoken_sha256"]!=meta["spoken_sha256"]:
                raise ValueError("录音或脚本已换，请在新版本目录重新分段")
        else:
            report = dict(score=1.,cuts=[],differences=[])
            if len(ids)>1:
                transcript = recognize(x,sr,cache,model,threads=threads)
                report = align(x,sr,[texts[j] for j in ids],transcript,physical=True)
            report.update(recording=digest, spoken_sha256=meta["spoken_sha256"])
            save_json(output,report)
        limits = [0]+[round(c["time"]*sr) for c in report["cuts"]]+[len(x)]
        assert len(limits)==len(ids)+1
        assert limits==sorted(set(limits))
        for i,j in enumerate(ids):
            if j in selected:
                continue
            flags = []
            for label,h in [("开头",i-1),("结尾",i)]:
                if 0<=h<len(report["cuts"]):
                    cut = report["cuts"][h]
                    if cut["gap"]<.065 or cut["signal"]>.04:
                        flags.append(label+"停顿短")
            if report["score"]<.82:
                flags.append("整段转写差异较大")
            found[j].append(dict(path=str(wav.relative_to(private)),take=meta["take"],
                                 start=limits[i],stop=limits[i+1],rate=sr,flags=flags))
    return found


def write_shots(ep, found, update=False):
    private = ep/"renders"
    (private/"voice").mkdir(parents=True,exist_ok=True)
    path = private/"editing"/"selection.json"
    choices = read_json(path) if path.is_file() else {}
    selected = {}
    for j, options in found.items():
        if not options:
            continue
        choice = choices.get(str(j),{})
        if choice.get("path"):
            options = [o for o in options if o["path"]==choice["path"]]
        if not options:
            raise ValueError(f"镜头 {j} 的选录文件与文稿不匹配，请核对 selection.json")
        best = max(o["take"] for o in options)
        winners = [o for o in options if o["take"]==best]
        if len(winners)!=1:
            raise ValueError(f"镜头 {j} 有多个选项，请在 selection.json 中选录音")
        take = dict(winners[0])
        infile = private/take["path"]
        x,sr = load_wav(infile)
        for k in ("start","stop"):
            if k in choice:
                take[k]=int(choice[k])
        a,b = take["start"],take["stop"]
        assert sr==take["rate"] and 0<=a<b<=len(x) and b-a>sr*.3
        if a==0 and b==len(x):
            content = infile.read_bytes()
        else:
            content = wave_bytes(x[a:b],sr)
        dest = private/"voice"/f"{j:02}.wav"
        h = sha256(content).hexdigest()
        if dest.exists() and dest.read_bytes()!=content:
            if not update:
                raise ValueError(f"镜头 {j} 已有另一版本，需确认选段并用 --update 保留旧版")
            backup = private/"previous"/f"{j:02}-{sha256(dest.read_bytes()).hexdigest()[:16]}.wav"
            backup.parent.mkdir(exist_ok=True)
            if backup.exists():
                assert backup.read_bytes()==dest.read_bytes()
            else:
                backup.write_bytes(dest.read_bytes())
        if not dest.exists() or dest.read_bytes()!=content:
            target = dest.with_suffix(".partial")
            target.write_bytes(content)
            target.replace(dest)
        take["sha256"] = h
        take["seconds"] = round((b-a)/sr,4)
        selected[str(j)] = take
    save_json(private/"editing"/"selected.json",selected)
    return selected


def tempo_factor(text, x, sr):
    """A small presentational adjustment. Keep the original pitch; flag outliers separately."""
    count = len(chinese(text))
    rate = count/voiced_seconds(x,sr)
    numeric = len(re.findall("[零一二两三四五六七八九十百千万亿点]",text))>=5
    target = 4.18 if numeric else 4.46
    speed = round(max(.90,min(1.,(target/rate)**.65)),2)
    return speed


def edit_shot(path, spoken, phrases, lead, voice, cache, args, manual):
    signature = sha256(path.read_bytes()).hexdigest()
    saved = path.parent.parent / "editing" / ("beat-"+path.stem+".json")
    # Temporary recognition data is versioned by the recording, verbal text and selected phrasing.
    key = sha(json.dumps([signature,spoken,phrases,lead,manual,bool(args.second_model)],ensure_ascii=False))
    if saved.is_file() and read_json(saved).get("key")==key:
        return read_json(saved)
    x, sr = load_wav(path)
    speed = manual.get("tempo",tempo_factor(spoken,x,sr))
    assert .8<=speed<=1.15
    edited = voice.sound(path,speed)
    sec = round(len(edited)/voice.RATE,4)
    recognized = recognize(edited,voice.RATE,cache,args.model,threads=args.threads)
    result = align(edited,voice.RATE,phrases,recognized)
    cuts = [round(d["time"]+lead,3) for d in result["cuts"]]
    for which, value in manual.get("cuts",{}).items():
        if not 1<=int(which)<=len(cuts):
            raise ValueError("修改的切点序号不在本镜字幕范围内")
        cuts[int(which)-1] = float(value)
    flags = []
    ticks = [lead]+cuts+[lead+sec]
    for j,(a,b,s) in enumerate(zip(ticks,ticks[1:],phrases),1):
        if not a<b:
            raise ValueError("请复核修改后的切点")
        if (b-a)<.69 or len(chinese(s))/(b-a)>7.4:
            flags.append(f"第 {j} 条过快")
    cps = round(len(chinese(spoken))/voiced_seconds(edited,voice.RATE),2)
    if not 3.25<=cps<=5.35:
        flags.append("复核语速")
    if result["score"]<.875:
        flags.append("复核原音")
    if args.second_model:
        other = recognize(edited,voice.RATE,cache,args.second_model,"para",args.threads)
        text = chinese(spoken)
        obs = chinese(other["text"])
        _,diff,score = match(text,obs)
        result["second"] = dict(recognition=obs,differences=diff,score=score)
        # A common omission across both engines is worth checking even at very high total accuracy.
        important = {v[0] for v in diff if not v[3]}
        overlap = [v for v in result["differences"] if v[0] in important and not v[3]]
        if overlap:
            result["common"] = overlap
    result.update(key=key,sha256=signature,tempo=speed,lead=lead,duration=sec,speed=cps,
                  pitch=pitch(x,sr),cuts_seconds=cuts,flags=flags)
    save_json(saved,result)
    return result


def execute(args):
    ep = episode(args.episode)
    private = ep/"renders"
    os.chdir(ep)
    sys.path.insert(0,str(ep.parent/"pipeline"))
    import voice
    cache = args.cache or private/"editing"/"words"
    texts = read_script(ep)
    opts = read_json(ep/"studio/overrides.json")
    found = sources(ep,texts,cache,args.model,args.threads)
    selected = write_shots(ep,found,args.update)
    print(ep.name, len(selected), "/",len(texts),"镜有录音",flush=True)
    changes = private/"editing"/"manual.json"
    tweaks = read_json(changes) if changes.is_file() else {}
    earlier = ep/"timeline/beats.json"
    approved = read_json(earlier) if earlier.exists() else []
    matched = voice.matching_takes(voice.audio_manifest(),opts["reference_list_sha256"]) if len(texts)==len(selected) else set()
    for key, item in selected.items():
        j = int(key)
        phrases = opts["phrases"][key]
        assert "".join(phrases)==texts[j]
        lead = voice.AUDIO["lead_seconds" if j>1 else "opening_lead_seconds"]
        if j in matched and j<=len(approved) and key not in tweaks and (
            [c[2] for c in approved[j-1]["cues"]]==[s.rstrip("，。") for s in phrases]
            and len(opts["cuts_seconds"].get(key,[]))==len(phrases)-1):
            print(f"{j:02}　复用已核准的切点",flush=True)
            continue
        result = edit_shot(private/"voice"/f"{j:02}.wav", texts[j], phrases, lead,
                           voice,cache,args,tweaks.get(key,{}))
        if result["tempo"]==1:
            opts["tempo"].pop(key,None)
        else:
            opts["tempo"][key]=result["tempo"]
        opts["cuts_seconds"][key]=result["cuts_seconds"]
        flags = item["flags"]+result["flags"]
        if result.get("common"):
            flags.append("双转写复核")
        print(f"{j:02}　{result['score']:.3f}　{result['duration']:.2f} s　"
              f"{result['speed']:.2f} 字/秒　{result['pitch']} Hz　"+"、".join(flags),flush=True)
    if len(texts)!=len(selected):
        if args.apply:
            raise ValueError("缺少录音，未写入正式剪辑")
        return
    manifest = voice.audio_manifest()
    opts["reference_list_sha256"] = sha(manifest)
    # A new recording, tempo or pause structure invalidates a previous measured gain.
    if opts!=read_json(ep/"studio/overrides.json"):
        opts.pop("mix_gain_db",None)
    save_json(private/"editing"/"cut.json",opts)
    if args.apply:
        save_json(ep/"studio/overrides.json",opts)
        (private/"audio-sha256.txt").write_text(manifest)
        voice.build()


if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("episode",type=int)
    p.add_argument("--model",type=Path,required=True,help="含 model.int8.onnx 和 tokens.txt 的 SenseVoice 文件夹")
    p.add_argument("--second-model",type=Path,help="本机 Paraformer 文件夹")
    p.add_argument("--threads",type=int,default=1)
    p.add_argument("--cache",type=Path,help="本地私有识别缓存目录")
    p.add_argument("--apply",action="store_true",help="从本次计算的切点构建试听版，原始录音不变")
    p.add_argument("--update",action="store_true",help="启用选定的新录音，另存被替换的旧录音")
    pars = p.parse_args()
    for k in ("model","second_model","cache"):
        val = getattr(pars,k)
        if val:
            setattr(pars,k,val.resolve())
    execute(pars)

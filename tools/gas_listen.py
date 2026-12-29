"""Check each Mandarin subtitle in isolation against the edited 48 kHz WAV, offline.

This pass never chooses a take and never changes the mix or subtitles. It complements
the longer-context alignments from gas_align.py. A difference calls for review, as
isolated nouns and numbers often produce plausible homophones in a short window.
"""
import argparse
from hashlib import sha256
from pathlib import Path
import subprocess

import numpy as np

import gas_align as align

NUMBERS = frozenset("正负零〇一二两三四五六七八九十百千万亿点半倍分之")
UNITS = frozenset("焦耳瓦帕秒升克卡度仄摩尔开温热焓功氮氧氢")
RATE = 16000


def fingerprint(model):
    """Do not reuse an old transcript if either the vocabulary or weights changed."""
    h = sha256()
    for name in ("tokens.txt", "model.int8.onnx"):
        with (model/name).open("rb") as src:
            while data := src.read(1048576):
                h.update(data)
    return h.hexdigest()


def windows(beats, script, frames):
    elapsed = 0
    if len(beats) != len(script):
        raise ValueError("脚本和录音的镜头数不一致")
    for j, shot in enumerate(beats, 1):
        if shot["id"] != j or abs(shot["start"]*30 - elapsed) > 1.e-6:
            raise ValueError(f"第 {j} 镜起点错误")
        cues = shot["cues"]
        text = "".join(align.chinese(row[2]) for row in cues)
        if not text or text != align.chinese(script[j]):
            raise ValueError(f"第 {j} 镜台词与字幕不同")
        end = 0
        for k, (a, b, caption) in enumerate(cues, 1):
            if not end <= a < b <= shot["frames"]/30 or not align.chinese(caption):
                raise ValueError(f"请检查第 {j} 镜第 {k} 句边界")
            start = round((shot["start"] + a) * RATE)
            stop = round((shot["start"] + b) * RATE)
            if stop <= start:
                raise ValueError("字幕时长不足一个采样")
            yield j, k, start, stop, caption
            end = b
        elapsed += shot["frames"]
    if elapsed * 1600 != frames:
        raise ValueError("旁白与动画帧数不一致")


def resample(voice):
    # A low-pass filter removes high frequency energy before decimation.
    cmd = ["ffmpeg", "-v", "error", "-nostdin", "-threads", "1", "-filter_threads", "1",
           "-i", str(voice), "-map", "0:a:0", "-ar", str(RATE), "-ac", "1", "-f", "f32le", "-"]
    return np.frombuffer(subprocess.check_output(cmd), dtype="<f4")


def compare(caption, readings):
    target = align.chinese(caption)
    records, positions = [], []
    for raw in readings:
        _, issues, quality = align.match(target, raw)
        records.append(dict(text=raw, score=quality, differences=issues))
        positions.append({i for i, expected, heard, near in issues
                          if not near or expected in NUMBERS or heard in NUMBERS})
    common = sorted(set.intersection(*positions))
    notes = []
    for label, chars in (("数值", NUMBERS), ("单位或术语", UNITS)):
        if any(i in common and (a in chars or b in chars)
               for r in records for i, a, b, _ in r["differences"]):
            notes.append(label)
    if common and not notes:
        notes.append("字音")
    if max(r["score"] for r in records) < .72:
        notes.append("短句识别率低")
    return dict(recognitions=records, shared=common, flags=notes)


def signal(samples):
    """Compare the ends of the exported line with its active volume."""
    n = RATE // 100
    if len(samples) < n:
        raise ValueError("字幕音窗短于 10 毫秒")
    blocks = samples[:len(samples)//n*n].reshape(-1, n)
    strength = np.sqrt((blocks**2).mean(axis=1))
    reference = float(np.percentile(strength, 90))
    if reference < 1.e-5:
        raise ValueError("句轨缺少有效旁白")
    return [round(float(np.sqrt((s**2).mean()))/reference, 3)
            for s in (samples[:n], samples[-n:])]


def check(ep, engines, threads=1, report_root=None):
    folder = ep/"renders"
    master = folder/"master"
    voice = master/"voice.wav"
    path = master/"timeline.json"
    output = report_root or folder/"editing"/"cue-checks"
    digest = sha256(voice.read_bytes()).hexdigest()
    clock = sha256(path.read_bytes()).hexdigest()
    samples, rate = align.load_wav(voice)
    if rate != 48000:
        raise ValueError("请使用 48 kHz 单声道整轨")
    grid = list(windows(align.read_json(path), align.read_script(ep), len(samples)))
    data = resample(voice)
    if abs(len(samples)-3*len(data)) > 2:
        raise ValueError("转换后音轨长度改变")
    checks = []
    for j, k, a, b, caption in grid:
        clip = data[a:b]
        edges = signal(clip)
        # Pads contain zeroes only. No words from the previous or following cue.
        buf = np.pad(clip, RATE//4)
        readings = []
        for kind, model, key in engines:
            cache = output/key
            rec = align.recognize(buf, RATE, cache, model, kind=kind, threads=threads)
            # Paraformer can supply a complete transcript without token times.
            # Only the subtitle's own sample window is authoritative here.
            readings.append(align.chinese(rec["text"].translate(
                str.maketrans("0123456789", "零一二三四五六七八九"))))
        review = compare(caption, readings)
        if max(edges) > .5 and review["shared"]:
            review["flags"].append("句界")
        checks.append(dict(shot=j, cue=k, caption=caption, edge=edges,
                           seconds=round((b-a)/RATE, 3), **review))
    if digest != sha256(voice.read_bytes()).hexdigest() or clock != sha256(path.read_bytes()).hexdigest():
        raise ValueError("复核期间音轨或时序发生变化")
    result = dict(episode=ep.name, voice=digest, timeline=clock,
                  models={kind:key for kind, _, key in engines}, cues=checks)
    align.save_json(output/"inspection.json", result)
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("episodes", type=int, nargs="+")
    p.add_argument("--model", type=Path, required=True, help="离线 SenseVoice 目录")
    p.add_argument("--second-model", type=Path, required=True, help="离线 Paraformer 目录")
    p.add_argument("--threads", type=int, default=1)
    p.add_argument("--details", action="store_true", help="输出需回听的片段和转写结果")
    args = p.parse_args()
    if args.threads < 1:
        p.error("请指定正数线程数")
    engines = [(kind, path, fingerprint(path)) for kind, path in
               (("sense", args.model), ("para", args.second_model))]
    if engines[0][2] == engines[1][2]:
        p.error("请使用两套不同的识别模型")
    for n in dict.fromkeys(args.episodes):
        result = check(align.episode(n), engines, args.threads)
        suspects = [c for c in result["cues"] if c["flags"]]
        print(f"EP{n:02} 已查 {len(result['cues'])} 条独立句轨，回听候选 {len(suspects)} 条", flush=True)
        if args.details:
            for c in suspects:
                print(f"{c['shot']:02}-{c['cue']:02}", "、".join(c["flags"]), c["caption"],
                      *(r["text"] for r in c["recognitions"]), sep="  ")


if __name__ == "__main__":
    main()

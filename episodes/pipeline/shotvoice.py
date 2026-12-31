"""Replace selected takes, keep all other PCM blocks and gains frozen."""

import math
import re
from shutil import copyfile
import subprocess
import wave
from revision import RATE, FPS, SAMPLES, stem, fp, pcm_blocks, write, load


def phrases(text):
    result = re.findall(r"[^，。？！]+[，。？！]?", text)
    if not result or "".join(result) != text:
        raise ValueError("请检查旁白断句")
    return result


def estimate(script, hold, initial):
    seconds, spoken, _ = script
    parts = phrases(spoken)
    lead = 0.38 if initial else 0.24
    weight = [max(5, len(p)) for p in parts]
    frames = round(max(float(seconds), lead + hold + len(parts) * 0.85) * FPS)
    span = frames / FPS - lead - hold
    t = lead
    cues = []
    for p, w in zip(parts, weight):
        end = t + w * span / sum(weight)
        cues.append([t, end, p.rstrip("，。")])
        t = end
    return dict(frames=frames, cues=cues)


def take_recording(target, spoken, make):
    """This is the only optional network call. Keep text and credentials out of errors."""
    if not make:
        raise ValueError(f"请先提供 {target.name} 对应的录音，或经本人授权后使用 --record")
    try:
        from google import genai
        from gemini_tts import resolve, synth
        import os

        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"], http_options={"api_version": "v1beta"})
        audio = synth(client, resolve(client), spoken)
    except Exception as exc:
        code = getattr(exc, "code", None)
        raise ValueError(
            f"配音已停止，错误 {type(exc).__name__} {code if isinstance(code, int) else ''}"
        ) from None
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as f:
        f.write(audio)


def replacement(i, line, render, lead, hold, args, manual):
    import numpy as np
    import voice

    spoken = line[1]
    dest = render / "voice" / (stem(i) + ".wav")
    supplied = args.takes.get(i)
    if supplied:
        copyfile(supplied, dest)
    else:
        target = args.cache / (stem(i) + "-" + fp(spoken)[:16] + ".wav")
        if not target.is_file():
            take_recording(target, spoken, args.record)
        copyfile(target, dest)
    parts = manual.get("phrases", phrases(spoken))
    if "".join(parts) != spoken:
        raise ValueError(f"镜 {i} 录音分句不符")
    tempo = manual.get("tempo", 1)
    marks = manual.get("cuts_seconds")
    if args.model:
        from gas_align import edit_shot

        options = {k: manual[k] for k in ("tempo", "cuts") if k in manual}
        result = edit_shot(dest, spoken, parts, lead, voice, args.cache / "asr", args, options)
        tempo = result["tempo"]
        marks = marks or result["cuts_seconds"]
        print("对齐", i, round(result["score"], 3), result.get("flags"), flush=True)
    if not 0.8 <= tempo <= 1.15:
        raise ValueError("语速修正过大")
    x = voice.sound(dest, tempo)
    times = (
        [0] + [m - lead for m in marks] + [len(x) / RATE] if marks is not None else voice.align(x, parts)
    )
    if len(times) != len(parts) + 1:
        raise ValueError("音频切点与分句数不符")
    tail = hold + 0.55
    size = math.ceil((lead + len(x) / RATE + tail) * FPS)
    start = round(lead * RATE)
    padded = np.pad(x, (start, size * SAMPLES - start - len(x)))
    pcm = (np.clip(padded, -1, 1) * 32767).astype("<i2").tobytes()
    cues = [[lead + t, lead + times[k + 1], p.rstrip("，。")] for k, (p, t) in enumerate(zip(parts, times))]
    cues[-1][1] += 0.55
    return (
        dict(frames=size, cues=cues),
        pcm,
        dict(phrases=parts, tempo=tempo, cuts_seconds=[c[0] for c in cues[1:]], tail_seconds=tail),
    )


def quiet_gaps(pcm, intervals):
    """Attenuate selected pauses only, without changing the length or the original take."""
    from array import array
    import sys

    samples = array("h", pcm)
    if sys.byteorder == "big":
        samples.byteswap()
    prev = 0
    if not isinstance(intervals, list) or not intervals:
        raise ValueError("请列出要清理的停顿")
    for gap in intervals:
        if not isinstance(gap, list) or len(gap) != 2 or not all(
            type(s) in (int, float) and math.isfinite(s) for s in gap
        ):
            raise ValueError("停顿应是相对本镜开头的起止秒数")
        a, b = [round(s * RATE) for s in gap]
        if not prev <= a < b <= len(samples) or b - a < 0.025 * RATE or b - a > RATE:
            raise ValueError("停顿时间发生重叠、超界或长度不合适")
        fade = min(round(RATE * 0.022), (b - a) // 3)
        for k in range(a, b):
            q = min(1.0, min(k - a, b - 1 - k) / fade)
            samples[k] = round(samples[k] * (0.01 + 0.99 * math.cos(q * math.pi / 2) ** 2))
        prev = b
    if sys.byteorder == "big":
        samples.byteswap()
    return samples.tobytes()


def gain_for(pcm):
    p = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-nostats",
            "-f",
            "s16le",
            "-ar",
            str(RATE),
            "-ac",
            "1",
            "-i",
            "-",
            "-af",
            "ebur128=framelog=verbose",
            "-f",
            "null",
            "-",
        ],
        input=pcm,
        capture_output=True,
        check=True,
    )
    values = re.findall(rb"I:\s+(-?[\d.]+) LUFS", p.stderr)
    if not values or float(values[-1]) < -40:
        raise ValueError("重录音量过低或无声")
    return round(-15.85 - float(values[-1]), 2)


def assemble(base, out, lock, oldrows, order, script, plan, rows, actions, args):
    previous = {i: row for i, row in zip(lock["order"], oldrows, strict=True)}
    oldpcm = dict(pcm_blocks(base, lock["order"], oldrows)) if previous else {}
    (out / "voice").mkdir()
    gains = {}
    edits = {}
    manual = load(args.edit) if args.edit else {}
    if any("voice" not in actions.get(i, set()) for i in manual):
        raise ValueError("剪辑参数中有未点名的镜号")
    with wave.open(str(out / "master/voice.wav"), "wb") as dst:
        dst.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        for j, i in enumerate(order):
            key = stem(i) + ".wav"
            edit = manual.get(i, {})
            if "quiet_gaps" in edit:
                if (
                    set(edit) != {"quiet_gaps"}
                    or i in args.takes
                    or i not in oldpcm
                    or rows[j]["cues"] != previous[i]["cues"]
                    or rows[j]["frames"] != previous[i]["frames"]
                    or fp(script[j][1]) != lock["shots"][i]["spoken"]
                ):
                    raise ValueError("停顿清理只能沿用同一镜的原文、时长与原录音")
                copyfile(base / "voice" / key, out / "voice" / key)
                pcm = quiet_gaps(oldpcm[i], edit["quiet_gaps"])
                gains[i] = lock["shots"][i]["gain"]
                edits[i] = edit
            elif "voice" in actions.get(i, set()):
                hold = plan["holds"][j] if "holds" in plan else 0.48
                rows[j], pcm, edits[i] = replacement(
                    i, script[j], out, 0.24 if j else 0.38, hold, args, manual.get(i, {})
                )
                gains[i] = manual.get(i, {}).get("gain_db", gain_for(pcm))
            else:
                copyfile(base / "voice" / key, out / "voice" / key)
                pcm = oldpcm[i]
                if "length" in actions.get(i, set()):
                    wanted = rows[j]["frames"] * SAMPLES * 2
                    if any(pcm[wanted:]):
                        raise ValueError(f"镜 {i} 裁掉非静音采样，需另行剪辑")
                    pcm = pcm[:wanted].ljust(wanted, b"\0")
                gains[i] = lock["shots"][i]["gain"]
            if args.master_gain is not None:
                gains[i] = args.master_gain
            if gains[i] is None or not -24 <= gains[i] <= 24:
                raise ValueError("原片无固定增益，首次需明确指定 --master-gain")
            dst.writeframesraw(pcm)
    write(out / "edits.json", edits)
    write(out / "master/mix.json", dict(gains=gains))
    return gains


def audiochain(render, lock, rows):
    """Retain the original single-gain path bit-for-bit for picture-only edits.

    With multiple gains, scale in float before the same true peak limiter.
    There is no level detector across the full programme.
    """
    import numpy as np

    master = render / "master"
    order = lock["order"]
    gains = {i: lock["shots"][i]["gain"] for i in order}
    if len(set(gains.values())) == 1:
        gain = next(iter(gains.values()))
        args = ["-i", master / "voice.wav"]
    else:
        gain = 0
        tmp = master / "levels.f32"
        with tmp.open("wb") as track:
            for i, pcm in pcm_blocks(render, order, rows):
                x = np.frombuffer(pcm, dtype="<i2").astype("<f4")
                track.write((x * (10 ** (gains[i] / 20) / 32768)).astype("<f4").tobytes())
        args = ["-f", "f32le", "-ar", str(RATE), "-ac", "1", "-i", tmp]
    ceiling = 10 ** ((-1.5 - 0.71) / 20)
    filt = (
        f"aresample=192000,volume={gain}dB,"
        f"alimiter=limit={ceiling:.3f}:attack=3:release=45:level=0:latency=1,aresample={RATE}"
    )
    return args, filt

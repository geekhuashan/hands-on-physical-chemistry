"""Assemble complete WAV takes, detect pauses and align subtitles locally."""

import argparse
import itertools
import json
import re
import subprocess as sp
import wave
from hashlib import sha256

import numpy as np
from settings import (
    AUDIO,
    COUNT,
    FPS,
    OUT,
    PRIVATE,
    RATE,
    SAMPLES_PER_FRAME,
    STUDIO,
    TAKES,
    read_script,
)
from timeline import export, validate

WINDOW = RATE // 100  # The alignment clock ticks in hundredths of a second.


def audio_manifest():
    lines = []
    for i in range(1, COUNT + 1):
        f = TAKES / f"{i:02}.wav"
        if not f.is_file():
            raise FileNotFoundError(
                f"缺少 {f.name}，请先把按镜头编号的录音放入 renders/voice/。"
            )
        lines.append(f"{sha256(f.read_bytes()).hexdigest()}  renders/voice/{f.name}")
    return "\n".join(lines) + "\n"


def matching_takes(manifest, expected_digest):
    """Keep hand edits only for the takes used during the original edit."""
    if sha256(manifest.encode()).hexdigest() == expected_digest:
        return set(range(1, COUNT + 1))
    checks = PRIVATE / "audio-sha256.txt"
    if (
        not checks.is_file()
        or sha256(checks.read_bytes()).hexdigest() != expected_digest
    ):
        return set()
    original = set(checks.read_text().splitlines())
    return {i for i, line in enumerate(manifest.splitlines(), 1) if line in original}


def save(f, x):
    with wave.open(str(f), "wb") as w:
        w.setparams((1, 2, RATE, 0, "NONE", "NONE"))
        w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())


def cut(s):
    # Keep punctuation inside a phrase, especially the units of a calculation.
    parts = re.findall("[^，。？！；：]+[，。？！；：]?", s)
    result = []
    while parts:
        part = parts.pop(0)
        while parts and len(part) + len(parts[0]) <= (26 if len(part) < 6 else 21):
            if part[-1] in "。？！" and len(part) > 5:
                break
            if (
                len(part) > 7
                and len(parts[0]) >= 6
                and parts[0][-1] == "，"
                and len(parts) > 1
                and len(parts[1]) + len(parts[0]) <= 20
            ):
                break
            part += parts.pop(0)
        result.append(part)
    return result


def signal(x):
    y = x[: len(x) // WINDOW * WINDOW].reshape(-1, WINDOW)
    e = np.sqrt(np.mean(y * y, axis=1))
    return e, np.percentile(e, 90)


def sound(f, tempo):
    x = np.frombuffer(
        sp.check_output(
            [
                "ffmpeg",
                "-loglevel",
                "error",
                "-i",
                str(f),
                "-af",
                "highpass=f=70,lowpass=f=11000"
                + (f",atempo={tempo}" if tempo != 1 else ""),
                "-ar",
                str(RATE),
                "-ac",
                "1",
                "-f",
                "f32le",
                "-",
            ]
        ),
        "<f4",
    ).copy()
    if len(x) < RATE // 4 or not np.isfinite(x).all():
        raise ValueError(f"{f.name} 缺少有效的录音")
    e, hi = signal(x)
    j = np.where(e > hi * 0.12)[0]
    if not len(j) or hi <= 0:
        raise ValueError(f"{f.name} 没有检测到人声")
    x = x[max(0, j[0] - 9) * WINDOW : (j[-1] + 16) * WINDOW]
    # Reduce long gaps between thoughts without cutting breaths or stops.
    e, hi = signal(x)
    idx = np.where(e > hi * 0.075)[0]
    for n in np.where(np.diff(idx) > round(AUDIO["trim_pause_above_seconds"] * 100))[0][
        ::-1
    ]:
        a, b = idx[n], idx[n + 1]
        m = int((a + b) / 2 * WINDOW)
        gap = int(((b - a) * 0.01 - AUDIO["trim_pause_to_seconds"]) * RATE)
        step = WINDOW
        left = m - gap // 2
        right = left + gap
        fade = np.linspace(0, 1, step)
        x = np.concatenate(
            [
                x[:left],
                x[left : left + step] * (1 - fade) + x[right : right + step] * fade,
                x[right + step :],
            ]
        ).astype("float32")
    e, hi = signal(x)
    x *= 0.135 / hi
    x = 0.94 * np.tanh(x / 0.94)
    x[: 2 * WINDOW] *= np.linspace(0, 1, 2 * WINDOW)
    x[-3 * WINDOW :] *= np.linspace(1, 0, 3 * WINDOW)
    return x


def align(x, parts):
    e, hi = signal(x)
    voice = e > hi * 0.105
    N = len(e)
    # A syllable clock advances slowly over pauses. Find acoustic gaps near clause breaks.
    flow = np.cumsum(0.035 + 0.965 * np.convolve(voice, np.ones(11) / 11, "same"))
    counts = [len(re.sub("[，。？！、；：]", "", s)) for s in parts]
    expected = np.interp(
        np.cumsum(counts)[:-1] / sum(counts), flow / flow[-1], np.arange(N)
    )
    silent = np.where(voice)[0]
    gaps = [
        (int((silent[k] + silent[k + 1]) / 2), int(silent[k + 1] - silent[k]))
        for k in np.where(np.diff(silent) >= 6)[0]
    ]
    cuts = [0]
    for j, v in enumerate(expected):
        future = expected[j + 1] if j + 1 < len(expected) else N
        lo = max(cuts[-1] + 45, v - 82)
        hi2 = min(future - 39, v + 82)
        choices = [
            (abs(p - v) / 29 - min(g, 43) / 14, p) for p, g in gaps if lo <= p <= hi2
        ]
        cuts.append(min(choices)[1] if choices else int(max(lo, v)))
    cuts.append(N)
    if not all(a < b for a, b in itertools.pairwise(cuts)):
        raise ValueError("音频过短，请检查录音与字幕切分")
    return [p / 100 for p in cuts]


def build(auto=False):
    script = read_script()
    opts = json.loads((STUDIO / "overrides.json").read_text(encoding="utf-8"))
    manifest = audio_manifest()
    matched = set() if auto else matching_takes(manifest, opts["reference_list_sha256"])
    ledger=STUDIO.parent/"timeline/revisions.json"
    if ledger.is_file() and json.loads(ledger.read_text(encoding="utf8")).get("schema")==1 and len(matched)!=COUNT:
        raise ValueError("请用 tools/revise.py --shot 镜号 --voice，避免改动已锁定的其他音轨")
    print(f"复用原录音切点和语速的镜头数 {len(matched)}/{COUNT}")
    pos = 0
    tracks, rows, lines = [], [], []
    for i, (_, text, _) in enumerate(script, 1):
        key = str(i)
        tempo = opts["tempo"].get(key, 1) if i in matched else 1
        x = sound(TAKES / f"{i:02}.wav", tempo)
        parts = opts["phrases"].get(key) if i in matched else None
        parts = parts or cut(text)
        if "".join(parts) != text:
            raise ValueError(f"beat-{i:02} 断句与文稿不符，请更新录音和切点")
        lead = AUDIO["lead_seconds" if i > 1 else "opening_lead_seconds"]
        tail = opts["tail_seconds"].get(key, AUDIO["tail_seconds"])
        marks = opts["cuts_seconds"].get(key) if i in matched else None
        if marks:
            if len(marks) != len(parts) - 1:
                raise ValueError(f"beat-{i:02} 的人工切点与句数不符")
            times = [0] + [m - lead for m in marks] + [len(x) / RATE]
        else:
            times = align(x, parts)
        frames = int(np.ceil((lead + len(x) / RATE + tail) * FPS))
        start = round(lead * RATE)
        tracks.append(np.pad(x, (start, frames * SAMPLES_PER_FRAME - start - len(x))))
        cues = []
        for j, part in enumerate(parts):
            a = lead + times[j]
            b = lead + times[j + 1]
            if j == len(parts) - 1:
                b += min(tail * 0.56, 0.55)
            cues.append([a, b, part.rstrip("，。")])
            lines.append(f"{i:02}-{j + 1:02}\t" + part)
        rows.append({"id": i, "start": pos / FPS, "frames": frames, "cues": cues})
        pos += frames
    validate(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    voice = OUT / "voice.wav"
    save(voice, np.concatenate(tracks))
    # Only the reviewed recording may reuse a measured gain. An edit or replacement
    # defaults to the series loudness filter until a new listening pass.
    mix = {}
    if len(matched) == COUNT and "mix_gain_db" in opts:
        mix = {"gain_db": opts["mix_gain_db"], "wav_sha256": sha256(voice.read_bytes()).hexdigest()}
    (OUT / "mix.json").write_text(json.dumps(mix), encoding="utf-8")
    (OUT / "timeline.json").write_text(
        json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    (OUT / "lines.tsv").write_text("\n".join(lines), encoding="utf-8")
    export(rows, OUT)
    print(f"{pos} 帧，{pos / FPS:.3f} 秒，{len(lines)} 条字幕")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--auto",
        action="store_true",
        help="Ignore hand-edited timings and tempo for all takes",
    )
    try:
        build(parser.parse_args().auto)
    except (FileNotFoundError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()

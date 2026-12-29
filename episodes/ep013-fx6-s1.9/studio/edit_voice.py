"""Assemble selected intervals from verified private takes. Never synthesize, overwrite or publish."""
import argparse
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import wave

import numpy as np

import release

RAW = release.MASTER.parent / "recordings"
RECIPE = release.MASTER.parent / "editing" / "splices.json"


def require(ok, text):
    if not ok:
        raise ValueError(text)


def pcm(path):
    with wave.open(str(path)) as w:
        require(w.getnchannels() == 1 and w.getsampwidth() == 2, "只接受单声道 16 位 PCM")
        x = np.frombuffer(w.readframes(w.getnframes()), "<i2")
        require(len(x) == w.getnframes(), "录次不完整")
        return x, w.getframerate()


def attenuate(sound, a, b, gain, edge):
    """Ease down a breath inside a verified pause. Keep its duration and a quiet room tone."""
    require(0 <= a < b <= len(sound) and b-a > 2*edge and -30 <= gain < 0 and edge > 1,
            "镜内增益必须为负，且起止点和渐变要在本段内")
    fade = .5 - .5*np.cos(np.linspace(0, np.pi, edge))
    weights = np.ones(b-a)
    weights[:edge], weights[-edge:] = fade, fade[::-1]
    sound[a:b] *= 1 + (10**(gain/20)-1)*weights


def compose(key, spec, script, phrases):
    number, parts = int(key), spec["parts"]
    take = spec["take"]
    require(0 < number <= len(script) and 1 < take < 100 and parts, "检查镜号和剪辑版本")
    text = script[number-1][1]
    checksum = sha256(text.encode()).hexdigest()
    rate, model, nxt, blocks = None, None, 1, []
    for part in parts:
        name = part["name"]
        require(re.fullmatch(r"\d{2}-\d{2}-[0-9a-f]{12}-t\d{2}\.wav", name), "检查录次文件名")
        path = RAW/name
        meta = release.load(path.with_suffix(".json"))
        require(path.resolve() == path and "edit" not in meta and meta["take"] < take, "只用更早的原录次")
        require(meta["episode"] == release.EP.name and meta["scripts"][key] == checksum,
                "来源并非本镜的已审旁白")
        require(meta["file_sha256"] == part["sha256"] == sha256(path.read_bytes()).hexdigest(),
                "原始录音已变化")
        first, last = part["captions"]
        require(first == nxt and last >= first, "分句重叠或缺失")
        nxt = last+1
        x, sr = pcm(path)
        if not rate:
            rate, model = sr, meta["model"]
        require(sr == rate and model == meta["model"], "录音规格或模型不同")
        a, b = part["samples"]
        require(0 <= a < b <= len(x) and b-a > sr//5, "请检查样本边界")
        z = x[a:b].astype(float)
        for start, stop, gain in part.get("attenuation", []):
            attenuate(z, start-a, stop-a, gain, sr//40)
        # 8 ms fades on both sides of a splice, always in the gap between clauses.
        k = sr*8//1000
        ramp = np.linspace(0, 1, k)
        z[:k] *= ramp
        z[-k:] *= ramp[::-1]
        blocks.append(z)
    require(nxt == len(phrases[key])+1, "未覆盖全部字幕")
    output = np.rint(np.concatenate(blocks)).astype("<i2")
    buf = BytesIO()
    with wave.open(buf, "wb") as w:
        w.setparams((1, 2, rate, 0, "NONE", "NONE"))
        w.writeframes(output.tobytes())
    data = buf.getvalue()
    out = RAW/f"{number:02}-{number:02}-{checksum[:12]}-t{take:02}.wav"
    details = dict(episode=release.EP.name, model=model, take=take, spoken_sha256=checksum,
                   scripts={key: checksum}, duration=round(len(output)/rate, 6),
                   file_sha256=sha256(data).hexdigest(), edit=spec)
    return out, data, details


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    _, script, _, phrases, _ = release.read_source()
    edits = release.load(RECIPE)
    for key, spec in edits.items():
        out, data, info = compose(key, spec, script, phrases)
        side = out.with_suffix(".json")
        if out.exists() or side.exists():
            require(out.read_bytes() == data and release.load(side) == info, "请先递增剪辑版本，保留旧文件")
        elif args.write:
            with out.open("xb") as w:
                w.write(data)
            release.store(side, info)
        print(f"镜 {key}　{len(spec['parts'])} 段　{info['duration']:.3f} s")


if __name__ == "__main__":
    main()

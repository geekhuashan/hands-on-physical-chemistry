"""Measure the AAC chain locally. Save gain only for the exact selected 48 kHz master."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from course_chapters import location


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def write(path, value):
    tmp = path.with_suffix(".partial")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
    tmp.replace(path)


def levels(path):
    proc = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-v", "info", "-threads", "1",
         "-i", path, "-map", "0:a", "-af", "ebur128=peak=true:framelog=verbose", "-f", "null", "-"],
        text=True, capture_output=True, check=True,
    )
    report = proc.stderr.split("Summary:")[-1]
    integrated = float(re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", report)[-1])
    peak = float(re.findall(r"Peak:\s+(-?\d+(?:\.\d+)?) dBFS", report)[-1])
    return integrated, peak


def measure(n, save):
    ep = location(n)
    os.chdir(ep)
    sys.path.insert(0, str(ep.parent/"pipeline"))
    import finish
    import voice
    from settings import AUDIO, OUT

    path = ep/"studio/overrides.json"
    opts = load(path)
    manifest = ep/"renders/audio-sha256.txt"
    if (not manifest.is_file() or voice.audio_manifest() != manifest.read_text(encoding="utf8")
            or digest(manifest) != opts["reference_list_sha256"]):
        raise ValueError("逐镜录音已换，请先复核断句和混音来源")
    src = OUT/"voice.wav"
    fingerprint = digest(src)
    original, raw_peak = levels(src)
    target, ceiling = AUDIO["integrated_lufs"], AUDIO["true_peak_dbtp"]
    gain = round(target-original, 2)
    result = []
    # Run the same limiter as the final muxer without touching the current mix.
    try:
        with TemporaryDirectory(dir=OUT) as temp:
            finish.OUT = Path(temp)
            (finish.OUT/"voice.wav").symlink_to(src)
            sample = finish.OUT/"test.m4a"
            for _ in range(4):
                mix = dict(gain_db=gain, wav_sha256=fingerprint)
                write(finish.OUT/"mix.json", mix)
                subprocess.run(
                    ["ffmpeg", "-v", "error", "-nostdin", "-y", "-threads", "1", "-i", src,
                     "-af", finish.audio_filter(), "-ar", "48000", "-c:a", "aac", "-b:a", "160k", sample],
                    check=True,
                )
                integrated, peak = levels(sample)
                result.append(dict(gain=gain, integrated=integrated, peak=peak))
                if abs(integrated-target) <= .1 and peak <= ceiling:
                    break
                gain = round(gain + (-.2 if peak > ceiling else target-integrated), 2)
    finally:
        finish.OUT = OUT
    report = dict(source=[original, raw_peak], tests=result)
    print(ep.name, json.dumps(report), flush=True)
    if not (abs(target-integrated) <= .4 and peak <= ceiling):
        raise ValueError("需人工核对增益或限幅设置，未写入剪辑参数")
    if save:
        if (digest(src) != fingerprint or load(path) != opts
                or sha256(voice.audio_manifest().encode()).hexdigest() != opts["reference_list_sha256"]):
            raise ValueError("测量过程中剪辑发生变化，请再测一次")
        opts["mix_gain_db"] = mix["gain_db"]
        write(path, opts)
        # Keep the byte representation identical to voice.build() in the extracted project.
        tmp = OUT/"mix.partial"
        tmp.write_text(json.dumps(mix), encoding="utf8")
        tmp.replace(OUT/"mix.json")
        report_path = ep/"renders/editing/levels.json"
        report_path.parent.mkdir(parents=True, exist_ok=True)
        write(report_path, report)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=int)
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    measure(args.episode, args.save)

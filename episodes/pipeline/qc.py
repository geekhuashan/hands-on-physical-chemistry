"""Optional private-cut check. Compare the decoded movie to its narration and drawn frames."""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path.cwd() / "studio"))
from finish import check_master
from settings import AUDIO, FPS, OUT, RATE, SAMPLES_PER_FRAME, STEM, VIDEO
from timeline import load


def check_audio(movie, rows):
    with wave.open(str(OUT / "voice.wav")) as track:
        x = np.frombuffer(track.readframes(track.getnframes()), np.int16).astype(np.float32)
    decoded = subprocess.run(
        ["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-xerror", "-i", movie,
         "-map", "0:a", "-af", "ebur128=peak=true:framelog=verbose",
         "-ar", str(RATE), "-ac", "1", "-f", "s16le", "-"],
        check=True, capture_output=True,
    )
    y = np.frombuffer(decoded.stdout, np.int16).astype(np.float32)
    if len(x) != sum(row["frames"] for row in rows)*SAMPLES_PER_FRAME or abs(len(y)-len(x)) > 1024:
        raise ValueError("解码音频长度偏差超过一帧 AAC")
    report = decoded.stderr.decode(errors="replace")
    loudness = float(re.findall(r"I:\s+(-?\d+(?:\.\d+)?) LUFS", report)[-1])
    peak = float(re.findall(r"Peak:\s+(-?\d+(?:\.\d+)?) dBFS", report)[-1])
    print(f"成片响度 {loudness:.1f} LUFS，真峰值 {peak:.1f} dBTP", flush=True)
    if abs(loudness-AUDIO["integrated_lufs"]) > .5 or peak > AUDIO["true_peak_dbtp"]:
        raise ValueError("成片响度或峰值未达到系列目标，请复听和复测")
    # Estimate lag to millisecond precision about the expected start of each shot.
    ms = RATE // 1000
    for row in rows:
        off = round(row["start"]*RATE)
        first, last = off + 40*ms, off + row["frames"]*SAMPLES_PER_FRAME - 40*ms
        a = x[first:last]
        scores = []
        for shift in range(-8, 9):
            b = y[first+shift*ms:last+shift*ms]
            denominator = np.sqrt((a*a).sum() * (b*b).sum())
            scores.append(((a*b).sum()/denominator if denominator else 0, shift))
        coefficient, lag = max(scores)
        if lag or coefficient < .9:
            raise ValueError(f"请复听镜头 {row['id']}，波形时移 {lag} ms，相关系数 {coefficient:.3f}")
    print(f"{len(rows)} 段旁白在毫秒精度内对齐", flush=True)


def selection(indices):
    # Balance the expression tree to avoid FFmpeg's parser recursion limit on long cuts.
    if len(indices) == 1:
        return f"eq(n\\,{indices[0]})"
    middle = len(indices) // 2
    return f"({selection(indices[:middle])}+{selection(indices[middle:])})"


def check_frames(movie, rows, draw_frame=None):
    if draw_frame is None:
        from art import frame as draw_frame
    samples = {}
    for row in rows:
        base = round(row["start"]*FPS)
        points = [round((a+b)*FPS/2) for a,b,_ in row["cues"]]
        for index in [0, *points, row["frames"]-1]:
            samples[base+index] = (row, index / FPS)
    w, h = 480, 270
    filters = "select="+selection(sorted(samples))+f",scale={w}:{h}:flags=area"
    args = ["ffmpeg", "-nostdin", "-loglevel", "error", "-xerror", "-threads", "3", "-i", movie,
            "-map", "0:v", "-vf", filters, "-fps_mode", "passthrough", "-pix_fmt", "rgb24",
            "-f", "rawvideo", "-"]
    shape = VIDEO["width"], VIDEO["height"]
    checked = []
    with subprocess.Popen(args, stdout=subprocess.PIPE) as proc:
        for n in sorted(samples):
            raw = proc.stdout.read(w*h*3)
            if len(raw) != w*h*3:
                raise ValueError(f"解码提前结束，缺少帧 {n}")
            image = np.frombuffer(raw, np.uint8).reshape((h,w,3))
            row, seconds = samples[n]
            surface = draw_frame(row, seconds)
            reference = Image.frombytes("RGB", shape, bytes(surface.get_data()), "raw", "BGRX")
            smaller = reference.resize((w,h), Image.Resampling.BOX)
            diff = np.abs(image.astype(np.float32) - np.asarray(smaller))
            # Allow for H.264 and RGB ↔ YUV round trips. Inspect the subtitle band separately.
            if diff.mean() > 5 or diff[230:].mean() > 6:
                checked.append(n)
        if proc.stdout.read() or proc.wait():
            raise ValueError("视频解码或取样数量有误")
    if checked:
        raise ValueError(f"请复核与绘图源差异过大的帧 {checked}")
    print(f"检查了每镜首尾和每条字幕中点，共 {len(samples)} 帧")


def main(draw_frame=None):
    rows = load(OUT / "timeline.json")
    movie = OUT / f"{STEM}.mp4"
    check_master(movie, rows)
    if rows != json.loads((Path.cwd() / "timeline/beats.json").read_text(encoding="utf-8")):
        raise ValueError("实际时间线与核准版本不同")
    check_audio(movie, rows)
    check_frames(movie, rows, draw_frame)


if __name__ == "__main__":
    main()

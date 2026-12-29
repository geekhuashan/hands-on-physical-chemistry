"""Read one delivered film end to end. Numerical flags are prompts for viewing, not verdicts.

Usage: python3 -B tools/review_cut.py <episode directory> <movie> [--srt PATH --vtt PATH] [--close-card]
Dependencies: FFmpeg, ffprobe and NumPy. The JSON report contains no media or file paths.
"""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

import numpy as np

FPS = 30
RATE = 48000
WIDTH, HEIGHT = 320, 180
BASE = ["ffmpeg", "-nostdin", "-xerror", "-threads", "2", "-filter_threads", "1"]


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def stamp(s, sep):
    minutes, ms = divmod(round(s*1000), 60000)
    return f"{minutes//60:02}:{minutes%60:02}:{ms//1000:02}{sep}{ms%1000:03}"


def caption_text(rows, web):
    sep = "." if web else ","
    text = ["WEBVTT\n\n"] if web else []
    for r in rows:
        for a, b, s in r["cues"]:
            slot = f"{stamp(r['start']+a, sep)} --> {stamp(r['start']+b, sep)}"
            text.append(f"{len(text) + (0 if web else 1)}\n{slot}\n{s}\n\n")
    return "".join(text)


def check_rows(plan, rows):
    frames = count = 0
    for n, r in enumerate(rows, 1):
        if (r["id"] != n or abs(r["start"]*FPS-frames) > 1e-5
                or not r["cues"] or not isinstance(r["frames"], int) or r["frames"] < 1):
            raise ValueError(f"镜头 {n} 的起点、编号、时长或字幕无效")
        prev = 0
        for a, b, text in r["cues"]:
            if not prev <= a < b <= r["frames"]/FPS or not text.strip():
                raise ValueError(f"镜头 {n} 字幕重叠、越界或空白")
            prev = b
            count += 1
        frames += r["frames"]
    starts = [j for j, _ in plan["chapters"]]
    if not rows or not starts or starts[0] != 1 or starts != sorted(set(starts)) or starts[-1] > len(rows):
        raise ValueError("章节顺序或首镜错误")
    return frames, count


def ranges(flags, hz, min_seconds):
    values = np.asarray(flags, dtype=np.int8)
    edges = np.flatnonzero(np.diff(np.r_[0, values, 0])).reshape(-1, 2)
    return [[round(float(a)/hz, 3), round(float(b)/hz, 3)]
            for a, b in edges if b-a >= hz*min_seconds]


def visual(stream, frames):
    """Decode every frame. Ignore header/speech band only for the stillness indicator."""
    size, dark, idle = WIDTH*HEIGHT, [], []
    anchor = None
    for i in range(frames):
        data = stream.read(size)
        if len(data) != size:
            raise ValueError(f"少帧或解码提前中断，首个缺帧为 {i}")
        img = np.frombuffer(data, np.uint8).reshape(HEIGHT, WIDTH)
        dark.append(img.max() < 14)
        crop = img[20:151, 5:-5].astype(np.int16)
        # Compare to a fixed start until it moves. Comparing only adjacent frames
        # would call a slowly advancing piston stationary.
        hold = anchor is not None and np.count_nonzero(np.abs(crop-anchor) > 10) < 24
        if not hold:
            anchor = crop
        idle.append(hold)
    if stream.read(1):
        raise ValueError("视频比所选时间线长")
    return dict(frames=frames, black=ranges(dark, FPS, 1/FPS), still=ranges(idle, FPS, 4))


def image_pass(movie, frames):
    cmd = BASE + ["-loglevel", "error", "-i", movie, "-map", "0:v:0", "-an",
                  "-vf", f"scale={WIDTH}:{HEIGHT}:flags=area,format=gray",
                  "-fps_mode", "passthrough", "-f", "rawvideo", "-"]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as proc:
        try:
            data = visual(proc.stdout, frames)
        except BaseException:
            proc.terminate()
            raise
        if proc.wait():
            raise ValueError("视频解码失败")
        return data


def sound_pass(movie, frames):
    cmd = BASE + ["-hide_banner", "-nostats", "-loglevel", "info", "-i", movie,
                  "-map", "0:a:0", "-vn", "-af", "ebur128=peak=true:framelog=verbose",
                  "-ar", str(RATE), "-ac", "1", "-f", "s16le", "-"]
    run = subprocess.run(cmd, capture_output=True, check=True)
    report = run.stderr.decode(errors="replace")
    pcm = np.frombuffer(run.stdout, dtype="<i2")
    delta = len(pcm)-frames*(RATE//FPS)
    window = RATE//100
    x = pcm[:len(pcm)//window*window].reshape(-1, window).astype(np.float32) / 32768
    quiet = np.mean(x*x, axis=1) < 10**(-49/10)
    if not len(x) or quiet.all():
        raise ValueError("音轨为空或全程静音")
    return dict(samples=len(pcm), deltaSamples=delta,
                integratedLUFS=float(re.findall(r"I:\s+(-?[\d.]+) LUFS", report)[-1]),
                peakDBTP=float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", report)[-1]),
                quiet=ranges(quiet, 100, 1.4))


def gold_dot_spans(data, first, frames):
    """Find the stationary round cap before gasboard.close_card draws its underline.

    At 1920 x 1080 the gold underline starts at (127.2, 630). Confirm gold
    there but not immediately to its right. Allow five frames for a moving
    stroke, and treat any persistent dot as a prompt for visual inspection.
    """
    if first < 0 or first >= frames or len(data) != (frames-first)*76*24*3:
        raise ValueError("片尾裁切的帧数与时间线不一致")
    pixels = np.frombuffer(data, np.uint8).reshape(-1, 24, 76, 3)
    r, g, b = pixels.astype(np.int16).transpose(3, 0, 1, 2)
    gold = (r > 175) & (g > 130) & (r-b > 55) & (g-b > 18)
    cap = gold[:, 8:16, 11:20].sum((1, 2)) > 14
    bar = gold[:, 8:16, 23:34].sum((1, 2)) >= 6
    # Return absolute half-open intervals in seconds, including a cap that
    # survives to the last frame. Add the offset before rounding.
    return [[round((first+a)/FPS, 3), round((first+b)/FPS, 3)]
            for a, b in ranges(cap & ~bar, 1, 6)]


def close_card_pass(movie, first, frames, size):
    if tuple(size) != (1920, 1080):
        raise ValueError("仅支持 1920 × 1080 的片尾下划线检查")
    cmd = BASE + ["-loglevel", "error", "-ss", f"{first/FPS:.8f}", "-i", movie,
                  "-map", "0:v:0", "-an", "-vf", "crop=76:24:112:618,format=rgb24",
                  "-fps_mode", "passthrough", "-f", "rawvideo", "-"]
    return gold_dot_spans(subprocess.check_output(cmd), first, frames)


def inspect(episode, movie, srt=None, vtt=None, close_card=False):
    plan = load(episode/"studio/production.json")
    rows = load(episode/"timeline/beats.json")
    if episode.name != plan["episode"]:
        raise ValueError("视频工程和制作目录不一致")
    frames, count = check_rows(plan, rows)
    if plan["episode"].startswith("ep013-"):
        if plan.get("version") != "v2.0.0" or (len(rows), count) != (19, 100):
            raise ValueError("第 13 集只复查 v2.0.0")
        silent = load(episode/"timeline/beats-silent.json")
        if [[c[2] for c in r["cues"]] for r in silent] != [[c[2] for c in r["cues"]] for r in rows]:
            raise ValueError("第 13 集新版的原句或断句发生变化")
    probe = json.loads(subprocess.check_output(
        ["ffprobe", "-v", "error", "-of", "json", "-show_streams", "-show_chapters", movie]))
    video, = [s for s in probe["streams"] if s["codec_type"] == "video"]
    audio, = [s for s in probe["streams"] if s["codec_type"] == "audio"]
    if Fraction(video["avg_frame_rate"]) != FPS or int(video["nb_frames"]) != frames:
        raise ValueError("片源与时间线的帧率或帧数不一致")
    chapters = probe["chapters"]
    match = len(chapters) == len(plan["chapters"]) and all(
        abs(float(c["start_time"])-rows[j-1]["start"]) < .002 and c.get("tags", {}).get("title") == title
        for c, (j, title) in zip(chapters, plan["chapters"])
    )
    subs = {}
    for ext, path in [("srt", srt), ("vtt", vtt)]:
        subs[ext] = None if path is None else (
            path.read_text(encoding="utf-8-sig").strip() == caption_text(rows, ext=="vtt").strip()
        )
    result = dict(episode=plan["episode"], version=plan.get("version"), shots=len(rows), cues=count,
                sha256=sha256(movie.read_bytes()).hexdigest(), duration=round(frames/FPS, 3),
                resolution=[video["width"], video["height"]], sampleRate=int(audio["sample_rate"]),
                fps=FPS, chapters=len(chapters), chaptersMatch=match, captions=subs,
                video=image_pass(movie, frames), audio=sound_pass(movie, frames))
    if close_card:
        result["video"]["closeCardDot"] = close_card_pass(
            movie, frames-rows[-1]["frames"], frames, result["resolution"])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("episode", type=Path)
    parser.add_argument("movie", type=Path)
    parser.add_argument("--srt", type=Path)
    parser.add_argument("--vtt", type=Path)
    parser.add_argument("--close-card", action="store_true",
                        help="检查末镜左侧下划线起点是否滞留黄点（1080p）")
    args = parser.parse_args()
    print(json.dumps(inspect(**vars(args)), ensure_ascii=False, indent=2))

"""Mux checked shots and a synchronized voice track. Private archiving is opt-in."""

import argparse
import json
import subprocess
import wave
from hashlib import sha256
from zipfile import ZIP_DEFLATED, ZipFile

from settings import (
    AUDIO,
    CHAPTERS,
    COUNT,
    FPS,
    OUT,
    RATE,
    ROOT,
    SAMPLES_PER_FRAME,
    STUDIO,
    STYLE,
    STYLE_DIR,
    TAKES,
    VIDEO,
)
from timeline import load, validate


def probe(path):
    output = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-show_chapters",
            "-show_streams",
            "-of",
            "json",
            path,
        ]
    )
    return json.loads(output)


def video_ok(stream, frames):
    return (
        stream["codec_name"] == "h264"
        and stream["width"] == VIDEO["width"]
        and stream["height"] == VIDEO["height"]
        and stream["r_frame_rate"] == f"{FPS}/1"
        and int(stream["nb_frames"]) == frames
        and abs(float(stream["duration"]) - frames / FPS) < 0.001
    )


def check_master(path, rows):
    frames = validate(rows)
    info = probe(path)
    video, audio = info["streams"][:2]
    if not video_ok(video, frames) or audio["codec_name"] != "aac":
        raise ValueError("成片编码、画幅或帧数有误")
    if (
        int(audio["sample_rate"]) != RATE
        or abs(float(audio["duration"]) - frames / FPS) > 1 / FPS
    ):
        raise ValueError("音轨采样率或长度有误")
    if len(info["chapters"]) != len(CHAPTERS):
        raise ValueError("章节数量不符")
    for chapter, (i, title) in zip(info["chapters"], CHAPTERS):
        if (
            chapter["tags"]["title"] != title
            or abs(float(chapter["start_time"]) - rows[i - 1]["start"]) > 0.001
        ):
            raise ValueError(f"章节错误 {title}")


def mux(rows):
    frames = validate(rows)
    for row in rows:
        path = OUT / f"{row['id']:02}.mp4"
        if not path.is_file() or not video_ok(probe(path)["streams"][0], row["frames"]):
            raise ValueError(f"请重新渲染 {path.name}")
    with wave.open(str(OUT / "voice.wav"), "rb") as track:
        if (
            track.getnframes() != frames * SAMPLES_PER_FRAME
            or track.getframerate() != RATE
            or track.getnchannels() != 1
        ):
            raise ValueError("请重新生成整轨旁白")
    (OUT / "list.txt").write_text(
        "".join(f"file '{r['id']:02}.mp4'\n" for r in rows), encoding="utf-8"
    )
    meta = f";FFMETADATA1\ntitle={STYLE['series']} 001 · 蜡烛烧短了，针筒压顶了\n"
    for j, (n, title) in enumerate(CHAPTERS):
        start = round(rows[n - 1]["start"] * FPS)
        end = (
            round(rows[CHAPTERS[j + 1][0] - 1]["start"] * FPS)
            if j + 1 < len(CHAPTERS)
            else frames
        )
        meta += (
            f"[CHAPTER]\nTIMEBASE=1/{FPS}\nSTART={start}\nEND={end}\ntitle={title}\n"
        )
    (OUT / "chapters.txt").write_text(meta, encoding="utf-8")
    loudness = f"loudnorm=I={AUDIO['integrated_lufs']}:TP={AUDIO['true_peak_dbtp']}:LRA={AUDIO['loudness_range_lu']}"
    target = OUT / "ep01.mp4"
    temporary = target.with_suffix(".part.mp4")
    subprocess.run(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            OUT / "list.txt",
            "-i",
            OUT / "voice.wav",
            "-i",
            OUT / "chapters.txt",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-map_metadata",
            "2",
            "-map_chapters",
            "2",
            "-c:v",
            "copy",
            "-af",
            loudness,
            "-ar",
            str(RATE),
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-movflags",
            "+faststart",
            temporary,
        ],
        check=True,
    )
    check_master(temporary, rows)
    temporary.replace(target)
    print(f"{frames} frames, {frames / FPS:.3f} s, {len(CHAPTERS)} chapters")


def archive():
    """Keep the private package limited to named inputs, even in a reused checkout."""
    sources = [
        "README.md",
        "script.tsv",
        "overrides.json",
        "art.py",
        "cover.py",
        "settings.py",
        "timeline.py",
        "voice.py",
        "gemini_tts.py",
        "finish.py",
        "publish.py",
        "test_studio.py",
    ]
    target = OUT / "ep01-studio.zip"
    part = target.with_suffix(".part")
    hashes = []
    with ZipFile(part, "w", ZIP_DEFLATED) as z:
        for name in sources:
            z.write(STUDIO / name, "studio/" + name)
        for name in [
            "README.md",
            "episode.yaml",
            "assets-manifest.yaml",
            "timeline/beats.json",
        ]:
            z.write(ROOT / name, name)
        for name in ["style.json", "STYLE.md"]:
            z.write(STYLE_DIR / name, name)
        license_path = ROOT / "LICENSES.md"
        if not license_path.is_file():
            license_path = ROOT.parents[1] / "LICENSES.md"
        z.write(license_path, "LICENSES.md")
        for name in [
            "timeline.json",
            "lines.tsv",
            "ep01.srt",
            "ep01.vtt",
            "chapters.txt",
        ]:
            z.write(OUT / name, "renders/master/" + name)
        for i in range(1, COUNT + 1):
            path = TAKES / f"{i:02}.wav"
            archive_name = "renders/voice/" + path.name
            data = path.read_bytes()
            z.writestr(archive_name, data)
            hashes.append(f"{sha256(data).hexdigest()}  {archive_name}\n")
        z.writestr("renders/audio-sha256.txt", "".join(hashes))
    part.replace(target)
    print("Private archive includes the recorded voice tracks.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive",
        action="store_true",
        help="Also build a private ZIP containing all 39 recordings",
    )
    args = parser.parse_args()
    mux(load(OUT / "timeline.json"))
    if args.archive:
        archive()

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
    STEM,
    STUDIO_FILES,
    TITLE,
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


def audio_filter():
    """Use the original gain only on a verified legacy rebuild; never normalize a revision."""
    levels = OUT / "mix.json"
    mix = json.loads(levels.read_text(encoding="utf-8")) if levels.exists() else {}
    if mix and mix["wav_sha256"] == sha256((OUT / "voice.wav").read_bytes()).hexdigest():
        gain = float(mix["gain_db"])
        if not -24 <= gain <= 24:
            raise ValueError("请核对混音增益")
        # Oversample for a short lookahead limiter, leaving headroom for AAC encoding.
        limit = 10 ** ((AUDIO["true_peak_dbtp"] - 0.71) / 20)
        return (f"aresample=192000,volume={gain}dB,"
                f"alimiter=limit={limit:.3f}:attack=3:release=45:level=0:latency=1,aresample={RATE}")
    ledger=ROOT/"timeline/revisions.json"
    if ledger.is_file() and json.loads(ledger.read_text(encoding="utf8")).get("schema")==1:
        raise ValueError("本版旁白已按镜锁定，请用 tools/revise.py --shot 镜号 --voice 补录")
    return (f"loudnorm=I={AUDIO['integrated_lufs']}:TP={AUDIO['true_peak_dbtp']}"
            f":LRA={AUDIO['loudness_range_lu']}")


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
    meta = f";FFMETADATA1\ntitle={STYLE['series']} {TITLE}\n"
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
    loudness = audio_filter()
    target = OUT / f"{STEM}.mp4"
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
    sources = ["README.md", "script.tsv", "overrides.json", "art.py", "cover.py",
               "test_studio.py", *STUDIO_FILES]
    target = OUT / f"{STEM}-studio.zip"
    part = target.with_suffix(".part")
    hashes = []
    with ZipFile(part, "w", ZIP_DEFLATED) as z:
        for name in ("__init__.py", "contract.py", "qc.py", "settings.py", "gemini_tts.py", "voice.py", "timeline.py",
                     "finish.py", "publish.py", "web.py", "graphics.py"):
            z.write(STYLE_DIR / "pipeline" / name, "pipeline/" + name)
        for name in sources:
            z.write(STUDIO / name, "studio/" + name)
        for name in [
            "README.md",
            "episode.yaml",
            "assets-manifest.yaml",
            "timeline/beats.json",
        ]:
            z.write(ROOT / name, name)
        if (ROOT / "timeline/chapters.json").is_file():
            z.write(ROOT / "timeline/chapters.json", "timeline/chapters.json")
        for name in ["style.json", "STYLE.md", "PRODUCTION.md"]:
            z.write(STYLE_DIR / name, name)
        license_path = ROOT / "LICENSES.md"
        if not license_path.is_file():
            license_path = ROOT.parents[1] / "LICENSES.md"
        z.write(license_path, "LICENSES.md")
        for name in [
            "timeline.json",
            "lines.tsv",
            f"{STEM}.srt",
            f"{STEM}.vtt",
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--archive",
        action="store_true",
        help="Also build a private ZIP containing the selected recordings",
    )
    args = parser.parse_args()
    mux(load(OUT / "timeline.json"))
    if args.archive:
        archive()


if __name__ == "__main__":
    main()

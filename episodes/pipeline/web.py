"""Encode the authorized public edition without exporting any voice stems."""

import argparse
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from finish import audio_filter, check_master
from publish import digest, verify
from settings import FPS, OUT, PLAN, RATE, STEM
from timeline import load


def encode(destination: Path):
    if destination.exists():
        raise FileExistsError("请选择一个新的发布目录")
    verify()
    rows = load(OUT / "timeline.json")
    loudness = audio_filter()
    # Two-pass H.264 keeps the complete 1080p cut within the static host's 25 MiB limit.
    with TemporaryDirectory(dir=OUT) as work:
        video = Path(work) / f"{STEM}.mp4"
        source = [
            "ffmpeg", "-nostdin", "-hide_banner", "-v", "warning",
            "-threads", "2", "-i", OUT / f"{STEM}.mp4",
        ]
        seconds = sum(row["frames"] for row in rows) / FPS
        # Reserve mux overhead and 96 kbit/s for audio. A short lesson can keep more detail.
        kbps = min(int(PLAN.get('webKbps', 4000)), int(24 * 1024 * 1024 * 8 / seconds / 1000) - 96)
        if kbps < 180:
            raise ValueError("本集较长，请先评估播放画质和托管容量")
        encoder = [
            "-c:v", "libx264", "-threads", "3", "-preset", "slow",
            "-b:v", f"{kbps}k", "-pix_fmt", "yuv420p", "-g", "150",
        ]
        log = Path(work) / "web"
        subprocess.run(
            [*source, "-map", "0:v:0", "-an", *encoder, "-pass", "1",
             "-passlogfile", log, "-f", "null", "-"],
            check=True,
        )
        subprocess.run(
            [*source, "-i", OUT / "voice.wav", "-map", "0:v:0", "-map", "1:a:0",
             "-map_metadata", "0", "-map_chapters", "0", *encoder, "-pass", "2",
             "-passlogfile", log, "-af", loudness, "-ar", str(RATE),
             "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", video],
            check=True,
        )
        check_master(video, rows)
        if video.stat().st_size > 25 * 1024 * 1024:
            raise ValueError("文件超出单个静态资源上限")
        subprocess.run(
            ["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", video,
             "-map", "0:v", "-map", "0:a", "-f", "null", "-"],
            check=True,
        )
        destination.mkdir(mode=0o700, parents=True, exist_ok=False)
        for item in (video, OUT / "cover.png", OUT / f"{STEM}.srt", OUT / f"{STEM}.vtt"):
            copy = destination / item.name
            shutil.copyfile(item, copy)
            checksum = digest(copy)
            if checksum != digest(item):
                raise ValueError(f"文件校验失败 {item.name}")
            print(checksum, item.name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    encode(parser.parse_args().destination)


if __name__ == "__main__":
    main()

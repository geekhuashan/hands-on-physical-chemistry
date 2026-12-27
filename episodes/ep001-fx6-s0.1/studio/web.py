"""Encode the authorized public edition without exporting any voice stems."""

import argparse
import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from finish import check_master
from publish import digest, verify
from settings import AUDIO, OUT, RATE
from timeline import load


def encode(destination: Path):
    if destination.exists():
        raise FileExistsError("请选择一个新的发布目录")
    verify()
    rows = load(OUT / "timeline.json")
    loudness = (
        f"loudnorm=I={AUDIO['integrated_lufs']}:TP={AUDIO['true_peak_dbtp']}"
        f":LRA={AUDIO['loudness_range_lu']}"
    )
    # Two-pass H.264 keeps the complete 1080p cut within the static host's 25 MiB limit.
    with TemporaryDirectory(dir=OUT) as work:
        video = Path(work) / "ep01.mp4"
        source = [
            "ffmpeg", "-nostdin", "-hide_banner", "-v", "warning",
            "-threads", "2", "-i", OUT / "ep01.mp4",
        ]
        encoder = [
            "-c:v", "libx264", "-threads", "3", "-preset", "slow",
            "-b:v", "328k", "-pix_fmt", "yuv420p", "-g", "150",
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
        for item in (video, OUT / "cover.png", OUT / "ep01.srt", OUT / "ep01.vtt"):
            copy = destination / item.name
            shutil.copyfile(item, copy)
            checksum = digest(copy)
            if checksum != digest(item):
                raise ValueError(f"文件校验失败 {item.name}")
            print(checksum, item.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    encode(parser.parse_args().destination)

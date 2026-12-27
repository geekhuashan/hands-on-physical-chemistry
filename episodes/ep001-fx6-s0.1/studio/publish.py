"""Verify the cut and optionally copy files to a local folder. Never uploads files."""

import argparse
import hashlib
import subprocess
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile

from finish import check_master
from settings import COUNT, OUT
from timeline import captions, load


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def verify():
    rows = load(OUT / "timeline.json")
    video = OUT / "ep01.mp4"
    check_master(video, rows)
    for ext in ("srt", "vtt"):
        if (OUT / f"ep01.{ext}").read_text(encoding="utf-8") != captions(rows, ext):
            raise ValueError(f"{ext} 与实际时间线不一致")
    lines = (OUT / "lines.tsv").read_text(encoding="utf-8").splitlines()
    expected = [
        (f"{r['id']:02}-{j:02}", cue[2])
        for r in rows
        for j, cue in enumerate(r["cues"], 1)
    ]
    if len(lines) != len(expected):
        raise ValueError("逐句索引长度不符")
    for line, (cue_id, text) in zip(lines, expected):
        key, s = line.split("\t")
        if key != cue_id or s.rstrip("，。") != text:
            raise ValueError(f"请检查字幕 {cue_id}")
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "3",
            "-i",
            video,
            "-map",
            "0:v",
            "-map",
            "0:a",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    print(
        f"Verified {len(rows)} beats, {len(lines)} cues, {sum(r['frames'] for r in rows)} frames."
    )


def collect(dest, private=False):
    names = ["ep01.mp4", "cover.png", "ep01.srt", "ep01.vtt"]
    if private:
        names += ["voice.wav", "ep01-studio.zip", "lines.tsv", "timeline.json"]
        with ZipFile(OUT / "ep01-studio.zip") as z:
            if z.testzip() or sum(n.endswith(".wav") for n in z.namelist()) != COUNT:
                raise ValueError("请重新生成工程包")
            for f in ("timeline.json", "ep01.srt", "ep01.vtt", "lines.tsv"):
                if z.read("renders/master/" + f) != (OUT / f).read_bytes():
                    raise ValueError("备份中的时间线已过期，请重新生成工程包")
    sums = {n: digest(OUT / n) for n in names}
    dest.mkdir(mode=0o700, parents=True, exist_ok=False)
    for name, expected in sums.items():
        target = dest / name
        copyfile(OUT / name, target)
        if digest(target) != expected:
            raise OSError(f"{name} 复制校验未通过")
    (dest / "ep01-checksums.txt").write_text(
        "".join(f"{value}  {name}\n" for name, value in sums.items()), encoding="utf-8"
    )
    print(f"Verified local copy in {dest}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "directory",
        nargs="?",
        type=Path,
        help="New local directory for verified copies",
    )
    parser.add_argument(
        "--private",
        action="store_true",
        help="Include private voice WAV and studio ZIP in the copy",
    )
    args = parser.parse_args()
    if args.private and not args.directory:
        parser.error("--private 需要指定本地导出目录")
    verify()
    if args.directory:
        collect(args.directory, args.private)

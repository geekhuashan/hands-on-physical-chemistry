"""Check the public cut and export captions without the private recordings."""

import argparse
import itertools
import json
import re

from settings import CHAPTERS, COUNT, FPS, OUT, REFERENCE, read_script


def stamp(t, separator="."):
    seconds, ms = divmod(round(t * 1000), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}{separator}{ms:03}"


def validate(rows):
    script = read_script()
    if [r["id"] for r in rows] != list(range(1, COUNT + 1)):
        raise ValueError("镜头编号必须完整且连续")
    if CHAPTERS[0][0] != 1 or not all(
        a[0] < b[0] <= COUNT for a, b in itertools.pairwise(CHAPTERS)
    ):
        raise ValueError("章节起点不正确")
    pos = 0
    for r, (_, text, _) in zip(rows, script):
        i = r["id"]
        if (
            abs(r["start"] - pos / FPS) > 1e-7
            or not isinstance(r["frames"], int)
            or r["frames"] < 1
        ):
            raise ValueError(f"beat-{i:02} 起点或帧数错误")
        previous = 0
        for start, end, caption in r["cues"]:
            if not previous <= start < end <= r["frames"] / FPS or not caption.strip():
                raise ValueError(f"beat-{i:02} 字幕重叠、为空或超出画面")
            previous = end
        joined = "".join(c[2] for c in r["cues"])
        if re.sub("[，。]", "", joined) != re.sub("[，。]", "", text):
            raise ValueError(f"beat-{i:02} 字幕与旁白文稿不一致，请重新构建时间线")
        pos += r["frames"]
    return pos


def load(path=None):
    if path is None:
        local = OUT / "timeline.json"
        path = local if local.is_file() else REFERENCE
    rows = json.loads(path.read_text(encoding="utf-8"))
    validate(rows)
    return rows


def captions(rows, ext):
    separator = "," if ext == "srt" else "."
    out = ["WEBVTT\n\n"] if ext == "vtt" else []
    num = 0
    for r in rows:
        for t, u, text in r["cues"]:
            num += 1
            start, end = (stamp(r["start"] + v, separator) for v in (t, u))
            out.append(f"{num}\n{start} --> {end}\n{text}\n\n")
    return "".join(out)


def export(rows, dest):
    dest.mkdir(parents=True, exist_ok=True)
    for ext in ["vtt", "srt"]:
        (dest / f"ep01.{ext}").write_text(captions(rows, ext), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--export",
        action="store_true",
        help="Write the reference SRT and VTT to renders/reference",
    )
    args = parser.parse_args()
    rows = load(REFERENCE)
    pos = validate(rows)
    print(
        f"{len(rows)} beats, {pos} frames, {pos / FPS:.3f} s, {sum(len(r['cues']) for r in rows)} cues, {len(CHAPTERS)} chapters"
    )
    if args.export:
        export(rows, OUT.parent / "reference")


if __name__ == "__main__":
    main()

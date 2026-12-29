"""Check the public cut and export captions without the private recordings."""

import argparse
import json

if __package__:
    from .contract import validate_timing
else:
    from contract import validate_timing
from settings import CHAPTERS, COUNT, FPS, OUT, REFERENCE, STEM, read_script


def stamp(t, separator="."):
    seconds, ms = divmod(round(t * 1000), 1000)
    minutes, seconds = divmod(seconds, 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{seconds:02}{separator}{ms:03}"


def validate(rows):
    return validate_timing(rows, read_script(), FPS, CHAPTERS)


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
        (dest / f"{STEM}.{ext}").write_text(captions(rows, ext), encoding="utf-8")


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

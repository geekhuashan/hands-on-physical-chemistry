"""EP016. From the episode directory run python3 -B studio/cut.py --help."""

import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from settings import FPS, PLAN, PRIVATE, ROOT, STYLE, read_script
from contract import chapter_map
from timeline import export, stamp

OUT = PRIVATE / "silent"
REF = ROOT / "timeline" / "beats-silent.json"
CHAPTERS = ROOT / "timeline" / "chapters-silent.json"


def estimated():
    """One clock for the animation, burned captions, separate captions and chapters."""
    # Revised silence uses original timings for all untouched voice sources.
    return json.loads(REF.read_text(encoding="utf8"))


def checked(rows):
    expected = [
        [p.rstrip("，。") for p in re.findall(r"[^，。？！]+[，。？！]", text)]
        for _, text, _ in read_script()
    ]
    if [[c[2] for c in r["cues"]] for r in rows] != expected:
        raise ValueError("分句与画面触发次序不同，配音只能调整起止时刻")
    if len(rows) != len(PLAN["shots"]):
        raise ValueError("画面数量与逐镜稿不符")
    return chapter_map(PLAN, PLAN["headings"], rows, read_script(), FPS)


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf8")


def join(rows, chapters):
    # Use relative names generated from validated IDs, never an arbitrary concat list.
    entries = []
    metadata = [";FFMETADATA1", "title=" + PLAN["title"] + " · 无声校读版"]
    for r in rows:
        name = f"{r['id']:02}.mp4"
        n = subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-select_streams",
                "v:0",
                "-show_entries",
                "stream=nb_frames",
                "-of",
                "csv=p=0",
                str(OUT / name),
            ]
        )
        if int(n) != r["frames"]:
            raise ValueError(f"{name} 帧数不符，请重画")
        entries.append("file " + name)
        # Avoid per-segment MP4 duration rounding in ffmpeg's concat demuxer.
        entries.append(f"duration {r['frames'] / FPS:.9f}")
    starts = [c["startMs"] for c in chapters["chapters"]] + [chapters["durationMs"]]
    for c, a, b in zip(chapters["chapters"], starts[:-1], starts[1:], strict=True):
        metadata.extend(["[CHAPTER]", "TIMEBASE=1/1000", f"START={a}", f"END={b}", "title=" + c["title"]])
    (OUT / "parts.txt").write_text("\n".join(entries) + "\n", encoding="utf8")
    (OUT / "tags.txt").write_text("\n".join(metadata) + "\n", encoding="utf8")
    subprocess.run(
        [
            "ffmpeg",
            "-v",
            "error",
            "-y",
            "-f",
            "concat",
            "-i",
            "parts.txt",
            "-i",
            "tags.txt",
            "-map",
            "0:v:0",
            "-map_metadata",
            "1",
            "-map_chapters",
            "1",
            "-an",
            "-c:v",
            "copy",
            "-movflags",
            "+faststart",
            "partial.mp4",
        ],
        check=True,
        cwd=OUT,
    )
    (OUT / "partial.mp4").replace(OUT / "ep16-silent.mp4")
    export(rows, OUT)
    save(OUT / "chapters.json", chapters)


def main():
    if "shotIds" in PLAN:
        raise SystemExit("固定镜号版用仓库根目录 tools/revise.py 16，校读加 --silent")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("action", choices=["plan", "check", "stills", "shot", "cover", "join"])
    p.add_argument("ids", type=int, nargs="*")
    p.add_argument(
        "--at",
        type=int,
        nargs="+",
        default=[15, 50, 93],
        help="still positions as percentages of each shot",
    )
    p.add_argument("--width", type=int, default=800)
    args = p.parse_args()
    rows = estimated()
    chapters = checked(rows)
    if args.action == "plan":
        save(REF, rows)
        save(CHAPTERS, chapters)
    if (
        json.loads(REF.read_text(encoding="utf8")) != rows
        or json.loads(CHAPTERS.read_text(encoding="utf8")) != chapters
    ):
        p.error("请核对逐镜稿与时间线，确认后运行 plan")
    if args.action in ("plan", "check"):
        for r, (title, _, _) in zip(rows, PLAN["shots"]):
            print(f"{r['id']:02}", stamp(r["start"]), f"{r['frames'] / FPS:.2f}", title)
        print(sum(r["frames"] for r in rows), chapters["durationMs"], sum(len(r["cues"]) for r in rows))
        return
    OUT.mkdir(parents=True, exist_ok=True)
    if args.action == "join":
        join(rows, chapters)
        return
    import graphics as g
    import art

    if len(art.SHOTS) != len(rows):
        p.error("画面和逐镜稿的数量不一致")
    if args.action == "cover":
        art.cover().write_to_png(str(OUT / "cover.png"))
        return
    ids = args.ids or range(1, len(rows) + 1)
    if not all(1 <= i <= len(rows) for i in ids):
        p.error("镜号超出范围")
    if args.action == "shot":
        g.OUT = OUT
        for i in ids:
            g.render(rows[i - 1], art.frame)
    else:
        if not all(0 <= n <= 100 for n in args.at):
            p.error("静帧百分比超出范围")
        g.W, g.H = args.width, round(args.width * 9 / 16)
        dest = OUT / "stills"
        dest.mkdir(exist_ok=True)
        for i in ids:
            row = rows[i - 1]
            for n in args.at:
                t = min(row["frames"] - 1, int(row["frames"] * n / 100)) / FPS
                art.frame(row, t).write_to_png(str(dest / f"{i:02}-{n:02}.png"))


if __name__ == "__main__":
    main()

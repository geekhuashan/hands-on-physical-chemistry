"""量每一镜的语速、画面字数、字号、文字重叠、出界和“只有字”的镜头。只读，不改文件。

python3 -B tools/legibility.py 145            # 只列超限的镜头
python3 -B tools/legibility.py 145 --shots 3 7 --all

字号按 1600 × 900 画布换算，字数不计顶栏和底部字幕。
程序只负责挑出可疑镜头，讲得对不对、好不好看仍要人看片。
"""
import argparse
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RATE, CHARS, SMALL, INK = 4.5, 150, 25, .5
TOP, BOTTOM = 105, 790


def collect(folder, at, report):
    import cairo
    import numpy as np

    os.chdir(folder)
    sys.path[:0] = [str(ROOT / "episodes/pipeline"), str(folder / "studio")]
    import graphics as g

    log, original, quiet = [], g.txt, False

    def txt(x, y, s, z=32, q=None, align=0, b=0, a=1, maxw=1450, serif=False):
        if s:
            thermal = sys.modules.get("thermal")
            seen = a * (thermal.visibility if thermal else 1)
            log.append((str(s), x, y, z, align, maxw, g.c.get_matrix(), seen))
        return None if quiet else original(x, y, s, z, q, align, b, a, maxw, serif)

    g.txt = txt  # Patch before the lesson imports it by name.
    import shotrender

    ruler = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 1, 1))
    ruler.select_font_face("Noto Sans CJK SC", 0, 0)
    timeline = folder / "timeline"
    voiced = (timeline / "beats.json").exists()
    rows = json.loads((timeline / ("beats.json" if voiced else "beats-silent.json")).read_text())
    plan = json.loads((folder / "studio/production.json").read_text())
    g.W, g.H, g.COUNT, g.voiced_cut, g.base_key = 800, 450, len(rows), voiced, None
    k, stills = 1600 / g.W, {}
    for name, row in zip(plan.get("shotIds") or [str(r["id"]) for r in rows], rows, strict=True):
        name = str(name)
        for part in at:
            log.clear()
            moment = (folder, plan, name, dict(row, position=row["id"]), row["frames"] / 30 * part, voiced)
            shotrender.draw_unit(*moment)
            boxes = []
            for s, x, y, z, align, maxw, m, seen in log:
                if seen < .35:
                    continue
                ruler.set_font_size(z)
                wide = ruler.text_extents(s).width
                fit = min(1, maxw / max(wide, 1))
                size = z * fit * (m.xx**2 + m.yx**2)**.5 * k
                left, wide = x - wide * fit * (align + 1) / 2, wide * fit
                x0, x1 = ((m.xx * v + m.xy * y + m.x0) * k for v in (left, left + wide))
                mid = (m.yx * x + m.yy * y + m.y0) * k
                if mid + size * .42 > TOP and mid - size * .42 < BOTTOM:
                    boxes.append((s, x0, x1, mid, size))
            report(name, row, boxes)
            if part == at[-1]:
                # Draw once more without text. What is left is the picture itself.
                quiet = True
                raw = shotrender.draw_unit(*moment).get_data()
                quiet = False
                stills[name] = np.ndarray((g.H, g.W, 4), np.uint8, raw)[60:375, :, :3].astype(np.int16)
    blank = np.median(np.stack(list(stills.values())), 0)
    return {n: float((abs(a - blank).max(2) > 26).mean() * 100) for n, a in stills.items()}


def problems(boxes, full):
    found = []
    chars = sum(len(b[0].replace(" ", "")) for b in boxes)
    if chars > CHARS:
        found.append(f"画面 {chars} 个字")
    small = [b[0] for b in boxes if b[4] < SMALL and (full or re.search(r"\w{2}", b[0]))]
    if small:
        found.append("字太小：" + "、".join(small[:4]))
    off = [b[0] for b in boxes if b[1] < 20 or b[2] > 1580]
    if off:
        found.append("出界：" + "、".join(off[:4]))
    for i, a in enumerate(boxes):
        for b in boxes[:i]:
            across = min(a[2], b[2]) - max(a[1], b[1])
            down = (a[4] + b[4]) * .42 - abs(a[3] - b[3])
            if across > 6 and down > 5 and a[0] != b[0]:
                found.append(f"重叠：{b[0]}／{a[0]}")
    return chars, found


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("episode", type=int)
    args.add_argument("--shots", nargs="+")
    args.add_argument("--at", type=float, nargs="+", default=[.25, .5, .75, .95])
    args.add_argument("--all", action="store_true", help="没问题的镜头也列出来")
    args = args.parse_args()
    folder = next((ROOT / "episodes").glob(f"ep{args.episode:03}-*"))
    table = {}

    def report(name, row, boxes):
        item = table.setdefault(name, dict(chars=0, found=[]))
        text = "".join(c[2] for c in row["cues"])
        item["rate"] = len(re.findall(r"\w", text)) / (row["frames"] / 30)
        chars, found = problems(boxes, args.all)
        item["chars"] = max(item["chars"], chars)
        item["found"] += [f for f in found if f not in item["found"]]

    plain = [name for name, ink in collect(folder, args.at, report).items() if ink < INK]
    bad = 0
    for name, item in table.items():
        if args.shots and name not in args.shots:
            continue
        found = ([f"每秒 {item['rate']:.1f} 个字"] if item["rate"] > RATE else []) + item["found"]
        if name in plain:
            found.append("只有字，没有图")
        bad += bool(found)
        if found or args.all:
            print(f"镜 {name}\t{item['rate']:.1f} 字/秒\t{item['chars']} 字\t{'；'.join(found) or '通过'}")
    mean = sum(i["chars"] for i in table.values()) / len(table)
    print(f"第 {args.episode} 集，{len(table)} 镜，平均每镜 {mean:.0f} 个字，{len(plain)} 镜只有字，{bad} 镜要看")
    raise SystemExit(bool(bad))

"""Verify both editions. New cuts use the common revision command. Run from this episode's directory. No network access."""

import argparse
import re
from concurrent.futures import ProcessPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "pipeline"))
from contract import chapter_map

EP = Path(__file__).resolve().parents[1]

STUDIO = EP / "studio"
TIMES = EP / "timeline"
MASTER = EP / "renders/master"
OVERRIDES = STUDIO / "overrides.json"
FPS = 30



def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def store(path, value):
    text = json.dumps(value, ensure_ascii=False, indent=2) + "\n"
    if path.is_file() and path.read_text(encoding="utf8") == text:
        return
    temp = path.with_suffix(".partial")
    temp.write_text(text, encoding="utf8")
    temp.replace(path)


def read_source():
    plan = load(STUDIO / "production.json")
    if plan["slug"] != "pcx-037":
        raise ValueError("核对本集版号及文章")
    script = [s.split("\t") for s in (STUDIO / "script.tsv").read_text(encoding="utf8").splitlines()]
    silent = load(TIMES / "beats-silent.json")
    if chapter_map(plan, plan["headings"], silent, script, FPS) != load(TIMES / "chapters-silent.json"):
        raise ValueError("原校读片与章节不符")
    phrases, tails = {}, {}
    for row, (_, spoken, _), hold in zip(silent, script, plan["holds"], strict=True):
        key = plan["shotIds"][row["id"] - 1]
        parts = re.findall(r"[^，。？！]+[，。？！]", spoken)
        if "".join(parts) != spoken or [p.rstrip("，。") for p in parts] != [c[2] for c in row["cues"]]:
            raise ValueError(f"第 {key} 镜的断句与无声稿不符")
        phrases[key] = parts
        # Voice extends the last cue by 0.55 s. Preserve the full post-caption pause.
        tails[key] = round(hold + 0.55, 2)
    return plan, script, silent, phrases, tails


def prepare():
    _, _, _, phrases, tails = read_source()
    if OVERRIDES.exists():
        old = load(OVERRIDES)
        if old["phrases"] != phrases or old["tail_seconds"] != tails:
            raise ValueError("保留原剪辑，请先核对其版本、分句及停顿")
        print("已保留原有分句、录音切点和混音参数")
        return
    store(
        OVERRIDES,
        dict(reference_list_sha256="", tempo={}, phrases=phrases, tail_seconds=tails, cuts_seconds={}),
    )
    print(f"已准备 {len(phrases)} 镜的分句、观察停顿")


def check(rows):
    plan, script, silent, _, tails = read_source()
    mapping = chapter_map(plan, plan["headings"], rows, script, FPS)
    for row, old in zip(rows, silent, strict=True):
        n = row["id"]
        if [c[2] for c in row["cues"]] != [c[2] for c in old["cues"]]:
            raise ValueError(f"第 {n} 镜分句变化，拒绝渲染")
        hold = row["frames"] / FPS - row["cues"][-1][1]
        minimum = tails[plan["shotIds"][n - 1]] - 0.55
        if hold + 0.001 < minimum:
            raise ValueError(f"第 {n} 镜的观察停顿不足")
    return mapping


def accept():
    import voice

    rows = load(MASTER / "timeline.json")
    mapping = check(rows)
    prepare()
    opts = load(OVERRIDES)
    if sha256(voice.audio_manifest().encode()).hexdigest() != opts["reference_list_sha256"]:
        raise ValueError("入选的旁白有变动，请先重新对齐")
    for path, data in ((TIMES / "beats.json", rows), (TIMES / "chapters.json", mapping)):
        if path.exists() and load(path) != data:
            raise ValueError("保留现有时间线。请在独立版本中复核变更")
    store(TIMES / "beats.json", rows)
    store(TIMES / "chapters.json", mapping)
    print(f"已核准 {len(rows)} 镜，{sum(len(r['cues']) for r in rows)} 句，{len(mapping['chapters'])} 章，共 {mapping['durationMs']} ms")


def final_rows():
    rows = load(TIMES / "beats.json")
    if check(rows) != load(TIMES / "chapters.json") or rows != load(MASTER / "timeline.json"):
        raise ValueError("音轨、章节和核准时间线必须属于同一版")
    return rows


def choose(rows, ids):
    if ids is None:
        return rows
    order = load(STUDIO / "production.json")["shotIds"]
    requested = set(map(str, ids))
    if not ids or len(ids) != len(requested) or not requested <= set(order):
        raise ValueError("重画时请指定本集有效且不重复的镜号")
    return [row for i, row in zip(order, rows, strict=True) if i in requested]


def voiced(row, seconds):
    import art

    return art.frame(row, seconds, voiced=True)


def render_one(row):
    # Cairo drawing state belongs to one process. graphics.render writes atomically.
    import graphics

    graphics.render(row, voiced)


def render(jobs, shots=None):
    rows = choose(final_rows(), shots)
    with ProcessPoolExecutor(max_workers=jobs) as workers:
        list(workers.map(render_one, rows))


def mux():
    import finish
    import timeline

    rows = final_rows()
    timeline.export(rows, MASTER)
    store(MASTER / "chapters.json", check(rows))
    finish.mux(rows)


def audit():
    import timeline
    import qc

    rows = final_rows()
    import art

    for ext in ("srt", "vtt"):
        if (MASTER / ("ep16." + ext)).read_text(encoding="utf8") != timeline.captions(rows, ext):
            raise ValueError("字幕与本版时间线不匹配")
    qc.main(voiced)
    art.cover().write_to_png(str(MASTER / "cover.png"))


def main():
    if Path.cwd() != EP:
        raise SystemExit("请从 ep016-fx6-s2.1 目录执行")
    from revision import load_sources, check_sources

    plan, script, _ = load_sources(EP)
    lock = load(TIMES / "revisions.json")
    check_sources(EP, lock, plan, script, load(TIMES / "beats.json"), {})
    if "shotIds" in plan:
        raise SystemExit("本版已使用固定镜号，请用仓库根目录 tools/revise.py")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "accept", "render", "mux", "audit"))
    parser.add_argument("--jobs", type=int, choices=range(1, 9), default=2)
    parser.add_argument("--shots", type=int, nargs="+", help="只重画列出的镜号")
    args = parser.parse_args()
    if args.shots and args.action != "render":
        parser.error("--shots 只适用于 render")
    if args.action == "render":
        render(args.jobs, args.shots)
    else:
        {"prepare": prepare, "accept": accept, "mux": mux, "audit": audit}[args.action]()


if __name__ == "__main__":
    main()

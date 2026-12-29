"""Build the approved 19-shot cut. Run from this episode's directory. No network access."""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

EP = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EP.parent / "pipeline"))
from contract import chapter_map, validate_timing

STUDIO = EP / "studio"
TIMES = EP / "timeline"
MASTER = EP / "renders/master"
OVERRIDES = STUDIO / "overrides.json"
FPS = 30
LOCKED = {
    STUDIO / "script.tsv": "cc05da232670ab1b46fb792ac8a2a49f871e754abe6e14850d996e8ed8450630",
    TIMES / "beats-silent.json": "7f67127937abd4cdf4ba90a36757888d24dcec1322ff338641716d3a907cb9aa",
}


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
    for path, expected in LOCKED.items():
        if sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError("已通过的无声稿发生变化，须先重新审片")
    plan = load(STUDIO / "production.json")
    if plan["version"] != "v2.0.0" or plan["slug"] != "pcx-033":
        raise ValueError("核对本集版号及文章")
    script = [s.split("\t") for s in (STUDIO / "script.tsv").read_text(encoding="utf8").splitlines()]
    silent = load(TIMES / "beats-silent.json")
    spec, = [
        ast.literal_eval(node.value)
        for node in ast.parse((STUDIO / "cut.py").read_text(encoding="utf8")).body
        if isinstance(node, ast.Assign) and len(node.targets) == 1
        and getattr(node.targets[0], "id", "") == "SHOTS16"
    ]
    validate_timing(silent, script, FPS, plan["chapters"])
    if len(silent) != 19 or sum(len(r["cues"]) for r in silent) != 100:
        raise ValueError("无声片应为 19 镜、100 句")
    phrases, tails = {}, {}
    for item, row, (_, spoken, _), shot in zip(spec, silent, script, plan["shots"], strict=True):
        key = str(row["id"])
        expected = [c[2] for c in row["cues"]]
        if item[0] != shot[0] or item[3].split("|") != expected:
            raise ValueError(f"第 {key} 镜的动画触发次序与已审字幕不符")
        # TTS keeps every punctuation mark. Display captions omit trailing ， and 。
        parts, cursor = [], 0
        for caption in expected:
            if not spoken.startswith(caption, cursor):
                raise ValueError(f"第 {key} 镜的断句与口播不符")
            stop = cursor + len(caption)
            if spoken[stop:stop + 1] in ("，", "。"):
                stop += 1
            parts.append(spoken[cursor:stop])
            cursor = stop
        if cursor != len(spoken):
            raise ValueError(f"第 {key} 镜遗漏口播")
        phrases[key] = parts
        # The voice pipeline extends the final caption by up to 0.55 s.
        # Maintain the full post-caption hold, including the countdown in shot 02.
        tails[key] = round(1.05 + item[2], 2) if item[2] else 0.53
    return plan, script, silent, phrases, tails


def prepare():
    _, _, _, phrases, tails = read_source()
    if OVERRIDES.exists():
        old = load(OVERRIDES)
        if old["phrases"] != phrases or old["tail_seconds"] != tails:
            raise ValueError("保留原剪辑，请先核对其版本、分句及停顿")
        print("已保留原有分句、录音切点和混音参数")
        return
    store(OVERRIDES, dict(reference_list_sha256="", tempo={}, phrases=phrases,
                          tail_seconds=tails, cuts_seconds={}))
    print("已准备第 013 集 v2.0.0 的 19 镜、100 句和片内停顿")


def check(rows):
    plan, script, silent, _, tails = read_source()
    mapping = chapter_map(plan, plan["headings"], rows, script, FPS)
    for row, old in zip(rows, silent, strict=True):
        n = row["id"]
        if [c[2] for c in row["cues"]] != [c[2] for c in old["cues"]]:
            raise ValueError(f"第 {n} 镜分句变化，拒绝渲染")
        hold = row["frames"] / FPS - row["cues"][-1][1]
        minimum = tails[str(n)] - 0.55
        if hold + 0.001 < minimum:
            raise ValueError(f"第 {n} 镜的观察停顿不足")
    return mapping


def accept():
    import voice

    rows = load(MASTER / "timeline.json")
    mapping = check(rows)
    opts = load(OVERRIDES)
    if sha256(voice.audio_manifest().encode()).hexdigest() != opts["reference_list_sha256"]:
        raise ValueError("入选的旁白有变动，请先重新对齐")
    for path, data in ((TIMES / "beats.json", rows), (TIMES / "chapters.json", mapping)):
        if path.exists() and load(path) != data:
            raise ValueError("保留现有时间线。请在独立版本中复核变更")
    store(TIMES / "beats.json", rows)
    store(TIMES / "chapters.json", mapping)
    print(f"已核准 19 镜，100 句，{len(mapping['chapters'])} 章，共 {mapping['durationMs']} ms")


def final_rows():
    rows = load(TIMES / "beats.json")
    if check(rows) != load(TIMES / "chapters.json") or rows != load(MASTER / "timeline.json"):
        raise ValueError("音轨、章节和核准时间线必须属于同一版")
    os.environ.update(EP13_FINAL="1", EP13_BEATS=str(TIMES / "beats.json"))
    return rows


def choose(rows, ids):
    if ids is None:
        return rows
    if not ids or len(ids) != len(set(ids)) or not all(1 <= n <= len(rows) for n in ids):
        raise ValueError("重画时请指定本集有效且不重复的镜号")
    return [row for row in rows if row["id"] in ids]


def render(jobs, shots=None):
    rows = choose(final_rows(), shots)

    def run(row):
        # Draw into a separate directory, preserving the previous segment on failure.
        tmp = MASTER.parent / "v2-staging"
        tmp.mkdir(exist_ok=True)
        n = row["id"]
        subprocess.run([sys.executable, "-B", "studio/cut.py", "shot", str(n)], check=True,
                       env=dict(os.environ, EP13_OUT=str(tmp)))
        path = tmp / f"{n:02}.mp4"
        path.replace(MASTER / path.name)

    with ThreadPoolExecutor(max_workers=jobs) as workers:
        list(workers.map(run, rows))


def mux():
    import finish
    import timeline

    rows = final_rows()
    timeline.export(rows, MASTER)
    finish.mux(rows)


def audit():
    import timeline
    import qc

    rows = final_rows()
    import cut
    if cut.R != rows:
        raise ValueError("渲染器没有加载本版时间线")
    for ext in ("srt", "vtt"):
        if (MASTER / ("ep13." + ext)).read_text(encoding="utf8") != timeline.captions(rows, ext):
            raise ValueError("字幕与本版时间线不匹配")
    qc.main(lambda row, seconds: cut.frame(row["id"], seconds))
    # A frame from the approved opening, after the final cue leaves the screen.
    cut.frame(1, (rows[0]["frames"] - 2) / FPS).write_to_png(str(MASTER / "cover.png"))


def main():
    if Path.cwd() != EP:
        raise SystemExit("请从 ep013-fx6-s1.9 目录执行")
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

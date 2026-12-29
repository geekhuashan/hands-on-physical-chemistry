"""Settings for a production. Run from the selected episode directory."""
import json
from pathlib import Path

ROOT = Path.cwd()
STUDIO = ROOT / "studio"
if not (STUDIO / "production.json").is_file():
    raise SystemExit("请从要制作的单集目录运行，目录中需有 studio/production.json")
PLAN = json.loads((STUDIO / "production.json").read_text(encoding="utf-8"))
SCRIPT = STUDIO / "script.tsv"
STYLE_DIR = ROOT if (ROOT / "style.json").is_file() else ROOT.parent
STYLE = json.loads((STYLE_DIR / "style.json").read_text(encoding="utf-8"))
VIDEO, AUDIO = STYLE["video"], STYLE["narration"]
RATE, FPS = AUDIO["sample_rate"], VIDEO["fps"]
if RATE % FPS or VIDEO["width"] * 9 != VIDEO["height"] * 16:
    raise ValueError("画布需要 16:9，采样率须为帧率的整数倍。")
if not 0.02 < AUDIO["trim_pause_to_seconds"] < AUDIO["trim_pause_above_seconds"]:
    raise ValueError("语句停顿的目标时长应小于压缩阈值。")
SAMPLES_PER_FRAME = RATE // FPS
PRIVATE = ROOT / "renders"
TAKES = PRIVATE / "voice"
OUT = PRIVATE / "master"
REFERENCE = ROOT / "timeline" / "beats.json"
NUMBER = int(PLAN["episode"].split("-")[0][2:])
STEM = f"ep{NUMBER:02}"
TITLE = f"{NUMBER:03} · {PLAN['title']}"
CHAPTERS = [tuple(c) for c in PLAN["chapters"]]


def read_script():
    rows = [line.split("\t") for line in SCRIPT.read_text(encoding="utf-8").splitlines()]
    if not rows or any(len(row) != 3 or not all(s.strip() for s in row) for row in rows):
        raise ValueError("逐镜稿每行依次为预估秒数、旁白、画面提示。")
    return rows


COUNT = len(read_script())
STUDIO_FILES = ("production.json", "model.py")

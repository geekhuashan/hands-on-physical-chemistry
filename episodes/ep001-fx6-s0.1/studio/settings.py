"""Shared design, episode sources and local-only paths. No network or I/O on import beyond the style file."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDIO = ROOT / "studio"
# A stand-alone archive carries the shared files next to episode.yaml.
STYLE_DIR = ROOT if (ROOT / "style.json").is_file() else ROOT.parent
STYLE = json.loads((STYLE_DIR / "style.json").read_text(encoding="utf-8"))
VIDEO = STYLE["video"]
AUDIO = STYLE["narration"]
FPS = VIDEO["fps"]
RATE = AUDIO["sample_rate"]
if RATE % FPS or VIDEO["width"] * 9 != VIDEO["height"] * 16:
    raise ValueError("画布需要 16:9，采样率须为帧率的整数倍。")
if not 0.02 < AUDIO["trim_pause_to_seconds"] < AUDIO["trim_pause_above_seconds"]:
    raise ValueError("语句停顿的目标时长应小于压缩阈值。")
SAMPLES_PER_FRAME = RATE // FPS
COUNT = 39
SCRIPT = STUDIO / "script.tsv"
REFERENCE = ROOT / "timeline" / "beats.json"
PRIVATE = ROOT / "renders"
TAKES = PRIVATE / "voice"
OUT = PRIVATE / "master"
CHAPTERS = [
    (1, "蜡烛与针筒"),
    (5, "从燃烧到守恒"),
    (12, "理论合流"),
    (16, "针筒里的分子"),
    (18, "学科的形成"),
    (20, "六个发展方向"),
    (29, "从微米到纳米"),
    (34, "密闭钟罩的质量账"),
    (36, "气压为什么下降？"),
]


def read_script():
    rows = [
        line.split("\t") for line in SCRIPT.read_text(encoding="utf-8").splitlines()
    ]
    if len(rows) != COUNT or any(len(row) != 3 or not all(row) for row in rows):
        raise ValueError(f"逐镜稿应有 {COUNT} 行，每行依次为预估秒数、旁白、画面提示。")
    return rows

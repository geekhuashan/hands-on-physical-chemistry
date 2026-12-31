"""Compare two uncompressed renders at identical cue times. Run from this episode's directory."""

import argparse
from pathlib import Path

import numpy as np

import release

# Rectangles in the full 1920 × 1080 frame, with padding for font hinting.
PROOF = np.s_[51:106, 1226:1405]
CREDIT = np.s_[814:876, 663:1256]


def compare(a, b, shot):
    if a.shape != (1080, 1920, 4) or a.shape != b.shape:
        raise ValueError("画布尺寸不同")
    changed = np.any(a != b, axis=2)
    if shot.isdigit() and not changed[PROOF].any():
        raise ValueError("无声标记未切换")
    changed[PROOF] = False
    credit = False
    if shot == "20":
        credit = bool(changed[CREDIT].any())
        changed[CREDIT] = False
    if changed.any():
        raise ValueError(f"第 {shot} 镜在版本标记和片尾授权以外还有像素变化")
    return credit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--silent", action="store_true", help="对照原校读时间线测试两种标记")
    args = parser.parse_args()
    if Path.cwd() != release.EP:
        raise SystemExit("请从 ep016-fx6-s2.1 目录执行")
    if args.silent:
        beats = release.TIMES / "beats-silent.json"
        release.read_source()
    else:
        beats = release.TIMES / "beats.json"
        release.check(release.load(beats))
    import art
    from shotrender import draw_unit

    plan = release.load(release.STUDIO / "production.json")
    rows = release.load(beats)

    def pixels(row, seconds, final):
        slot = plan["shotIds"][row["id"] - 1]
        if slot.isdigit():
            art.PLAN["shots"][int(slot) - 1] = plan["shots"][row["id"] - 1]
        surface = draw_unit(release.EP, plan, slot, dict(row, position=row["id"]), seconds, final)
        return np.frombuffer(surface.get_data(), dtype=np.uint8).copy().reshape(1080, 1920, 4)

    count, credit = 0, False
    for r in rows:
        n = r["id"]
        for t in [0.0, *((a + b) / 2 for a, b, _ in r["cues"]), (r["frames"] - 1) / release.FPS]:
            credit |= compare(pixels(r, t, False), pixels(r, t, True), plan["shotIds"][n - 1])
            count += 1
    if count != sum(2 + len(r["cues"]) for r in rows) or not credit:
        raise ValueError("请核对抽帧数量和片尾授权")
    print(f"核对 {count} 对未压缩帧，仅无声标记和末镜授权区域有变化")


if __name__ == "__main__":
    main()

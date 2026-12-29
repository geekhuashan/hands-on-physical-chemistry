"""Compare two uncompressed renders at identical cue times. Run from this episode's directory."""
import argparse
import os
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
    if not changed[PROOF].any():
        raise ValueError("无声标记未切换")
    changed[PROOF] = False
    credit = False
    if shot == 19:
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
        raise SystemExit("请从 ep013-fx6-s1.9 目录执行")
    if args.silent:
        beats = release.TIMES / "beats-silent.json"
        release.read_source()
    else:
        beats = release.TIMES / "beats.json"
        release.check(release.load(beats))
    os.environ["EP13_BEATS"] = str(beats)
    import cut

    def pixels(n, seconds, final):
        os.environ["EP13_FINAL"] = str(int(final))
        surface = cut.frame(n, seconds)
        return np.frombuffer(surface.get_data(), dtype=np.uint8).copy().reshape(1080, 1920, 4)

    count, credit = 0, False
    for r in cut.R:
        n = r["id"]
        for t in [0., *((a+b)/2 for a, b, _ in r["cues"]), (r["frames"]-1)/release.FPS]:
            credit |= compare(pixels(n, t, False), pixels(n, t, True), n)
            count += 1
    if count != 138 or not credit:
        raise ValueError("请核对抽帧数量和片尾授权")
    print(f"核对 {count} 对未压缩帧，仅无声标记和末镜授权区域有变化")


if __name__ == "__main__":
    main()

"""Read the actual MP4 and sidecars. Fail on a missing frame, burned caption or chapter."""

import json
from pathlib import Path
import subprocess
import sys

import cut
from timeline import captions


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check(folder):
    rows = cut.estimated()
    mapping = cut.checked(rows)
    total = sum(r["frames"] for r in rows)
    file = folder / "ep16-silent.mp4"
    meta = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-of", "json", "-show_streams", "-show_chapters", str(file)]
        )
    )
    require(not any(s["codec_type"] == "audio" for s in meta["streams"]), "校读片不能有音轨")
    (v,) = [s for s in meta["streams"] if s["codec_type"] == "video"]
    require(
        (v["codec_name"], v["pix_fmt"], v["width"], v["height"], v["r_frame_rate"])
        == ("h264", "yuv420p", 1920, 1080, "30/1"),
        "编码与规格不符",
    )
    require(
        int(v["nb_frames"]) == total
        and float(v["start_time"]) == 0
        and abs(float(v["duration"]) - total / cut.FPS) < 0.0001,
        "时长或帧数不符",
    )
    require(json.loads((folder / "chapters.json").read_text(encoding="utf8")) == mapping, "章节文件不符")
    end = mapping["durationMs"]
    for ch, ref in reversed(list(zip(meta["chapters"], mapping["chapters"], strict=True))):
        require(
            ch["tags"]["title"] == ref["title"]
            and round(float(ch["start_time"]) * 1000) == ref["startMs"]
            and round(float(ch["end_time"]) * 1000) == end,
            "片内章节不符",
        )
        end = ref["startMs"]
    for suffix in ("srt", "vtt"):
        require(
            (folder / ("ep16." + suffix)).read_text(encoding="utf8") == captions(rows, suffix),
            "外置字幕不符",
        )
    # Check presentation timestamps rather than accepting the average frame rate alone.
    pts = subprocess.check_output(
        [
            "ffprobe",
            "-v",
            "error",
            "-select_streams",
            "v:0",
            "-show_entries",
            "packet=pts_time",
            "-of",
            "csv=p=0",
            str(file),
        ],
        text=True,
    )
    for i, t in zip(range(total), sorted(map(float, pts.splitlines())), strict=True):
        require(abs(t - i / cut.FPS) < 0.00001, f"第 {i} 帧时间不符")
    visible = bytearray(total)
    for row in rows:
        start = round(row["start"] * cut.FPS)
        for a, b, text in row["cues"]:
            first, last = [start + round(x * cut.FPS) for x in (a, b)]
            visible[first:last] = bytes([1]) * (last - first)
    # Decode every frame at full input resolution before scaling for a brightness test.
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-xerror",
        "-i",
        str(file),
        "-map",
        "0:v:0",
        "-vf",
        "scale=480:270:out_range=full",
        "-pix_fmt",
        "gray",
        "-f",
        "rawvideo",
        "-",
    ]
    with subprocess.Popen(cmd, stdout=subprocess.PIPE) as stream:
        try:
            for i in range(total):
                frame = stream.stdout.read(480 * 270)
                require(len(frame) == 480 * 270, "解码提前结束")
                require(max(frame[42 * 480 : 221 * 480]) > 165, f"第 {i} 帧画面为空")
                has_caption = max(frame[234 * 480 : 262 * 480]) > 165
                require(has_caption == bool(visible[i]), f"第 {i} 帧烧录字幕起止有误")
            require(stream.stdout.read(1) == b"", "解码帧过多")
        finally:
            stream.stdout.close()
        require(stream.wait() == 0, "解码失败")
    print(f"{total} frames, {sum(visible)} caption frames, {len(meta['chapters'])} chapters, no audio")


if __name__ == "__main__":
    check(Path(sys.argv[1]) if len(sys.argv) > 1 else cut.OUT)

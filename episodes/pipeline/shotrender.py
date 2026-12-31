"""Render one local-time unit. Legacy drawing indices never follow display positions."""

from concurrent.futures import ProcessPoolExecutor
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
from functools import lru_cache
from revision import FPS, stem
from gasclips import launch_encoder

FF = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-filter_threads", "1"]
H264 = ["-threads", "2", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]


@lru_cache(None)
def module(path):
    spec = importlib.util.spec_from_file_location("shot_" + path.stem, path)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


def draw_unit(ep, plan, i, row, t, voiced):
    """Base art uses the legacy slot. Caption times always belong to this shot."""
    n = int(ep.name[2:5])
    slot = int(i) if i.isdigit() else None

    def base():
        if slot is None:
            raise ValueError(f"请先提供插镜 studio/shots/{stem(i)}.py")
        local = dict(row, id=slot)
        if n == 13:
            import cut

            cut.R[slot - 1] = local
            return cut.frame(slot, t)
        import art

        if n == 16:
            return art.frame(local, t, voiced=voiced)
        return art.frame(local, t)

    shot = ep / "studio/shots" / (stem(i) + ".py")
    if shot.exists():
        return module(shot).frame(row, t, base)
    return base()


def render_one(task):
    ep, plan, i, row, target, proof = task
    os.chdir(ep)
    sys.path.insert(1, str(ep / "studio"))
    os.environ.pop("EP13_BEATS", None)
    os.environ["EP13_FINAL"] = "1"
    import graphics as g
    import settings as cfg

    if ep.name.startswith("ep013-"):
        __import__("cut")  # Sets drawing defaults, overridden below.
    number = cfg.NUMBER
    width, height = (960, 540) if proof else (1920, 1080)
    if number == 1:
        import art

        art.W, art.H = width, height
    g.W, g.H = width, height
    g.voiced_cut = not plan.get("_silent", proof)
    g.COUNT = len(plan.get("shotIds", plan.get("shots", []))) or cfg.COUNT
    g.base_key = None
    if number == 1:
        art.COUNT = g.COUNT
        art.base_key = None
    # Only the corner counter uses the position. Legacy scene selection uses its slot.
    row = dict(row, position=row["id"])
    if number == 16:
        import art

        if i.isdigit():
            art.PLAN["shots"][int(i) - 1] = plan["shots"][row["id"] - 1]
    target.parent.mkdir(exist_ok=True, parents=True)
    tmp = target.with_suffix(".part.mp4")
    stride = 5 if proof else 1
    args = (
        FF
        + [
            "-f",
            "rawvideo",
            "-pix_fmt",
            "bgr0",
            "-s",
            f"{width}x{height}",
            "-r",
            str(FPS / stride),
            "-i",
            "-",
        ]
        + H264
        + [str(tmp)]
    )
    with launch_encoder(args) as proc:
        try:
            for j in range(0, row["frames"], stride):
                surface = draw_unit(ep, plan, i, row, j / FPS, not proof)
                proc.stdin.write(surface.get_data())
        finally:
            proc.stdin.close()
        if proc.wait():
            raise RuntimeError(f"镜 {i} 渲染失败")
    tmp.replace(target)
    return i


def render(ep, plan, order, rows, targets, jobs, proof=False):
    items = [
        (ep, plan, i, row, targets[i], proof) for i, row in zip(order, rows, strict=True) if i in targets
    ]
    if not items:
        return
    with ProcessPoolExecutor(max_workers=min(jobs, len(items))) as pool:
        for i in pool.map(render_one, sorted(items, key=lambda it: -it[3]["frames"])):
            print("已画", i, flush=True)


def decorate(task):
    """Only regenerate the corner and bar on the presentation copy after insertion."""
    src, out, ep, k, count, frames = task
    from PIL import Image, ImageDraw, ImageFont
    from io import BytesIO

    first = Image.open(
        BytesIO(
            subprocess.check_output(
                FF + ["-i", src, "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"]
            )
        )
    ).convert("RGB")
    # Sample the original margin just above and below the old label.
    paper = sum(first.getpixel((1750, 36))) > 500
    tile = Image.new("RGB", (360, 58))
    for y in range(58):
        for x in range(360):
            tile.putpixel(
                (x, y), first.getpixel((1488 + x, 50 + y if y < 8 or y >= 50 else (49 if y < 29 else 101)))
            )
    draw = ImageDraw.Draw(tile)
    fontpath = subprocess.check_output(
        ["fc-match", "-f", "%{file}", "Noto Sans CJK SC:style=Bold"], text=True
    )
    font = ImageFont.truetype(fontpath, 28)
    draw.text(
        (342, 28),
        f"EP. {ep:02}     /     {k:02} — {count}",
        font=font,
        fill="#546b71" if paper else "#98b7c7",
        anchor="rm",
    )
    png = out.with_suffix(".png")
    tile.save(png)
    # n is one-based inside overlay. Use actual frame count, not a rounded duration.
    graph = (
        f"[0:v][1:v]overlay=x=1488:y=50:format=yuv420,drawbox=0:1068:1920:12:0x183e51:t=fill[b];"
        f"color=c=0x49ddc9:s=1920x12:r=30[fg];"
        f"[b][fg]overlay=x='-1920+1920*({k - 1}+(n-1)/{frames})/{count}':y=1068:shortest=1"
    )
    subprocess.run(
        FF
        + [
            "-i",
            src,
            "-i",
            png,
            "-filter_complex_threads",
            "1",
            "-filter_complex",
            graph,
            "-frames:v",
            str(frames),
        ]
        + H264
        + [out],
        check=True,
    )
    png.unlink()


def presentation(renders, lock, rows, number, jobs):
    order = lock["order"]
    clips = []
    tasks = []
    for k, (i, row) in enumerate(zip(order, rows, strict=True), 1):
        path = renders / "master" / (stem(i) + ".mp4")
        if lock["shots"][i]["display"] != [k, len(order)]:
            target = renders / "display" / path.name
            target.parent.mkdir(exist_ok=True)
            tasks.append((path, target, number, k, len(order), row["frames"]))
            path = target
        clips.append(path)
    if tasks:
        with ProcessPoolExecutor(max_workers=jobs) as pool:
            list(pool.map(decorate, tasks))
    return clips


if __name__ == "__main__":
    import json

    args = json.loads(sys.stdin.read())
    render(
        Path(args["ep"]),
        args["plan"],
        args["order"],
        args["rows"],
        {k: Path(p) for k, p in args["targets"].items()},
        args["jobs"],
    )

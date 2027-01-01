"""Cairo drawing tools, subtitles and frame-accurate encoding on a 1600 × 900 canvas."""

import argparse
import re
import subprocess
from functools import lru_cache
from math import atan2, cos, pi, sin

import cairo
from settings import COUNT, FPS, NUMBER, OUT, STYLE, VIDEO, STEM
from timeline import load

W, H = VIDEO["width"], VIDEO["height"]
# The first 16 episodes already have voiced clips, so their rule stays where it was.
HEADER_RULE = 122 if NUMBER <= 16 else 104
palette, layout, fonts = STYLE["palette"], STYLE["layout"], STYLE["fonts"]
navy, ice, mint, gold, red, blue, gray = (
    palette[k] for k in ("navy", "ice", "mint", "gold", "red", "blue", "gray")
)


def clamp(x):
    return min(1, max(0, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def E(a=0, b=1):
    return ease((u - a) / (b - a))


@lru_cache(None)
def color(q):
    return tuple(int(q[i : i + 2], 16) / 255 for i in (0, 2, 4))


def col(q, a=1):
    if isinstance(q, str):
        c.set_source_rgba(*color(q), a)
    else:
        c.set_source(q)


def grad(x, y, X, Y, *qs):
    g = cairo.LinearGradient(x, y, X, Y)
    for j, q in enumerate(qs):
        g.add_color_stop_rgb(j / (len(qs) - 1), *color(q))
    return g


def finish(q, w=0, a=1):
    col(q, a)
    if w:
        c.set_line_width(w)
        c.stroke()
    else:
        c.fill()


def box(x, y, w, h, q, r=0, l=0, a=1):
    c.new_path()
    if r:
        r = min(w / 2, h / 2, r)
        for i, (X, Y) in enumerate(
            [
                (x + w - r, y + r),
                (x + w - r, y + h - r),
                (x + r, y + h - r),
                (x + r, y + r),
            ]
        ):
            c.arc(X, Y, r, (i - 1) * pi / 2, i * pi / 2)
        c.close_path()
    else:
        c.rectangle(x, y, w, h)
    finish(q, l, a)


def dot(x, y, r, q, w=0, a=1):
    c.new_path()
    c.arc(x, y, r, 0, 2 * pi)
    finish(q, w, a)


def poly(ps, q, w=0, a=1):
    c.new_path()
    c.move_to(*ps[0])
    for p in ps[1:]:
        c.line_to(*p)
    if not w:
        c.close_path()
    finish(q, w, a)


def line(x, y, X, Y, q, w=3, a=1):
    poly([(x, y), (X, Y)], q, w, a)


def arr(x, y, X, Y, q, w=4):
    t = atan2(Y - y, X - x)
    line(x, y, X, Y, q, w)
    poly(
        [(X, Y)] + [(X - 18 * cos(t + j), Y - 18 * sin(t + j)) for j in [-0.47, 0.47]],
        q,
    )


@lru_cache(maxsize=12)
def scaled_font(family, weight):
    ctx = cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24, 1, 1))
    ctx.select_font_face(family, 0, weight)
    return ctx.get_scaled_font()


@lru_cache(maxsize=2048)
def font_runs(text, primary, weight):
    """Use a whole formula when possible. Keep chemical symbols with their subscripts."""

    def supports(family, fragment):
        glyphs = scaled_font(family, weight).text_to_glyphs(0, 0, fragment, False)
        return all(glyph.index for glyph in glyphs)

    candidates = tuple(dict.fromkeys([primary, fonts["formula"], fonts["body"]]))
    for family in candidates:
        if supports(family, text):
            return ((text, family),)

    # Cairo's single-face text API has no fallback for mixed Chinese and math.
    runs = []
    for token in re.findall(r"[A-Za-z0-9₀-₉]+|.", text):
        family = next((f for f in candidates if supports(f, token)), None)
        if family is None:
            raise ValueError(
                f"当前字体不能显示 {token!r}，请检查 style.json 和系统字体"
            )
        if runs and runs[-1][1] == family:
            token = runs.pop()[0] + token
        runs.append((token, family))
    return tuple(runs)


def txt(x, y, s, z=32, q=None, align=0, b=0, a=1, maxw=1450, serif=False):
    if not s:
        return
    c.save()
    c.translate(x, y)
    primary = (
        fonts["title" if serif else "body"]
        if re.search(r"[\u3400-\u9fff\uf900-\ufaff]", s)
        else fonts["formula"]
    )
    runs = font_runs(s, primary, b)
    c.set_font_size(z)
    cursor = 0
    segments = []
    for fragment, family in runs:
        c.select_font_face(family, 0, b)
        ex = c.text_extents(fragment)
        segments.append((cursor, fragment, family, ex))
        cursor += ex.x_advance
    left = min(x0 + e.x_bearing for x0, _, _, e in segments)
    right = max(x0 + e.x_bearing + e.width for x0, _, _, e in segments)
    top = min(e.y_bearing for _, _, _, e in segments)
    bottom = max(e.y_bearing + e.height for _, _, _, e in segments)
    width = right - left
    sc = min(1, maxw / max(1, width))
    c.scale(sc, sc)
    col(q or ink, a)
    for x0, fragment, family, _ in segments:
        c.select_font_face(family, 0, b)
        c.move_to(x0 - left - width * (align + 1) / 2, -(top + bottom) / 2)
        c.show_text(fragment)
    c.restore()


def local(x, y, s=1):
    c.save()
    c.translate(x, y)
    c.scale(s, s)


def glow(x, y, r, q, a=0.25):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *color(q), a)
    g.add_color_stop_rgba(1, *color(q), 0)
    dot(x, y, r, g)


def ball(x, y, r, q):
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.4, 0, x, y, r)
    for f, k in [(0, "fcfffa"), (0.35, q), (1, "194359")]:
        g.add_color_stop_rgb(f, *color(k))
    dot(x, y, r, g)


def mol(x, y, r=20, kind=0, t=0):
    local(x, y)
    c.rotate(t)
    if kind == 0:
        ball(-r * 0.82, 0, r, red)
        ball(r * 0.82, 0, r, red)
    elif kind == 1:
        for d in [-1, 1]:
            ball(d * r * 1.65, 0, r, red)
        ball(0, 0, r, "6b93a8")
    else:
        ball(0, 0, r, red)
        for d in [-1, 1]:
            ball(d * r * 0.95, r * 0.8, r * 0.66, ice)
    c.restore()


def note(x, y, s, z=27):
    txt(x, y, s, z, sub)


def badge(x, y, s, q=None):
    q = q or accent
    w = 30 * len(s) + 60
    box(x - w / 2, y - 27, w, 54, q, 27, a=0.12)
    txt(x, y, s, 26, q, b=1)


def at(phrase, seconds=0.42, lead=0.0):
    """Ramp a drawing change from the start of the cue containing this phrase."""
    for start, _, text in playing:
        if phrase in text:
            return ease((T - start + lead) / seconds)
    raise ValueError(f"beat-{i:02} 缺少动画所需的字幕 {phrase!r}")


base_key = None



def compose(row, t, title, draw, *, paper=False, burn=True):
    global c, i, T, u, ink, sub, accent, playing
    playing = row["cues"]
    T = t
    i = row["id"]
    u = t / (row["frames"] / FPS)
    ink, sub, accent = (
        (palette["paper_ink"], palette["paper_note"], palette["paper_accent"])
        if paper
        else (ice, gray, mint)
    )
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    c = cairo.Context(surf)
    c.scale(W / 1600, H / 900)
    c.set_line_cap(1)
    c.set_line_join(1)
    global base, base_key
    position = row.get("position", i)
    key = (i, position, COUNT, W, H, title, paper)
    if key != base_key:
        base_key = key
        base = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
        ctx = c
        c = cairo.Context(base)
        c.scale(W / 1600, H / 900)
        box(
            0,
            0,
            1600,
            900,
            grad(0, 0, 1430, 900, *palette["paper" if paper else "board"]),
        )
        for x in range(0, 1600, 60):
            line(x, 0, x, 900, ink, 1, 0.035)
        for y in range(0, 900, 60):
            line(0, y, 1600, y, ink, 1, 0.035)
        txt(70, 66, STYLE["series"], 28, accent, -1, 1)
        line(304, 48, 304, 84, sub, 2)
        txt(344, 65, title, layout["header_size"], ink, -1, 1, maxw=875)
        txt(1525, 65, f"EP. {STEM[2:]}     /     {position:02} — {COUNT}", 23, sub, 1, 1)
        line(72, HEADER_RULE, 1526, HEADER_RULE, sub, 1, 0.5)
        c = ctx
    c.save()
    c.identity_matrix()
    c.set_source_surface(base)
    c.paint()
    c.restore()
    c.save()
    draw()
    c.restore()
    top = layout["caption_top"]
    box(0, top, 1600, 900 - top, palette["caption_band"])
    if burn:
        for a, b, s in row["cues"]:
            if a <= t < b:
                txt(
                    800,
                    layout["caption_center"],
                    s,
                    layout["caption_size"],
                    ice,
                    b=1,
                    maxw=layout["caption_max_width"],
                )
    h = layout["progress_height"]
    box(0, 900 - h, 1600, h, palette["progress_track"])
    box(0, 900 - h, 1600 * (position - 1 + u) / COUNT, h, mint)
    return surf


def render(row, frame):
    """Render one silent segment. Preserve any previous render on failure."""
    n = row["id"]
    target = OUT / f"{n:02}.mp4"
    temp = target.with_suffix(".part.mp4")
    args = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "bgr0",
        "-s",
        f"{W}x{H}",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-threads",
        "3",
        "-c:v",
        "libx264",
        "-crf",
        str(VIDEO["crf"]),
        "-preset",
        VIDEO["preset"],
        "-pix_fmt",
        "yuv420p",
        str(temp),
    ]
    with subprocess.Popen(args, stdin=subprocess.PIPE) as proc:
        for k in range(row["frames"]):
            surface = frame(row, k / FPS)
            proc.stdin.write(surface.get_data())
        proc.stdin.close()
        if proc.wait():
            raise subprocess.CalledProcessError(proc.returncode, args)
    temp.replace(target)
    print("rendered", n, flush=True)


def main(titles, frame):
    global W, H
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "beats",
        nargs="+",
        help="check for stills, all for the full cut, or one or more beat numbers",
    )
    args = parser.parse_args()
    rows = load()
    if len(titles) != len(rows):
        parser.error("镜头标题与时间线数量不一致")
    OUT.mkdir(exist_ok=True, parents=True)
    if args.beats == ["check"]:
        W, H = 800, 450
        dest = OUT / "previews"
        dest.mkdir(exist_ok=True)
        for row in rows:
            # Some short cues fall between the two still frames.
            for _, _, caption in row["cues"]:
                font_runs(caption, fonts["body"], 1)
            for pct in [25, 85]:
                t = row["frames"] / FPS * pct / 100
                frame(row, t).write_to_png(str(dest / f"beat-{row['id']:02}-{pct}.png"))
        print(f"{len(rows) * 2} previews in {dest}")
        return
    if args.beats == ["all"]:
        selected = range(1, COUNT + 1)
    else:
        if not all(n.isdecimal() and 1 <= int(n) <= COUNT for n in args.beats):
            parser.error(f"请输入 check、all 或 1 至 {COUNT} 的镜头编号")
        selected = set(map(int, args.beats))
    for row in rows:
        if row["id"] in selected:
            render(row, frame)

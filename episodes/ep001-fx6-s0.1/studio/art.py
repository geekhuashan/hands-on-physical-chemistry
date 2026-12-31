"""Draw the 39 scenes with Cairo. Coordinates refer to a 1600 by 900 design canvas."""

import argparse
import re
import subprocess
from functools import lru_cache
from math import atan2, cos, log10, pi, sin, sqrt

import cairo
from settings import COUNT, FPS, OUT, STYLE, VIDEO
from timeline import load

W, H = VIDEO["width"], VIDEO["height"]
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


def candle(x, y, scale=1, sealed=True, fire=1, shrink=0.4, read="?", wet=0):
    local(x, y, scale)
    box(-242, 145, 484, 30, "53798b", 10)
    box(-219, 168, 438, 82, grad(-210, 0, 220, 0, "27475a", "486879", "17394f"), 12)
    box(-155, 183, 310, 52, "051e2c", 8)
    txt(0, 209, read, 32, mint, b=1)
    if sealed:
        c.save()
        if i == 1:
            c.rectangle(-270, -330, 540, 490)
            c.clip()
            c.translate(0, -660 * (1 - E(0.32, 0.47)))
        c.move_to(-187, 143)
        c.line_to(-187, -76)
        c.arc(0, -76, 187, pi, 2 * pi)
        c.line_to(187, 143)
        c.close_path()
        col("84e5ff", 0.094)
        c.fill_preserve()
        finish("94e3f6", 5, 0.85)
        c.arc(0, -76, 170, 3.5, 4.32)
        finish(ice, 12, 0.42)
        line(-171, -62, -171, 75, ice, 7, 0.38)
        box(-24, -289, 48, 25, "7eb8cc", 11)
        box(-205, 132, 410, 12, "a9d4d7", 4)
        for j in range(18):
            xx = -150 + j * 17
            yy = -35 - sqrt(155**2 - xx**2) + wet * ((j * 37) % 110)
            dot(xx, yy, 4 + 3 * sin(j) ** 2, blue, a=wet)
        box(-163, 120, 326, 12, blue, 6, a=wet)
        c.restore()
    box(-95, 107, 190, 24, "b68343", 10)
    box(-86, 100, 172, 12, gold, 6)
    h = 185 - 91 * shrink
    box(
        -51,
        103 - h,
        102,
        h,
        grad(-52, 0, 51, 0, "c88d62", "ffdf9d", "fff2d0", "db9257"),
        10,
    )
    for j in range(3):
        box(-40 + j * 31, 104 - h, 16, 22 + j * 9, "ffe5ae", 8)
    line(0, 106 - h, 1, 84 - h, navy, 6)
    if fire > 0:
        local(0, 90 - h, fire)
        glow(0, -42, 170, "ffad36", 0.46)
        for j, q in enumerate(["ff8739", "ffce4d", "fff5b5"]):
            c.save()
            c.scale(1 - j * 0.24, 1 - j * 0.29)
            c.move_to(0, 0)
            p = 14 * sin(5 * T) + 6 * sin(13 * T)
            c.curve_to(-58, -13, -8, -73, p, -122 + 7 * sin(8 * T))
            c.curve_to(-2, -78, 73, -26, 0, 0)
            finish(q)
            c.restore()
        c.restore()
    c.restore()


def gauge(x, y, r, f=0, label="?", unit="Δp   /   kPa"):
    local(x, y, r / 170)
    dot(0, 0, 173, "071e2f")
    dot(0, 0, 166, grad(-160, -130, 110, 160, "c2dae0", "567782", "d5ebef"))
    dot(0, 0, 153, "102f41")
    for j in range(41):
        a = (j / 40 - 0.5) * 4.5 - pi / 2
        l = 119 if j % 5 == 0 else 132
        line(
            l * cos(a),
            l * sin(a),
            141 * cos(a),
            141 * sin(a),
            mint if j < 20 else ice,
            4 if j % 5 == 0 else 2,
        )
        if not j % 10 and unit:
            txt(99 * cos(a), 99 * sin(a), str(j // 5 - 4), 18, ice)
    a = -pi / 2 + f * 2.25 / 4
    poly(
        [
            (-6 * sin(a), 6 * cos(a)),
            (128 * cos(a), 128 * sin(a)),
            (6 * sin(a), -6 * cos(a)),
        ],
        gold,
    )
    dot(0, 0, 12, gold)
    txt(0, 48, unit, 18, ice)
    txt(0, 89, label, 31, gold, b=1)
    c.restore()


def syringe():
    lo, hi = (0.38, 0.59) if i == 3 else (0.072, 0.133)
    f = E(lo, hi)
    v = 20 - 10 * f
    p = 2000 / v
    # At 20 mL the handle ends at x = 964. The graph starts at x = 1020.
    local(118, 452, 0.83)
    box(-55, -20, 68, 40, "86afc1", 7)
    box(-65, -30, 18, 60, gold, 6)
    box(0, -104, 675, 208, ice, 15, 4)
    w = 30 * v
    box(4, -100, w, 200, blue, a=0.15)
    for j in range(21):
        line(j * 30, -104, j * 30, -75 if j % 5 == 0 else -91, ice, 2)
        if not j % 5:
            txt(j * 30, -141, str(j), 35, ice)
    txt(680, -141, "mL", 34, gray)
    # Integrate the collision clock along the piston trajectory.
    phase = (
        T
        * sum(
            572 / (572 - 300 * ease((u * (n + 0.5) / 60 - lo) / (hi - lo)))
            for n in range(60)
        )
        / 60
    )
    for j in range(22):
        r = (j * 0.618 + 0.27 * sin(8.7 * j) + phase * (0.32 + 0.013 * j)) % 2
        x = 16 + (w - 28) * (1 - abs(1 - r))
        y = 79 * (1 - 2 * abs((j * 0.233 + 0.53 * sin(3.7 * j) + T * (0.38 + 0.017 * j)) % 2 - 1))
        line(x - 17 * (1 if r < 1 else -1), y - 5, x, y, mint, 4, 0.42)
        ball(x, y, 9, mint)
        if w - x < 28:
            dot(w, y, 14, gold, a=0.58)
    box(w, -99, 32, 198, gold, 7)
    box(w + 32, -21, 377, 42, grad(0, -20, 0, 20, "7497ad", ice, "648498"), 5)
    box(w + 395, -91, 24, 182, ice, 8)
    arr(w + 310, -66, w + 190, -66, gold)
    txt(401, 195, f"{v:.1f} mL   /   {p:.0f} kPa", 52, gold, b=1)
    c.restore()
    if i == 3:
        txt(1230, 355, "分子变多了？", 44, ink, b=1)
        txt(1230, 451, "还是撞得更勤了？", 37, mint)
        txt(1230, 565, "封住出口 · 慢推", 42, gold)
        txt(800, 712, "同一份气体   ·   等温模型   ·   绝对压强", 41, ice)
    elif T < playing[7][0]:
        X = 1020
        Y = 612
        arr(X, Y, X, 269, gray)
        arr(X, Y, 1500, Y, gray)
        txt(1030, 219, "p / kPa", 36)
        txt(1460, 649, "V / mL", 34)
        poly([(X + j * 1.8, Y - 26000 / j) for j in range(80, 251)], mint, 5)
        dot(X + 360, Y - 130, 12, ice, 3)
        if T >= playing[3][0]:
            txt(450, 238, "20 → 10 mL    100 → 200 kPa", 41, ice, b=1)
        box(X, Y - p * 1.3, v * 18, p * 1.3, mint, a=0.13)
        dot(X + v * 18, Y - p * 1.3, 10, gold)
        txt(1305, 288, "pV = 2.0 J", 38, gold, b=1)
        txt(800, 715, "同一份理想气体   ·   初末同温   ·   绝对压强", 41, ice)
    elif T < playing[10][0]:
        # One representative particle with fixed normal speed. Count the hits
        # on the right wall over the same two round trips of the long path.
        txt(1240, 231, "同样久，撞几次？", 44, ice, b=1)
        distance = 4 * clamp((T - playing[7][0]) / 4.9)
        for j in range(2):
            width = 302 / (j + 1)
            y = 350 + 191 * j
            x = 1044
            travel = distance * (j + 1)
            count = int((travel + 1) / 2)
            box(x, y - 33, width, 66, blue, 3, 4)
            line(x + width, y - 38, x + width, y + 38, gold, 10)
            z = x + width * (1 - abs(1 - travel % 2))
            dot(z, y, 14, mint)
            txt(1440, y, f"{count} 次", 44, gold, b=1)
            txt(x, y + 77, ["20 mL", "10 mL"][j], 37, ice, -1)
        txt(800, 715, "单个分子示意   ·   沿筒方向的速率相同   ·   只数撞活塞", 41, ice)
    else:
        for j, k in enumerate("xyz"):
            xx = 1080 + j * 134
            box(xx, 394, 116, 116, [mint, blue, gold][j], 8, a=0.8)
            txt(xx + 58, 452, k, 52, navy, b=1)
        txt(1270, 248, "单一组分理想气体", 43, ice)
        txt(1270, 327, "三个方向均分", 40, ice)
        txt(1270, 585, "pV = ⅓ Nm⟨v²⟩", 42, gold)
        txt(800, 715, "N 为分子数   ·   m 为单个分子的质量   ·   各方向运动等价", 41, ice)


def lab():
    if i in [3, 16]:
        syringe()
        return
    if i in [1, 2, 39]:
        end = i == 39
        candle(
            473,
            470,
            0.98,
            i != 1 or u > 0.32,
            0 if end else 1 - E(0.62, 0.85) if i == 1 else 0,
            1 if i != 1 else E(0.04, 0.75),
            "Δm = 0" if (end and T > 0.9) or (i == 2 and T >= 2.1) else "Δm = ?",
            1 if end else 0,
        )
        if i == 1:
            txt(1111, 330, "蜡烛烧短了", 73, ice, b=1, serif=True)
            txt(1111, 439, "针筒压顶了", 73, gold, b=1, serif=True)
            line(900, 526, 1322, 526, mint)
            note(1111, 594, "从日常现象走向定量")
        else:
            line(662, 455, 662 + 298 * (1 if end else E(0.01, 0.2)), 455, "80b2bf", 10)
            if end:
                drop = ease((T - 1.6) / 1.38)
                gauge(1130, 430, 196, -3.22 * drop, "−3.22" if T > 2.97 else "?")
                txt(1130, 173, "罩内压差 · 放大示意", 41, ice)
                if T < playing[1][0]:
                    txt(1110, 694, "同温 · 定容 · 初末水汽饱和", 41, ice)
                else:
                    if T >= playing[2][0]:
                        c.set_dash([16, 9])
                        box(209, 161, 528, 483, mint, 46, 4)
                        c.set_dash([])
                    question = "系统的边界在哪儿？" if T < playing[3][0] else "气压计测的是什么？"
                    txt(1105, 683, question, 42, gold, b=1)
            else:
                gauge(1130, 430, 182, 0, "?")
                txt(1110, 688, "冷却后，指针还回零吗？", 42, gold)
                if T < 3.87:
                    line(816, 186, 1444, 186, gray, 4, 0.4)
                    line(816, 186, 816 + 628 * E(0.23, 0.44), 186, mint, 6)
                else:
                    box(720, 144, 800, 84, "f4e7cc", 10)
                    txt(1120, 186, "§0.1  物理化学的建立与发展  ·  第 2–4 页", 39, "17394f", b=1)
        if end and T >= next((a for a, b, txt0 in playing if "下一集" in txt0), 12):
            box(0, 144, 1600, 617, navy, a=1)
            txt(800, 303, "下一集   /   绪论 0.2", 31, mint)
            txt(800, 440, "物理化学的目的和内容", 72, ice, b=1, serif=True)
            note(800, 582, "动手学物理化学    ·    花衫    /    文章与分镜")
            txt(800, 650, "旁白使用花衫本人授权的 AI 复刻音色", 24, sub)
        return
    if i in (4, 5, 7, 8, 36):
        closed = i in [7, 8, 36]
        f = E(0.25, 0.79)
        candle(
            414,
            463,
            0.98,
            closed,
            1 - f if i == 36 else 0 if i == 8 and T >= playing[3][0] else 1,
            (0.62 if T >= playing[3][0] else 0.26 + 0.6 * E(0.02, 0.48))
            if i == 8 else 0.25 + 0.72 * f,
            ("Δm = ?" if i == 7 and T < 3 else "Δm = 0") if closed else "Δm < 0",
            f if i == 36 else 0,
        )
        if i == 36:
            for j in range(2):
                x = 953 + 337 * j
                txt(x, 280, ["初态", "冷却后"][j], 33)
                box(x - 104, 339, 208, 246, gray, 10, 3)
                for k in range(12):
                    mol(
                        x - 72 + (k % 4) * 49,
                        380 + k // 4 * 68 + 7 * sin(k + T * 2),
                        11,
                        2,
                        k * 0.6,
                    )
                txt(x, 622, "298 K", 39, mint)
            txt(1120, 192, "等体积 · 饱和水汽等量", 42, gold)
            txt(1120, 707, "液水另计，忽略所占体积", 41, ice)
        elif i == 7:
            f = E(0.033, 0.265)
            c.set_dash([13, 8])
            box(304 - 150 * f, 341 - 182 * f, 220 + 300 * f, 265 + 213 * f, mint, 35, 5)
            c.set_dash([])
            txt(1114, 219, "密闭 · 没有物质进出", 44, mint, b=1)
            for j, (name, k) in enumerate([("氧气", 0), ("二氧化碳", 1), ("水", 2)]):
                y = 347 + j * 139
                mol(845, y, 26, k, T * 0.52)
                txt(922, y, name, 42, ice, -1, 1)
                txt(1450, y, "罩内消耗" if not j else "罩内生成", 43, blue if not j else gold, 1, 1)
        elif i == 5:
            txt(1099, 286, "金属煅烧", 42)
            for j in range(13):
                ball(947 + j * 25, 525 - 24 * sin(pi * j / 12), 28, "b7cad6")
            for j in range(6):
                mol(983 + j * 47, 364 + 105 * f, 15, 0, j + T)
            txt(1100, 631, "Δm > 0", 52, gold)
        elif i == 8:
            snapshot = T >= playing[3][0]
            n = 1 if snapshot else 0.5 + round(8 * E(0.02, 0.48)) / 8
            if snapshot:
                box(734, 145, 763, 78, "f4e7cc", 10)
                txt(1116, 183, "切回 1 mmol 算例", 45, "17394f", b=1)
            for j, (k, s, q) in enumerate(
                [
                    ("模型蜡", 0.352, mint),
                    ("消耗的氧气", 1.216, blue),
                    ("全部产物", 1.568, gold),
                ]
            ):
                y = 290 + j * 128
                txt(820, y, k, 40, ink, -1)
                txt(1425, y, "%.3f g" % (s * n), 40, q, 1, 1)
                box(820, y + 36, s * n * 252, 15, q, 7)
            txt(1115, 694, "气压变化   Δp = ?" if snapshot else f"耗蜡量   {n:.3f} mmol", 42, mint)
        else:
            for j, (s, k) in enumerate([("氧气", 0), ("二氧化碳", 1), ("水", 2)]):
                y = 325 + j * 126
                mol(879, y, 25, k, T * 0.6)
                txt(980, y, s, 34, ink, -1)
                arr(
                    1425 if not j else 1197,
                    y,
                    1197 if not j else 1425,
                    y,
                    [blue, red, mint][j],
                )
                dot(1197 + 228 * ((T * 0.45 * (1 if j else -1)) % 1), y, 9, gold)
            badge(
                1112, 687, "罩内转化 · 无物质进出" if closed else "敞口 · 物质跨过边界"
            )


history = {
    6: (
        "18 世纪",
        "把空气也称进去",
        "罗蒙诺索夫   /   密闭称量",
        "拉瓦锡   /   氧化与燃烧",
    ),
    9: ("1780s", "热量也能测量", "拉瓦锡和拉普拉斯", "冰量热计   ·   以融冰量测热"),
    10: ("1840", "盖斯定律", "相同初态与终态", "ΔH = ΔH₁ + ΔH₂"),
    11: (
        "19 世纪初",
        "电量与析出量",
        "伏打   →   戴维   →   法拉第",
        "电量 Q = 电流 × 时间（恒流）",
    ),
    12: (
        "19 世纪",
        "组成与周期性",
        "道尔顿   /   原子学说",
        "门捷列夫   /   元素周期律",
    ),
    13: ("1860s", "反应有多快？", "古德贝格和瓦格", "浓度如何影响反应速率"),
    14: ("19 世纪末", "温度、溶液与催化", "阿伦尼乌斯   ·   范特霍夫", "奥斯特瓦尔德"),
    15: ("1870s", "方向与限度", "吉布斯   /   自由能", "恒温恒压   ·   仅做体积功"),
    17: ("1927", "氢原子怎样成键？", "海特勒和伦敦", "用量子力学研究共价键"),
    18: ("18 世纪中叶", "一个名字的来历", "罗蒙诺索夫", "“物理化学”"),
    19: (
        "1887",
        "有了自己的期刊",
        "奥斯特瓦尔德和范特霍夫",
        "物理化学独立建科的重要标志",
    ),
}


def history_art():
    d, h, s, z = history[i]
    x = 928
    txt(x, 261, d, 42, accent, -1, 1)
    txt(x, 376, h, 50, ink, -1, 1, maxw=600, serif=True)
    line(x, 451, x + 546 * E(0.03, 0.33), 451, accent, 4)
    if i == 15:
        txt(x, 512, "恒温恒压 · 仅做体积功", 42, ink, -1, 1, ease(T - 4))
        txt(x, 608, "朝 G 降低的方向变", 41, accent, -1, 1, ease(T - 7))
        txt(x, 699, "G 最低处达到平衡", 41, ink, -1, 1, ease(T - 10))
    else:
        txt(x, 521, s, 30, ink, -1, a=E(0.12, 0.26))
        txt(x, 607, z, 33, accent, -1, 1, E(0.37, 0.56), 580)
    local(465, 451)
    f = E(0.1, 0.83)
    teal = "147e80"
    rust = "b54b32"
    dot(0, 0, 262, teal, a=0.055)
    dot(0, 0, 264, teal, 1, 0.28)
    for j in range(60):
        r = j * pi / 30
        line(254 * cos(r), 254 * sin(r), 260 * cos(r), 260 * sin(r), teal, 1, 0.5)
    if i == 6:
        poly([(-46, 164), (0, -65), (46, 164)], ink)
        box(-109, 155, 218, 19, ink, 6)
        c.rotate(0.13 * (1 - f))
        line(-176, -68, 176, -68, teal, 10)
        dot(0, -68, 15, rust)
        for j in [-145, 145]:
            poly([(j - 70, 75), (j, -68), (j + 70, 75)], ink, 3)
            box(j - 72, 74, 144, 14, teal, 6)
            if j < 0:
                box(j - 36, -8, 72, 81, teal, 18, 4)
                box(j - 25, -15, 50, 10, ink)
                for k in range(5):
                    dot(j + 19 * sin(k + T), 32 + 23 * cos(k * 5 + T), 6, rust)
            else:
                box(j - 37, 31, 74, 40, rust, 6)
                box(j - 15, 18, 30, 18, rust, 5)
    elif i == 9:
        box(-143, -164, 286, 216, teal, 18, 4)
        for j in range(15):
            xx = -114 + (j % 5) * 56
            yy = -132 + j // 5 * 70
            box(xx - 23, yy - 23, 46, 46, "9ed6dc", 7)
            line(xx - 16, yy, xx, yy - 15, ice, 4)
        dot(0, -60, 68, rust)
        txt(0, -60, "热", 45, "ffffff")
        box(-21, 51, 42, 28, ink)
        dot(0, 86 + 67 * (T % 1), 8, teal)
        poly([(-60, 112), (-60, 196), (60, 196), (60, 112)], ink, 4)
        box(-56, 194 - 45 * f, 112, 45 * f, teal)
    elif i == 10:
        for x, y, l in [(-176, 113, "A"), (0, -128, "B"), (176, 113, "C")]:
            dot(x, y, 36, ink)
            txt(x, y, l, 30, ice)
        arr(-149, 80, -28, -90, teal)
        arr(28, -90, 149, 80, teal)
        arr(-127, 113, 127, 113, rust)
        txt(-150, -43, "ΔH₁", 26)
        txt(150, -43, "ΔH₂", 26)
        txt(0, 156, "ΔH", 29, rust)
        dot(-125 + 250 * E(0.08, 0.47), 113, 11, gold)
        if T >= playing[2][0]:
            pos = ease((T - playing[2][0]) / 3.9)
            dot(-149 + 298 * pos, 80 - 170 * (1 - abs(1 - 2 * pos)), 12, teal)
    elif i == 11:
        for j in range(10):
            box(-191, 85 - j * 20, 105, 18, teal if j % 2 else rust, 5)
        poly([(-144, -94), (-144, -155), (39, -155), (39, -58)], ink, 5)
        poly([(-144, 100), (-144, 151), (221, 151), (221, -126), (151, -126), (151, -66)], ink, 5)
        txt(6, -100, "+", 36, rust, b=1)
        txt(118, -98, "−", 36, teal, b=1)
        txt(0, 201, "电量加倍，析出量加倍", 35, ink, b=1, a=E(0.67, 0.73))
        txt(747, 245, "同一电极反应 · 电流效率相同", 39, ink, a=E(0.38, 0.55))
        box(-4, -27, 208, 153, "b4dce1", 8)
        for x in [39, 151]:
            box(x - 12, -86, 24, 186, ink, 4)
        box(139 - 13 * f, 2, 12 + 13 * f, 97, rust)
        for j in range(13):
            dot(63 + 56 * ((j * 0.16 + T * 0.37) % 1), j * 10 - 18, 5, teal)
        poly([(-5, -60), (-5, 127), (205, 127), (205, -60)], ink, 5)
    elif i == 12:
        for j in range(24):
            x = (j % 6 - 2.5) * 60
            y = (j // 6 - 1.5) * 68
            box(x - 28, y - 30, 56, 60, teal, 4, 2, f)
            ball(
                x + (1 - f) * 56 * sin(T + j),
                y + (1 - f) * 71 * cos(T * 2 + j),
                12 + (j % 6) * 2,
                [mint, gold, red][j % 3],
            )
        txt(0, 190, "周期性排列示意", 34, a=E(0.67, 0.83))
    elif i == 13:
        for j in range(2):
            xx = j * 217 - 109
            box(xx - 94, -127, 188, 254, teal, 12, 3)
            for k in range(9 + 18 * j):
                ball(
                    xx + 72 * sin(k * 4 + T * (0.6 + k % 3)),
                    99 * cos(k * 1.3 + T),
                    11,
                    red if k % 2 else mint,
                )
            txt(xx, 169, ["低浓度", "高浓度"][j], 26)
    elif i in [14, 15]:
        arr(-177, 153, -177, -156, ink)
        arr(-177, 153, 210, 153, ink)

        def path(t, b):
            return (
                -155 + 338 * t,
                (
                    5 + 90 * t - b * sin(pi * t) ** 2
                    if i == 14
                    else 98 - 840 * (t - 0.5) ** 2
                ),
            )

        for b, q in [(189, rust), (110, teal)] if i == 14 else [(176, teal)]:
            poly([path(j / 100, b) for j in range(101)], q, 5)
            dot(*path(E(0.04, 0.91) if i == 14 else E(0.04, 0.88) / 2, b), 10, q)
        if i == 14:
            arr(14, -115, 14, -78, ink, 4)
            txt(-196, -189, "能量", 30, ink)
        else:
            txt(-207, -146, "G", 34, ink)
            line(14, 98, 14, 150, rust, 4, E(0.74, 0.91))
        txt(0, 199, "反应坐标" if i == 14 else "反应进度 ξ", 34)
        txt(15, -208, "催化降低能垒" if i == 14 else "吉布斯自由能", 35)
    elif i == 17:
        for j in [-1, 1]:
            x = j * (137 - 86 * f)
            glow(x, 0, 146, teal, 0.55)
            dot(x, 0, 12, rust)
            txt(x, 144, "H", 34)
            dot(x + 98 * cos(T * 2 + j), 68 * sin(T * 2 + j), 7, teal)
        txt(0, -181, "H + H   →   H₂", 35)
    else:
        c.rotate(-0.12 + 0.14 * f)
        box(-148, -188, 316, 405, ink, 6, a=0.17)
        box(-160, -201, 316, 405, "fffaf0", 5)
        box(-160, -201, 15, 405, teal)
        line(-110, -111, 114, -111, rust, 3)
        line(-110, 86, 114, 86, rust, 3)
        txt(0, -147, "1887" if i == 19 else "1750s", 25, accent)
        txt(0, -28, "物理化学", 51, ink, b=1, serif=True)
        txt(0, 36, "杂 志" if i == 19 else "学科名称", 27, teal)
        for j in range(3):
            line(
                -88,
                125 + j * 14,
                -88 + 176 * E(0.25 + 0.12 * j, 0.48 + 0.12 * j),
                125 + j * 14,
                ink,
                2,
                0.35,
            )
        if i == 19:
            c.rotate(0.14)
            dot(101, 120, 51, rust, 4, E(0.62, 0.7))
            txt(101, 120, "创刊", 27, rust, b=1, a=E(0.62, 0.7))
    c.restore()


def crystal(x, y, s, d):
    local(x, y, s)
    for j in range(2):
        for k in [0, 1]:
            for h in [0, 1]:
                xx = (k - h) * 84 * (1 - d) + (k * 2 + h - 1.5) * 216 * d
                yy = ((k + h - 1) * 41 + (1 - 2 * j) * 48.5) * (1 - d) + (1 - 2 * j) * 126 * d
                p = (xx, yy)
                l = (xx - 84, yy - 41)
                r = (xx + 84, yy - 41)
                up = (xx, yy - 82)
                for shape, q in [
                    ([l, p, r, up], mint),
                    ([l, p, (xx, yy + 97), (xx - 84, yy + 56)], "16817f"),
                    ([p, r, (xx + 84, yy + 56), (xx, yy + 97)], "285477"),
                ]:
                    poly(shape, q)
                    poly(shape + [shape[0]], navy, 2)
    c.restore()


def lattice(x, y, s, lit=False):
    local(x, y, s)
    for j in range(5):
        for k in range(9):
            if 3 <= k <= 4 and j < 3:
                continue
            active = j == 0 or j == 3 and k in (3, 4) or j < 3 and k in (2, 5)
            ball((k - 4) * 54, j * 49, 29, gold if active and lit else "5eb1bd")
    c.restore()


def pellet(x, y, r):
    ball(x, y, r, "59c5bb")
    for j in range(38):
        a = j * 2.4 + T * 0.086
        b = r * 0.86 * sqrt(j / 38)
        X = x + b * cos(a)
        Y = y + b * sin(a)
        dot(X, Y, r * 0.087, navy)
        dot(X + 2, Y + 3, r * 0.07, "225368")


directions = [
    "宏观  →  微观",
    "体相  →  表相",
    "静态  →  动态",
    "定性  →  定量",
    "单一  →  交叉",
    "平衡  →  非平衡",
]


def modern():
    f = E(0.1, 0.81)
    if i in [20, 27]:
        local(511, 453)
        for y, d in [(-143, 1), (144, -1)]:
            x = -360 * d
            line(x, y, 0, y, "608da4", 29)
            for j in range(5):
                dot(
                    x * (1 - (T * 0.33 + j * 0.2) % 1)
                    if d == 1
                    else x * ((T * 0.33 + j * 0.2) % 1),
                    y,
                    8,
                    mint if d == 1 else gold,
                )
        box(
            -169,
            -230,
            338,
            460,
            grad(-169, 0, 169, 0, "29546a", "638595", "345d72", "133347"),
            100,
        )
        box(-141, -163, 282, 329, navy, 54)
        for j in range(24):
            b = (j * 0.127 + T * 0.117) % 1
            mol(105 * sin(11 * j + T), -137 + b * 277, 12, int(b > 0.55), j + T)
        for y in [-65, 65]:
            box(-190, y, 380, 15, "80a9b2", 7)
        c.restore()
        if i == 20:
            for j, k in enumerate(["能转化多少？", "要花多久？", "用什么催化剂？"]):
                txt(1003, 301 + j * 139, "0" + str(j + 1), 26, mint)
                txt(
                    1077, 301 + j * 139, k, 41, ink, -1, 1, E(j * 0.24, j * 0.24 + 0.18)
                )
        else:
            gauge(1140, 399, 161, 0, "稳态", "")
            txt(1140, 640, "出口组成稳定，净反应继续", 43, gold)
    elif i in [21, 28]:
        pellet(460, 440, 200)
        for j, d in enumerate(directions):
            y = 230 + 82 * j
            txt(900, y, "0" + str(j + 1), 24, mint)
            txt(993, y, d, 34, ink, -1, a=0.23 + 0.77 * E(0.12 * j, 0.12 * j + 0.17))
        if i == 28:
            line(258, 688, 662, 688, gold, 3)
            txt(460, 647, "直径  d", 28, gold)
    elif i in [22, 23, 24]:
        if i == 22:
            gauge(363, 420, 164, 2 * f, str(round(25 + 15 * f)) + " %", "")
            txt(363, 657, "出口产物占比 · 示意", 41, ice)
            arr(618, 434, 825, 434, gold)
            lattice(1170, 411, 1.1, True)
            for j in range(5):
                mol(980 + j * 96, 286 + 27 * sin(T + j), 21, j % 2, T + j)
        elif i == 23:
            pellet(349, 437, 179)
            arr(589, 440, 781, 440, mint)
            lattice(1157, 308, 1.22, u > 0.29)
            mol(1124, 223 + 210 * f, 19, 0, T)
            txt(1157, 671, "孔道内壁也是表面", 35, gold)
        else:
            # A and B first adsorb on two neighbouring sites, then leave as AB.
            settle = E(0.29, 0.59)
            depart = E(0.84, 0.97)
            bond = E(0.68, 0.78)
            for j in range(3):
                for k in range(10):
                    active = k in (4, 5) and not j
                    ball(440 + 80 * k, 463 + 67 * j, 39, gold if active else "5eb1bd")
            y = 287 + 103 * settle - 109 * depart
            gap = 40 + 127 * (1 - settle)
            if bond > 0:
                line(800 - gap, y, 800 + gap, y, gold, 16, bond)
            for sign, q in [(-1, red), (1, blue)]:
                x = 800 + sign * gap
                ball(x, y, 34, q)
                txt(x, y, "A" if sign == -1 else "B", 33, ice, b=1)
            for j, k in enumerate(["吸附", "反应", "离开"]):
                step = 0 if u < 0.67 else 1 if u < 0.845 else 2
                txt(390 + 410 * j, 702, k, 46, gold if j == step else gray, b=1)
            txt(800, 188, "表面反应示意   ·   A + B → AB", 42, ice)
    elif i == 25:
        arr(212, 635, 212, 237, gray)
        arr(212, 635, 921, 635, gray)
        txt(214, 194, "转化量 / mol", 37)
        txt(715, 688, "t / s", 38)
        f = 0.18 + 0.82 * E(0.04, 0.82)
        line(834, 626, 834, 646, ice)
        txt(834, 682, "5", 32, ice)
        for k, s in enumerate(["0.5", "1.0"], 1):
            yy = 635 - k * 162
            txt(158, yy, s, 36, ice)
            c.set_dash([10, 10])
            line(212, yy, 834, yy, ice, 2, 0.35)
            c.set_dash([])
        for j, q in enumerate([blue, gold]):
            x = 622 * f
            y = (162 + 162 * j) * f
            line(212, 635, 212 + x, 635 - y, q, 6)
            dot(212 + x, 635 - y, 10, q)
            txt(1190, 346 + j * 140, ["0.10 mol/s", "0.20 mol/s"][j], 48, q, b=1)
        txt(1190, 614, "同样 5 秒，转化量差一倍", 39, ice, a=E(0.7, 0.82))
        txt(1190, 694, "匀速示例 · 斜率表示速率", 41, ice)
    elif i == 26:
        pellet(340, 435, 154)
        arr(585, 438, 773, 438, gold)
        for j in range(110):
            a = j * 2.4
            b = sqrt(j / 110) * 192
            x = b * cos(a)
            y = b * sin(a)
            if abs(x) < 67 and y < 0:
                continue
            ball(1145 + x, 460 + y, 36 + 4 * sin(T + j), [mint, blue, "b4a8e9"][j % 3])
        mol(1145, 199 + 194 * f, 32, 1, T * 0.1)
        txt(1145, 708, "酶与底物", 31)
    elif i in [29, 30]:
        # Unfold the two layers into rows so all eight cubes are visible.
        phase = E(0.33, 0.72) if i == 29 else 1
        crystal(474, 448, 1.06 - 0.12 * phase, phase)
        txt(1156, 308, "1   →   8", 69, gold, b=1)
        txt(1156, 440, "总体积不变" if i == 30 else "总体积变了吗？", 45)
        if i == 30:
            for k in range(8):
                x = 474 + (k % 4 - 1.5) * 216 * 0.94
                y = 448 + (2 * (k // 4) - 1) * 126 * 0.94 - 36
                txt(x, y, str(k + 1), 31, navy, b=1, a=E(k * 0.06, 0.08 + k * 0.06))
        if i == 30:
            txt(1156, 570, "8 × (½)² = 2", 51, mint, b=1, a=E(0.25, 0.48))
            txt(1156, 661, "分开后总表面积翻倍", 41, ice, a=E(0.64, 0.77))
        else:
            note(1156, 582, "沿三个方向各切一刀")
    elif i == 31:
        for j in range(3):
            for k in range(1, 10):
                x = 194 + (j + log10(k)) * 404
                line(x, 484, x, 484 + (41 if k == 1 else 22), gray, 3)
        line(194, 484, 1406, 484, ice, 4)
        box(194, 400, 808, 74, mint, 10, a=0.17 * f)
        for j in range(4):
            txt(194 + j * 404, 576, ["1 nm", "10 nm", "100 nm", "1 μm"][j], 32)
        x = 1406 - 1212 * f
        dot(x, 484, 11, gold)
        line(x, 387, x, 484, gold)
        txt(x, 328, "%.1f nm" % (1000 ** (1 - f)), 37, gold)
        txt(800, 220, "1 μm = 1000 nm", 47, ice, b=1)
        txt(800, 687, "纳米尺度通常约为 1–100 nm", 42, mint, a=f)
    elif i == 32:
        crystal(292, 445, 0.72, 0)
        pellet(800, 445, 105)
        mol(1307, 445, 47, 1, T * 0.3)
        for j, k in enumerate(["宏观平均", "介观行为", "原子与分子"]):
            txt(292 + j * 508, 655, k, 32, gold if j == 1 else ice)
        for x in [493, 1007]:
            arr(x, 448, x + 101, 448, mint)
    else:
        for j, k in enumerate(["催化表面", "原子簇", "分子运动", "生物大分子"]):
            x = 236 + j * 375
            dot(x, 424, 152, mint, 2, 0.22 + 0.72 * E(j * 0.16, 0.15 + j * 0.16))
            txt(x, 650, k, 33)
            if j == 0:
                lattice(x, 390, 0.48, True)
            if j == 1:
                pellet(x, 424, 89)
            if j == 2:
                mol(x, 424 + 25 * sin(T), 34, 1, T)
            if j == 3:
                for n in range(18):
                    a = 71 * sin(n * 0.45 + T)
                    y = 320 + 12 * n
                    line(x - a, y, x + a, y, gray, 4)
                    ball(x - a, y, 12, mint)
                    ball(x + a, y, 12, gold)


def endcalc():
    if i == 34:
        txt(800, 217, "模型计算   ·   密闭定容   ·   10.0 L   ·   298 K   ·   氧气充足", 43, ice, b=1)
        for j, (x, key, n) in enumerate(
            [
                (272, "C₂₅H₅₂", "1.00"),
                (644, "O₂", "38"),
                (1020, "CO₂", "25"),
                (1365, "H₂O", "26"),
            ]
        ):
            onset = playing[[5, 7, 8, 9][j]][0]
            t = ease((T - onset + 0.12) / 0.27)
            q = [gold, blue, mint, ice][j]
            if j:
                txt(x - 181, 498, ["", "+", "→", "+"][j], 49, sub)
            if j == 0:
                for k in range(25):
                    ball(x - 108 + 9 * k, 375 + 8 * (-1) ** k, 9, gold)
            else:
                mol(x, 370, 32, j - 1, 0.25 * sin(T))
            if j == 0 and T < playing[4][0]:
                key = "C₂₅…" if T >= playing[3][0] else "模型蜡"
            txt(x, 494, ("" if not j else "? " if T < onset else n + " ") + key, 48, q, b=1)
            txt(x, 587, n + " mmol", 41, q, a=t)
        txt(800, 702, "初末水汽均饱和   ·   净生成的水按冷却后的液态水计", 41, ice)
    if i == 35:
        for j, (x, h, labels, vals) in enumerate(
            [
                (449, "参与反应", ["蜡", "氧气"], [0.352, 1.216]),
                (1151, "生成物", ["二氧化碳", "水"], [1.10, 0.468]),
            ]
        ):
            txt(x, 243, h, 35)
            y = 420
            for k, n in enumerate(vals):
                q = [[gold, blue], [mint, ice]][j][k]
                f = E(0.06 + 0.45 * j + 0.1 * k, 0.16 + 0.45 * j + 0.1 * k)
                txt(x - 215, 329 + 65 * k, labels[k], 29, q, -1)
                txt(x + 214, 329 + 65 * k, f"{n:.3f} g", 32, q, 1, 1, f)
                box(x - 214 + sum(vals[:k]) * 272, 465, n * 272 * f, 31, q, 3)
            txt(x, 562, "1.568 g", 51, ink, b=1, a=E(0.27 + 0.41 * j, 0.36 + 0.41 * j))
        txt(800, 559, "=", 52, mint, a=E(0.7, 0.8))
        txt(800, 691, "整个装置    Δm = 0", 39, gold, a=E(0.75, 0.91))
    if i == 37:
        for j, (name, n, q) in enumerate(
            [("消耗 O₂", 38, blue), ("生成 CO₂", 25, mint)]
        ):
            y = 277 + 133 * j
            txt(213, y, name, 32, q, -1)
            for k in range(n):
                dot(
                    460 + k * 20,
                    y,
                    7.8,
                    q,
                    a=0.1
                    + 0.9 * E(0.07 + j * 0.27 + k * 0.006, 0.14 + j * 0.27 + k * 0.006),
                )
            txt(1350, y, ["−38 mmol", "+25 mmol"][j], 42, q, b=1)
        box(950, 233, 260, 88, gold, 15, 3, E(0.55, 0.67))
        txt(800, 568, "Δn = 25 − 38 = −13 mmol", 53, gold, b=1, a=E(0.47, 0.66))
        txt(800, 185, "气相收支   ·   每点代表 1 mmol", 41, ice)
        txt(800, 685, "忽略 CO₂ 溶解和凝聚相体积变化", 42, ice)
    if i == 38:
        if T < playing[2][0]:
            for j, (kind, constant, changed) in enumerate(
                [("针筒", "气体的量不变", "体积减半"), ("钟罩", "气相体积不变", "气体少 13 mmol")]
            ):
                x = 460 + 680 * j
                active = int(T >= playing[1][0]) == j
                box(x - 296, 220, 592, 405, mint if active else blue, 25, 5)
                txt(x, 302, kind, 54, ice, b=1)
                txt(x, 421, constant, 44, mint)
                txt(x, 537, changed, 54, gold, b=1)
            txt(800, 703, "理想气体近似   ·   初末同温", 42, ice)
            return
        f = E(0.62, 0.80)
        gauge(430, 438, 222, -3.22 * f, f"{-3.22 * f:.2f}" if f else "0.00")
        txt(1115, 273, "Δp = Δn RT / V", 54, ice, b=1)
        txt(1115, 403, "−0.0130 × 8.314 × 298", 40, mint, a=E(0.25, 0.46))
        line(842, 444, 1388, 444, mint, 3, E(0.25, 0.46))
        txt(1115, 489, "10.0", 38, mint, a=E(0.25, 0.46))
        txt(1115, 621, "≈ −3.22 kPa", 60, gold, b=1, a=E(0.80, 0.817))
        txt(800, 703, "理想气体近似   ·   R = 8.314 kPa·L/(mol·K)", 41, ice)


titles = [
    "两种读数，一个问题",
    "总质量不变，气压呢？",
    "针筒为什么顶手？",
    "秤上究竟放了什么？",
    "燃素说遇到的难题",
    "密闭称量",
    "把边界画在罩外",
    "换一个耗蜡量",
    "从质量到热量",
    "两条路径，同一结果",
    "电如何参与化学反应？",
    "物质由什么组成？",
    "从组成到速率",
    "反应快慢受什么影响？",
    "反应能走多远？",
    "等温压缩与分子碰撞",
    "从统计到量子",
    "回看学科起点",
    "独立建科的标志",
    "走进炼油厂",
    "一颗催化剂，六个视角",
    "01   宏观到微观",
    "02   体相到表相",
    "03   静态到动态",
    "04   定性到定量",
    "05   单一到交叉",
    "06   平衡到非平衡",
    "颗粒的大小重要吗？",
    "把立方体切成八块",
    "体积与表面积",
    "从微米走向纳米",
    "宏观与微观之间",
    "四个研究方向",
    "钟罩里的化学反应",
    "第一本账 · 质量",
    "水去了哪里？",
    "第二本账 · 气体的量",
    "冷却后的压强变化",
    "回到开头的两只表",
]
base_key = None


def frame(row, t, burn=True):
    global c, i, T, u, ink, sub, accent, playing
    playing = row["cues"]
    T = t
    i = row["id"]
    u = t / (row["frames"] / FPS)
    paper = i in history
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
    key = (i, position, COUNT, W, H)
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
        txt(344, 65, titles[i - 1], layout["header_size"], ink, -1, 1)
        txt(1525, 65, f"EP. 01     /     {position:02} — {COUNT}", 23, sub, 1, 1)
        line(72, 122, 1526, 122, sub, 1, 0.5)
        c = ctx
    c.save()
    c.identity_matrix()
    c.set_source_surface(base)
    c.paint()
    c.restore()
    c.save()
    if paper:
        history_art()
    elif 20 <= i <= 33:
        modern()
    elif i in [34, 35, 37, 38]:
        endcalc()
    else:
        lab()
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


def render(row):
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


def main():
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
            render(row)


if __name__ == "__main__":
    main()

"""Original illustrations, animated by cue number on the shared 1600 × 900 board."""

from contextlib import contextmanager
from math import cos, pi, sin

import cairo
import graphics as g
from gasboard import bracket, cue, dash, during, ellipse, mix, path
from graphics import (
    arr,
    box,
    clamp,
    dot,
    ease,
    finish,
    glow,
    gold,
    grad,
    gray,
    ice,
    line,
    local,
    mint,
    navy,
    poly,
    txt,
)
from settings import PLAN
import model as m

HOT, COOL, GLASS = "ff9068", "6acaff", "b4e5ed"
SUN, RIVER = "ffc76a", "59dfd3"
STEM, SINK = "46768a", "071d2c"
BASE = "绝热混合模型  ·  水的比热容取相同常数"


def label(x, y, s, q=ice, a=1, z=37, w=700, align=0, *, serif=False):
    if a > 0.001:
        txt(x, y, s, z, q, align, 1, a, w, serif)


def foot(s=BASE, a=1):
    label(800, 715, s, ice, a, 42, 1490)


def temp(v):
    return f"{v:.1f} °C"


def ramp(t, duration=0.55):
    return ease((g.T - t) / duration)


def lerp(a, b, f):
    return "%02x%02x%02x" % tuple(round(255 * mix(x, y, f)) for x, y in zip(g.color(a), g.color(b)))


@contextmanager
def layer(a=1, x=0, y=0, scale=1, angle=0):
    c = g.c
    local(x, y, scale)
    c.rotate(angle)
    if a < 1:
        c.push_group()
    try:
        yield
    finally:
        if a < 1:
            c.pop_group_to_source()
            c.paint_with_alpha(clamp(a))
        c.restore()


def chrome(x, y, w, h, r=3, horizontal=False):
    target = (x, y + h) if horizontal else (x + w, y)
    box(x, y, w, h, grad(x, y, *target, "407084", "9cbeca", "f1ffff", "8db2c3", "416376"), r)


def lcd(x, y, s, q, w=251, h=88, size=51, show=1):
    box(x - w / 2 - 4, y - h / 2 + 4, w + 8, h + 8, SINK, 20, a=0.5)
    box(x - w / 2, y - h / 2, w, h, grad(x, y - h / 2, x, y + h / 2, "d6ebed", "7596a8", "365570"), 17)
    box(x - w / 2 + 5, y - h / 2 + 5, w - 10, h - 10, "294759", 13)
    box(x - w / 2 + 10, y - h / 2 + 10, w - 20, h - 20, "071c29", 10)
    line(x - w * 0.38, y - h / 2 + 13, x + w * 0.38, y - h / 2 + 13, "81a1a5", 2, 0.2)
    label(x, y + 1, "– –", STEM, 1 - show, size - 6, w - 32)
    label(x, y + 1, s, q, show, size, w - 32)


def probe(x, y, length, s, q=ice, show=1, wide=251):
    chrome(x - 7, y + 28, 14, length - 30, 5)
    dot(x, y + length - 5, 6, GLASS)
    box(x - 16, y + 27, 32, 42, "406175", 8)
    chrome(x - 18, y + 55, 36, 9)
    lcd(x, y, s, q, wide, show=show)


def spout(x, y, flow, end, display=True):
    """A single mixer outlet conceals the proportions until we read the scales."""
    with layer(x=x, y=y):
        for j, (value, q) in enumerate(((m.HOT, HOT), (m.COLD, COOL))):
            off = -72 + j * 144
            if display:
                label(off, -83, f"{value:.0f} °C", q, 1, 38, 138)
            chrome(off - 12, -49, 24, 43, 5)
            box(off - 27, -49, 54, 12, q, 5)
        chrome(-101, -28, 202, 28, 10, True)
        for j, q in enumerate((HOT, COOL)):
            box(-96 + 182 * j, -26, 10, 24, q, 3)
        chrome(-19, -36, 38, 47, 6)
        chrome(-22, 1, 44, 14, 4, True)
        if flow > 0.001:
            h = end - y - 12
            w = 15 * flow
            box(-w, 13, 2 * w, h, grad(-w, 13, w, 13, "57b5db", "c3f6fa", "61bedb"), 5)
            for j in range(5):
                p = (g.T * 1.09 + j * 0.2) % 1
                line(-w * 0.34, 15 + p * (h - 25), -w * 0.32, 27 + p * (h - 25), ice, 3, 0.64 * flow)
            for j in range(3):
                p = (g.T * 1.9 + j * 0.33) % 1
                ellipse(0, h + 13, 4 + p * 52, p * 7, ice, 2, flow * (1 - p))


def bowl_shape(offset=0):
    c = g.c
    c.new_path()
    c.move_to(-266 + offset, -191)
    c.curve_to(-245 + offset, -80, -235 + offset, -13, -156 + offset, 0 - offset)
    c.curve_to(-61, 18 - offset, 61, 18 - offset, 156 - offset, 0 - offset)
    c.curve_to(235 - offset, -13, 245 - offset, -80, 266 - offset, -191)
    c.close_path()


def tub(x, y, tone, amount=1, *, thick=0, rim=None, agit=None):
    """Open, transparent basin in oblique view. Colour is a qualitative cue only."""
    with layer(x=x, y=y):
        c = g.c
        ellipse(0, 12, 244, 26, "041422", a=0.54)
        ellipse(0, -192, 269, 26, "48798d", a=0.34)
        ellipse(0, -192, 269, 26, GLASS, 4, 0.76)
        bowl_shape()
        finish("62c7d7", a=0.15)
        with layer():
            bowl_shape(2 + thick)
            c.clip()
            if amount > 0.001:
                top = -12 - 141 * amount
                base = lerp(tone, SINK, 0.68)
                body = lerp(tone, SINK, 0.30)
                box(-270, top, 540, 195, grad(0, top, 0, 10, tone, body, base))
                if agit is not None:
                    with layer():
                        c.rectangle(-270, top, 540, 212)
                        c.clip()
                        layers_of_water(*agit)
            box(-269, -198, 538, 238, grad_glass())
            for j in (-1, 1):
                for k in (0, 1):
                    x0 = (248 - 20 * k) * j
                    poly(
                        [(x0, -188), (x0 - j * 10, -188), (x0 - j * 49, -28), (x0 - j * 37, -28)],
                        ice,
                        a=0.16 if not k else 0.085,
                    )
            if amount > 0.001:
                amp = 8 + 9 * amount
                ellipse(0, top, 226 + 25 * amount, amp, lerp(tone, "fafffb", 0.26))
                ellipse(0, top, 226 + 25 * amount, amp, ice, 2, 0.58)
                for j in range(3):
                    z = -133 + 98 * j + 14 * sin(2.1 * g.T + 2 * j)
                    line(
                        z,
                        top + 4 * sin(g.T + j),
                        z + 42 + 9 * cos(3 * g.T + j),
                        top + 4 * sin(g.T + j),
                        ice,
                        3,
                        0.6,
                    )
        c.new_path()
        c.move_to(-266, -191)
        c.curve_to(-245, -80, -235, -13, -156, 0)
        c.curve_to(-61, 18, 61, 18, 156, 0)
        c.curve_to(235, -13, 245, -80, 266, -191)
        finish(GLASS if not thick else (rim or tone), 6 + thick * 1.25, 0.86)
        c.new_path()
        c.move_to(-272, -192)
        c.curve_to(-239, -158, 239, -158, 272, -192)
        finish(GLASS, 9, 0.88)
        line(-114, -166, 38, -166, ice, 3, 0.7)
        for edge in (-1, 1):
            chrome(edge * 276 - 20, -205, 40, 20, 6, True)


def grad_glass():
    v = cairo.LinearGradient(-265, 0, 265, 0)
    for x, a in [(0, 0.26), (0.14, 0.04), (0.43, 0.0), (0.82, 0.04), (1, 0.26)]:
        v.add_color_stop_rgba(x, 0.84, 0.96, 1, a)
    return v


def pair(kind):
    with_water = kind != "open"
    amount = 1 if with_water else during(1, 2)
    flow = 0 if with_water else cue(1, 0.26) * (1 - ramp(g.playing[1][1] - 0.38, 0.36))
    for j, (x, v, q) in enumerate(((402, m.A, SUN), (1198, m.B, RIVER))):
        reveal = 1 if with_water else cue(4 + j, 0.36)
        glow(x, 422, 337, q, 0.06 + 0.08 * reveal)
        tub(x, 546, lerp("83d7e5", q, 0.82 * amount), amount)
        spout(x - 85, 260, flow, 534 - 141 * amount)
        probe(x + 155, 295, 185, temp(v), q, reveal)
        if kind == "answer":
            a = cue(5)
            label(x, 614, "3 kg", ice, 1 - ease(a * 2), 44)
            label(
                x,
                614,
                ("热水 2 kg  ＋  冷水 1 kg", "热水 1 kg  ＋  冷水 2 kg")[j],
                q,
                ease(2 * a - 1),
                38,
            )
        else:
            label(x, 614, "3 kg", ice, 1 if with_water else cue(3), 44)
    if kind == "guess":
        label(800, 389, "?", gold, cue(2), 124, 180)
        hold = g.playing[-1][1]
        span = clamp((g.T - hold) / 1.52)
        line(717, 504, 883, 504, gray, 6, 0.3 * cue(-1))
        if span > 0.005:
            line(717, 504, 717 + 166 * span, 504, gold, 6)
    elif kind == "answer":
        label(767, 188, "按未舍入值算", ice, cue(5), 42, 316)
        label(800, 366, "25 °C ÷ 3", ice, cue(6), 36, 194)
        label(800, 425, f"≈ {m.A - m.B:.2f} °C", gold, cue(6), 37, 202)
        a = cue(2)
        b = cue(3)
        label(302, 713, "绝热混合模型", mint, 1, 44, 415)
        label(986, 713, "等比热，忽略盆和探针吸热、蒸发与搅动功", ice, b, 42, 1020)
        if a > 0.01:
            line(174, 745, 174 + 256 * a, 745, mint, 3)
        return
    foot()


def opening():
    pair("open")


def guess():
    pair("guess")


def book():
    a = ramp(-0.25, 0.88)
    with layer(x=484 - 620 * (1 - a), y=433, angle=-0.034 - 0.15 * (1 - a)):
        box(-321, -248, 673, 532, "856039", 6, a=0.15)
        box(-333, -261, 675, 532, "eeeadc", 5)
        box(-339, -267, 675, 532, "fffdf7", 5)
        line(-283, -267, -283, 265, "d3c9af", 2)
        txt(-242, -213, "070　　第二章　热力学第一定律", 25, "526c7a", -1, 1)
        a = cue(2, 0.82, 0.24)
        if a > 0.01:
            box(-250, -168, 401 * a, 65, "ffdf92", 5)
        label(-233, -136, "2.1　热力学概论", "15638b", 1, 44, 492, -1, serif=True)
        for i in range(9):
            box(
                -239,
                -52 + 33 * i,
                [480, 496, 487, 351, 470, 498, 480, 440, 308][i],
                10,
                "cad1cc",
                4,
                a=0.78,
            )
        with layer(x=-254, y=-248, angle=-0.36):
            box(-87, -16, 174, 32, "dec17e", 2, a=0.67)
    a = cue(3, 0.86)
    with layer(0.96, x=1174, y=426, angle=0.026):
        box(-251, -170, 534, 373, "8c7553", 3, a=0.25)
        box(-264, -182, 534, 373, "fffaf0", 3)
        label(0, -111, "同样三千克水", "233d47", 1, 51, 468, serif=True)
        label(0, -24, "差在哪儿？", "aa4528", 1, 62, 465, serif=True)
        if a > 0.01:
            line(-155, 23, -155 + 310 * a, 23, "aa4528", 5)
        label(0, 121, "傅献彩等　第六版上册　70–72 页", "526571", 1, 26, 492)
        with layer(x=-10, y=-179, angle=-0.12):
            box(-84, -17, 168, 34, "dabe80", 2, a=0.74)
    with layer(cue(4), x=1174, y=690):
        label(0, 0, "先称一称", "945334", 1, 40, 300)


def beaker(x, base, mass, q, *, scale=1, weighing=True, show=1, tag=None):
    with layer(x=x, y=base, scale=scale):
        if weighing:
            box(-134, 12, 268, 93, "47687b", 20)
            chrome(-143, 0, 286, 22, 10, True)
            lcd(0, 61, f"{mass:.0f} kg", q, 202, 77, 45, show)
        ellipse(0, 0, 108, 13, "071a24", a=0.72)
        ellipse(0, -247, 104, 12, GLASS, 4, 0.75)
        box(-100, -247, 200, 242, "80cedf", 13, a=0.12)
        h = mass * 94
        box(-95, -h - 8, 190, h, grad(0, -h - 8, 0, -8, q, lerp(q, "092338", 0.56)), 10)
        ellipse(0, -h - 8, 95, 9, lerp(q, ice, 0.34))
        for k in range(1, 10):
            yy = -8 - k * 23.5
            line(-97, yy, -58 if k % 4 == 0 else -76, yy, ice, 4, 0.90 if k % 4 == 0 else 0.5)
        for a in (-1, 1):
            line(a * 101, -246, a * 101, -14, GLASS, 5, 0.83)
        line(74, -220, 74, -25, ice, 9, 0.26)
        ellipse(0, -9, 100, 10, GLASS, 4, 0.84)
        if tag:
            label(0, -294, tag, q, 1, 46, 251)


def scales():
    for j, (x, v) in enumerate(((409, 2), (1191, 1))):
        a = 1 if j == 0 else cue(4, 0.75, 0.38)
        with layer(a, y=28 * (1 - a)):
            beaker(x - 156, 486, v, HOT, tag="45 °C", show=cue(2 if not j else 4))
            beaker(x + 156, 486, 3 - v, COOL, tag="20 °C", show=cue(3 if not j else 4))
            label(x, 654, ("左盆", "右盆")[j] + "   3 kg", ice, cue(5), 42)
            k = cue(6)
            if k > 0.01:
                line(x - 248, 604, x - 248 + 184 * k, 604, gold, 6)
    line(800, 172, 800, 675, gray, 2, 0.46 * cue(4))
    foot("两种水的初温不动，只换冷热水的质量")


def lens(x, y, r, track, time):
    c = g.c
    with layer(x=x, y=y, scale=r / 229):
        glow(0, 0, 281, COOL, 0.13)
        dot(0, 0, 231, grad(0, -226, 0, 228, "2b7292", "15445f", "061d32"))
        with layer():
            c.new_path()
            c.arc(0, 0, 225, 0, 2 * pi)
            c.clip()
            # Stylised liquid. Neighbours move cooperatively, with independent rotations.
            for j in range(-5, 6):
                for i in range(-5, 6):
                    f = 8.35 * i + j * 12.31
                    x0 = i * 56 + 27 * (j % 2) + 14 * sin(j * 0.8 + time * 1.58)
                    y0 = j * 51 + 11 * cos(time * 1.97 + i * 0.63)
                    xx = x0 + 8 * sin(time * 2.32 + f)
                    yy = y0 + 7 * cos(time * 2.14 + f)
                    if xx * xx + yy * yy > 262 * 262:
                        continue
                    g.mol(xx, yy, 14 + 2 * sin(f), 2, f + time * 1.14 + sin(f + time * 2))
                    if i == j == 0:
                        target = xx, yy
            if track > 0.002:
                xx, yy = target
                dot(xx, yy, 30, gold, 4, track)
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    line(xx + 36 * dx, yy + 36 * dy, xx + 45 * dx, yy + 45 * dy, gold, 4, track)
        dot(0, 0, 232, GLASS, 8)
        dot(0, 0, 243, GLASS, 2, 0.54)


def follow():
    a = cue(2, 0.84, 0.48)
    beaker(363, 581, 2, HOT, scale=1.28, weighing=False, tag="45 °C")
    line(400, 408, 918, 207, GLASS, 2, 0.5 * a)
    line(400, 408, 918, 616, GLASS, 2, 0.5 * a)
    dot(400, 408, 16, ice, 4, 0.8 * a)
    lens(1046 - 200 * (1 - a), 414, 158 + 86 * a, cue(3) * (1 - cue(5)), g.T)
    label(1046, 715, "分子运动示意", ice, 1, 42)
    label(362, 666, "追踪一个分子？", gold, a * (1 - cue(5)), 40)


def macro():
    a = cue(2, 0.8, 0.22)
    back = 1 - a
    x = 363 + 83 * a
    beaker(x, 540 + 41 * back, 2, HOT, scale=1.28 - 0.06 * a, weighing=False)
    with layer(1 - ease(1.35 * a)):
        lens(1046, 414, 244, 0, g.T)
    with layer(a):
        chrome(x - 174, 541, 348, 26, 11, True)
        lcd(x, 602, "2 kg", HOT, 251, 94, 55)
        probe(x, 204 + 48 * cue(3), 176, "45 °C", HOT, cue(3))
        label(1087, 236, "质量", ice, cue(2, 0.45, -0.36), 49)
        label(1087, 325, "温度", ice, cue(3), 49)
        b = cue(4)
        if b > 0.005:
            line(857, 398, 857 + 460 * b, 398, gray, 3, 0.56)
        label(1087, 474, "整份水的性质", gold, cue(5), 51, 670, serif=True)
        label(1087, 584, "宏观量", mint, cue(6), 62)
        foot("从宏观量出发，用实验规律推断结果", cue(6))


def boundary():
    a = during(1, 1)
    beaker(341, 543, 2, HOT, weighing=False, tag="2 kg")
    beaker(794, 543, 1, COOL, weighing=False, tag="1 kg")
    label(341, 612, "45 °C", HOT, 1, 41)
    label(794, 612, "20 °C", COOL, 1, 41)
    if a > 0.002:
        with layer():
            g.c.set_dash([15, 11])
            box(135, 164, 864, 505, gold, 75, 4, a)
    for n, s in enumerate(["盆、探针不吸热", "无蒸发", "对外绝热", "忽略搅动功"]):
        k = cue(n + 2)
        y = 253 + 103 * n
        if k > 0.01:
            line(1082, y - 2, 1093, y + 10, mint, 5, k)
            line(1093, y + 10, 1117, y - 18, mint, 5, k)
        label(1144, y, s, ice, k, 42, 405, -1)
    p = during(6, 7)
    if p > 0.025:
        arr(465, 449, 465 + 207 * p, 449, gold, 7)
    label(568, 395, "传热", gold, cue(6), 37)
    foot("两份水合在一起看  ·  内部传热，外界没有供能", cue(6))


CENTRES = (285, 523, 761)
BOTTOM, DY, WIDTH = 594, 14, 180


def ytemp(v):
    return BOTTOM - (v - m.COLD) * DY


def columns(hot, values, detail=False, units=True):
    """Temperatures live on a common scale. Height shows energy above the 20 °C reference."""
    top = ytemp(m.HOT)
    for t in (20, 45):
        y = ytemp(t)
        label(164, y, f"{t} °C", gray, 1, 32, 128, 1)
        line(181, y, 875, y, gray, 2, 0.6)
    for j, (x, v) in enumerate(zip(CENTRES, values)):
        q = HOT if j < hot else COOL
        left = x - WIDTH / 2
        box(left, top, WIDTH, BOTTOM - top, "04182a", 4, a=0.68)
        y = ytemp(v)
        if BOTTOM - y > 0.02:
            box(left, y, WIDTH, BOTTOM - y, grad(0, y, 0, BOTTOM, q, lerp(q, "102e44", 0.55)))
        if detail:
            for k in range(1, 25):
                line(
                    left,
                    top + k * DY,
                    left + WIDTH,
                    top + k * DY,
                    navy if top + k * DY > y else gray,
                    2,
                    0.5 if top + k * DY > y else 0.12,
                )
        else:
            for k in (1, 2):
                dash(left, top + k * 25 * DY / 3, left + WIDTH, top + k * 25 * DY / 3, ice, 2, 0.56)
        box(left, top, WIDTH, BOTTOM - top, gray, 4, 2, 0.62)
        line(left, y, left + WIDTH, y, q, 6)
        label(x, 183, ("%g" % v if v == int(v) else f"{v:.1f}") + " °C", q, 1, 42, 221)
        if units:
            label(x, 642, ("原热水" if j < hot else "原冷水") + " 1 kg", q, 1, 30, 218)
    line(995, 191, 995, 636, gray, 2, 0.35)


def units():
    split = during(1, 1)
    shift = cue(3, 0.86)
    with layer():
        g.c.rectangle(1600 * shift, 124, 1600, 639)
        g.c.clip()
        # Divide a single wide column in place. The total filled area is unchanged.
        for j, x in enumerate(CENTRES):
            q = HOT if j < 2 else COOL
            if j < 2:
                x += (1 if j == 0 else -1) * 29 * (1 - split)
            left = x - 90
            box(left, 242, 180, 291, GLASS, 5, a=0.07)
            box(left, 320, 180, 210, grad(0, 320, 0, 530, q, lerp(q, navy, 0.49)))
            line(left, 320, left + 180, 320, ice, 4, 0.82)
            for side in (0, 1):
                divider = j < 2 and j + side == 1
                line(left + 180 * side, 240, left + 180 * side, 533, GLASS, 4, split if divider else 0.87)
            line(left, 533, left + 180, 533, GLASS, 4, 0.87)
            label(x, 622, "1 kg", q, 1 if j == 2 else ease((split - 0.48) / 0.41), 38)
        label(404, 622, "2 kg", HOT, 1 - ease(split / 0.4), 38)
        label(1243, 332, "三份水", ice, cue(1), 53)
        label(1243, 430, "每份一样重", gold, cue(2), 44)
    with layer():
        g.c.rectangle(0, 124, 1600 * shift, 639)
        g.c.clip()
        label(542, 160, "格子表示比 20 °C 多出的能量", gold, 1, 43, 899)
        with layer(x=50, y=65, scale=0.91):
            columns(2, [m.HOT, m.HOT, m.COLD], True)
            x = CENTRES[2]
            box(x - 85, 299, 170, 218, navy, 10)
            label(x, 349, "水还在", COOL, 1, 44, 169)
            label(x, 414, "多出的", ice, 1, 41, 168)
            label(x, 472, "能量是 0", ice, 1, 41, 169)
        label(1262, 230, "1 kg 水", ice, 1, 53, 450)
        label(1262, 330, "升高 1 °C", gold, cue(4), 46)
        a = cue(5)
        line(1087, 407, 1437, 407, gray, 2, 0.5 * a)
        label(1262, 484, "吸收的热量", ice, a, 41)
        k = cue(6)
        if k > 0.005:
            box(1172, 560, WIDTH, DY, gold, 2, a=k)
            # The key lives outside the graph. The 20 °C column must still show zero.
        label(1262, 626, "一小格", gold, k, 39)
        foot("等比热模型  ·  以 20 °C 为起点，每列代表 1 kg 水")


def flight(j, t):
    """Translate a single equal-energy strip. Once it lands, the receiving level includes it."""
    x0, x1 = CENTRES[j], CENTRES[2]
    x = mix(x0, x1, t)
    y = mix(ytemp(45), BOTTOM - DY * (1 + j), t) - 126 * sin(t * pi)
    glow(x, y + 7, 92, gold, 0.13)
    box(x - WIDTH / 2, y, WIDTH, DY, gold, 2)
    line(x - WIDTH / 2 + 2, y + 1, x + WIDTH / 2 - 2, y + 1, ice, 2, 0.55)


def degree():
    a = cue(2, 0.69)
    a1, a2 = during(3, 3), during(4, 4)
    values = [45 - int(a > 0.03)] * 2 + [20 + int(a1 == 1) + int(a2 == 1)]
    columns(2, values, True)
    if a > 0.03:
        for j, t in enumerate((a1, a2)):
            if t < 1:
                flight(j, t)
    label(1264, 224, "每份热水", HOT, 1, 42)
    label(1264, 328, "各降 1 °C", ice, a, 52, 447)
    label(1264, 451, "一份冷水", COOL, cue(5), 42)
    label(1264, 551, "升 2 °C", gold, cue(6), 59)
    foot("等比热模型  ·  每小格代表 1 kg 水升温 1 °C 所需的热量")


def convergence(hot, fraction, landed):
    values = m.levels(hot, fraction)
    columns(hot, values)
    target = m.fixed_total(hot)
    y = ytemp(target)
    # Divide the original gap in exact thirds. The brackets have the same units as the scale.
    for i in range(3):
        y0 = ytemp(45) + i * DY * 25 / 3
        q = HOT if i < 3 - hot else COOL
        bracket(912, y0 + 6, 912, y0 + DY * 25 / 3 - 6, q, 4, 11)
    if landed > 0.002:
        glow(523, y, 240, gold, 0.09 * landed)
        line(178, y, 869, y, gold, 5, landed)
        for x in CENTRES:
            dot(x, y, 9, gold, a=landed)


def meet():
    p = during(2, 4)
    end = cue(5)
    convergence(2, p, end)
    label(1260, 222, "初温差 25 °C", ice, 1, 48, 483)
    label(1260, 337, "热水降一段", HOT, cue(2), 44)
    label(1260, 421, "冷水升两段", COOL, cue(3), 44)
    label(1260, 566, "≈ " + temp(m.A), gold, cue(7), 61, 486)
    foot("左盆 · 绝热、等比热 · 每列表示比 20 °C 多出的能量")


def swap():
    # 2 K is 12% of the full 50/3 K fall. Hold the integer readings until cue 6.
    p = 0.12 * during(4, 4) + 0.88 * during(6, 6)
    convergence(1, p, cue(7))
    label(1260, 221, "一份热水、两份冷水", ice, cue(1), 44, 517)
    landed = cue(7, 0.28, -0.35)
    label(1260, 337, "热水每降 2 °C", HOT, cue(4) * (1 - ease(landed * 2)), 48)
    label(1260, 421, "冷水各升 1 °C", COOL, cue(5) * (1 - ease(landed * 2)), 48)
    label(1260, 337, "热水降两段", HOT, ease(landed * 2 - 1), 48)
    label(1260, 421, "冷水各升一段", COOL, ease(landed * 2 - 1), 48)
    label(1260, 566, "≈ " + temp(m.B), gold, cue(7), 61, 486)
    foot("右盆 · 绝热、等比热 · 每列表示比 20 °C 多出的能量")


def graph(hot, both=0, middle=0):
    def xy(v):
        return 190 + 245 * v, 592 - (m.fixed_total(v) - 20) * 14

    label(94, 177, "终温 / °C", ice, 1, 31, 180, -1)
    arr(190, 592, 190, 218, gray, 3)
    arr(190, 592, 980, 592, gray, 3)
    for k in range(4):
        x, y = xy(k)
        line(x, 592, x, 603, gray, 3)
        label(x, 640, str(k), ice, 1, 34)
        if k != 0:
            line(177, y, 190, y, gray, 3)
        if k in (0, 3):
            label(156, y, str(round(m.fixed_total(k))), ice, 1, 33, 110, 1)
    label(976, 641, "热水 / kg", ice, 1, 31, 184, -1)
    fill = during(1, 2) if g.i == 12 else 1
    if fill > 0.002:
        path([xy(1 - fill), xy(1 + 2 * fill)], GLASS, 5, 0.85)
    for k, q in ((1, RIVER), (2, SUN)):
        x, y = xy(k)
        a = (1 if k == 1 else both) * (1 - middle)
        if a <= 0.001:
            continue
        dash(190, y, x, y, q, 3, 0.8 * a)
        dash(x, y, x, 592, q, 3, 0.8 * a)
        label(159, y, f"{m.fixed_total(k):.1f}", q, a, 36, 120, 1)
        dot(x, y, 12, q, a=a)
    x, y = xy(hot)
    if middle > 0.002:
        dash(190, y, x, y, gold, 3, middle)
        dash(x, y, x, 592, gold, 3, middle)
        label(159, y, f"{m.fixed_total(hot):.1f}", gold, middle, 36, 120, 1)
        label(x, 640, "1.5", gold, middle, 34)
    glow(x, y, 53, gold, 0.35)
    dot(x, y, 16, navy)
    dot(x, y, 12, gold)
    if both > 0.01 and middle < 0.99:
        a = both * (1 - middle)
        x1, y1 = xy(1)
        x2, y2 = xy(2)
        dash(x1, y1, x2 + 73, y1, gold, 2, 0.8 * a)
        dash(x2, y2, x2 + 73, y2, gold, 2, 0.8 * a)
        with layer(a):
            bracket(x2 + 67, y1, x2 + 67, y2, gold, 5, 14)
        label(779, (y1 + y2) / 2, f"≈ {m.A - m.B:.2f} °C", gold, a, 37, 260, -1)


def diagram():
    hot = 1 + during(3, 5)
    graph(hot, cue(6))
    label(1282, 218, "总质量 3 kg", ice, 1, 40, 440)
    for j in range(3):
        x = 1082 + 136 * j
        box(x, 287, 126, 83, COOL, 7)
        w = 126 * clamp(hot - j)
        if w > 0.01:
            box(x, 287, w, 83, HOT, 7)
    label(1281, 430, f"热水 {hot:.1f} kg", HOT, cue(2), 40, 426)
    label(1281, 511, "替换了三分之一", gold, cue(6), 36, 439)
    label(1281, 598, "25 °C ÷ 3", ice, cue(7), 49, 428)
    foot("绝热、等比热 · 用 45 °C 热水替换 20 °C 冷水")


def average():
    a = during(1, 1)
    graph(2 - 0.5 * a, 1, cue(2))
    label(1278, 210, "各占一半", gold, cue(1), 44)
    label(1278, 296, "32.5 °C", ice, cue(2), 53)
    line(1082, 360, 1477, 360, gray, 2, 0.5)
    label(1280, 428, "45 °C × ½", HOT, cue(3), 43)
    label(1280, 504, "＋ 20 °C × ½", COOL, cue(4), 43)
    label(1278, 605, "按质量加权平均", gold, cue(6), 40, 452)
    foot("绝热、等比热 · 终温由冷热水的质量占比决定")


def cold_rim():
    k = cue(3, 0.78)
    p = during(5, 5)
    hot = during(6, 6)
    label(800, 191, "45 °C 热水 2 kg   ＋   20 °C 冷水 1 kg", ice, 1, 40, 1220)
    tub(409, 566, SUN)
    probe(409, 305, 201, temp(m.A), SUN)
    label(409, 644, "薄盆吸热忽略", ice, 1, 41)
    with layer(k):
        tone = lerp(COOL, "ebb473", hot)
        tub(1191, 566, lerp(SUN, "f7c883", hot), p, thick=17, rim=tone)
        label(1191, 644, "厚盆初温 20 °C", COOL, cue(4), 41)
        with layer(1 - cue(6)):
            spout(
                1191,
                306,
                cue(5, 0.18) * (1 - ramp(g.playing[4][1] - 0.22, 0.2)),
                554 - 141 * p,
                display=False,
            )
        if hot > 0.018:
            for side in (-1, 1):
                arr(1191 + side * 78, 449, 1191 + side * (78 + 129 * hot), 480, gold, 6)
        label(1191, 308, "盆壁升温", gold, cue(6, 0.46, -0.55), 43)
    foot("绝热混合模型  ·  这次让厚盆也参与热交换")


def weigh_rim():
    k = cue(2)
    h = cue(4, 1.2)
    label(443, 202, "冷水与盆的初温都是 20 °C", ice, 1, 40)
    tub(443, 513, lerp(COOL, SUN, h), 1 / 3 + 2 * h / 3, thick=15)
    probe(443, 297, 146, temp(m.HEAVY), gold, cue(6))
    label(443, 615, "冷水 1 kg  ＋  冷盆", COOL, 1 - ease(h * 2), 41)
    label(443, 615, "再加入 2 kg 热水", SUN, ease((h - 0.5) * 2), 41)
    label(1187, 217, "盆的热容", ice, 1, 43)
    label(1187, 307, "相当于 0.20 kg 水", gold, k, 45)
    box(913, 388, 543, 70, "0c1d2e", 8)
    box(913, 388, 451, 70, COOL, 7)
    if k > 0.001:
        box(1368, 388, 88 * k, 70, gold, 7)
    label(1138, 423, "冷水 1 kg", navy, 1, 43)
    label(1185, 522, "冷侧合计相当于 1.20 kg 水", ice, cue(3), 35, 665)
    label(1185, 622, f"{temp(m.A)}    →    {temp(m.HEAVY)}", gold, cue(6), 50, 650)
    foot("绝热、等比热 · 盆的初温与冷水相同")


def contact(mode):
    """Heat can cross a wall. No water crosses, so each portion has a defined mass."""
    normal = mode == "forward"
    # In reverse mode the dashed arrow is explicitly a counterfactual.
    rev = 0 if normal else cue(4)
    done = during(2, 3) if normal else 0
    if normal:
        target = m.fixed_total(1.5)
        v, w = mix(m.HOT, target, done), mix(m.COLD, target, done)
    else:
        v, w = 45, 20
    for j, (x, q, tag) in enumerate(((500, HOT, "热水"), (1100, COOL, "冷水"))):
        a = 1 if j else -1
        tone = lerp(q, RIVER, done)
        with layer(x=x, y=446):
            box(-300, -95, 600, 230, GLASS, 13, a=0.07)
            top = -53 + 2 * sin(g.T * 2 + j)
            box(-299, top, 598, 129 - top, grad(0, top, 0, 135, tone, lerp(tone, navy, 0.68)), 3)
            line(-296, top, 296, top, GLASS, 4, 0.85)
            line(300 * a, -93, 300 * a, 128, GLASS, 7, 0.88)
            line(-300, 131, 300, 131, GLASS, 7, 0.88)
            if normal:
                label(0, -162, "原" + tag + " 1.5 kg", q, 1, 42)
                label(0, 33, temp((v, w)[j]), ice, 1, 53)
            else:
                label(0, -162, tag + " 1.5 kg", q, 1, 42)
                label(0, 30, ("放热", "吸热")[j], ice, 1 - rev, 47)
                label(0, 30, ("更热", "更冷")[j], ice, cue(6 - j), 47)
    chrome(790, 339, 20, 240, 5)
    label(800, 619, "导热隔板", gray, 1, 29)
    if normal:
        k = cue(2) * (1 - ease((done - 0.78) / 0.22))
        with layer(k):
            arr(648, 307, 953, 307, gold, 8)
        label(800, 193, "自发传热", gold, 1 - cue(3), 44)
        done_text = cue(6, 0.44, -0.45)
        label(800, 193, "达到平衡，净传热为零", mint, ramp(g.playing[2][1] - 0.15, 0.45) * (1 - ease(done_text * 2)), 45)
        label(800, 193, "第二定律  ·  方向与限度", gold, ease(done_text * 2 - 1), 49)
        foot("绝热、等比热模型  ·  隔板热容忽略，没有其他驱动")
    else:
        with layer(1 - rev):
            arr(656, 307, 949, 307, gold, 8)
        with layer(rev):
            dash(939, 307, 661, 307, gold, 7, 1)
            poly([(648, 307), (679, 292), (679, 322)], gold)
        change = 1 - ramp(1.25, 0.3)
        with layer(change):
            box(412, 145, 776, 94, gold, 19)
            label(800, 191, "换成两边各 1.5 kg", SINK, 1, 56, 740)
        label(800, 196, "第一定律  ·  能量守恒", ice, cue(2) * (1 - ease(rev * 2)), 43)
        label(800, 196, "假设反过来传热", gold, ease(rev * 2 - 1), 43)
        foot("两边一增一减，能量仍守恒  ·  能自发发生吗？", cue(6))


def reverse():
    contact("reverse")


def direction():
    contact("forward")
    label(447, 632, "方向   高温 → 低温", ice, cue(4), 41, 429)
    label(1150, 632, "限度   温差归零", ice, cue(5), 41, 429)


def layers_of_water(f, swirl):
    """A schematic of mixing, with no stopwatch scale or measured temperature field."""
    if f > 0.997:
        return
    for i in range(12):
        p = i / 12
        yy = -152 + p * 162
        q = lerp(HOT, COOL, ease((p - 0.53) * 3 + 0.5))
        q = lerp(q, SUN, f)

        def edge(k, x):
            return (
                k
                + 24 * sin(0.015 * x + g.T * 2.36 + p * 2.3) * swirl
                + 2 * sin(0.018 * x + g.T + p * 1.3)
            ) * (1 - f * 0.15)

        xx = range(-276, 288, 12)
        pts = [(x, edge(yy - 4, x) if i else -154) for x in xx]
        pts += [(x, edge(yy + 16, x) if i < 11 else 28) for x in reversed(xx)]
        poly(pts, q, a=1 - f)


def stir():
    p = during(4, 6)
    slow = 0.05 + 0.27 * during(3, 9)
    k = cue(2, 1)
    turn = g.T * 4.6
    for j, x in enumerate((409, 1191)):
        a = p if j == 0 else slow
        base = lerp("cf965f", SUN, a)
        tub(x, 527, base, agit=(a, k * (1 - p) if j == 0 else 0))
        if j == 0:
            with layer(k):
                xx = x + 100 * cos(turn)
                yy = 396 + 12 * sin(turn)
                line(xx + 38, 239, xx, yy, "79503c", 23)
                line(xx + 34, 239, xx - 4, yy, "e4bc7a", 14)
                ellipse(xx, yy, 19, 6, "88563c")
                for t in (0, pi):
                    pts = [
                        (x + 176 * cos(turn + t - i * 0.05), yy + 20 * sin(turn + t - i * 0.05))
                        for i in range(24)
                    ]
                    path(pts, ice, 4, 0.62)
        label(x, 620, ("轻轻搅动", "静置")[j], ice, cue(2 + j), 46)
    label(800, 181, "两盆配方相同  ·  热水 2 kg，冷水 1 kg", ice, 1, 42, 1200)
    a = cue(7)
    with layer(a):
        dot(800, 405, 90, navy)
        dot(800, 405, 85, GLASS, 5)
        for j in range(12):
            ax, ay = sin(j * pi / 6), -cos(j * pi / 6)
            line(800 + 73 * ax, 405 + 73 * ay, 800 + 79 * ax, 405 + 79 * ay, gray, 3)
        label(800, 405, "?", gold, 1, 79)
    foot("过程示意 · 忽略搅动功，颜色表示冷热分布，时间未定标")


def answer():
    pair("answer")


def soup():
    x = 560
    a = cue(2, 0.6)
    b = cue(3, 0.8)
    with layer(1 - a):
        tub(x, 553, SUN)
    with layer(b):
        line(x + 140, 513, x + 436, 412, "4a6a80", 40)
        line(x + 140, 505, x + 436, 405, "d3edee", 29)
        line(x + 161, 497, x + 427, 407, "f4fcfa", 8, 0.8)
        c = g.c
        c.new_path()
        c.move_to(x - 221, 516)
        c.curve_to(x - 178, 710, x + 176, 697, x + 222, 516)
        finish(grad(x, 519, x, 661, "d9ecec", "8bb6cb", "355574"))
        ellipse(x, 515, 224, 60, GLASS)
        ellipse(x, 519, 204, 48, grad(x, 475, x, 563, "c75b30", "ffba4c"))
        for j in range(4):
            with layer(x=x - 119 + j * 60, y=516 + 24 * sin(j * 4 + g.T), angle=j + g.T * 0.18):
                ellipse(0, 0, 11, 6, "43884e")
                line(-7, 0, 7, 0, "9aca79", 2, 0.74)
        for j in (-1, 1):
            pts = [(x + j * 129 + 10 * sin(i * 0.34 + g.T * 2), 471 - 5 * i) for i in range(20)]
            path(pts, ice, 5, 0.29)
    insert = during(4, 4)
    probe(x, 258 - 64 * a + 78 * insert, 221 + 55 * insert, "? °C", COOL, 1)
    label(1191, 248, "下一集  ·  2.2", mint, 1, 36)
    label(1191, 376, "一根凉探针", ice, b, 56, 570, serif=True)
    label(1191, 486, "会把汤测凉吗？", gold, cue(5), 53, 574, serif=True)
    label(1191, 613, "热平衡与热力学第零定律", gray, cue(5), 32, 566)


def cover():
    """Use the same basins, colours and thermometers as the first and last scenes."""
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, g.W, g.H)
    g.c = cairo.Context(surface)
    g.T = 0
    g.c.scale(g.W / 1600, g.H / 900)
    g.c.set_line_join(1)
    g.c.set_line_cap(1)
    box(0, 0, 1600, 900, grad(36, 0, 1420, 945, *g.palette["cover"]))
    for x in range(0, 1600, 60):
        line(x, 0, x, 900, GLASS, 1, 0.04)
    for y in range(0, 900, 60):
        line(0, y, 1600, y, GLASS, 1, 0.04)
    label(94, 108, "动手学物理化学    /    EP. 16", mint, 1, 35, 712, -1)
    line(94, 166, 205, 166, mint, 5)
    label(94, 332, PLAN["cover"][0], ice, 1, 112, 715, -1, serif=True)
    label(94, 504, PLAN["cover"][1], gold, 1, 117, 758, -1, serif=True)
    label(99, 673, PLAN["cover"][2], ice, 1, 48, 726, -1)
    label(99, 812, "2.1    热力学概论", gray, 1, 37, 672, -1)
    for x, y, tone, value in ((1099, 383, SUN, m.A), (1221, 780, RIVER, m.B)):
        with layer(x=x, y=y, scale=1.08):
            glow(0, -118, 341, tone, 0.11)
            tub(0, 0, tone)
            probe(40, -252, 192, temp(value), tone)
            label(-127, -81, "3 kg", navy, 1, 42, 140)
    return surface


SHOTS = [
    opening,
    guess,
    book,
    scales,
    follow,
    macro,
    boundary,
    units,
    degree,
    meet,
    swap,
    diagram,
    average,
    cold_rim,
    weigh_rim,
    reverse,
    direction,
    stir,
    answer,
    soup,
]


def frame(row, t, *, voiced=False):
    i = row["id"]

    def draw():
        SHOTS[i - 1]()
        if not voiced:
            label(1160, 65, "无声校读版", g.sub, 1, 25, 185, 1)
        elif i == len(SHOTS):
            label(800, 706, "旁白采用花衫本人授权的 AI 复刻音色", g.sub, cue(3), 27, 1100)

    return g.compose(row, t, PLAN["shots"][i - 1][0], draw, paper=(i == 3), burn=True)

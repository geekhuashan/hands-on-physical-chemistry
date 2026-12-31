"""Coffee and sugar. All moving gauges use model.py and the actual recorded cue times."""
import sys
from math import cos, exp, log, pi, sin, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
if Path.cwd() != HERE:
    raise SystemExit("请在第二集目录运行 studio/art.py")
sys.path.insert(0, str((HERE if (HERE / "pipeline").is_dir() else HERE.parent) / "pipeline"))

import cairo
import graphics as g
from graphics import (
    E, arr, at, ball, blue, box, clamp, col, dot, ease, finish, glow, gold,
    grad, gray, ice, line, local, mint, navy, poly, red, txt,
)
from model import (
    ADDED, ADVANTAGE, CAPACITY, C0, CS, FAST, FAST_FIVE, GAP, SLOW, SLOW_FIVE,
    STOP, VOLUME, state,
)

TITLES = [
    "第 5 分钟，杯底哪边少？", "等到平衡呢？", "同一杯，两种问法",
    "第一问 · 方向和限度", "第二问 · 速率和过程", "第三问 · 结构与性质", "从晶体到水中",
    "固定温度，换成糖水", "每升的缺口，整杯的缺口", "先算平衡时的杯底",
    "贴着糖粒的那层水", "从糖面到整杯", "搅动改变了哪一项？",
    "勺子没停，曲线怎么平了？", "斜率和缺口", "把时间切得很短", "原来的缺口还剩几成？",
    "慢搅 · 还可以溶多少？", "慢搅 · 已经溶了多少？", "快搅 · 同样是五分钟", "第五分钟的三笔数",
    "把时间往后拨", "只加一克糖会怎样？", "回到开头的两杯", "下一问 · 一杯热茶",
]
VIOLET = "c3a3ff"
COFFEE = ("b97443", "824328", "4d281f")
SYRUP = ("539dba", "256589", "163b56")
TEA = ("f9b644", "be6229", "643620")


def oval(x, y, rx, ry, q, w=0, a=1):
    c = g.c
    c.new_path()
    c.save()
    c.translate(x, y)
    c.scale(rx, ry)
    c.arc(0, 0, 1, 0, 2 * pi)
    c.restore()
    finish(q, w, a)


def dash(x, y, X, Y, q, w=2, a=0.7):
    g.c.set_dash([9, 9])
    line(x, y, X, Y, q, w, a)
    g.c.set_dash([])


def crystal(x, y, size, angle):
    local(x, y, size)
    g.c.rotate(angle)
    poly([(-1, -.7), (.48, -1), (1, -.4), (.76, .78), (-.4, 1), (-1, .58)], "c99e59")
    poly([(-1, -.7), (.48, -1), (1, -.4), (-.5, .02)], "fffde5")
    poly([(-1, -.7), (-.5, .02), (-.4, 1), (-1, .58)], "f7d68e")
    poly([(-.5, .02), (1, -.4), (.76, .78), (-.4, 1)], "fcecc1")
    g.c.restore()


def vapour(x, y, phase, opacity):
    c = g.c
    for k in range(3):
        x0 = x + (k - 1) * 66
        t = phase * 1.85 + k * 1.9
        c.new_path()
        for j in range(32):
            f = j / 31
            c.line_to(x0 + 16 * sin(t + f * 7) + 15 * f, y - 102 * f)
        q = cairo.LinearGradient(0, y, 0, y - 103)
        for j, a in [(0, 0), (.35, .48), (1, 0)]:
            q.add_color_stop_rgba(j, *g.color(ice), a * opacity)
        finish(q, 6)


def cup(x, y, scale, solid=3, phase=0, stir=0, liquid=SYRUP, spoon=1.0,
        steam=0, pour=0, rim=False):
    """Tapered glass, spoon following an ellipse and a bed proportional to remaining sugar."""
    c = g.c
    local(x, y, scale)
    oval(7, 169, 199, 26, "020f17", a=.44)
    oval(7, 164, 166, 19, "7598ac", 2, .29)
    oval(0, 157, 145, 14, ice, 2, .42)
    # Handle goes behind the glass.
    for width, color, opacity in [(30, "8cb8c8", .62), (20, "224257", .86), (4, ice, .56)]:
        c.new_path()
        c.move_to(143, -81)
        c.curve_to(257, -110, 230, 62, 135, 88)
        finish(color, width, opacity)
    c.new_path()
    c.move_to(-169, -158)
    c.curve_to(-161, 72, -150, 136, -122, 153)
    c.curve_to(-80, 173, 80, 173, 122, 153)
    c.curve_to(150, 136, 161, 72, 169, -158)
    c.curve_to(105, -187, -105, -187, -169, -158)
    c.close_path()
    path = c.copy_path()
    finish("94cce1", 0, .12)
    c.append_path(path)
    finish("9ac2d9", 4, .86)
    oval(0, -158, 169, 24, "c5efff", 4, .75)
    oval(0, -156, 162, 19, "e7faff", 1.6, .51)
    c.save()
    c.append_path(path)
    c.clip()
    box(-166, -99, 332, 253, grad(0, -98, 0, 158, *liquid))
    oval(0, 135, 136, 14, liquid[2])
    oval(0, -99, 162, 21, grad(0, -118, 0, -76, liquid[0], liquid[1]))
    oval(0, -99, 162, 21, "fde1ae" if liquid != SYRUP else "abf1ff", 2.7, .71)
    for j in range(3):
        c.new_path()
        c.save()
        c.translate(0, -99)
        c.scale(1, .13)
        start = phase * .75 + j * 1.7
        c.arc(0, 0, 73 + 23 * j, start, start + 2.8)
        c.restore()
        finish(ice, 2.4, .06 + .46 * stir)
    if spoon:
        x0, y0 = 74 * cos(phase), 33 + 12 * sin(phase)
        tx = x0 * .45 + 53
        line(x0, y0, tx, -152, "9fbed0", 13, .60 * spoon)
        oval(x0, y0, 21 + 8 * cos(phase), 35, "dceaf3", a=.66 * spoon)
        oval(x0 - 1, y0, 15 + 7 * cos(phase), 28, "517083", a=.78 * spoon)
    if solid > .0001:
        # A level bed is an illustration, not a measurement of packed volume.
        height = 24 * solid
        bed = 140 - height
        box(-133, bed, 266, height, grad(0, bed, 0, 144, "fde5ac", "c69558"), 4)
        oval(0, bed, 133, min(11, height * .42), "ffecba")
        oval(0, 140, 131, min(10, height * .40), "d8b174")
        for n in range(84):
            pos = n % 21
            j = n // 21
            sx = -124 + pos * 12.4 + 2 * sin(n * 31)
            sy = bed + height * (j + .29) / 4 + 4 * sin(n * 5.3)
            lift = max(0, sin(n * 4.1 + phase)) ** 4 * stir * (41 + 57 * (j == 0))
            crystal(sx + lift * .13, sy - lift, min(5.2, 4 * solid), n * 1.1 + stir * phase)
        if rim:
            dash(-145, 140 - ADDED * 24, 144, 140 - ADDED * 24, ice)
    for side in [-1, 1]:
        line(side * 148, -138, side * 129, 111, ice, 12, .16)
        line(side * 154, -134, side * 146, -12, ice, 4, .64)
        line(side * 135, 126, side * 120, 148, ice, 4, .63)
    for j in range(6):
        line(-151, -75 + j * 26, -136 + 9 * (j % 2), -75 + j * 26, ice, 2, .74)
    c.restore()
    if spoon:
        # The visible and submerged portions meet on the same surface.
        t = (y0 + 99) / (y0 + 152)
        xx = x0 + t * (tx - x0)
        xt = x0 + (tx - x0) * ((y0 + 254) / (y0 + 152))
        line(xx, -99, xt, -254, grad(xx - 5, 0, xx + 18, 0, "92b6ca", "effbff", "8cacbd"), 16, spoon)
        line(xx - 4, -108, xt - 4, -251, ice, 3, .83 * spoon)
        dot(xt, -254, 9, ice, a=spoon)
    if steam:
        vapour(-18, -120, phase, steam)
    if 0 < pour < 1:
        for j in range(32):
            p = clamp((pour - .009 * j) / .71)
            if 0 < p < 1:
                crystal(-61 + 21 * sin(21 * j) + p * 41, (-211 + 277*p**2 if g.i == 10 else -284 + 350*p**2), 7, 3 * p + j)
    c.restore()

def dial(x, y, label, a, delta):
    local(x, y)
    dot(0, 0, 151, "163a51")
    dot(0, 0, 151, gray, 4)
    for k in range(-9, 10):
        th = k * .195 - pi / 2
        inner = 109 if k % 3 == 0 else 120
        line(inner * cos(th), inner * sin(th), 131 * cos(th), 131 * sin(th),
             ice if not k else gray, 5 if k % 3 == 0 else 2)
    th = -pi / 2 - 1.2 * a
    arr(0, 0, 101 * cos(th), 101 * sin(th), gold, 7)
    dot(0, 0, 11, mint)
    txt(0, 68, delta, 33, ice, b=1)
    txt(0, 209, label, 35, mint, b=1)
    g.c.restore()


def pair(minutes, scale=.92, kind=SYRUP, motion=0, solid=None, phase=0, spoon=1, steam=0, pour=0):
    for n, (k, x) in enumerate([(SLOW, 432), (FAST, 1148)]):
        reading = state(k, minutes)
        cup(x, 456, scale, reading.solid if solid is None else solid,
            phase * (n + 1) + .62, motion * (.53 + .4 * n), kind, spoon,
            steam, pour, rim=minutes is not None and minutes > 0)
        txt(x, 680, ("慢搅", "快搅")[n], 39, (blue, mint)[n], b=1)


def opening():
    i = g.i
    if i < 3:
        # A visible difference in the bed, with equal scale and a shared clock.
        if i == 1:
            start = next(x[0] for x in g.playing if '左边' in x[2])
            stop = next(x[0] for x in g.playing if '第五分钟' in x[2])
            p = clamp((g.T-start)/max(.1, stop-start))
            speed = ease(p*12)*(1-ease((p-.9)*10))
        else:
            p, speed = 1, 0
        pair(STOP*p, .91, COFFEE, speed, phase=13*p, steam=.26)
        secs = round(p*300)
        txt(800, 191, f"{secs//60:02}:{secs%60:02}", 57, gold, b=1)
        if i == 1:
            txt(800, 280, '各加一样多的糖' if p<1 else '同时停勺', 35, ice, b=1)
        else:
            txt(800, 280, '到了平衡呢？', 46, ice, b=1)
        if p<1:
            txt(800, 448, '看杯底', 40, gold, b=1)
            return
        # Magnify both layer heights by the same factor, without implying real masses.
        x0, y0 = 726, 533
        for j, solid in enumerate((SLOW_FIVE.solid,FAST_FIVE.solid)):
            x = x0 + 155*j
            h = 91*solid
            box(x-49,y0-h,98,h,'edc480',7)
            txt(x, y0+36, ('慢搅','快搅')[j], 34, (blue,mint)[j], b=1)
        dash(654,y0-91*SLOW_FIVE.solid,951,y0-91*SLOW_FIVE.solid,gold,3)
        txt(800,619,'杯底厚度放大示意',32,gray)
        if i == 2:
            txt(800,727,'右边多溶一些　　还是　　一样多？',42,gold,b=1)
            pause = at('先挑一个',1.18)
            line(662,668,662+276*pause,668,mint,6,pause > .02)
    else:
        for j,x in enumerate((282,686)):
            cup(x, 454, .89, solid=(SLOW_FIVE,FAST_FIVE)[j].solid,
                phase=.62, spoon=0, liquid=COFFEE, rim=True)
            txt(x, 679, ('慢搅','快搅')[j], 42, (blue,mint)[j], b=1)
        box(927,176,597,273,'fff2d6',15)
        txt(1225,255,'§0.2　　第 4–5 页',43,navy,b=1)
        txt(1225,352,'物理化学的目的和内容',44,navy,b=1,maxw=547)
        txt(1218,542,'第五分钟　·　已溶多少？',40,ice,b=1,a=at('第五分钟'))
        txt(1218,657,'最终平衡　·　能溶多少？',40,gold,b=1,a=at('最后能溶'))


def hydroxyl():
    # R–O–H···O is nearly linear at the donor H. H–O–H angle is 104.5°.
    c = g.c
    x, y = 293, 392
    zoom = at("放大", 1.4)
    local(425, 420, .72 + zoom * .32)
    c.translate(-425, -420)
    line(x - 50, y + 148, x, y, gray, 18)
    line(x, y, x + 108, y, ice, 19)
    ball(x - 50, y + 148, 49, "82a0b3")
    ball(x, y, 58, red)
    ball(x + 108, y, 36, "eefcff")
    txt(x - 50, y + 148, "C", 25, navy, b=1)
    txt(x, y, "O", 32, navy, b=1)
    txt(x + 108, y, "H", 22, navy, b=1)
    a = at("氢键", .66)
    ox = 656 - 55 * a
    for side in (-1, 1):
        angle = side * 52.25 * pi / 180
        px, py = ox + 106 * cos(angle), y + 106 * sin(angle)
        line(ox, y, px, py, ice, 18)
        ball(px, py, 35, "eefcff")
        txt(px, py, "H", 22, navy, b=1)
    ball(ox, y, 57, red)
    txt(ox, y, "O", 32, navy, b=1)
    dash(x + 155, y, ox - 61, y, gold, 5, a)
    txt(491, y - 47, "氢键", 26, gold, b=1, a=a)
    txt(ox + 43, 561, "水分子", 28, ice)
    txt(342, 269, "羟基   –OH", 30, mint, b=1, a=at("羟基"))
    txt(243, 629, "蔗糖局部", 26, gray)
    c.restore()


def exchange():
    # A schematic for exchange, with no claims about the actual crystal lattice.
    local(408, 437)
    box(-292, -224, 584, 448, grad(0, -224, 0, 224, "10304b", "1b5474"), 28)
    for i in range(34):
        x = -235 + 474 * ((i * .618 + .024 * g.T) % 1)
        y = -162 + (i * 43) % 172 + sin(i + g.T * 2) * 9
        g.mol(x, y, 9, kind=2, t=i + g.T*.15)
    for row in range(3):
        for col in range(7):
            if row == 0 and col in (2, 4):
                continue
            crystal(-186 + 62 * col, 63 + 53 * row, 26, -.14)
    p = .5 - .5 * cos(g.T * 1.22)
    for side, amount in [(-1, p), (1, 1-p)]:
        crystal(62 * side + 17 * sin(amount * 3), 63 - amount * 205, 26, -.14 + amount)
    arr(-127, 9, -127, -93, gold, 4)
    arr(127, -93, 127, 9, mint, 4)
    txt(-191, -44, "离开", 27, gold)
    txt(189, -44, "返回", 27, mint)
    g.c.restore()


def questions():
    i = g.i
    if i == 4:
        cup(402, 444, 1.02, 2.12, .7, spoon=0, liquid=COFFEE)
        up = at("接着溶", 2.4)
        arr(112, 585, 112, 533 - 206 * up, mint, 4)
        dash(86, 326, 204, 326, gold, 3, at("能溶到"))
        txt(142, 282, "饱和浓度", 29, gold, b=1, a=at("能溶到"))
        txt(111, 629, "浓度", 26, gray)
        txt(410, 678, "浓度会升到哪儿？", 33, ice, b=1)
    if i == 5:
        cup(405, 454, 1, 2.2, 2.9*g.T, .65, liquid=COFFEE)
        for k in range(4):
            f = (g.T * .23 + .25 * k) % 1
            dot(381 + 64 * sin(f * 4.2 + .6), 520 - 145*f, 10, gold, a=1-f*.67)
        txt(415, 676, "五分钟，够不够？", 33, gold, b=1, a=at("够不够"))
    if i == 6:
        hydroxyl()
        txt(435, 713, "局部相互作用示意", 24, gray)
    if i == 7:
        exchange()
        txt(414, 695, "固体和溶液之间的交换示意", 25, gray)
    line(799, 209, 799, 683, gray, 2, .38)
    for n, (question, name) in enumerate([
        ("能到哪儿？", "方向与限度   ·   热力学"),
        ("怎么走？要多久？", "过程与速率   ·   动力学"),
        ("糖和水怎样相互作用？", "结构与性质"),
    ]):
        y = 254 + n * 158
        active = i == n+4 or (i == 7 and n == 2)
        a = (at("第一问") if i == 4 else 1) if active else (.48 if i > n+4 else 0)
        txt(886, y, f"0{n+1}", 31, mint, -1, 1, a)
        txt(980, y, question, 42, gold if active else ice, -1, 1, a, maxw=548)
        delay = {4:"限度", 5:"动力学", 6:None, 7:"性质"}.get(i)
        explain = (at(delay) if delay else 0) if active else 1
        txt(982, y + 62, name, 29, ice, -1, a=a * explain)
    if i == 4:
        txt(1153, 503, "一杯咖啡，连问三次", 38, ice, b=1, a=1-at("第一问"))
    if i == 7:
        txt(1165, 700, "只数氢键，算不出溶解度", 30, mint, b=1, a=at("光数"))

def thermometer(x, y, frac, q):
    box(x - 11, y - 195, 22, 197, "214057", 11)
    box(x - 11, y - 195, 22, 197, ice, 11, 3)
    box(x - 5, y - 180 * frac, 10, 180 * frac + 4, q, 5)
    dot(x, y, 22, q)
    dot(x, y, 22, ice, 3)
    for k in range(7):
        line(x + 13, y - 30 - 24*k, x + 24 + 8 * (k % 3 == 0), y - 30 - 24*k, ice, 2)


def bath():
    change = at("换成", 1.08)
    cooling = at("会凉", 2.8)
    if change < 1:
        txt(800, 191, "咖啡在降温", 40, ice, b=1, a=1-change)
    if change > 0:
        txt(800, 191, "同一恒温水浴", 40, mint, b=1, a=change)
        box(172, 344, 1256, 284, blue, 28, a=.14*change)
        for j in range(3):
            pts = [(187 + n*9, 348 + j*9 + 5*sin(.41*n + g.T*1.9)) for n in range(137)]
            poly(pts, blue, 2, .55*change)
    for n, x in enumerate((430, 1140)):
        cup(x, 439, .94, (SLOW_FIVE, FAST_FIVE)[n].solid * (1 - change),
            .65*g.T, liquid=(COFFEE if change < .5 else SYRUP), spoon=0,
            steam=(1-.74*cooling)*(1-change))
        if 0 < change < 1:
            glow(x, 427, 310, mint, .74*sin(change*pi))
    thermometer(800, 514, .93 - .46*cooling, gold if change < .5 else mint)
    if change:
        box(172, 344, 1256, 284, "8ac8d7", 28, 4, .8*change)
    txt(800, 692, "接下来用假设值演算", 35, gold, b=1, a=at("假设"))


def per_litre():
    filled = at("八百六十", .18, .18)
    saturated = at("八百八十", .18, .18)
    deficit = at("二十克")
    portion = at("十分之一", .82)
    cup(349, 402, .95, solid=0, spoon=0)
    txt(351, 646, "每杯 100 mL", 40, ice, b=1)
    txt(754, 204, "每升糖液含糖", 34, gray, -1)
    txt(1490, 204, "假设值", 26, gold, 1)
    x, X = 756, 1486
    txt(x, 312, f"起初  {C0} g/L", 40, blue, -1, 1, filled)
    txt(X, 312, f"饱和  {CS} g/L", 40, mint, 1, 1, saturated)
    line(x, 376, X, 376, gray, 4, .37)
    if saturated:
        arr(x, 376, x + (X-x)*saturated, 376, mint, 4)
    dot(x, 376, 10, blue, a=filled)
    dot(X, 376, 10, mint, a=saturated)
    txt(1120, 442, f"相差   {GAP} g/L", 46, gold, b=1, a=deficit)
    for j in range(10):
        xx = x + 74*j
        box(xx, 555, 64, 73, gray, 7, 2, filled)
        box(xx, 555, 64, 73, blue, 8, a=.24*filled)
    box(x, 555, 64, 73, mint, 8, a=portion)
    if portion:
        dash(526, 529, x + 32, 555, mint, 3, portion)
    txt(1120, 691, "1 L   ÷   10   =   0.100 L", 38, mint, b=1, a=portion)


def capacity():
    initial = at("两克", .25, .2)
    added = at("加三克", 1.41)
    balanced = at("充分平衡", .64, .12)
    amount = ADDED*ease((added-.27)/.73) - CAPACITY*balanced
    txt(800, 198, "20 g/L   ×   0.100 L   =   2.00 g", 44, ice, b=1, a=initial)
    for x in (390, 1197):
        cup(x, 470, .9, solid=max(0, amount), phase=0, spoon=0, pour=added)
        txt(x, 688, "各加 3.00 g", 33, gray, b=1, a=added)
    txt(800, 334, "每杯还能溶", 34, gray, a=initial*clamp(1-4*balanced))
    txt(800, 405, "2.00 g", 56, mint, b=1, a=initial*clamp(1-4*balanced))
    balanced = clamp((balanced-.3)/.7)
    txt(800, 316, "充分平衡后", 33, gray, a=balanced)
    txt(800, 409, "3.00 − 2.00", 42, ice, b=1, a=balanced)
    line(654, 465, 946, 465, gray, 2, balanced)
    txt(800, 533, "杯底  1.00 g", 44, gold, b=1, a=int(balanced>=1))
    dash(551, 576, 1051, 576, gold, 3, at("记下来"))


def transport():
    """Enlarged sugar–solution interface. The flow field is qualitative."""
    c = g.c
    i = g.i
    zoom = at("一粒", .92) if i == 11 else 1
    if zoom < 1:
        cup(449, 436, 1.04, solid=1.82, phase=1, spoon=0)
        dot(408, 564, 53 + 130 * zoom, gold, 4)
        txt(1123, 400, "搅得快，帮了哪一步？", 44, ice, b=1, a=1-zoom)
    if zoom <= 0:
        return
    local(421, 558 - 127*zoom, .15+.85*zoom)
    box(-341, -229, 682, 458, grad(0, -230, 0, 228, "112f46", "20607e"), 28)
    c.save()
    box(-339, -227, 678, 454, "296589", 27, a=.01)
    c.rectangle(-332, -220, 664, 440)
    c.clip()
    rich = at("很浓", 1.5) if i == 11 else 1
    mix = at("搅一下", 1.65) if i == 11 else 1
    refill = at("补了进来", 1.59) if i == 11 else 1
    swift = at("就快", 1.52) if i == 12 else 0
    layer = 80 - 32*mix - 17*swift
    for j in range(24):
        box(-332, 77 - layer*(j+1)/24, 664, layer/24+.4, gold, a=.44*rich*(1-j/24))
    for n in range(82):
        cycle = (n*.618034 + g.T*.026 + mix*.56 + refill*.16 + swift*.39) % 1
        y = -187 + (n * 33) % 172
        x = -309 + 618*cycle
        color = "86d4f3" if n % 5 else "cbefff"
        dot(x, y + 8*sin(n + g.T), 4+(n%4), color, a=.20+.23*refill)
    for n in range(52):
        f = (n*.618034 + .04*g.T + mix*.55 + swift*.44) % 1
        lift = (n*23) % 53
        y = 69 - (lift * layer/77) - (mix * 144 + swift*55)*f**2
        dot(-321 + f*642, y + 2.4*sin(n+g.T*1.6), 5+n%3, gold, a=rich*(1-f*.46))
    for k in range(2):
        for j in range(11):
            crystal(-328 + j*66 + k*17, 108 + k*70, 37, -.19 + .08*sin(j))
    c.restore()
    line(-323, 76, 323, 76, gold, 4, .82)
    box(-259, 124, 162, 60, "ffefc2", 13)
    txt(-178, 154, "糖晶体", 31, navy, b=1)
    if mix > 0:
        poly([(-271 + mix*430*t/30, 32 - mix*149*(t/30)**2)
              for t in range(31)], gold, 5, mix)
        if mix > .75:
            arr(124, -90, 159, -117, gold, 5)
    if refill > .08:
        arr(-238, -144, -238, -144 + 131*refill, mint, 5)
    c.restore()
    txt(419, 704, "糖面附近的流动示意", 25, gray, a=zoom)
    if i == 11:
        txt(868, 233, "贴着糖面", 37, gold, -1, 1, rich)
        txt(868, 305, "糖水很浓，近似饱和", 37, ice, -1, a=rich)
        txt(868, 433, "勺子一搅", 37, mint, -1, 1, mix)
        txt(868, 502, "富糖的水被带走", 37, ice, -1, a=mix)
        txt(868, 572, "稍淡的水补进来", 37, ice, -1, a=refill)
    else:
        txt(864, 218, "糖面附近", 32, gold, -1)
        txt(1323, 218, "杯中平均", 32, mint, -1)
        txt(932, 290, "cₛ", 56, gold, b=1)
        txt(1394, 290, "c", 56, mint, b=1)
        dash(1003, 290, 1331, 290, gray, 3)
        txt(1161, 372, "浓度差   cₛ − c", 42, ice, b=1, a=at("浓度差"))
        a = at("面积", .75)
        txt(1161, 493, "暴露面积 A、液体体积 V 固定", 34, ice, a=a)
        line(875, 553, 1456, 553, gray, 2, a*.54)
        txt(1161, 634, "搅快，传质系数 h 增大", 37, mint, b=1, a=at("就快"))


def coefficient():
    a = at("除以体积", .75)
    units = at("单位", .75)
    txt(407, 216, "把三个量合在一起", 37, gray)
    txt(406, 324, "k = hA / V", 70, mint, b=1, a=a)
    for j, (symbol, label, unit) in enumerate([
            ("h", "传质系数", "m/min"), ("A", "暴露面积", "m²"), ("V", "液体体积", "m³")]):
        y = 466 + j * 83
        ink = gold if not j else ice
        txt(176, y, symbol, 37, ink, b=1, a=a)
        txt(248, y, label, 33, ink, -1, a=a)
        txt(647, y, unit, 31, ink, 1, a=a)
    line(779, 206, 779, 687, gray, 2, .33)
    txt(1156, 225, "k 的单位", 36, gray, a=units)
    txt(1156, 310, "(m/min) × m² / m³ = min⁻¹", 40, ice, b=1, a=units, maxw=690)
    for j, (k, name, ink, cue) in enumerate([(SLOW, "慢搅", blue, "零点二"),
                                              (FAST, "快搅", mint, "零点四")]):
        p = at(cue, .18, .18)
        y = 447 + 103*j
        txt(914, y, name, 34, ink, b=1, a=p)
        box(1007, y-11, 206 * k/FAST * p, 22, ink, 11)
        txt(1264, y, f"{k:.2f} min⁻¹", 35, ink, -1, 1, p)
    txt(1150, 665, "演算设定值", 31, gold, b=1, a=at("设定"))

def draw():
    if g.i <= 3:
        opening()
    elif g.i <= 7:
        questions()
    elif g.i == 8:
        bath()
    elif g.i == 9:
        per_litre()
    elif g.i == 10:
        capacity()
    elif g.i <= 12:
        transport()
    elif g.i == 13:
        coefficient()
    elif g.i <= 17:
        kinetics()
    elif g.i <= 20:
        minute_five()
    elif g.i == 21:
        compare()
    elif g.i == 22:
        equilibrium()
    elif g.i == 23:
        scarce()
    elif g.i == 24:
        recap()
    else:
        next_time()


def frame(row, t, burn=True):
    return g.compose(row, t, TITLES[row["id"]-1], draw, burn=burn)

class Graph:
    """Concentration deficit in grams per litre, using minutes on the x axis."""
    x0, x1, y0, y1 = 157, 884, 609, 249

    def __init__(self, limit=15):
        self.limit = limit
        txt(self.x0, 178, "浓度缺口 D   (g/L)", 32, ice, -1, 1)
        for d in [0, 5, 10, 15, 20]:
            y = self.y(d)
            txt(self.x0 - 27, y, str(d), 26, gray, 1)
            line(self.x0, y, self.x1, y, gray, 2, .25)
        for t in range(0, self.limit+1, 5):
            x = self.x(t)
            line(x, self.y1, x, self.y0, gray, 2, .22)
            txt(x, self.y0+42, str(t), 26, ice)
        arr(self.x0, self.y0, self.x1+41, self.y0, ice, 3)
        arr(self.x0, self.y0, self.x0, self.y1-31, ice, 3)
        txt(self.x1, 705, "时间  (min)", 26, gray, 1)

    def x(self, t):
        return self.x0 + (self.x1-self.x0)*t/self.limit

    def y(self, d):
        return self.y0 - (self.y0-self.y1)*d/GAP

    def location(self, k, t):
        return self.x(t), self.y(state(k,t).gap)

    def curve(self, k, end=None, a=1):
        t = self.limit if end is None else end
        ink = blue if k == SLOW else mint
        poly([self.location(k, t*j/180) for j in range(181)], ink, 7, a)

    def point(self, k, t, ink=gold, a=1, guide=True):
        x, y = self.location(k, t)
        if guide:
            dash(x, y, x, self.y0, ink, 2.5, .86*a)
            dash(self.x0, y, x, y, ink, 2.5, .86*a)
        glow(x, y, 57, ink, .35*a)
        dot(x, y, 16, navy, a=a)
        dot(x, y, 11, ink, a=a)

    def tangent(self, k, t, left=1.36, right=2.51, a=1):
        d = state(k,t).gap
        l = max(0, t-left)
        r = min(self.limit, t+right)
        line(self.x(l), self.y(d*(1-k*(l-t))), self.x(r), self.y(d*(1-k*(r-t))),
             gold, 4, a)


def exponential(x, y, small, size=57, ink=mint, a=1):
    txt(x, y, "e", size, ink, -1, 1, a)
    txt(x+size*.74, y-size*.41, small, size*.59, ink, -1, 1, a)


def kinetics():
    i = g.i
    half = log(2) / SLOW
    plot = Graph()
    if i == 14:
        progress = E(.06, .93)
        t = plot.limit * progress
        plot.curve(SLOW, t)
        plot.point(SLOW, t)
        cup(1244, 378, .68, state(SLOW, t).solid, 3.58*g.T, .48)
        txt(1248, 552, "慢搅  ·  转速不变", 31, blue, b=1)
        txt(1248, 645, "D = cₛ − c", 51, ice, b=1, a=at("每升"))
    elif i == 15:
        p = at("只剩一半", 1.64)
        t = half*p
        plot.curve(SLOW)
        plot.tangent(SLOW, t)
        plot.point(SLOW, t)
        d = state(SLOW, t).gap
        txt(1252, 216, "慢搅  ·  k 不变", 35, blue, b=1)
        txt(1252, 324, f"D = {d:.1f} g/L", 45, ice, b=1)
        txt(1252, 411, f"0.20 × {d:.1f} ≈ {SLOW*d:.1f}", 36, gray, a=at("零点二"))
        line(1022, 466, 1482, 466, gray, 2, .5)
        txt(1252, 713, "缺口少 1，浓度增 1（g/L）", 30, mint, b=1)
        txt(1252, 532, "浓度的瞬时增速", 32, gray, a=at("最初"))
        txt(1252, 622, f"{d*SLOW:.1f} g/(L·min)", 45, gold, b=1, a=at("最初"))
    elif i == 16:
        dt = 3.2 - 2.7 * at("时间切", 1.71)
        t = 1.20 + half * at("克数在变", 1.86)
        plot.curve(SLOW)
        x, y = plot.location(SLOW, t)
        X, Y = plot.location(SLOW, t+dt)
        box(x, y, X-x, plot.y0-y, gold, a=.16)
        plot.tangent(SLOW, t, right=max(2.0,dt))
        plot.point(SLOW, t, guide=False)
        dash(X, Y, X, plot.y0, gold)
        dot(X, Y, 8, ice)
        txt((x+X)*.5, 559, "Δt", 29, gold, b=1)
        txt(1248, 216, "dD/dt = −kD", 48, ice, b=1, a=at("时间切"))
        txt(1248, 317, "dD/D = −k dt", 48, mint, b=1, a=at("一小段"))
        a = at("当时缺口", .83)
        fraction = 1-exp(-SLOW*dt)
        removed = state(SLOW,t).gap * fraction
        txt(1248, 432, f"每隔 {dt:.1f} min", 33, gray, a=a)
        txt(1248, 522, f"填掉当时缺口的 {fraction:.1%}", 37, gold, b=1, a=a)
        txt(1248, 627, f"这小段约填掉  {removed:.2f} g/L", 32, ice, a=a)
    else:
        t = STOP * at("屏幕上", 3.81)
        plot.curve(SLOW)
        plot.point(SLOW,t)
        txt(1238, 234, "ln [D(t) / D₀] = −kt", 42, ice, b=1, a=at("对数", 1.43), maxw=556)
        p = at("两边", 1.12)
        if p > .12:
            arr(1238, 298, 1238, 298 + 54*p, gray, 4)
        txt(1300, 418, "D(t) / D₀ =", 49, ice, 1, 1, p)
        exponential(1325, 418, "−kt", 61, mint, p)
        a = at("屏幕上")
        box(1010, 534, 472, 36, "28506a", 18, a=a)
        frac = exp(-SLOW*t)
        box(1010, 534, 472*frac, 36, mint, 18, a=a)
        txt(1244, 642, f"剩下  {frac:.1%}", 46, mint, b=1, a=a)


def minute_five():
    i = g.i
    fast = i == 20
    k = FAST if fast else SLOW
    reading = state(k, STOP)
    ink = mint if fast else blue
    if i == 19:
        cup(395, 400, 1.02, reading.solid, .64, spoon=0, rim=True)
        txt(393, 667, "慢搅  ·  第 5 分钟", 35, blue, b=1)
        txt(1095, 213, "起初还能溶  2.00 g", 40, ice, b=1)
        a = at("减掉", .24, .24)
        b = at("一点二六", .72)
        x, w = 748, 682
        part = reading.dissolved / CAPACITY
        box(x, 311, w, 74, "245374", 14)
        box(x, 311, w*(part if a > 0 else 1), 74, blue, 14)
        dash(x+part*w, 289, x+part*w, 406, ice, 3, a)
        txt(x+w*(1+part)*.5, 349, f"{reading.room:.2f} g", 35, gold, b=1, a=a)
        txt(x+w*part*.5, 349, f"{reading.dissolved:.2f} g", 35, navy, b=1, a=b)
        txt(x+w*part*.5, 449, "新增已溶", 32, blue, b=1, a=b)
        txt(x+w*(1+part)*.5, 449, "仍可溶", 32, gold, b=1, a=a)
        txt(1093, 615, "2.00 − 0.74 ≈ 1.26 g", 49, ice, b=1, a=b)
        return
    plot = Graph()
    plot.curve(SLOW, a=.48 if fast else 1)
    plot.point(SLOW, STOP, VIOLET, .71 if fast else 1)
    if fast:
        p = at("这杯呢", 1.26)
        plot.curve(FAST, end=plot.limit*p)
        plot.point(FAST, STOP, gold, p)
    txt(plot.x(STOP), 699, "第 5 分钟", 29, VIOLET, b=1)
    txt(1237, 196, "快搅" if fast else "慢搅", 41, ink, b=1)
    a = at("零点四" if fast else "零点二", .9 if fast else .24, 0 if fast else .18)
    txt(1237, 283, f"kt = {k:.2f} × 5 = {k*STOP:.0f}", 41, ice, b=1, a=a)
    b = at("二点七一" if fast else "百分之三十七", .42 if fast else .22, 0 if fast else .18)
    exponential(1113, 370, f"−{k*STOP:.0f}", 50, ink, b)
    txt(1237, 366, f"≈ {reading.gap/GAP:.0%}", 39, ink, -1, 1, b)
    txt(1237, 446, f"缺口  {reading.gap:.2f} g/L", 34, ice, a=b)
    a = at("整杯", .42 if fast else .2, 0 if fast else .16)
    txt(1237, 518, "×   0.100 L", 30, gray, a=a)
    txt(1237, 593, f"仍可溶  {reading.room:.2f} g", 38, gold, b=1, a=a)
    if fast:
        txt(1237, 678, f"新增已溶  {reading.dissolved:.2f} g", 38, mint, b=1, a=at("一点七三"))


def compare():
    a = at("提前溶", .73)
    b = at("当成杯底", .45)
    d = at("还有一点", .24, .19)
    txt(470, 215, "慢搅", 38, blue, b=1)
    txt(763, 215, "快搅", 38, mint, b=1)
    line(95, 278, 902, 278, gray, 2, .56)
    for j, (name, attr, ink) in enumerate([("新增已溶", "dissolved", ice),
                                             ("仍可溶", "room", mint),
                                             ("杯底固糖", "solid", gold)]):
        y = 344 + 132*j
        appear = [1, b, b][j]
        txt(109, y, name, 34, ink, -1, 1, appear)
        for x, reading in [(470, SLOW_FIVE), (763, FAST_FIVE)]:
            txt(x, y, f"{getattr(reading,attr):.2f} g", 39, ink, b=1, a=appear)
        line(95, y+66, 902, y+66, gray, 2, .3*appear)
    txt(1246, 210, "快搅提前溶了", 35, gray, a=a)
    txt(1246, 300, f"约 {ADVANTAGE:.2f} g", 56, ice, b=1, a=a)
    line(1013, 389, 1482, 389, gray, 2, b*.6)
    txt(1246, 467, "2.00 − 1.73 ≈ 0.27 g", 35, mint, b=1, a=b)
    txt(1246, 547, "各加 3.00 g", 30, gray, a=at("加了三克"))
    txt(1246, 613, "3.00 − 1.73 ≈ 1.27 g", 35, gold, b=1, a=d)

def equilibrium():
    p = at("再往后", 3.40)
    t = STOP + (25-STOP)*p
    transition = int(at("充分平衡", .16, .12) >= .5)
    plot = Graph(25)
    for k, ink in [(SLOW, blue), (FAST, mint)]:
        plot.curve(k, a=.24)
        plot.curve(k, end=t)
        plot.point(k, t, ink, 1-transition)
    txt(1229, 205, f"{t:.2f} min", 44, ice, b=1, a=1-transition)
    txt(1229, 205, "充分平衡", 44, gold, b=1, a=transition)
    txt(1229, 302, "每杯新增已溶", 34, gray)
    for j, (k, name, ink) in enumerate([(SLOW,"慢搅",blue), (FAST,"快搅",mint)]):
        reading = state(k, None if transition > .5 else t)
        y = 401 + 98*j
        txt(1064, y, name, 35, ink, b=1)
        txt(1428, y, ("≈ " if transition < .5 else "") + f"{reading.dissolved:.2f} g", 43, ink, 1, 1)
    line(999, 567, 1459, 567, gray, 2, .51)
    txt(1229, 645, "还在接近平衡", 30, gray, a=1-transition)
    txt(1229, 645, "杯底都剩 1.00 g", 40, gold, b=1, a=at("都剩一克"))
    txt(164, 705, "缺口趋近于零", 29, gold, -1, 1, transition)


def scarce():
    dissolving = at("溶完", .92, .52)
    balanced = int(dissolving >= 1)
    added = at("只加一克", 1.1)
    final = state(SLOW, None, added=1.0)
    # Deliberately do not use the time curve for this new initial condition.
    txt(800, 204, "这一次，每杯只加 1.00 g", 43, ice, b=1, a=added)
    for x in (385, 1195):
        cup(x, 450, .90, solid=added*(1-dissolving), spoon=0, pour=added)
        txt(x, 682, "杯底无固糖", 35, gold, b=1, a=balanced)
    txt(800, 334, "全部溶完", 38, mint, b=1, a=balanced)
    txt(800, 419, f"{final.dissolved:.2f} g", 49, ice, b=1, a=balanced)
    a = at("还没饱和", .78)
    line(646, 488, 954, 488, gray, 2, a*.52)
    txt(800, 555, "仍未饱和", 40, gold, b=1, a=a)
    txt(800, 635, f"还可溶 {final.room:.2f} g", 31, ice, a=a)


def recap():
    p = at("平衡以后", .78)
    txt(800, 189, "恒温糖水模型　·　每杯加 3.00 g", 40, ice, b=1)
    for k, x, label, ink in [(SLOW, 376, "慢搅", blue), (FAST, 1204, "快搅", mint)]:
        solid = state(k, STOP).solid * (1-p) + p*state(k, None).solid
        cup(x, 435, .88, solid=solid, phase=.6, spoon=0, rim=True)
        txt(x, 662, label, 40, ink, b=1)
    txt(800, 284, "快搅多溶了多少？", 34, gray, b=1, a=at("下次"))
    a = at("第五分钟")
    txt(800, 384, "第 5 分钟", 32, ice, a=a)
    txt(800, 450, f"约 {ADVANTAGE:.2f} g", 50, gold, b=1, a=a)
    line(660, 508, 940, 508, gray, 2, p*.54)
    txt(800, 560, "充分平衡", 32, ice, a=p)
    txt(800, 625, "0 g", 50, mint, b=1, a=p)
    txt(800, 726, "快搅更早溶进去，平衡时两杯溶得一样多", 36, mint, b=1, a=p)


def next_time():
    cool = at("放凉", 3.64)
    tea = int(at("热茶", .18, .12) >= .5)
    cup(421, 452, .95, solid=0, phase=.66*g.T, liquid=COFFEE if tea < .5 else TEA,
        steam=(1 - .86 * cool)*(1-tea)+tea*.94, spoon=0)
    thermometer(741, 549, .91-.44*cool*(1-tea), gold)
    txt(421, 682, "真咖啡会凉", 36, gray, b=1, a=1-tea)
    txt(421, 682, "下回  ·  一杯热茶", 36, gold, b=1, a=tea)
    txt(1150, 358, "温度改变", 43, ice, b=1, a=1-tea)
    txt(1150, 459, "饱和浓度也可能改变", 37, gold, b=1, a=at("可能跟着")*(1-tea))
    if tea > 0:
        txt(1176, 201, "第三次，有多烫？", 43, ice, b=1, a=tea)
        a = at("两次", .94)
        b = at("猜中", .86)
        if tea > .2:
            arr(937, 597, 1488, 597, gray, 3)
            arr(937, 597, 937, 272, gray, 3)
        txt(915, 303, "温度", 25, gray, 1, a=tea)
        txt(1477, 641, "时间", 25, gray, 1, a=tea)
        for n, (x,y) in enumerate([(1011,319), (1205,431), (1399,503)]):
            visible = ease(2*a - n) if n<2 else b
            dash(x, 591, x, y+24, gray, 2, visible*.63)
            if n == 2:
                txt(x, y-6, "?", 61, gold, b=1, a=b)
            else:
                glow(x, y, 58, mint, visible*.38)
                dot(x, y, 13, mint, a=visible)
            txt(x, 631, str(n+1), 27, ice, b=1, a=visible)
        txt(1172, 718, "旁白采用花衫本人授权的 AI 复刻音色", 25, gray, a=tea)


if __name__ == "__main__":
    g.main(TITLES, frame)

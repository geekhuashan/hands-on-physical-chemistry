"""第 149 集（*§14.13 纳米粒子）· 原创动画（傅献彩《物理化学》第六版下册第 497–505 页）。

请从本集目录 `episodes/ep149-fx6-s14.13` 运行。每镜仅使用镜内局部时间，不依赖上一镜状态。
"""

from math import cos, log10, pi, sin
from pathlib import Path
import sys

import cairo

HERE = Path(__file__).resolve().parents[1]
if HERE != Path.cwd():
    raise SystemExit("请从本集目录运行绘图程序")
sys.path.insert(0, str((HERE if (HERE / "pipeline").is_dir() else HERE.parent) / "pipeline"))
from thermal import *  # noqa: E402,F403
import model as m  # noqa: E402

SOFT_ICE = "c6e2ec"


def fast_cue(which=1):
    """Ensure fixed values and callout boxes reach full opacity on the very first frame spoken."""
    return cue(which, seconds=0.14, advance=0.16)


def header_label():
    return f"EP. {NUMBER:03}"


def patch_header(position, paper=False):
    if not getattr(g, "voiced_cut", False):
        txt(1215, 65, "无声校读版", 23, g.sub, 1, 1)


def nano_ball(x, y, r_px, r_nm, reading, shell_q=mint, ask=False, rim_px=9):
    """Cutaway spherical nanoparticle with core, highlighted outer shell, and clear radius label."""
    with layer(x, y):
        glow(0, 0, r_px * 1.28, shell_q, 0.16)
        dot(0, 0, r_px, shell_q, a=0.88)
        dot(0, 0, r_px, ice, 2.5, 0.9)
        core_r = max(8, r_px - rim_px)
        core_grad = cairo.RadialGradient(-core_r * 0.3, -core_r * 0.3, 4, 0, 0, core_r)
        core_grad.add_color_stop_rgb(0, *g.color("24638c"))
        core_grad.add_color_stop_rgb(0.65, *g.color("103552"))
        core_grad.add_color_stop_rgb(1, *g.color("081e31"))
        dot(0, 0, core_r, core_grad)
        dot(0, 0, core_r, GLASS, 1.6, 0.55)
        line(0, 0, r_px, 0, gold, 3.2)
        dot(0, 0, 4.5, gold)
        if r_px >= 110:
            # Place well inside core with generous margin from shell ring
            tag(core_r * 0.43, -25, f"r = {r_nm:g} nm", gold, core_r * 0.80, z=26)
        else:
            # Place cleanly above small sphere so text never crosses the shell ring
            tag(0, -r_px - 28, f"r = {r_nm:g} nm", gold, 185, z=28)
        display(0, r_px + 66, reading, w=236, h=82, dark=not ask)


def shell_zoom_badge(x, y, appear=1.0):
    """Magnified rim callout clarifying that true δ = 0.30 nm is exaggerated for visibility."""
    with layer(x, y, opacity=appear):
        box(-190, -48, 380, 96, "0d2d44", 16)
        box(-190, -48, 380, 96, mint, 16, 2.2, 0.78)
        box(-170, -24, 22, 48, mint, 4)
        box(-148, -24, 50, 48, "144566", 4)
        bracket(-170, 33, -148, 33, gold, 2.5, 6)
        tag(44, -15, "外圈壳厚 δ = 0.30 nm", mint, 272, z=27)
        tag(44, 21, "剖面薄壳作等厚放大示意", SOFT_ICE, 272, z=24)


def two_spheres_stage(answered=False, show_question=True):
    tag(262, 168, "矿物防晒颗粒剖面 · 同种材料", mint, 396, z=31)
    nano_ball(285, 398, 146, 30, "2.97%", mint, ask=False, rim_px=9)
    right_val = "5.88%" if answered else "? %"
    nano_ball(695, 408, 74, 15, right_val, gold if not answered else mint, ask=not answered, rim_px=9)
    shell_zoom_badge(706, 202, 1.0)
    box(88, 662, 822, 68, "09293f", 14)
    box(88, 662, 822, 68, mint, 14, 2, 0.6)
    tag(499, 696, "球形连续壳模型 · 壳厚 δ = 0.30 nm", ice, 790, z=41)
    if show_question:
        tag(1235, 255, "半径 30 → 15 nm", ice, 560, z=42)
        tag(1235, 372, "壳厚同为 0.30 nm", mint, 560, z=38)
        if not answered:
            tag(1235, 505, "表层占比会翻倍吗？", gold, 580, fast_cue(5), 48)
            tag(1235, 615, "2.97% × 2 = 5.94%？", SOFT_ICE, 540, fast_cue(5), 35)
        else:
            tag(1235, 495, "2.97% → 5.88%", gold, 560, fast_cue(4), 54)
            tag(1235, 600, "比 5.94% 少 0.06 个百分点", mint, 580, fast_cue(6), 35)
            tag(1235, 678, "条件：数密度均匀 · 分散不团聚", ice, 590, fast_cue(2), 34)


def s01():
    two_spheres_stage(answered=False, show_question=True)


def s02():
    two_spheres_stage(answered=False, show_question=False)
    box(955, 160, 565, 64, "10364e", 14)
    tag(1238, 192, "承接 §14.12 乳液流动 → 单颗微粒", mint, 530, z=31)
    cards = [
        ("猜法一：恰好翻倍", "5.94%", gold, 315, fast_cue(4)),
        ("猜法二：差一点不到两倍", "< 5.94% ?", mint, 485, fast_cue(5)),
    ]
    for title, val, q, y, a in cards:
        with layer(opacity=max(0.28, a)):
            box(965, y - 58, 545, 122, "0c2c42", 18)
            box(965, y - 58, 545, 122, q, 18, 3, 0.85)
            tag(1135, y, title, ice, 290, z=32)
            tag(1395, y, val, q, 190, z=42)
    tag(1238, 648, "先猜一猜，再动手剥壳", gold, 540, fast_cue(4), 41)


def s03():
    # Paper landmark card + mesoscopic scale ruler
    with layer(385, 420):
        box(-275, -235, 550, 470, "fffcf2", 20)
        box(-275, -235, 550, 470, "c7b798", 20, 3)
        box(-275, -235, 550, 84, BRICK, 20)
        tag(0, -193, "物理化学（第六版）下册", "fffcf2", 490, z=33)
        tag(0, -98, "*§14.13　纳米粒子", COBALT, 490, z=44)
        tag(0, -30, "第十四章末节 · 第 497–505 页", TEAL, 490, z=31)
        for k in range(5):
            y = 36 + k * 34
            w = 410 if k < 4 else 270
            line(-205, y, -205 + w, y, "cfc4ae", 7)
    tag(1145, 215, "物质尺度的过渡桥梁", BRICK, 660, z=42)
    line(760, 415, 1510, 415, COBALT, 6)
    zones = [
        (760, 965, "原子簇", "< 1 nm", PLUM, 1.0),
        (965, 1305, "介观系统（纳米粒子）", "1 ~ 100 nm", TEAL, cue(4)),
        (1305, 1510, "宏观体相", "> 100 nm", COBALT, cue(5)),
    ]
    for x0, x1, name, span_txt, q, a in zones:
        with layer(opacity=max(0.25, a)):
            box(x0 + 6, 315, x1 - x0 - 12, 82, q, 14, a=0.16)
            box(x0 + 6, 315, x1 - x0 - 12, 82, q, 14, 2.5)
            tag((x0 + x1) / 2, 356, name, q, x1 - x0 - 24, z=29)
            tag((x0 + x1) / 2, 462, span_txt, g.ink, x1 - x0 - 16, z=30)
            line(x0, 398, x0, 432, COBALT, 3)
    line(1510, 398, 1510, 432, COBALT, 3)
    box(775, 555, 725, 128, "efe4cd", 16)
    tag(1138, 596, "既非典型微观，又非典型宏观", g.ink, 680, cue(5), 34)
    tag(1138, 646, "（注：部分文献亦将上限外的下限取至 0.1 nm）", g.sub, 680, cue(6), 26)


def s04():
    tag(800, 172, "观测手段决定看清的尺度（对数标尺）", mint, 1100, z=40)
    x0, x1, y = 150, 1450, 436
    lo, hi = -1.7, 3.0

    def xpos(nm):
        return x0 + (log10(nm) - lo) / (hi - lo) * (x1 - x0)

    # Keep 1861 band strictly ABOVE main axis so borders never cut below-axis tick labels
    box(xpos(1.0), y - 102, xpos(100.0) - xpos(1.0), 84, mint, 14, a=0.18)
    box(xpos(1.0), y - 102, xpos(100.0) - xpos(1.0), 84, mint, 14, 2.5, 0.78)
    tag((xpos(1.0) + xpos(100.0)) / 2, y - 60, "1861 胶体化学已触及：1 ~ 100 nm", mint, 520, z=31)
    line(x0, y, x1, y, ice, 5)
    # Only spaced decade ticks below the axis; 0.05 nm and 200 nm live in their callout badges
    for nm, lab in [(0.1, "0.1 nm"), (1, "1 nm"), (10, "10 nm"), (100, "100 nm"), (1000, "1 μm")]:
        x = xpos(nm)
        line(x, y - 14, x, y + 14, ice, 3)
        tag(x, y + 44, lab, SOFT_ICE, 130, z=27)

    with layer(opacity=fast_cue(3)):
        xo = xpos(200.0)
        dash(xo, 286, xo, y, red, 4, 0.95)
        point(xo, y, red, 11)
        box(xo - 190, 210, 380, 76, "351824", 14)
        box(xo - 190, 210, 380, 76, red, 14, 2.5)
        tag(xo, 248, "光学显微镜极限 ≈ 200 nm", red, 355, z=30)

    with layer(opacity=fast_cue(4)):
        xe = xpos(0.05)
        dash(xe, y, xe, 580, gold, 4, 0.95)
        point(xe, y, gold, 11)
        box(xe - 45, 580, 455, 84, "2c2614", 14)
        box(xe - 45, 580, 455, 84, gold, 14, 2.5)
        tag(xe + 182, 622, "超高分辨电镜 ≈ 0.05 nm（原子分辨）", gold, 430, z=29)
    tag(1135, 622, "看得见单颗粒子，才算得清结构与表面", ice, 650, fast_cue(5), 34)


def s05():
    peel = during(4, 6)
    cx, cy = 415, 442
    R = 192
    d_px = 36
    core_r = R - d_px
    tag(435, 168, "剥开球壳：外球减去同心内芯", mint, 680, z=38)
    shift = 98 * peel
    with layer(cx, cy):
        dot(0, 0, R, mint, a=0.32)
        dot(0, 0, R, mint, 4)
        dot(0, 0, core_r, navy, a=0.94)
        # Keep outer radius and shell thickness callouts on upper-left / left outside shifted core!
        line(0, 0, -R * 0.707, -R * 0.707, ice, 3.8)
        tag(-145, -R - 26, "整球半径 r", ice, 220, fast_cue(2), 32)
        bracket(-R, 8, -core_r, 8, gold, 3.5, 8)
        tag(-R - 58, 8, "壳厚 δ", gold, 110, fast_cue(3), 31)
    with layer(cx + shift, cy):
        core_g = cairo.RadialGradient(-40, -40, 8, 0, 0, core_r)
        core_g.add_color_stop_rgb(0, *g.color("2d729f"))
        core_g.add_color_stop_rgb(1, *g.color("0c2940"))
        dot(0, 0, core_r, core_g)
        dot(0, 0, core_r, blue, 3)
        line(0, 0, core_r, 0, gold, 4)
        dot(0, 0, 5, gold)
        tag(core_r * 0.5, -28, "r − δ", gold, 145, fast_cue(5), 34)
    box(930, 205, 575, 475, "0b283d", 20)
    box(930, 205, 575, 475, mint, 20, 2.2, 0.55)
    tag(1218, 268, "几何关系（0 < δ ≤ r）", mint, 520, z=41)
    tag(1218, 366, "整球半径：r（单位 nm）", ice, 520, fast_cue(2), 36)
    tag(1218, 448, "固定壳厚：δ（单位 nm）", mint, 520, fast_cue(3), 36)
    tag(1218, 544, "内芯半径 = r − δ", gold, 520, fast_cue(6), 46)
    tag(1218, 624, "球壳体积 = 整球体积 − 内芯体积", SOFT_ICE, 520, fast_cue(5), 30)


def s06():
    tag(800, 168, "从体积差到无量纲体积分数", mint, 960, z=40)
    box(105, 224, 660, 192, "0c2a40", 18)
    box(105, 224, 660, 192, blue, 18, 2.2, 0.7)
    tag(435, 272, "整球与球壳体积（nm³）", blue, 600, z=33)
    tag(435, 334, "V球 = (4π/3) r³", ice, 600, fast_cue(1), 38)
    tag(435, 388, "V壳 = (4π/3) [ r³ − (r − δ)³ ]", mint, 610, fast_cue(2), 36)

    # Stacked fraction so both (4π/3) factors align vertically at x = 282 for exact cancellation!
    with layer(opacity=fast_cue(3)):
        box(105, 442, 660, 265, "0c2a40", 18)
        box(105, 442, 660, 265, mint, 18, 2.2, 0.7)
        tag(435, 484, "除以整球体积，消去公共系数", mint, 600, z=32)
        tag(172, 574, "fₛ =", ice, 90, z=35)
        tag(282, 544, "(4π/3)", ice, 130, z=32)
        tag(498, 544, "[ r³ − (r − δ)³ ]", ice, 300, z=32)
        line(222, 575, 685, 575, SOFT_ICE, 3)
        tag(282, 608, "(4π/3)", ice, 130, z=32)
        tag(435, 608, "r³", ice, 110, z=33)
        if fast_cue(4) > 0.05:
            k = cue(4, 0.35, 0.12)
            line(232, 558, 232 + 100 * k, 530, red, 4.2)
            line(232, 622, 232 + 100 * k, 594, red, 4.2)
        tag(435, 668, "(r − δ)³ / r³ = (1 − δ/r)³", gold, 580, fast_cue(4), 34)

    with layer(opacity=max(0.22, fast_cue(5))):
        box(830, 255, 670, 415, "0d2f47", 22)
        box(830, 255, 670, 415, gold, 22, 3.5, 0.9)
        tag(1165, 325, "球壳体积分数精确式", mint, 600, z=41)
        tag(1165, 452, "fₛ = 1 − (1 − δ/r)³", gold, 620, fast_cue(6), 56)
        line(910, 530, 1420, 530, gray, 2, 0.5)
        tag(1165, 585, "只取决于无量纲比值 δ / r", ice, 600, fast_cue(6), 35)
        tag(1165, 634, "乘 100% 即得表层体积百分比", SOFT_ICE, 600, fast_cue(6), 30)


def s07():
    tag(465, 168, "代入 δ = 0.30 nm 复算两颗球", mint, 760, z=40)
    box(95, 222, 735, 205, "0b293e", 18)
    box(95, 222, 735, 205, blue, 18, 2.5)
    tag(260, 278, "大球 r₁ = 30 nm", blue, 300, z=35)
    tag(620, 278, "δ / r₁ = 0.01", SOFT_ICE, 280, z=32)
    tag(462, 362, "1 − 0.99³ = 2.9701% ≈ 2.97%", ice, 680, fast_cue(3), 42)

    with layer(opacity=max(0.25, fast_cue(4))):
        box(95, 458, 735, 225, "0b293e", 18)
        box(95, 458, 735, 225, mint, 18, 3)
        tag(260, 514, "小球 r₂ = 15 nm", mint, 300, z=35)
        tag(620, 514, "δ / r₂ = 0.02", SOFT_ICE, 280, z=32)
        tag(462, 602, "1 − 0.98³ = 5.8808% ≈ 5.88%", gold, 680, fast_cue(5), 43)

    box(885, 222, 620, 461, "0a2538", 18)
    tag(1195, 270, "与“恰好翻倍”差多少？", gold, 560, z=38)
    bars = [
        ("30 nm 精确值", 2.9701, blue, 355, fast_cue(3)),
        ("两倍基准 (2×2.97%)", 5.9402, SOFT_ICE, 455, fast_cue(6)),
        ("15 nm 精确值", 5.8808, gold, 555, fast_cue(5)),
    ]
    for name, pct, q, y, a in bars:
        with layer(opacity=max(0.2, a)):
            tag(1045, y - 26, name, ice, 290, z=27)
            tag(1405, y - 26, f"{pct:.2f}%", q, 160, z=31)
            bar(930, y, 520, 26, pct / 6.5, q)
    tag(1195, 640, "差值 = −0.06 个百分点（1.98 倍）", mint, 570, fast_cue(7), 36)


def s08():
    tag(800, 168, "展开三次方：薄壳近似漏掉了哪两项？", mint, 1100, z=40)
    box(100, 220, 1400, 155, "0c2c43", 18)
    box(100, 220, 1400, 155, gold, 18, 2.5, 0.8)
    tag(385, 298, "记厚度比 x = δ / r :", mint, 460, fast_cue(2), 38)
    tag(1025, 298, "fₛ = 3x − 3x² + x³", gold, 740, fast_cue(4), 54)

    # Fade card frame together with content so no empty box sits idle (fixes B-9)
    with layer(opacity=max(0.18, fast_cue(7))):
        box(100, 408, 670, 295, "0b263a", 18)
        box(100, 408, 670, 295, mint, 18, 2.2, 0.72)
        tag(435, 458, "第一项 3x = 3δ / r（薄壳近似）", mint, 610, z=35)
        tag(435, 528, "外表面积 4πr² × 厚度 δ", ice, 600, z=33)
        tag(435, 582, "除以整球体积 (4π/3)r³ → 恰好反比于 r", SOFT_ICE, 610, z=29)
        tag(435, 650, "摊平估算：30 nm 得 3.00%，15 nm 得 6.00%", gold, 620, fast_cue(8), 32)

    with layer(opacity=max(0.18, fast_cue(5))):
        box(830, 408, 670, 295, "0b263a", 18)
        box(830, 408, 670, 295, red, 18, 2.2, 0.72)
        tag(1165, 458, "修正项 −3x² + x³（球面曲率收缩）", red, 610, z=35)
        tag(1165, 530, "r = 30 nm (x=0.01)：扣去 0.03 个百分点", ice, 610, fast_cue(8), 32)
        tag(1165, 590, "r = 15 nm (x=0.02)：扣去 0.12 个百分点", ice, 610, fast_cue(8), 32)
        tag(1165, 652, "扣减量随 x² 增长，故略小于两倍", mint, 610, fast_cue(6), 33)


def s09():
    split = during(2, 4)
    tag(430, 168, "等质量材料：1 颗大球 = 8 颗小球", mint, 700, z=37)
    nano_ball(225, 415, 118, 30, "体积 1 份", blue, rim_px=7)
    arr(365, 415, 445, 415, gold, 4)
    with layer(610, 415, opacity=max(0.25, split)):
        offsets = [
            (-68, -68), (22, -68), (-92, -22), (-2, -22),
            (-68, 26), (22, 26), (-92, 72), (-2, 72),
        ]
        for dx, dy in offsets:
            g.ball(dx * (0.55 + 0.45 * split), dy * (0.55 + 0.45 * split), 36, mint)
        tag(-32, 165, "8 颗 r = 15 nm · 总外表面 × 2", gold, 430, z=32)

    with layer(opacity=max(0.2, fast_cue(5))):
        box(875, 205, 635, 495, "0b283d", 20)
        box(875, 205, 635, 495, gold, 20, 2.2, 0.7)
        tag(1192, 252, "放大一角球壳剖面", gold, 560, z=37)
        ox, oy = 1192, 565
        r_out, r_in = 238, 168
        a0, a1 = -pi * 0.72, -pi * 0.28
        outer_arc = [(ox + r_out * cos(mix(a0, a1, j / 30)), oy + r_out * sin(mix(a0, a1, j / 30))) for j in range(31)]
        inner_arc = [(ox + r_in * cos(mix(a1, a0, j / 30)), oy + r_in * sin(mix(a1, a0, j / 30))) for j in range(31)]
        poly(outer_arc + inner_arc, mint, a=0.28)
        path(outer_arc, mint, 6)
        path(inner_arc, blue, 5)
        tag(1192, 304, "外球面面积 4πr²（较宽）", mint, 520, z=30)
        # Placed cleanly below blue inner arc endpoints so text never touches the arc
        tag(1192, 502, "内芯球面 4π(r − δ)²（收缩）", blue, 520, fast_cue(6), 30)
        tag(1192, 650, "越往里越窄 → 壳体积略小于 4πr²δ", ice, 575, fast_cue(7), 32)


def s10():
    # Two-stage sweep synchronized to spoken cues: 100->20 nm on cues 1-2, 20->1 nm on cue 3
    p1 = during(1, 2)
    p2 = during(3, 3)
    if g.T < g.playing[2][0]:
        r_cur = 100.0 * ((20.0 / 100.0) ** p1)
    else:
        r_cur = 20.0 * ((1.0 / 20.0) ** p2)

    tag(540, 158, "核心图：球壳体积占比随半径缩小急剧抬升", mint, 850, z=35)
    xy = graph(
        145, 662, 735, 392,
        [(0, "0"), (15, "15"), (30, "30"), (60, "60"), (100, "100")],
        [(0, "0"), (25, "25%"), (50, "50%"), (75, "75%"), (100, "100%")],
        "颗粒半径 r / nm", "占比 / %", 0, 100, 0, 100, fs=25,
    )
    curve(xy, lambda r: min(100.0, 100.0 * m.thin_shell_approx(r)), 0.92, 100.0, gold, 3.2, 0.75, steps=160, dotted=True)
    curve(xy, lambda r: 100.0 * m.shell_fraction(r), 0.45, 100.0, mint, 5.0, 1.0, steps=180)

    # Stagger 15 nm and 30 nm labels with leader lines so they never collide!
    x15, y15 = xy(15.0, 100.0 * m.shell_fraction(15.0))
    point(x15, y15, mint, 8)
    line(x15 + 6, y15 - 8, x15 + 58, y15 - 78, mint, 2.2)
    tag(x15 + 145, y15 - 92, "15 nm: 5.88%", mint, 210, z=25)

    x30, y30 = xy(30.0, 100.0 * m.shell_fraction(30.0))
    point(x30, y30, mint, 8)
    line(x30 + 8, y30 - 6, x30 + 48, y30 - 34, ice, 2.2)
    tag(x30 + 138, y30 - 42, "30 nm: 2.97%", ice, 210, z=25)

    yc = 100.0 * m.shell_fraction(r_cur)
    guides(xy, r_cur, yc, gold, 0, 0)

    with layer(opacity=fast_cue(4)):
        for d_nm, area, pct in m.TEXTBOOK_SURFACE_EXAMPLES:
            rx = d_nm / 2.0
            X, Y = xy(rx, pct)
            dot(X, Y, 11, red)
            dot(X, Y, 11, ice, 2.2)

    box(935, 198, 585, 512, "0b283d", 18)
    box(935, 198, 585, 512, mint, 18, 2, 0.6)
    tag(1228, 246, "分开模型曲线与课本示例", gold, 535, z=36)
    line(968, 304, 1030, 304, mint, 5)
    tag(1265, 304, "连续球壳精确式 δ = 0.30 nm", mint, 430, z=28)
    dash(968, 352, 1030, 352, gold, 3.5, 0.9)
    tag(1265, 352, "薄壳线性近似 3δ / r", gold, 430, z=28)
    tag(1228, 408, f"当前 r = {r_cur:4.1f} nm → 模型 {yc:4.1f}%", ice, 535, z=32)
    with layer(opacity=fast_cue(4)):
        line(965, 452, 1490, 452, gray, 1.5, 0.5)
        dot(988, 496, 9, red)
        tag(1250, 496, "课本第 498 页 · 表面原子占比", red, 455, z=29)
        tag(1228, 554, "粒径 5 nm：约 50%（180 m²·g⁻¹）", ice, 535, fast_cue(5), 29)
        tag(1228, 606, "粒径 2 nm：约 82%（450 m²·g⁻¹）", ice, 535, fast_cue(5), 29)
        tag(1228, 666, "实际表层可跨 1~2 层晶格，与单层壳分开", SOFT_ICE, 545, fast_cue(6), 26)


def s11():
    tag(505, 160, "极限反例：r = 0.60 nm（δ = 0.30 nm）", gold, 810, z=37)
    xy = graph(
        145, 662, 650, 392,
        [(0.3, "0.3"), (0.6, "0.6"), (1.2, "1.2"), (2.0, "2.0"), (3.0, "3.0")],
        [(0, "0"), (50, "50%"), (100, "100%"), (150, "150%")],
        "小半径区 r / nm", "计算值 / %", 0.3, 3.0, 0, 160, fs=24,
    )
    x_l, y_100 = xy(0.3, 100)
    x_r, _ = xy(3.0, 100)
    dash(x_l, y_100, x_r, y_100, red, 3, 0.85)
    tag(x_r - 135, y_100 - 24, "整球上限 100%", red, 240, z=26)
    curve(xy, lambda r: min(160.0, 100.0 * m.thin_shell_approx(r)), 0.56, 3.0, gold, 3.5, 0.85, dotted=True)
    curve(xy, lambda r: 100.0 * m.shell_fraction(r), 0.3, 3.0, mint, 5.0)
    px150, py150 = xy(0.60, 150.0)
    point(px150, py150, gold, 10)
    tag(px150 + 178, py150 + 4, "薄壳式 150%（越界！）", gold, 300, fast_cue(2), 28)
    px87, py87 = xy(0.60, 87.5)
    point(px87, py87, mint, 10)
    tag(px87 + 158, py87 + 12, "几何式 87.5%", mint, 240, fast_cue(4), 28)

    box(865, 200, 650, 505, "0b283d", 20)
    box(865, 200, 650, 505, red, 20, 2.5, 0.75)
    tag(1190, 255, "直径 1.2 nm 只跨几个原子！", gold, 580, fast_cue(5), 37)
    with layer(1190, 445):
        dot(0, 0, 128, mint, 2.5, 0.25 * (1 - cue(5)))
        g.ball(0, 0, 32, blue)
        for k in range(8):
            ang = k * pi / 4 + 0.15 * sin(g.T)
            g.ball(76 * cos(ang), 76 * sin(ang), 30, gold)
    tag(1190, 615, "连续球壳模型失效", red, 580, fast_cue(6), 41)
    tag(1190, 668, "须改按离散原子晶格数谁缺了近邻", ice, 590, fast_cue(6), 30)


def s12():
    tag(465, 168, "为什么表层一多，性质就剧变？", mint, 760, z=39)
    with layer(450, 455):
        box(-330, -238, 660, 472, "092235", 20)
        coords = []
        for row_i in range(4):
            for col_j in range(5):
                ax = (col_j - 2) * 106
                ay = -112 + row_i * 78
                coords.append((row_i, col_j, ax, ay))
        for r1, c1, x1, y1 in coords:
            for r2, c2, x2, y2 in coords:
                if (r1 == r2 and c2 == c1 + 1) or (c1 == c2 and r2 == r1 + 1):
                    line(x1, y1, x2, y2, "3d6e88", 5)
        dangle = cue(6)
        for r1, c1, x1, y1 in coords:
            if r1 == 0:
                if dangle > 0.02:
                    arr(x1, y1 - 26, x1, y1 - 26 - 48 * dangle, gold, 4.5)
                g.ball(x1, y1, 25, gold)
            else:
                q = blue if not (r1 == 2 and c1 == 2) else mint
                g.ball(x1, y1, 25, q)
        dot(0, -112 + 2 * 78, 35, mint, 3, fast_cue(4))
        tag(0, -206, "颗粒外表面：朝外一侧缺少同类近邻", gold, 595, fast_cue(6), 30)
        tag(0, 196, "内部原子：四面配位饱和，受力均衡", mint, 595, fast_cue(4), 30)

    box(855, 220, 655, 470, "0b283d", 20)
    box(855, 220, 655, 470, gold, 20, 2.5, 0.8)
    tag(1182, 282, "(2) 表面效应的微观根源", gold, 590, z=41)
    tag(1182, 378, "力场不饱和 → 剩余价力（悬空键）", ice, 595, fast_cue(7), 35)
    tag(1182, 468, "表面能高 · 表面原子极活泼", mint, 590, fast_cue(8), 38)
    line(920, 530, 1445, 530, gray, 1.5, 0.5)
    tag(1182, 588, "正面：纳米催化剂活性大幅跃升", ice, 590, fast_cue(9), 31)
    tag(1182, 642, "警示：木屑、面粉、纤维至纳米级遇火易爆", red, 595, fast_cue(9), 28)


def s13():
    # Spontaneous agglomeration vs protective stabilization
    merge = during(2, 4)
    protect = cue(5)
    tag(465, 168, "热力学不稳定系统：自发团聚降低表面能", gold, 800, z=37)
    # Top panel: unprotected agglomeration
    box(95, 215, 740, 225, "0a2438", 18)
    sep = mix(135, 56, merge)
    for sgn in (-1, 1):
        cx = 465 + sgn * sep
        cy = 325
        dot(cx, cy, 58, gold if merge < 0.7 else "6c8290", a=0.3)
        g.ball(cx, cy, 52, mint)
        for k in range(8):
            ang = k * pi / 4
            # Hide inner seam dangling arrows when merged!
            if merge > 0.65 and ((sgn == -1 and cos(ang) > 0.5) or (sgn == 1 and cos(ang) < -0.5)):
                continue
            arr(cx + 52 * cos(ang), cy + 52 * sin(ang), cx + 74 * cos(ang), cy + 74 * sin(ang), gold, 2.5)
    if merge > 0.65:
        box(453, 276, 24, 98, red, 6, a=0.75)
    tag(465, 412, "无保护：颗粒粘连，活跃表面藏进接缝（自发过程）", red, 700, cue(3), 27)

    # Bottom panel: stabilized dispersion
    with layer(opacity=max(0.25, protect)):
        box(95, 468, 740, 235, "0a2438", 18)
        box(95, 468, 740, 235, mint, 18, 2, 0.7)
        for sgn in (-1, 1):
            cx = 465 + sgn * 155
            cy = 572
            dot(cx, cy, 74, mint, 3, 0.85)
            dot(cx, cy, 74, mint, a=0.14)
            g.ball(cx, cy, 48, blue)
            dot(cx, cy, 48, mint, 4)
        tag(465, 674, "惰性气氛或稳定介质包覆：阻断团聚，保住高比表面", mint, 700, z=27)

    box(885, 215, 625, 488, "0b283d", 20)
    tag(1198, 282, "为什么非护住不可？", gold, 560, z=41)
    tag(1198, 382, "表面能越高 → 越倾向缩小总表面", ice, 560, cue(2), 34)
    tag(1198, 468, "团聚使表面能降低（ΔG < 0）", red, 560, cue(4), 36)
    line(945, 528, 1450, 528, gray, 1.5, 0.5)
    tag(1198, 588, "防晒乳液与催化剂都要防抱团", mint, 560, cue(6), 33)
    tag(1198, 646, "一旦聚成大块，表层优势随之消失", gray, 560, cue(6), 29)


def s14():
    tag(800, 166, "(1) 小尺寸效应：周期性边界破坏，光电磁热齐变", mint, 1220, z=39)
    box(95, 218, 665, 485, "0a2538", 18)
    box(95, 218, 665, 485, blue, 18, 2, 0.65)
    tag(428, 268, "尺寸 ≤ 光波波长 / 电子德布罗意波长", blue, 610, fast_cue(2), 31)
    wave_pts = [(140 + k * 4.5, 425 + 34 * sin(k * 0.28 - g.T * 3)) for k in range(62)]
    path(wave_pts, gold, 4)
    g.ball(495, 425, 44, mint)
    for k in range(7):
        ang = -pi * 0.75 + k * pi * 0.25
        arr(495 + 54 * cos(ang), 425 + 54 * sin(ang), 495 + 115 * cos(ang), 425 + 115 * sin(ang), mint, 3)
    tag(428, 585, "晶体周期性边界条件破坏 · 表层密度减小", ice, 610, fast_cue(3), 29)
    tag(428, 645, "可见光改为散射；纳米铁抗断裂应力高 12 倍", SOFT_ICE, 610, fast_cue(4), 27)

    # Fixed melting-point bars drawn at FULL exact scale immediately when spoken (fixes B-4!)
    with layer(opacity=max(0.25, fast_cue(5))):
        box(810, 218, 695, 485, "0b283d", 18)
        box(810, 218, 695, 485, gold, 18, 2.5, 0.8)
        tag(1158, 268, "银的熔点对比（课本第 498 页实测）", gold, 635, z=36)
        line(915, 565, 1415, 565, gray, 2, 0.65)
        tag(872, 565, "0 K", SOFT_ICE, 75, z=24)
        cols = [
            (1025, "块状银", 1234, HOT, fast_cue(6)),
            (1315, "纳米银", 373, mint, fast_cue(7)),
        ]
        for cx, name, tk, q, a in cols:
            with layer(opacity=max(0.18, a)):
                box(cx - 42, 330, 84, 236, "071c2c", 12)
                box(cx - 42, 330, 84, 236, ice, 12, 2, 0.5)
                h = 220.0 * (tk / 1400.0)
                box(cx - 30, 565 - h, 60, h, q, 8)
                tag(cx, 608, name, ice, 200, z=33)
                tag(cx, 658, f"{tk} K", q, 220, z=42)
        with layer(opacity=fast_cue(7)):
            arr(1110, 448, 1230, 448, gold, 4)
            tag(1170, 404, "−861 K", gold, 160, z=33)


def s15():
    split = during(5, 6)
    tag(800, 164, "(3) 量子尺寸效应：有限原子数 N 让能带裂成离散台阶", mint, 1260, z=38)
    box(95, 215, 735, 490, "0a2538", 18)
    box(95, 215, 735, 490, mint, 18, 2.2, 0.7)
    tag(265, 262, "宏观金属 (N → ∞)", SOFT_ICE, 300, z=30)
    tag(620, 262, "纳米微粒 (N 有限)", mint, 300, z=30)
    box(165, 310, 200, 240, blue, 8, a=0.55)
    for k in range(17):
        line(170, 318 + k * 13.5, 360, 318 + k * 13.5, ice, 1.4, 0.45)
    line(150, 430, 380, 430, gold, 3.5)
    tag(265, 588, "δ_Kubo → 0（准连续）", SOFT_ICE, 310, z=27)

    gap = mix(14, 44, split)
    for k in range(-2, 3):
        yy = 430 + k * gap
        line(500, yy, 705, yy, mint if k <= 0 else ice, 5)
    bracket(722, 430 - gap, 722, 430, gold, 3, 8)
    tag(772, 430 - gap / 2, "δ_Kubo", gold, 105, z=26)
    tag(620, 588, "能隙变宽 · 离散不连续", mint, 340, fast_cue(6), 28)
    tag(462, 656, "式 (14.39)  δ_Kubo = 4Eᵢ / (3N)  （能级间距，区别于壳厚 δ）", gold, 700, fast_cue(3), 29)

    box(875, 215, 635, 490, "0b283d", 18)
    box(875, 215, 635, 490, gold, 18, 2.2, 0.75)
    tag(1192, 270, "Eᵢ：费米势能　·　N：粒子原子数", ice, 580, fast_cue(4), 33)
    with layer(opacity=max(0.2, fast_cue(7))):
        box(915, 330, 555, 145, "102e44", 14)
        dot(985, 402, 36, "d9e4ea")
        arr(1045, 402, 1115, 402, gold, 3.5)
        dot(1175, 402, 36, "14191f")
        dot(1175, 402, 36, gold, 2)
        tag(1345, 382, "银白铂 → 黑色“铂黑”", gold, 240, z=29)
        tag(1345, 426, "吸收向短波移动", SOFT_ICE, 240, z=26)
    with layer(opacity=max(0.2, fast_cue(8))):
        box(915, 505, 555, 155, "102e44", 14)
        tag(1192, 555, "普通银：良导体", ice, 510, z=32)
        tag(1192, 615, "粒径 < 20 nm 纳米银：变为绝缘体", red, 510, z=34)


def s16():
    tag(430, 168, "(4) 宏观量子隧道效应 (MQTE)", mint, 700, z=38)
    box(95, 215, 670, 490, "0a2538", 18)
    box(95, 215, 670, 490, blue, 18, 2, 0.7)
    pts = []
    for k in range(81):
        u = -1.5 + 3.0 * k / 80
        v = (u * u - 1.0) ** 2
        pts.append((430 + u * 175, 535 - v * 175))
    path(pts, blue, 5)
    pulse = 0.5 + 0.5 * sin(g.T * 2.6)
    dot(255, 515, 16, gold)
    dash(275, 475, 585, 475, gold, 4, 0.9)
    arr(350, 475, 520, 475, gold, 4)
    dot(605, 515, 16, mint, a=0.35 + 0.65 * pulse)
    tag(430, 275, "微粒磁化强度 / 磁通量 / 电荷", ice, 600, fast_cue(2), z=32)
    tag(430, 605, "低温下穿越宏观势垒", gold, 580, fast_cue(2), z=34)
    tag(430, 658, "例：金属镍超细微粒低温保持超顺磁性", SOFT_ICE, 610, fast_cue(3), z=28)

    with layer(opacity=max(0.25, fast_cue(4))):
        tag(1165, 168, "四大基本特征的共同根源", gold, 660, z=38)
        items = [
            (825, 220, "1 小尺寸效应", "周期边界破坏 · 熔点骤降", blue),
            (1175, 220, "2 表面效应", "比表面与悬空键激增", mint),
            (825, 395, "3 量子尺寸效应", "δ_Kubo = 4Eᵢ/(3N) 能级离散", gold),
            (1175, 395, "4 宏观量子隧穿", "磁化强度/磁通量穿势垒", GRAPE),
        ]
        for x, y, h1, h2, q in items:
            box(x, y, 330, 150, "0b283d", 16)
            box(x, y, 330, 150, q, 16, 2.5, 0.85)
            tag(x + 165, y + 52, h1, q, 300, z=31)
            tag(x + 165, y + 106, h2, ice, 305, z=26)
        box(825, 575, 680, 130, "10334a", 18)
        box(825, 575, 680, 130, mint, 18, 2.5)
        tag(1165, 640, "1 ~ 100 nm：原子数 N 有限，表面原子占大头", ice, 640, fast_cue(6), 35)


def s17():
    tag(435, 166, "制备关键：控粒径 · 窄分布 · 防团聚", mint, 720, z=37)
    box(95, 215, 680, 490, "0a2538", 18)
    box(95, 215, 680, 490, mint, 18, 2, 0.65)
    tag(435, 265, "表 14.13　纳米材料制备方法分类", gold, 620, cue(3), 33)
    # Top-down vs Bottom-up converging to uniform nanoparticles
    box(135, 320, 250, 115, "11354d", 14)
    tag(260, 358, "物理法（由大到小）", blue, 230, z=27)
    tag(260, 398, "球磨 · 蒸发 · 溅射", gray, 230, z=24)
    box(485, 320, 250, 115, "11354d", 14)
    tag(610, 358, "化学法（由小到大）", mint, 230, z=27)
    tag(610, 398, "沉淀 · 水热 · 溶胶凝胶", gray, 230, z=24)
    arr(260, 445, 385, 520, blue, 3.5)
    arr(610, 445, 485, 520, mint, 3.5)
    for k in range(5):
        g.ball(315 + k * 60, 565, 20, gold)
    tag(435, 648, "综合法（辐射化学、超声沉淀、激光化学等）", ice, 620, cue(3), 27)

    # Right: Biomimetic self-assembly (Textbook p. 502)
    with layer(opacity=max(0.25, cue(4))):
        tag(1170, 166, "仿生自组装：弱相互作用协同", gold, 660, z=37)
        box(825, 215, 685, 490, "0b283d", 18)
        box(825, 215, 685, 490, gold, 18, 2.2, 0.75)
        tag(1168, 272, "范德华力 · 氢键 · π–π 作用 · 疏水作用", mint, 635, cue(5), 30)
        # Double helix & bilayer schematic
        pts1 = [(900 + k * 8, 395 + 32 * sin(k * 0.28 + g.T * 1.5)) for k in range(36)]
        pts2 = [(900 + k * 8, 395 - 32 * sin(k * 0.28 + g.T * 1.5)) for k in range(36)]
        path(pts1, mint, 4)
        path(pts2, gold, 4)
        for k in range(0, 36, 4):
            line(pts1[k][0], pts1[k][1], pts2[k][0], pts2[k][1], ice, 2, 0.6)
        # Bilayer icons on right
        for k in range(7):
            bx = 1255 + k * 32
            dot(bx, 365, 9, blue)
            line(bx, 374, bx, 393, gold, 2.5)
            dot(bx, 425, 9, blue)
            line(bx, 416, bx, 397, gold, 2.5)
        tag(1168, 520, "天然纳米标尺（课本第 502 页）：", ice, 620, cue(6), 30)
        tag(1168, 578, "DNA 直径 ≈ 2 nm　·　血红蛋白 6.8 nm", gold, 625, cue(6), 31)
        tag(1168, 634, "生物膜厚度 6 ~ 10 nm", mint, 620, cue(6), 31)


def s18():
    tag(800, 164, "模板合成技术：把成核生长关进“纳米笼”", mint, 1180, z=39)
    box(95, 218, 665, 485, "0a2538", 18)
    box(95, 218, 665, 485, blue, 18, 2.2, 0.75)
    tag(428, 268, "硬模板：静止孔道限定形状", blue, 600, fast_cue(3), 35)
    box(175, 325, 505, 235, "435f73", 14)
    for k in range(4):
        px = 215 + k * 120
        box(px, 325, 58, 235, "081d2e", 8)
        box(px + 10, 355, 38, 185, gold, 8, a=0.82)
    tag(428, 605, "多孔氧化铝柱状孔 · 分子筛 · 碳纳米管", ice, 610, fast_cue(3), 29)
    tag(428, 654, "物质从开口进出，孔径直接决定线径", SOFT_ICE, 610, fast_cue(3), 27)

    with layer(opacity=max(0.25, fast_cue(4))):
        box(810, 218, 695, 485, "0b283d", 18)
        box(810, 218, 695, 485, mint, 18, 2.2, 0.8)
        tag(1158, 268, "软模板：W/O 反胶团（3 ~ 6 nm）", mint, 635, z=35)
        cx, cy = 1175, 442
        dot(cx, cy, 94, blue, a=0.35)
        dot(cx, cy, 94, mint, 3)
        for k in range(16):
            ang = k * pi / 8
            dot(cx + 98 * cos(ang), cy + 98 * sin(ang), 8, mint)
            line(cx + 106 * cos(ang), cy + 106 * sin(ang), cx + 132 * cos(ang), cy + 132 * sin(ang), gold, 3)
        tag(cx, cy - 36, "Ca(OH)₂ 水核", ice, 168, z=25)
        if fast_cue(5) > 0.05:
            arr(905, 442, cx - 104, 442, gold, 3.5)
            tag(922, 402, "CO₂(g)", gold, 130, z=27)
        if fast_cue(6) > 0.05:
            # Pill-shaped white precipitate badge fully encloses CaCO₃ even at 390 px (fixes A-10)
            box(cx - 56, cy + 4, 112, 42, "fff6dc", 18)
            box(cx - 56, cy + 4, 112, 42, gold, 18, 2)
            tag(cx, cy + 25, "CaCO₃", navy, 98, z=24)
        tag(1158, 605, "动态平衡纳米腔：水核内限域生成 CaCO₃", gold, 645, fast_cue(6), 29)
        tag(1158, 654, "正胶团 O/W 直径常在 5 ~ 100 nm", SOFT_ICE, 635, fast_cue(4), 27)


def s19():
    tag(800, 160, "纳米材料的六类应用与球壳估算边界", mint, 1180, z=38)
    apps = [
        ("1 光学材料", "1.3 nm 硅粒发橙红光 · 防紫外", gold, cue(3)),
        ("2 催化材料", "沸石纳米 CeO₂-Cu 净化尾气", mint, cue(2)),
        ("3 储氢材料", "LaNi₅ / FeTi 包覆 V, Pd", blue, cue(2)),
        ("4 电功能材料", "自组装复合膜 · Au-尼龙导电膜", ice, cue(3)),
        ("5 磁功能材料", "纳米 Fe₃O₄ 靶向控释与磁热疗", HOT, cue(4)),
        ("6 超微电极", "Nafion 修饰单细胞测多巴胺", GRAPE, cue(5)),
    ]
    for idx, (title, desc, q, a) in enumerate(apps):
        col_i = idx % 3
        row_i = idx // 3
        x = 95 + col_i * 485
        y = 205 + row_i * 165
        with layer(opacity=max(0.3, a)):
            box(x, y, 455, 142, "0a263a", 16)
            box(x, y, 455, 142, q, 16, 2.4, 0.85)
            tag(x + 228, y + 48, title, q, 415, z=32)
            tag(x + 228, y + 100, desc, ice, 420, z=25)

    # Prominent validity conditions banner (z >= 41 on mobile!)
    with layer(opacity=max(0.25, cue(6))):
        box(95, 552, 1415, 162, "0e3148", 18)
        box(95, 552, 1415, 162, gold, 18, 3)
        tag(802, 598, "球壳式估算表面原子的两项前提", gold, 1340, z=41)
        tag(802, 664, "① 壳内外原子数密度近似相同　　② 颗粒分散、未团聚封死外表面", ice, 1350, cue(7), 36)


def s20():
    two_spheres_stage(answered=True, show_question=True)


def s21():
    tag(800, 166, "全书收束：先画边界和尺度，再看哪一项变主角", gold, 1320, z=40)
    panels = [
        (105, "宏观热力学", "气缸 · 溶液 · 相图", "N 极大，表面项常可略", blue, fast_cue(2)),
        (585, "介观系统 1 ~ 100 nm", "纳米粒子 · 胶体界面", "有限 N 与高比表面当主角", mint, fast_cue(3)),
        (1065, "微观量子世界", "原子 · 分子 · 离散能级", "波函数与量子化主导", gold, fast_cue(2)),
    ]
    for x, title, mid, bot, q, a in panels:
        with layer(opacity=max(0.3, a)):
            box(x, 222, 430, 315, "0b283d", 20)
            box(x, 222, 430, 315, q, 20, 3, 0.88)
            tag(x + 215, 282, title, q, 390, z=34)
            line(x + 45, 330, x + 385, 330, gray, 1.5, 0.45)
            tag(x + 215, 395, mid, ice, 390, z=32)
            tag(x + 215, 472, bot, SOFT_ICE, 390, z=28)
    # Converging arrows [宏观] -> [介观] <- [微观] matching spoken narrative (fixes C-3)
    arr(540, 380, 578, 380, mint, 4)
    arr(1058, 380, 1020, 380, gold, 4)
    tag(800, 602, "《物理化学》第六版十四章收尾 · 边界清晰，尺度对号", ice, 1280, fast_cue(6), 37)
    closing_note()


def cover_surface():
    """Render 1920x1080 cover using section label when EP ID is pending."""
    OUT.mkdir(exist_ok=True, parents=True)
    surface = cairo.ImageSurface(cairo.FORMAT_RGB24, g.W, g.H)
    g.c = c = cairo.Context(surface)
    c.scale(g.W / 1600, g.H / 900)
    c.set_line_cap(1)
    c.set_line_join(1)
    g.T = 2.0
    g.u = 0.6
    g.i = 1
    g.playing = [[0.2, 2.0, ""]] * 8
    g.ink, g.sub, g.accent = ice, gray, mint
    box(0, 0, 1600, 900, grad(0, 0, 1600, 810, *g.palette["cover"]))
    for x in range(0, 1601, 50):
        line(x, 0, x, 900, ice, 1, 0.044)
    for y in range(0, 901, 50):
        line(0, y, 1600, y, ice, 1, 0.044)
    glow(1185, 470, 590, "187086", 0.52)
    txt(98, 109, STYLE["series"], 42, mint, -1, 1)
    line(481, 88, 481, 130, gray, 2)
    txt(526, 110, f"胶体与界面　*{PLAN['section']} 纳米粒子", 36, ice, -1)
    txt(1502, 109, header_label(), 35, gray, 1, 1)
    line(98, 178, 1500, 178, gray, 2, 0.46)
    one, two, question = PLAN["cover"]
    txt(92, 328, one, 110, ice, -1, 1, maxw=764, serif=True)
    txt(92, 505, two, 117, gold, -1, 1, maxw=768, serif=True)
    line(100, 615, 834, 615, gray, 2, 0.52)
    txt(98, 713, question, 41, ice, -1, 1, maxw=745)
    nano_ball(1065, 438, 148, 30, "2.97%", mint, ask=False, rim_px=10)
    nano_ball(1395, 444, 75, 15, "? %", gold, ask=True, rim_px=10)
    tag(1235, 224, "壳厚 δ = 0.30 nm", mint, 480, z=38)
    surface.write_to_png(str(OUT / "cover.png"))
    return surface


FN = [
    s01, s02, s03, s04, s05, s06, s07,
    s08, s09, s10, s11, s12, s13, s14,
    s15, s16, s17, s18, s19, s20, s21,
]


def frame(row, t, burn=True):
    idx = int(row["id"])
    is_paper = idx == 3

    def draw():
        patch_header(row.get("position", idx), paper=is_paper)
        FN[idx - 1]()

    return g.compose(row, t, TITLES[idx - 1], draw, paper=is_paper, burn=burn)


if __name__ == "__main__":
    g.main(TITLES, frame)

"""第 148 集（*§14.12 流变学简介）· 原创动画（傅献彩《物理化学》第六版下册第 491–496 页）。

请从本集目录 `episodes/ep148-fx6-s14.12` 运行。每镜仅使用镜内局部时间，不依赖上一镜状态。
"""

from math import atan2, cos, pi, sin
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
AMBER = "e89b2d"
PEARL = "58e2cf"


def fast_cue(which=1):
    """Ensure fixed readings and callouts reach full opacity on the very first frame spoken."""
    return cue(which, seconds=0.14, advance=0.16)


def patch_header():
    if not getattr(g, "voiced_cut", False):
        txt(1215, 65, "无声校读版", 23, g.sub, 1, 1)


def ribbon(ps, q, w=4.0, a=1.0):
    poly(ps, q, w, a)


def arrow_r(x0, y0, x1, y1, q=gold, w=4.0, head=13, a=1.0):
    """Horizontal or arbitrary directed arrow."""
    line(x0, y0, x1, y1, q, w, a)
    ang = atan2(y1 - y0, x1 - x0)
    p1 = (x1 - head * cos(ang - 0.48), y1 - head * sin(ang - 0.48))
    p2 = (x1 - head * cos(ang + 0.48), y1 - head * sin(ang + 0.48))
    poly([(x1, y1), p1, p2], q, a=a)


def shear_cell(cx, cy, title, sub_txt, fluid_q, slow_txt, fast_txt, fast_q, ask=False, shift=0.0, fast_appear=1.0):
    """Parallel-plate shear cell with bottom fixed plate, fluid layer, sliding top plate, and force meter."""
    with layer(cx, cy):
        box(-195, -188, 390, 386, "0b283d", 20)
        box(-195, -188, 390, 386, fluid_q, 20, 2.4, 0.72)
        tag(0, -148, title, fluid_q, 340, z=34)
        tag(0, -108, sub_txt, SOFT_ICE, 340, z=24)

        # Fluid shear parallelogram between y=-22 (top) and y=+46 (bottom)
        dx = 26.0 * shift
        poly([(-135 + dx, -22), (105 + dx, -22), (105, 46), (-135, 46)], fluid_q, a=0.44)
        for k in range(1, 4):
            fr = k / 4.0
            yk = 46 - 68 * fr
            arrow_r(-110, yk, -110 + (34 + 54 * shift) * fr, yk, ice, 2.4, 8, 0.75)

        # Fixed bottom plate + hatch
        box(-152, 46, 284, 16, "3c5a6e", 4)
        for hx in range(-140, 125, 22):
            line(hx, 62, hx - 10, 74, gray, 2, 0.6)
        # Sliding top plate + pull cable to force gauge badge
        box(-142 + dx, -38, 256, 16, "c5deea", 4)
        arrow_r(-35 + dx, -56, 62 + dx, -56, gold, 3.6, 11)
        speed_label = "v: 2.0 → 8.0 mm/s" if fast_appear > 0.4 else "慢推 v₁ = 2.0 mm/s"
        tag(12 + dx, -78, speed_label, gold if fast_appear > 0.4 else SOFT_ICE, 240, z=23)

        # Two comparable readings stacked cleanly below plate
        tag(-98, 108, "慢推 2 mm/s", SOFT_ICE, 160, z=24)
        box(-10, 86, 175, 44, "082133", 10)
        box(-10, 86, 175, 44, SOFT_ICE, 10, 1.8, 0.55)
        tag(78, 108, slow_txt, ice, 155, z=28)

        with layer(opacity=fast_appear):
            tag(-98, 160, "快推 8 mm/s", gold, 160, z=25)
            display(78, 158, fast_txt, w=178, h=54, dark=not ask)
            if not ask:
                box(-11, 131, 178, 54, fast_q, 12, 2.4, 0.85)


def two_cells_stage(answered=False, show_right_panel=True, stage_fast=False):
    sh = during(3, 5) if stage_fast else (0.25 + 0.75 * during(2, 4) if not answered else 1.0)
    f_honey = fast_cue(3) if stage_fast else 1.0
    f_lotion = fast_cue(4) if stage_fast else 1.0
    shear_cell(
        278, 392, "无晶蜂蜜", "牛顿流体模型", AMBER,
        "0.20 N", "0.80 N", gold, ask=False, shift=sh, fast_appear=f_honey,
    )
    shear_cell(
        704, 392, "防晒乳液", "胶体分散体系", PEARL,
        "0.20 N", "0.40 N" if answered else "? N", PEARL if answered else gold,
        ask=not answered, shift=sh, fast_appear=f_lotion,
    )
    box(84, 626, 816, 74, "09293f", 14)
    box(84, 626, 816, 74, mint, 14, 2, 0.62)
    tag(492, 663, "25 ℃ 恒温教学算例 · h = 0.50 mm · A = 100 cm²", ice, 780, z=33)

    if show_right_panel:
        op_speed = fast_cue(3) if stage_fast else 1.0
        tag(1245, 238, "板速提高 4 倍", ice, 520, op_speed, z=42)
        tag(1245, 326, "2.0 → 8.0 mm/s", mint, 520, op_speed, z=36)
        if not answered:
            tag(1245, 446, "蜂蜜：0.20 → 0.80 N（4×）", AMBER, 540, fast_cue(4), 35)
            tag(1245, 548, "防晒乳也翻四倍吗？", gold, 550, fast_cue(5), 46)
        else:
            tag(1245, 428, "蜂蜜：0.80 N（5.00 Pa·s）", AMBER, 550, fast_cue(3), 36)
            tag(1245, 514, "防晒乳：0.40 N（2.50 Pa·s）", PEARL, 560, fast_cue(5), 38)
            tag(1245, 608, "切稀减半 · 层流无滑移适用", ice, 560, fast_cue(6), 32)


def s01():
    two_cells_stage(answered=False, show_right_panel=True, stage_fast=True)


def s02():
    two_cells_stage(answered=False, show_right_panel=False)
    box(960, 166, 555, 64, "10364e", 14)
    tag(1238, 198, "锁住 25 ℃ 恒温 · 界面无滑移", mint, 520, z=31)
    cards = [
        ("猜法一：同样翻四倍", "0.80 N", AMBER, 324, fast_cue(3)),
        ("猜法二：越推越顺滑", "< 0.80 N ?", PEARL, 492, fast_cue(4)),
    ]
    for title, val, q, y, a in cards:
        with layer(opacity=max(0.28, a)):
            box(965, y - 58, 545, 118, "0c2c42", 18)
            box(965, y - 58, 545, 118, q, 18, 3, 0.85)
            tag(1140, y, title, ice, 300, z=31)
            tag(1405, y, val, q, 175, z=40)
    tag(1238, 648, "先猜一猜，再放大半毫米夹层", gold, 540, fast_cue(4), 36)


def s03():
    # Paper landmark card + Hooke solid <-> Rheology <-> Newton fluid bridge
    with layer(385, 420):
        box(-275, -235, 550, 470, "fffcf2", 20)
        box(-275, -235, 550, 470, "c7b798", 20, 3)
        box(-275, -235, 550, 84, BRICK, 20)
        tag(0, -193, "物理化学（第六版）下册", "fffcf2", 490, z=33)
        tag(0, -98, "*§14.12　流变学简介", COBALT, 490, z=42)
        tag(0, -30, "第十四章 · 第 491–496 页", TEAL, 490, z=31)
        for k in range(5):
            y = 36 + k * 34
            w = 410 if k < 4 else 270
            line(-205, y, -205 + w, y, "cfc4ae", 7)
    tag(1145, 210, "外力作用下的流动与形变", BRICK, 660, z=41)
    zones = [
        (755, 965, "Hooke 固体", "纯弹性形变", PLUM, 1.0),
        (975, 1295, "流变学（胶体与大分子）", "泥浆 · 油漆 · 血液 · 乳液", TEAL, fast_cue(3)),
        (1305, 1515, "Newton 流体", "恒黏度流动", COBALT, fast_cue(4)),
    ]
    for x0, x1, name, sub_t, q, a in zones:
        with layer(opacity=max(0.28, a)):
            box(x0, 295, x1 - x0, 155, q, 16, a=0.15)
            box(x0, 295, x1 - x0, 155, q, 16, 2.5)
            tag((x0 + x1) / 2, 345, name, q, x1 - x0 - 20, z=28)
            tag((x0 + x1) / 2, 405, sub_t, g.ink, x1 - x0 - 18, z=24)
    box(765, 510, 740, 155, "efe4cd", 16)
    tag(1135, 558, "既非理想胡克固体，又非简单牛顿流体", g.ink, 690, fast_cue(4), 32)
    tag(1135, 616, "取决于介质黏度、粒子浓度、大小形状与相互作用", g.sub, 700, fast_cue(5), 25)


def s04():
    # Redraw textbook Fig. 14.30: Viscous laminar shear between two parallel planes
    tag(800, 166, "课本图 14.30：两平面间的黏性流动与切变", mint, 1080, z=39)
    box(105, 224, 760, 476, "0b283d", 20)
    box(105, 224, 760, 476, blue, 20, 2.2, 0.7)

    x_left = 245
    y_bot, y_top = 590, 310
    # Top moving plate & bottom fixed plate
    slide = 40 * during(1, 4)
    box(205 + slide, y_top - 22, 540, 22, "d5ebf5", 5)
    arrow_r(410 + slide, y_top - 48, 565 + slide, y_top - 48, gold, 4.5, 13)
    tag(320 + slide, y_top - 50, "顶板匀速 v", gold, 180, z=29)

    box(195, y_bot, 585, 20, "3d5d73", 4)
    for hx in range(210, 770, 26):
        line(hx, y_bot + 20, hx - 14, y_bot + 38, gray, 2.2, 0.65)
    tag(660, y_bot + 54, "底板静止 (v = 0)", SOFT_ICE, 240, z=26)

    # Coordinate axes y (up) and x (right) + linear velocity profile arrows
    arrow_r(x_left, y_bot, x_left, y_top - 8, ice, 3.0, 11)
    tag(x_left - 42, (y_bot + y_top) / 2, "厚度 y", ice, 90, z=26)
    arrow_r(x_left, y_bot, 760, y_bot, ice, 2.6, 10)
    tag(795, y_bot, "x", ice, 40, z=28)

    line(x_left, y_bot, x_left + 390, y_top, mint, 3.2, 0.85)
    for k in range(1, 8):
        fr = k / 8.0
        yk = y_bot - (y_bot - y_top) * fr
        arrow_r(x_left, yk, x_left + 390 * fr, yk, PEARL, 3.4, 11)

    box(915, 245, 585, 435, "0c2c42", 20)
    box(915, 245, 585, 435, mint, 20, 2.4, 0.75)
    tag(1208, 305, "切变（shearing）", mint, 520, z=38)
    tag(1208, 385, "界面无滑移：薄层逐层错开", ice, 520, fast_cue(3), 31)
    tag(1208, 485, "切速率 D = dv / dy", gold, 520, fast_cue(5), 46)
    tag(1208, 568, "平行板均匀切变：D = v / h", SOFT_ICE, 520, fast_cue(5), 31)
    tag(1208, 632, "单位：(m·s⁻¹) / m = s⁻¹（每秒）", SOFT_ICE, 520, fast_cue(5), 26)


def s05():
    tag(800, 156, "代入板缝算切速率：提速与换薄垫片", mint, 1040, z=39)
    cards = [
        ("慢档基准（h = 0.50 mm）", "v₁ = 2.0 mm/s", "D₁ = 2.0 ÷ 0.50 = 4.0 s⁻¹", ice, 262, 1.0),
        ("提速四倍（h = 0.50 mm）", "v₂ = 8.0 mm/s", "D₂ = 8.0 ÷ 0.50 = 16.0 s⁻¹（4×）", gold, 434, fast_cue(3)),
        ("换薄垫片对照（v = 2.0 mm/s）", "h' = 0.25 mm（减半）", "D' = 2.0 ÷ 0.25 = 8.0 s⁻¹（2×）", PEARL, 606, fast_cue(5)),
    ]
    for title, left_v, right_d, q, cy, a in cards:
        with layer(opacity=max(0.24, a)):
            box(115, cy - 61, 1370, 122, "0c2b40", 18)
            box(115, cy - 61, 1370, 122, q, 18, 2.5, 0.8)
            tag(345, cy - 18, title, SOFT_ICE, 420, z=27)
            tag(345, cy + 26, left_v, ice, 420, z=33)
            arrow_r(600, cy + 6, 705, cy + 6, q, 4, 12)
            tag(1095, cy + 6, right_d, q, 720, z=37)


def s06():
    tag(800, 166, "从整板拉力到单位面积切力：牛顿黏度公式", mint, 1080, z=39)
    box(105, 235, 655, 200, "0c2a40", 18)
    box(105, 235, 655, 200, blue, 18, 2.2, 0.75)
    tag(432, 286, "课本式 (14.34)：整板切力 F", blue, 590, z=31)
    tag(432, 366, "F = η · A · (dv / dy)", ice, 590, fast_cue(2), 42)

    with layer(opacity=max(0.25, fast_cue(3))):
        box(105, 462, 655, 230, "0c2a40", 18)
        box(105, 462, 655, 230, mint, 18, 2.2, 0.75)
        tag(432, 508, "除以受剪面积 A = 100 cm² = 0.010 m²", mint, 600, z=28)
        tag(255, 588, "τ =", ice, 95, z=38)
        tag(355, 560, "F", gold, 80, z=34)
        line(315, 588, 395, 588, SOFT_ICE, 3)
        tag(355, 620, "A", gold, 80, z=34)
        tag(545, 588, "=  η · D", gold, 300, z=42)
        tag(432, 662, "切力 τ 单位：N·m⁻² = Pa（帕）", SOFT_ICE, 580, z=27)

    with layer(opacity=max(0.25, fast_cue(4))):
        box(820, 235, 675, 457, "0d2f47", 22)
        box(820, 235, 675, 457, gold, 22, 3.4, 0.9)
        tag(1158, 304, "Newton 黏度公式 · 式 (14.35)", mint, 610, z=36)
        tag(1158, 416, "τ = η · D", gold, 610, z=60)
        line(895, 492, 1420, 492, gray, 2, 0.5)
        tag(1158, 554, "黏度 η = τ / D（单位 Pa·s）", ice, 610, z=35)
        tag(1158, 624, "牛顿流体：定温下 η 为常数，不随 τ、D 改变", SOFT_ICE, 620, z=27)


def s07():
    tag(800, 166, "无晶蜂蜜核算：拉力翻四倍，黏度纹丝不动", AMBER, 1080, z=39)
    rows = [
        ("慢档 D₁ = 4.0 s⁻¹", "F₁ = 0.20 N  →  τ₁ = 20.0 Pa", "20.0 ÷ 4.0 = 5.00 Pa·s", 295, 1.0),
        ("快档 D₂ = 16.0 s⁻¹（4×）", "F₂ = 0.80 N  →  τ₂ = 80.0 Pa（4×）", "80.0 ÷ 16.0 = 5.00 Pa·s", 465, fast_cue(3)),
    ]
    for label, mid_t, res_t, cy, a in rows:
        with layer(opacity=max(0.25, a)):
            box(100, cy - 68, 920, 136, "0c2a40", 18)
            box(100, cy - 68, 920, 136, AMBER, 18, 2.4, 0.8)
            tag(330, cy - 22, label, SOFT_ICE, 400, z=29)
            tag(330, cy + 28, mid_t, ice, 420, z=30)
            tag(775, cy + 4, res_t, gold, 430, z=35)

    # Full-height equal viscosity bars from first frame spoken
    box(1065, 227, 435, 340, "0c2a40", 18)
    box(1065, 227, 435, 340, mint, 18, 2.2, 0.7)
    tag(1282, 268, "两档黏度比对（25 ℃）", mint, 390, z=30)
    for bx, lab, op in [(1190, "慢档", 1.0), (1375, "快档", fast_cue(4))]:
        with layer(opacity=max(0.3, op)):
            box(bx - 42, 330, 84, 155, AMBER, 10, a=0.88)
            tag(bx, 306, "5.00", gold, 120, z=28)
            tag(bx, 514, lab, ice, 120, z=27)
    line(1115, 485, 1450, 485, SOFT_ICE, 2.5)

    box(100, 608, 1400, 84, "2c1b24", 14)
    box(100, 608, 1400, 84, red, 14, 2.2, 0.82)
    tag(800, 650, "适用边界：定温层流无滑移；若流速过高进入湍流漩涡，或剪切升温，不再服从式 (14.35)", ice, 1340, fast_cue(5), 28)


def s08():
    tag(800, 166, "揭晓防晒乳液：提速四倍，拉力只翻两倍！", PEARL, 1080, z=39)
    revealed = fast_cue(3) > 0.45
    shear_cell(
        335, 432, "防晒乳液模型读数", "幂律模型 · h = 0.50 mm", PEARL,
        "0.20 N", "0.40 N" if revealed else "? N", PEARL if revealed else gold,
        ask=not revealed, shift=1.0,
    )
    box(615, 238, 885, 436, "0c2b40", 20)
    box(615, 238, 885, 436, PEARL, 20, 2.5, 0.82)
    tag(1058, 292, "表观黏度 η_a = τ / D（随切速率改变）", mint, 810, z=34)

    bars = [
        ("慢档 D₁ = 4.0 s⁻¹", "τ₁ = 20.0 Pa（0.20 N）", 5.00, AMBER, 388, 1.0),
        ("快档 D₂ = 16.0 s⁻¹", "τ₂ = 40.0 Pa（0.40 N）", 2.50, PEARL, 502, fast_cue(4)),
    ]
    for d_txt, t_txt, eta_v, q, y, op in bars:
        with layer(opacity=max(0.28, op)):
            tag(795, y - 16, d_txt, ice, 310, z=28)
            tag(795, y + 20, t_txt, SOFT_ICE, 310, z=24)
            w_bar = int(340 * (eta_v / 5.0))
            box(980, y - 22, w_bar, 44, q, 10, a=0.9)
            tag(980 + w_bar + 92, y, f"{eta_v:.2f} Pa·s", q, 165, z=31)

    tag(1058, 614, "表观黏度拦腰减半（5.00 → 2.50 Pa·s）· 推抹突然顺滑", gold, 820, fast_cue(5), 34)


def s09():
    tag(800, 162, "读图先认坐标轴：课本以 D 为纵轴、τ 为横轴", mint, 1080, z=39)
    gx, gy, gw, gh = 175, 624, 545, 350
    arrow_r(gx, gy, gx + gw + 25, gy, ice, 3.4, 12)
    arrow_r(gx, gy, gx, gy - gh - 18, ice, 3.4, 12)
    tag(gx + gw / 2, gy + 52, "横轴：切力 τ / Pa", gold, 360, z=31)
    tag(gx + 108, gy - gh - 34, "纵轴：切速率 D / s⁻¹", mint, 310, z=29)

    # Show two state chords with labels shifted strictly right of both dots (+162 px)
    p_slow = (gx + 250, gy - 115)
    p_fast = (gx + 315, gy - 295)
    line(gx, gy, p_slow[0], p_slow[1], AMBER, 3.6, 0.85)
    point(p_slow[0], p_slow[1], AMBER, 10)
    tag(p_slow[0] + 162, p_slow[1] + 6, "连线较平：cot θ 大（稠）", AMBER, 265, z=25)

    with layer(opacity=max(0.25, fast_cue(4))):
        line(gx, gy, p_fast[0], p_fast[1], PEARL, 4.2)
        point(p_fast[0], p_fast[1], PEARL, 11)
        dash(p_fast[0], gy, p_fast[0], p_fast[1], PEARL, 2.2, 0.65)
        dash(gx, p_fast[1], p_fast[0], p_fast[1], PEARL, 2.2, 0.65)
        tag(p_fast[0] + 164, p_fast[1], "连线扬起：cot θ 小（稀）", PEARL, 265, z=26)

    # Angle θ arc near origin
    ang_end = -atan2(295, 315)
    arc_pts = [(gx + 72 * cos(ang_end * k / 16.0), gy + 72 * sin(ang_end * k / 16.0)) for k in range(17)]
    ribbon(arc_pts, gold, 3.0, 0.9)
    tag(gx + 100, gy - 26, "θ", gold, 50, z=30)

    box(895, 240, 605, 425, "0c2c42", 20)
    box(895, 240, 605, 425, gold, 20, 2.6, 0.82)
    tag(1198, 305, "课本第 493 页几何关系", mint, 540, z=34)
    tag(1198, 404, "η_a = τ / D = cot θ", gold, 540, fast_cue(3), 48)
    line(960, 472, 1435, 472, gray, 2, 0.5)
    tag(1198, 534, "横坐标 τ 除以纵坐标 D = 夹角 θ 的余切", ice, 550, fast_cue(3), 29)
    tag(1198, 604, "原点连线越往纵轴 D 扬起，表观黏度越小", PEARL, 550, fast_cue(5), 30)


def s10():
    # Core Figure: Textbook Fig. 14.31 Four flow types (D vertical 0..20, τ horizontal 0..130, zero crowding!)
    tag(800, 158, "核心图（课本图 14.31）：四种流型的流变曲线", mint, 1120, z=38)
    xy = graph(
        150, 642, 655, 385,
        [(0, "0"), (20, "20"), (40, "40"), (80, "80"), (130, "130")],
        [(0, "0"), (4, "4"), (10, "10"), (16, "16"), (20, "20")],
        "切力 τ / Pa", "切速率 D / s⁻¹", 0, 130, 0, 20,
    )

    # Curve c: Pseudoplastic (τ = 10 * sqrt(D), ends at (44.7, 20))
    pts_c = [xy(10.0 * ((d / 2.0) ** 0.5), d / 2.0) for d in range(0, 41)]
    ribbon(pts_c, PEARL, 4.5)
    tag(*xy(25, 18.8), "c 假塑性", PEARL, 135, z=25)

    # Curve a: Newton (τ = 5 D, ends at (100, 20))
    pts_a = [xy(5.0 * d, d) for d in range(0, 21)]
    ribbon(pts_a, AMBER, 4.2)
    tag(*xy(76, 18.8), "a 牛顿型", AMBER, 135, z=25)

    # Curve d: Dilatant (τ = 2.2 * D^1.45, bends downward toward τ, reaches τ=129 at D=16.6)
    pts_d = [xy(2.2 * ((d / 2.0) ** 1.45), d / 2.0) for d in range(0, 34)]
    ribbon(pts_d, red, 3.8)
    tag(*xy(113, 18.0), "d 胀性型", red, 135, z=25)

    # Curve b: Bingham plastic (τ = 75 + 4.5 D, cleanly separated in lower-right τ >= 75)
    pts_b = [xy(75.0 + 4.5 * (d / 2.0), d / 2.0) for d in range(0, 25)]
    ribbon(pts_b, blue, 3.8)
    point(*xy(75.0, 0.0), blue, 8)
    tag(*xy(68.0, 1.8), "τ_y", blue, 60, z=24)
    tag(*xy(114, 4.8), "b 塑性型", blue, 135, z=25)
    dot(*xy(20.0, 4.0), 8, ice, 2.4, 0.9)

    # Live sweep of honey (curve a) and sunscreen emulsion (curve c) from D=4 to D=16
    p = during(2, 5)
    d_now = 4.0 + 12.0 * p
    tau_a = 5.0 * d_now
    tau_c = 10.0 * (d_now ** 0.5)
    xa, ya = xy(tau_a, d_now)
    xc, yc = xy(tau_c, d_now)
    xo, yo = xy(0, 0)
    dash(xo, yo, xc, yc, PEARL, 2.8, 0.85)
    point(xa, ya, AMBER, 11)
    point(xc, yc, PEARL, 11)

    box(885, 224, 625, 446, "0b283d", 20)
    box(885, 224, 625, 446, mint, 20, 2.2, 0.72)
    tag(1198, 272, "同切速率 D 下的四种响应", mint, 560, z=32)
    tag(1198, 342, f"当前 D = {d_now:4.1f} s⁻¹", gold, 540, z=33)
    tag(1198, 412, f"a 蜂蜜：τ = {tau_a:4.1f} Pa · η = 5.00 Pa·s", AMBER, 570, z=29)
    tag(1198, 476, f"c 防晒乳：τ = {tau_c:4.1f} Pa · η_a = {tau_c/d_now:.2f} Pa·s", PEARL, 575, z=29)
    line(935, 526, 1460, 526, gray, 1.8, 0.45)
    tag(1198, 574, "b 塑性型：超塑变值 τ_y 才流动", blue, 560, z=27)
    tag(1198, 624, "d 胀性型：随 D 增大而变稠（切稠）", red, 560, z=27)


def s11():
    tag(800, 166, "（1）塑性流体（Bingham 流体）：跨过塑变值才流动", blue, 1100, z=38)
    # Left: Toothpaste standing still vs flowing above yield value
    box(95, 232, 650, 446, "0b283d", 20)
    box(95, 232, 650, 446, blue, 20, 2.2, 0.72)
    tag(420, 282, "牙膏、油漆、钻井泥浆的骨架门槛", ice, 580, z=31)

    # Top sub-box: static bead on brush
    box(135, 326, 570, 142, "082032", 14)
    box(175, 422, 200, 16, "5a7d95", 4)
    for bx in range(190, 365, 16):
        line(bx, 422, bx, 398, SOFT_ICE, 3)
    box(205, 364, 130, 34, PEARL, 16, a=0.88)
    tag(515, 376, "τ ≤ τ_y：聚集骨架完好", gold, 310, z=27)
    tag(515, 418, "站立不塌（D = 0）", SOFT_ICE, 310, z=25)

    # Bottom sub-box: squeezed flow
    with layer(opacity=max(0.28, fast_cue(4))):
        box(135, 496, 570, 148, "082032", 14)
        box(165, 548, 70, 44, "c5deea", 6)
        poly([(235, 558), (375, 558), (395, 570), (375, 582), (235, 582)], PEARL, a=0.9)
        arrow_r(255, 534, 370, 534, gold, 3.5, 10)
        tag(530, 548, "τ > τ_y：骨架拆散流动", PEARL, 310, z=27)
        tag(530, 592, "自由粒子增多，呈切稀作用", SOFT_ICE, 320, z=24)

    # Right: Formula 14.36 + curve b zoom
    box(805, 232, 695, 446, "0c2c42", 20)
    box(805, 232, 695, 446, gold, 20, 2.6, 0.85)
    tag(1152, 294, "课本式 (14.36) · 塑性流体方程", mint, 610, z=33)
    tag(1152, 396, "τ − τ_y = η_pl · D", gold, 610, fast_cue(5), 52)
    line(875, 466, 1430, 466, gray, 2, 0.5)
    tag(1152, 524, "τ_y：开始流动的临界切力，叫塑变值（屈服值）", ice, 620, z=28)
    tag(1152, 580, "η_pl：塑性黏度；部分塑性体超 τ_y 后亦呈非线性", SOFT_ICE, 620, z=25)
    tag(1152, 632, "注：表观黏度 η_a = τ/D = η_pl + τ_y/D 随 D 增大而下降", PEARL, 620, z=24)


def s12():
    tag(800, 166, "（2）假塑性流体：幂律指数让表观黏度减半", PEARL, 1080, z=39)
    box(100, 232, 665, 450, "0c2a40", 20)
    box(100, 232, 665, 450, PEARL, 20, 2.4, 0.82)
    tag(432, 288, "课本式 (14.37) · 假塑性指数公式", mint, 600, z=32)
    tag(432, 374, "τ = K · Dⁿ   (0 < n < 1)", gold, 600, fast_cue(2), 46)
    tag(432, 452, "η_a = τ / D = K · Dⁿ⁻¹", PEARL, 600, fast_cue(3), 40)
    line(165, 514, 700, 514, gray, 2, 0.5)
    tag(432, 566, "K：液体稠度量度（K 越大越稠）", ice, 590, z=28)
    tag(432, 622, "n < 1  ⇒  指数 n − 1 < 0，D 越大 η_a 越小", SOFT_ICE, 590, z=27)

    with layer(opacity=max(0.26, fast_cue(4))):
        box(820, 232, 680, 450, "0d2f47", 20)
        box(820, 232, 680, 450, gold, 20, 2.6, 0.86)
        tag(1160, 288, "代入防晒乳模型（K = 10.0 Pa·s⁰·⁵, n = 0.50）", gold, 635, z=29)
        tag(1160, 374, "D₂ / D₁ = 16.0 / 4.0 = 4", ice, 600, z=35)
        tag(1160, 456, "τ₂ / τ₁ = 4⁰·⁵ = 2  （20 → 40 Pa）", gold, 610, z=36)
        tag(1160, 538, "η_a2 / η_a1 = 4⁻⁰·⁵ = 1 / 2", PEARL, 610, z=40)
        tag(1160, 622, "5.00 → 2.50 Pa·s（切力只翻两倍，推抹顺滑）", SOFT_ICE, 620, z=27)


def s13():
    tag(800, 166, "切稀的微观根源：不对称长链顺流定向与拆散", mint, 1080, z=39)
    # Top box: At rest / random orientation + thick solvation shell
    box(105, 224, 1390, 212, "0b283d", 18)
    box(105, 224, 1390, 212, AMBER, 18, 2.2, 0.75)
    tag(305, 266, "静止或极低切速：杂乱横挡", AMBER, 360, z=30)
    rods_rest = [(205, 348, 0.55), (345, 336, -0.82), (485, 352, 1.05), (625, 338, -0.45)]
    for rx, ry, ang in rods_rest:
        with layer(rx, ry):
            c = g.c
            c.save()
            c.rotate(ang)
            ellipse(0, 0, 48, 24, blue, a=0.28)
            line(-36, 0, 36, 0, AMBER, 8)
            c.restore()
    tag(1115, 314, "长轴朝向各异 + 絮凝网架未拆", ice, 660, z=30)
    tag(1115, 370, "外裹溶剂化层鼓起 → 有效阻拦截面大、黏度高", SOFT_ICE, 660, z=26)

    # Bottom box: High shear rate alignment + deformed solvation layer
    with layer(opacity=max(0.28, fast_cue(3))):
        box(105, 466, 1390, 228, "0b283d", 18)
        box(105, 466, 1390, 228, PEARL, 18, 2.4, 0.85)
        tag(315, 508, "切速 D 增大：顺流线排齐", PEARL, 380, z=30)
        for ry in (564, 622):
            arrow_r(150, ry, 710, ry, SOFT_ICE, 2.0, 9, 0.45)
        for rx, ry in [(235, 564), (425, 564), (605, 564), (325, 622), (515, 622)]:
            ellipse(rx, ry, 54, 11, PEARL, a=0.26)
            line(rx - 40, ry, rx + 40, ry, PEARL, 7)
        tag(1115, 538, "长轴转向流动方向 · 絮凝团拆散 · 溶剂化层拉扁", ice, 670, z=29)
        tag(1115, 594, "完全定向后黏度不再降，高切速下重回直线", gold, 670, fast_cue(5), 29)
        tag(1115, 646, "课本实例：血液在低切速呈假塑性，高切速呈牛顿流体", SOFT_ICE, 670, fast_cue(5), 25)


def s14():
    tag(800, 166, "（3）胀性流体（Reynolds）：浓粉浆越猛搅越稠", red, 1080, z=39)
    box(100, 232, 650, 452, "0c2a40", 20)
    box(100, 232, 650, 452, red, 20, 2.4, 0.82)
    tag(425, 286, "课本式 (14.38) · 切稠（shear thickening）", red, 600, z=30)
    tag(425, 372, "τ = K · Dⁿ   (n > 1)", gold, 580, fast_cue(2), 48)
    tag(425, 452, "η_a = K · Dⁿ⁻¹  随 D 增大而增大", ice, 580, z=34)
    line(160, 514, 690, 514, gray, 2, 0.5)
    tag(425, 568, "n = 1 退回牛顿流体；|n − 1| 越大非牛顿性越强", SOFT_ICE, 590, z=26)
    tag(425, 624, "图 14.31 曲线 d：向横轴 τ 弯下，余切越走越大", red, 590, z=26)

    box(805, 232, 695, 452, "0b283d", 20)
    box(805, 232, 695, 452, gold, 20, 2.4, 0.82)
    tag(1152, 284, "固含量 > 40% 高浓度粉末浆体", gold, 620, z=32)

    # Left mini-box slow dispersed vs right mini-box fast jammed cluster
    box(845, 332, 285, 196, "082032", 14)
    tag(988, 362, "静止/慢搅：彼此绕开", PEARL, 250, z=25)
    for px, py in [(905, 422), (985, 416), (1065, 424), (945, 480), (1028, 482)]:
        dot(px, py, 20, PEARL, a=0.78)

    with layer(opacity=max(0.3, fast_cue(3))):
        box(1175, 332, 285, 196, "2a1520", 14)
        box(1175, 332, 285, 196, red, 14, 2)
        tag(1318, 362, "猛搅相碰：搭桥咬死", red, 250, z=25)
        for px, py in [(1282, 425), (1324, 422), (1304, 458), (1346, 456), (1264, 462), (1362, 426)]:
            dot(px, py, 22, red, a=0.88)
            dot(px, py, 22, gold, 2)

    box(845, 558, 615, 96, "331722", 14)
    box(845, 558, 615, 96, red, 14, 2.4)
    tag(1152, 606, "工程警示：钻井泥浆若出现强胀性，猛转时会酿成严重卡钻事故！", ice, 585, fast_cue(5), 26)


def s15():
    # Redraw textbook Fig. 14.32: Thixotropic counter-clockwise hysteresis loop on (τ, D)
    tag(800, 162, "课本图 14.32：触变性流体的逆时针滞后环", mint, 1080, z=39)
    xy = graph(
        165, 640, 610, 390,
        [(0, "0"), (35, "35"), (70, "70"), (105, "105")],
        [(0, "0"), (5, "5"), (10, "10"), (15, "15"), (20, "20")],
        "切力 τ / Pa", "切速率 D / s⁻¹", 0, 110, 0, 20,
    )
    up_pts_raw, down_pts_raw = m.thixotropy_loop(20.0, 36)
    up_pts = [xy(t, d) for t, d in up_pts_raw]
    down_pts = [xy(t, d) for t, d in down_pts_raw]

    poly(up_pts + down_pts, PEARL, a=0.16)
    ribbon(up_pts, AMBER, 4.2)
    with layer(opacity=max(0.28, fast_cue(4))):
        ribbon(down_pts, PEARL, 4.2)

    # Directional arrows matching Fig. 14.32 (up-arrow on right branch, down-arrow on left branch)
    u1, u2 = xy(66, 9.5), xy(80, 13.0)
    arrow_r(u1[0] + 18, u1[1] + 6, u2[0] + 18, u2[1] + 6, AMBER, 3.6, 12)
    tag(u2[0] + 108, u2[1] + 22, "升速上行线", AMBER, 160, z=26)

    with layer(opacity=max(0.28, fast_cue(4))):
        d1, d2 = xy(68, 13.5), xy(47, 9.2)
        arrow_r(d1[0] - 20, d1[1] - 8, d2[0] - 20, d2[1] - 8, PEARL, 3.6, 12)
        tag(d2[0] - 92, d2[1] - 26, "降速下行线", PEARL, 160, z=26)

    box(855, 228, 645, 444, "0b283d", 20)
    box(855, 228, 645, 444, mint, 20, 2.3, 0.78)
    tag(1178, 284, "时间依赖性流体：黏度与受剪时长有关", mint, 590, z=31)
    tag(1178, 368, "恒温：凝胶（网架） ⇌ 溶胶（拆散）", gold, 590, fast_cue(3), 35)
    tag(1178, 448, "针状/片状粒子边端吸引成网，剪切时拆散变稀", ice, 590, z=27)
    tag(1178, 514, "降速/停手时靠布朗运动碰撞重建网架需要时间", SOFT_ICE, 590, fast_cue(4), 27)
    tag(1178, 596, "同一切速率下：下行切力 < 上行切力（逆时针环）", PEARL, 595, fast_cue(5), 29)


def s16():
    tag(800, 166, "触变性的工程妙用与负触变反例", mint, 1040, z=39)
    cards = [
        ("刷油漆 / 油墨", "刷动时：高切速拆散网架 → 稀而省力、自动流平光滑", "离刷后：黏度迅速回升 → 不流挂、不垂流厚薄不匀", PEARL, 232),
        ("钻井循环泥浆", "钻进时：泥浆黏度小 → 冲刷力强、泥浆泵效率高", "停钻后：黏度迅速变大 → 托住矿屑杂质不沉底卡钻", gold, 472),
    ]
    for title, l1, l2, q, y0 in cards:
        box(95, y0, 880, 205, "0c2a40", 18)
        box(95, y0, 880, 205, q, 18, 2.4, 0.8)
        tag(535, y0 + 46, title, q, 800, z=34)
        tag(535, y0 + 108, l1, ice, 820, z=27)
        tag(535, y0 + 162, l2, SOFT_ICE, 820, z=27)

    with layer(opacity=max(0.28, fast_cue(4))):
        box(1020, 232, 480, 445, "1c2238", 20)
        box(1020, 232, 480, 445, PLUM, 20, 2.4, 0.85)
        tag(1260, 282, "反例：负触变（顺时针环）", "e3a6ff", 430, z=30)
        # Mini clockwise loop on D-τ axes
        ox, oy = 1110, 525
        arrow_r(ox, oy, ox + 290, oy, SOFT_ICE, 2.4, 9)
        arrow_r(ox, oy, ox, oy - 190, SOFT_ICE, 2.4, 9)
        tag(ox + 275, oy + 28, "τ", gold, 40, z=24)
        tag(ox - 24, oy - 180, "D", mint, 40, z=24)
        ribbon([(ox, oy), (ox + 85, oy - 95), (ox + 225, oy - 165)], "e3a6ff", 3.5)
        ribbon([(ox + 225, oy - 165), (ox + 165, oy - 65), (ox, oy)], AMBER, 3.5)
        arrow_r(ox + 72, oy - 105, ox + 132, oy - 142, "e3a6ff", 2.8, 9)
        arrow_r(ox + 175, oy - 55, ox + 115, oy - 25, AMBER, 2.8, 9)
        tag(1260, 588, "受剪黏度迅速变大，静置恢复", ice, 430, z=25)
        tag(1260, 634, "典型：5% 聚异丁烯苯溶液", SOFT_ICE, 430, z=25)


def s17():
    tag(800, 164, "震凝性（rheopexy）与胀性系统的严格区分", mint, 1080, z=39)
    # Left: 1.3% montmorillonite test tube tapped gently for 15 s -> gel
    box(95, 228, 560, 456, "0b283d", 20)
    box(95, 228, 560, 456, PEARL, 20, 2.3, 0.78)
    tag(375, 276, "课本第 495 页震凝实验（25 ℃）", PEARL, 500, z=30)

    # Test tube (diameter 1 cm schematic) + tapping rubber rod
    wobble = 6 * sin(g.T * 14.0) * (1.0 - during(3, 5))
    with layer(285 + wobble, 455):
        box(-42, -120, 84, 210, "163d57", 36)
        box(-36, -40, 72, 124, PEARL if fast_cue(3) > 0.5 else "4aa3c7", 30, a=0.72)
        box(-42, -120, 84, 210, ice, 36, 3, 0.85)
    # Rubber rod tapping
    line(365, 420, 475, 385, AMBER, 9)
    tag(455, 348, "橡胶棒轻敲 15 s", gold, 220, z=25)
    tag(375, 600, "1.3% 蒙脱土 + 1 滴饱和 NaCl/KCl", ice, 510, z=26)
    tag(375, 644, "有节奏轻敲 → 不对称粒子定向凝成凝胶", gold, 510, fast_cue(3), 26)

    # Right comparison table: Dilatant vs Rheopectic
    box(700, 228, 805, 456, "0c2c42", 20)
    box(700, 228, 805, 456, gold, 20, 2.4, 0.82)
    tag(1102, 278, "同样“受力变稠”，微观与停手完全不同", gold, 740, z=31)
    line(740, 322, 1465, 322, gray, 2, 0.5)
    line(1102, 322, 1102, 650, gray, 2, 0.45)

    tag(920, 364, "胀性系统（无时间因素）", red, 340, z=29)
    tag(920, 434, "高浓度：固含量常 > 40%", ice, 340, fast_cue(4), 27)
    tag(920, 502, "良好润湿粉末强搅碰撞阻塞", SOFT_ICE, 340, fast_cue(4), 25)
    tag(920, 586, "外力一撤：立即稀化复原", gold, 340, fast_cue(4), 28)

    tag(1284, 364, "震凝系统（时间依赖）", PEARL, 340, z=29)
    tag(1284, 434, "低浓度：固含量仅 1% ~ 2%", ice, 340, fast_cue(5), 27)
    tag(1284, 502, "不对称粒子借节奏震动定向排网", SOFT_ICE, 340, fast_cue(5), 25)
    tag(1284, 586, "外力去除：仍保持凝胶一段时间", PEARL, 350, fast_cue(5), 28)


def s18():
    tag(800, 166, "黏弹性流体：弹簧贮能与阻尼耗散并存 · 蠕变", mint, 1080, z=39)
    # Left: Spring (Hooke) + Dashpot (Newton) schematic
    box(95, 232, 610, 450, "0b283d", 20)
    box(95, 232, 610, 450, mint, 20, 2.3, 0.78)
    tag(400, 282, "大分子浓溶液 / 熔体的双重身份", mint, 550, z=31)

    # Hooke spring row
    box(135, 336, 530, 132, "082032", 14)
    pts_sp = [(170, 402)]
    for k in range(7):
        pts_sp.append((190 + k * 22, 378 if k % 2 == 0 else 426))
    pts_sp.append((350, 402))
    ribbon(pts_sp, gold, 4)
    tag(505, 384, "弹性部分（Hooke）", gold, 290, z=27)
    tag(505, 424, "贮存弹性势能，撤力想回弹", SOFT_ICE, 295, z=23)

    # Newton dashpot row
    box(135, 498, 530, 142, "082032", 14)
    line(170, 568, 235, 568, AMBER, 4)
    box(235, 538, 78, 60, "184663", 6)
    box(235, 538, 78, 60, AMBER, 6, 3)
    line(272, 546, 272, 590, gold, 5)
    line(313, 568, 355, 568, AMBER, 4)
    tag(505, 548, "黏性部分（Newton）", AMBER, 290, z=27)
    tag(505, 590, "克服内摩擦化作热耗散", SOFT_ICE, 295, z=23)

    # Right: Creep curve γ(t) under constant stress
    box(755, 232, 750, 450, "0c2c42", 20)
    box(755, 232, 750, 450, gold, 20, 2.4, 0.82)
    tag(1130, 282, "恒定切力下的蠕变（creep）：形变随时间渐进发展", gold, 690, z=29)
    xy = graph(
        845, 598, 565, 248,
        [(0, "0"), (2, "2"), (4, "4"), (6, "6"), (8, "8")],
        [(0, "0"), (0.5, "0.5"), (1.0, "1.0"), (1.5, "1.5")],
        "受剪时间 t / s（恒定切力 τ₀）", "形变 γ", 0, 8, 0, 1.5,
    )
    t_end = 8.0 * max(0.15, during(3, 6))
    n_seg = 40
    c_pts = [xy(0, 0)] + [xy(t_end * i / n_seg, m.creep_strain(t_end * i / n_seg)) for i in range(n_seg + 1)]
    ribbon(c_pts, PEARL, 4.5)
    point(*c_pts[-1], gold, 10)
    tag(*xy(5.1, 0.58), "渐进趋向大形变（非瞬间完成）", PEARL, 385, fast_cue(4), 25)


def s19():
    # Redraw textbook Fig. 14.33: Weissenberg rod-climbing effect (noted textbook prints Weissenbarg)
    tag(800, 162, "课本图 14.33：Weissenberg“爬杆”效应", mint, 1080, z=39)

    # Left beaker (a) Newtonian fluid: centrifugal vortex dip
    with layer(415, 455):
        box(-305, -225, 610, 455, "0b283d", 20)
        box(-305, -225, 610, 455, AMBER, 20, 2.3, 0.78)
        tag(0, -178, "（a）Newton 流体：离心凹陷", AMBER, 520, z=32)
        # Beaker + dipped meniscus
        pts_liq_a = [(-155, -28), (-95, -18), (-35, 16), (-14, 42), (14, 42), (35, 16), (95, -18), (155, -28), (155, 130), (-155, 130)]
        poly(pts_liq_a, AMBER, a=0.45)
        ribbon(pts_liq_a[:8], AMBER, 4)
        line(-158, -95, -158, 132, ice, 4)
        line(158, -95, 158, 132, ice, 4)
        line(-158, 132, 158, 132, ice, 4)
        # Rotating rod
        box(-11, -142, 22, 245, "d4e8f2", 4)
        arrow_r(-55, -124, 55, -124, gold, 3, 9)
        arrow_r(-42, 72, -125, 72, gold, 3.2, 10)
        arrow_r(42, 72, 125, 72, gold, 3.2, 10)
        tag(0, 178, "旋转离心力甩向杯壁 → 棒旁液面下降", SOFT_ICE, 540, z=26)

    # Right beaker (b) Viscoelastic fluid: normal hoop tension rod-climbing
    with layer(1185, 455, opacity=max(0.3, fast_cue(3))):
        box(-305, -225, 610, 455, "0b283d", 20)
        box(-305, -225, 610, 455, PEARL, 20, 2.5, 0.85)
        tag(0, -178, "（b）黏弹性流体：沿棒爬升", PEARL, 520, z=32)
        climb = 56 * max(0.35, during(3, 6))
        pts_liq_b = [
            (-155, 14), (-85, 10), (-38, -10), (-14, -24 - climb),
            (14, -24 - climb), (38, -10), (85, 10), (155, 14),
            (155, 116), (-155, 116),
        ]
        poly(pts_liq_b, PEARL, a=0.45)
        ribbon(pts_liq_b[:8], PEARL, 4.2)
        # Symmetric stretched rubber-band hoop rings centered on rod x=0
        for ry, rx in [(44, 76), (78, 108)]:
            ring_pts = [(rx * cos(2 * pi * k / 36.0), ry + 12 * sin(2 * pi * k / 36.0)) for k in range(37)]
            ribbon(ring_pts, gold, 2.6, 0.85)
        arrow_r(-124, 62, -40, 62, gold, 3.6, 10)
        arrow_r(124, 62, 40, 62, gold, 3.6, 10)
        line(-158, -95, -158, 118, ice, 4)
        line(158, -95, 158, 118, ice, 4)
        line(-158, 118, 158, 118, ice, 4)
        box(-11, -142, 22, 232, "d4e8f2", 4)
        arrow_r(-55, -124, 55, -124, gold, 3, 9)
        tag(0, 156, "环向弹性张力如收紧橡皮圈向中心挤压", gold, 550, z=26)
        tag(0, 194, "克服重力与离心力“爬杆”（课本亦印 Weissenbarg）", SOFT_ICE, 560, z=22)


def s20():
    two_cells_stage(answered=True, show_right_panel=True)


def s21():
    # Positive-order narrative bridge directly into EP149 (*§14.13 纳米粒子)!
    tag(800, 166, "从推薄的防晒乳液膜，走进下一节的固体纳米颗粒", mint, 1120, z=39)
    # Left: Spread-out thin sunscreen film on skin/plate with magnifying circle
    box(95, 232, 615, 412, "0b283d", 20)
    box(95, 232, 615, 412, PEARL, 20, 2.3, 0.78)
    tag(402, 280, "本节 *§14.12：宏观切稀铺成均匀薄层", PEARL, 550, z=30)
    box(155, 482, 495, 44, "d7b99e", 10, a=0.55)
    poly([(165, 438), (635, 450), (635, 482), (165, 482)], PEARL, a=0.45)
    arrow_r(215, 408, 555, 408, gold, 4, 12)
    tag(385, 378, "推抹切稀：η_a 减半至 2.50 Pa·s", gold, 460, z=27)
    for px in (245, 325, 415, 495, 565):
        dot(px, 464, 9, ice, a=0.9)
    dot(415, 464, 38, gold, 3.2, 0.9)
    tag(402, 584, "真正阻挡紫外线的，是液膜里的固体微粒", SOFT_ICE, 555, z=26)

    # Right: Preview of EP149 (*§14.13 Nanoparticles: r=30 nm 2.97% vs r=15 nm ? %)
    with layer(opacity=max(0.3, fast_cue(3))):
        box(760, 232, 745, 412, "0d2f47", 20)
        box(760, 232, 745, 412, gold, 20, 3.0, 0.9)
        tag(1132, 280, "下一集 EP149 · *§14.13 纳米粒子", gold, 680, z=34)

        # Two cutaway spheres matching EP149 Shot 1!
        dot(980, 426, 80, PEARL, a=0.88)
        dot(980, 426, 71, "103552")
        line(980, 426, 1060, 426, gold, 3)
        tag(980, 326, "r = 30 nm（表层 2.97%）", PEARL, 280, z=25)

        dot(1295, 432, 43, gold, a=0.88)
        dot(1295, 432, 34, "103552")
        line(1295, 432, 1338, 432, gold, 3)
        tag(1295, 364, "r = 15 nm（? %）", gold, 240, z=26)

        tag(1132, 556, "防晒颗粒的半径减半，表层占比会翻倍吗？", ice, 690, fast_cue(4), 33)
        tag(1132, 606, "壳厚同为 0.30 nm · 进入 1 ~ 100 nm 介观世界", SOFT_ICE, 680, fast_cue(4), 25)
    closing_note()


def cover_surface():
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
    glow(1210, 475, 590, "187086", 0.50)
    txt(98, 109, STYLE["series"], 42, mint, -1, 1)
    line(481, 88, 481, 130, gray, 2)
    txt(526, 110, f"胶体与界面　*{PLAN['section']} 流变学简介", 36, ice, -1)
    txt(1502, 109, f"EP. {NUMBER:03}", 35, gray, 1, 1)
    line(98, 178, 1500, 178, gray, 2, 0.46)
    one, two, question = PLAN["cover"]
    txt(92, 328, one, 110, ice, -1, 1, maxw=760, serif=True)
    txt(92, 505, two, 108, gold, -1, 1, maxw=768, serif=True)
    line(100, 615, 834, 615, gray, 2, 0.52)
    txt(98, 713, question, 39, ice, -1, 1, maxw=750)

    tag(1222, 232, "h = 0.50 mm · 提速 4 倍（2 → 8 mm/s）", mint, 560, z=32)
    with layer(1056, 494, 0.76):
        shear_cell(0, 0, "无晶蜂蜜", "牛顿流体", AMBER, "0.20 N", "0.80 N", gold, ask=False, shift=1.0)
    with layer(1388, 494, 0.76):
        shear_cell(0, 0, "防晒乳液", "胶体分散体系", PEARL, "0.20 N", "? N", gold, ask=True, shift=1.0)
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
        patch_header()
        FN[idx - 1]()

    return g.compose(row, t, TITLES[idx - 1], draw, paper=is_paper, burn=burn)


if __name__ == "__main__":
    g.main(TITLES, frame)

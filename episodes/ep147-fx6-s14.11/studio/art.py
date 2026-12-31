"""第 147 集（§14.11 Donnan 平衡和聚电解质溶液的渗透压）· 原创动画（第六版下册第 488–490 页）。

请从本集目录 `episodes/ep147-fx6-s14.11` 运行。每镜仅使用镜内局部时间，不依赖上一镜状态。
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
VIOLET = "a58bff"


def fast_cue(which=1):
    """Ensure fixed readings and callouts reach full opacity on the first spoken frame."""
    return cue(which, seconds=0.14, advance=0.16)


def patch_header():
    if not getattr(g, "voiced_cut", False):
        txt(1215, 65, "无声校读版", 23, g.sub, 1, 1)


def ribbon(ps, q, w=4.0, a=1.0):
    poly(ps, q, w, a)


def arrow_r(x0, y0, x1, y1, q=gold, w=4.0, head=13, a=1.0):
    line(x0, y0, x1, y1, q, w, a)
    ang = atan2(y1 - y0, x1 - x0)
    p1 = (x1 - head * cos(ang - 0.48), y1 - head * sin(ang - 0.48))
    p2 = (x1 - head * cos(ang + 0.48), y1 - head * sin(ang + 0.48))
    poly([(x1, y1), p1, p2], q, a=a)


def draw_membrane_strip(x_mid, y_top, h_mem, q="8cb8cc"):
    """Hatched semipermeable membrane strip matching textbook Fig. 14.28 & Fig. 14.29."""
    box(x_mid - 9, y_top, 18, h_mem, "173d56", 3)
    box(x_mid - 9, y_top, 18, h_mem, q, 3, 2.0, 0.85)
    for yy in range(int(y_top) + 10, int(y_top + h_mem) - 4, 16):
        line(x_mid - 7, yy + 6, x_mid + 7, yy - 6, q, 1.8, 0.75)


def membrane_cell(cx, cy, title, sub_txt, accent_q, cl_l_txt, cl_r_txt, ask=False, charged=False, eq_alpha=1.0):
    """Equal-volume two-chamber semipermeable osmometer cell with dual Cl^- readouts."""
    with layer(cx, cy):
        box(-200, -190, 400, 388, "0b283d", 20)
        box(-200, -190, 400, 388, accent_q, 20, 2.4, 0.75)
        tag(0, -150, title, accent_q, 355, z=33)
        tag(0, -112, sub_txt, SOFT_ICE, 355, z=23)

        # Dual equal-volume chamber tank
        box(-156, -72, 312, 134, "082032", 10)
        poly([(-154, -52), (-9, -52), (-9, 60), (-154, 60)], accent_q, a=0.22)
        poly([(9, -52), (154, -52), (154, 60), (9, 60)], blue, a=0.20)
        box(-156, -72, 312, 134, ice, 10, 2.4, 0.82)
        draw_membrane_strip(0, -72, 134)

        # Macromolecules in left chamber (cannot pass membrane)
        for px, py in [(-108, -14), (-56, 22)]:
            dot(px, py, 19, accent_q, a=0.88)
            tag(px, py, "P¹⁵⁻" if charged else "P", "061826", 48, z=15)
        # Small permeable Cl- ions: symmetrical 3:3 in neutral cell, 2:4 in charged cell
        cl_pts = (
            [(-132, 34), (-34, -22), (-86, 42), (46, -18), (94, 26), (128, -12)]
            if not charged
            else [(-128, 34), (-34, -22), (44, -18), (82, 26), (108, -28), (132, 10)]
        )
        for sx, sy in cl_pts:
            point(sx, sy, PEARL, 4.8)
        if charged:
            for nx, ny in [(-82, -32), (-132, -34), (-34, 34), (-86, 42)]:
                point(nx, ny, gold, 4.8)

        tag(-82, 82, "左室 Cl⁻", SOFT_ICE, 140, z=23)
        tag(82, 82, "右室 Cl⁻", SOFT_ICE, 140, z=23)

        with layer(opacity=eq_alpha):
            display(-82, 138, cl_l_txt, w=156, h=54, dark=not ask)
            display(82, 138, cl_r_txt, w=156, h=54, dark=not ask)
            if not ask:
                box(-160, 111, 156, 54, accent_q, 12, 2.2, 0.85)
                box(4, 111, 156, 54, accent_q, 12, 2.2, 0.85)


def two_pools_stage(answered=False, show_right_panel=True, stage_reveal=False):
    eq_a = fast_cue(5) if (stage_reveal and not answered) else 1.0
    ask_a = fast_cue(6) if (stage_reveal and not answered) else 1.0
    membrane_cell(
        312, 434, "中性蛋白池（等电点）", "左 P 1.0 mM · 右初加 15.0 mM 盐",
        AMBER, "7.5 mM", "7.5 mM", ask=False, charged=False, eq_alpha=eq_a,
    )
    membrane_cell(
        738, 434, "带负电蛋白池（聚电解质）", "左 Na₁₅P 1.0 mM · 右初加 15.0 mM 盐",
        PEARL,
        "5.0 mM" if answered else "? mM",
        "10.0 mM" if answered else "? mM",
        ask=not answered, charged=True, eq_alpha=ask_a,
    )
    box(112, 646, 826, 46, "082235", 12)
    tag(525, 669, "25 ℃ 恒温 · 等体积锁容 V_左 = V_右 · 膜放行水与 Na⁺、Cl⁻", SOFT_ICE, 790, z=25)

    if show_right_panel:
        tag(1258, 250, "右室同加 15.0 mM NaCl", ice, 500, z=36)
        tag(1258, 314, "静置到扩散完全停止", PEARL, 480, z=32)
        if not answered:
            tag(1258, 416, "中性池：左 7.5 = 右 7.5 mM", AMBER, 510, fast_cue(5), 30)
            tag(1258, 504, "带电蛋白池也会平分吗？", gold, 510, fast_cue(6), 38)
        else:
            tag(1258, 404, "中性池：7.5 = 7.5 mM（平分）", AMBER, 520, fast_cue(2), 29)
            tag(1258, 474, "带电池：左 5.0 < 右 10.0 mM", PEARL, 520, fast_cue(3), 31)
            tag(1258, 542, "左钠 20.0 > 右钠 10.0 mM", gold, 510, fast_cue(3), 29)
            tag(1258, 608, "高盐可压回额外唐南渗透压", ice, 510, fast_cue(4), 26)


def s01():
    two_pools_stage(answered=False, show_right_panel=True, stage_reveal=True)


def s02():
    two_pools_stage(answered=False, show_right_panel=False, stage_reveal=False)
    tag(1258, 240, "锁住 25 ℃ 与等体积刚性液室", mint, 520, z=33)
    tag(1258, 294, "Cl⁻ 明明能自由穿过半透膜，你猜哪一种？", SOFT_ICE, 520, z=25)

    with layer(opacity=fast_cue(3)):
        box(998, 348, 520, 118, "0c2c42", 18)
        box(998, 348, 520, 118, AMBER, 18, 2.5, 0.85)
        tag(1258, 386, "猜法一：照样左右拉平", AMBER, 470, z=30)
        tag(1258, 434, "左 7.5 mM = 右 7.5 mM", ice, 470, z=30)

    with layer(opacity=fast_cue(4)):
        box(998, 496, 520, 118, "0c2c42", 18)
        box(998, 496, 520, 118, PEARL, 18, 2.8, 0.92)
        tag(1258, 534, "猜法二：停在一少一多", PEARL, 470, z=30)
        tag(1258, 582, "左室 Cl⁻ ≠ 右室 Cl⁻（分不匀）", gold, 470, z=30)


def s03():
    # Beige textbook signpost: Sixth Edition Vol. 2 §14.11, pp. 488–490 (only section, title, pages + gray text lines)
    box(108, 212, 620, 444, "efe4cf", 22)
    box(108, 212, 620, 444, "8f7450", 22, 3, 0.78)
    tag(418, 278, "傅献彩《物理化学》第六版下册", "5b452a", 530, z=28)
    line(168, 318, 668, 318, "b49d79", 2)
    tag(418, 382, "§14.11  Donnan 平衡", "1a2a36", 540, z=40)
    tag(418, 438, "和聚电解质溶液的渗透压", "1a2a36", 540, z=36)
    tag(418, 514, "第十四章 · 印刷页第 488–490 页", "7a5628", 520, z=28)
    line(188, 566, 648, 566, "c5b397", 3.2)
    line(228, 594, 608, 594, "cfc0a7", 3.2)

    # Right: Polyelectrolyte macromolecule + <0.1% trace salt ion count
    box(790, 212, 705, 444, "f4ecdc", 22)
    box(790, 212, 705, 444, "247488", 22, 3, 0.75)
    tag(1142, 268, "天然生物大分子多是聚电解质", "184c5e", 620, z=33)

    # Charged polymer chain schematic
    chain_pts = [(855 + k * 48, 368 + (18 if k % 2 == 0 else -18)) for k in range(13)]
    ribbon(chain_pts, "1e6f84", 5.0)
    for px, py in chain_pts[1::2]:
        dot(px, py, 14, "c9522b")
        tag(px, py, "−", "ffffff", 24, z=20)
        dot(px + 18, py - 28, 9, "247488")

    box(840, 448, 605, 164, "ebe0c9", 16)
    box(840, 448, 605, 164, "9c6b30", 16, 2.2, 0.75)
    tag(1142, 492, "蛋白质、核酸携带大量可解离基团", "1f2d38", 560, z=27)
    tag(1142, 540, "常含 < 0.1% 微量小离子盐杂质：按粒子数计仍很可观", "8a431b", 575, fast_cue(3), 24)
    tag(1142, 584, "小离子自由穿膜，平衡后在两侧分布却不均等", "184c5e", 565, fast_cue(3), 24)


def s04():
    # Redraw textbook Fig. 14.28(a) + Eq. (14.29)
    tag(800, 164, "情况（1）课本图 14.28(a)：不带电大分子对纯水", mint, 1100, z=38)

    box(95, 228, 660, 448, "0b283d", 20)
    box(95, 228, 660, 448, AMBER, 20, 2.3, 0.78)
    tag(425, 276, "图 14.28(a)  蛋白质在等电点（净电荷 z = 0）", AMBER, 590, z=29)

    box(165, 326, 520, 210, "082032", 10)
    poly([(167, 354), (416, 354), (416, 534), (167, 534)], AMBER, a=0.22)
    poly([(434, 354), (683, 354), (683, 534), (434, 534)], blue, a=0.20)
    box(165, 326, 520, 210, ice, 10, 2.6, 0.85)
    draw_membrane_strip(425, 326, 210)

    tag(290, 405, "P", AMBER, 80, z=44)
    tag(290, 464, "c₂ = 1.0 mmol/L", SOFT_ICE, 210, z=24)
    tag(560, 405, "H₂O", ice, 120, z=40)
    tag(560, 464, "纯水（μ_水 较高）", SOFT_ICE, 210, z=24)
    arrow_r(505, 502, 345, 502, PEARL, 4.0, 12)
    tag(425, 578, "水自右向左渗透 → 两侧水的化学势相等达平衡", PEARL, 580, fast_cue(2), 25)
    tag(425, 628, "（20.0 g/L 蛋白质，真实摩尔质量 M = 20.0 kg/mol）", SOFT_ICE, 580, z=23)

    box(805, 228, 700, 448, "0c2c42", 20)
    box(805, 228, 700, 448, gold, 20, 2.4, 0.82)
    tag(1155, 286, "课本式 (14.29) · van't Hoff 渗透压公式", mint, 620, z=31)
    tag(1155, 378, "Π₁ = c₂ · R · T", gold, 580, fast_cue(3), 50)
    tag(1155, 456, "25 ℃ 下：Π₁ = 2.48 kPa", PEARL, 560, fast_cue(4), 38)
    line(865, 514, 1445, 514, gray, 2, 0.48)
    tag(1155, 566, "局限 ①：大分子质量大、浓度极稀 → Π₁ 小、误差大", SOFT_ICE, 630, fast_cue(5), 25)
    tag(1155, 618, "局限 ②：处于等电点的蛋白质极易发生凝聚沉淀", red, 630, fast_cue(5), 26)


def s05():
    # Redraw textbook Fig. 14.28(b): salt-free polyelectrolyte Na_zP -> zNa+ + P^z-
    tag(800, 164, "情况（2）课本图 14.28(b)：带电大离子把反离子拴在同侧", PEARL, 1120, z=38)

    box(95, 228, 680, 448, "0b283d", 20)
    box(95, 228, 680, 448, PEARL, 20, 2.4, 0.82)
    tag(435, 276, "图 14.28(b)  蛋白质钠盐对纯水（无外加盐）", PEARL, 600, z=29)

    box(165, 326, 540, 214, "082032", 10)
    poly([(167, 354), (426, 354), (426, 538), (167, 538)], PEARL, a=0.22)
    poly([(444, 354), (703, 354), (703, 538), (444, 538)], blue, a=0.18)
    box(165, 326, 540, 214, ice, 10, 2.6, 0.85)
    draw_membrane_strip(435, 326, 214)

    dot(286, 422, 34, PEARL, a=0.9)
    tag(286, 422, "P¹⁵⁻", "061826", 76, z=26)
    for k in range(15):
        ang = 2 * pi * k / 15.0
        nx = 286 + 60 * cos(ang)
        ny = 422 + 52 * sin(ang)
        dot(nx, ny, 8.5, gold, a=0.92)
    tag(294, 514, "z Na⁺（15 份反离子）", gold, 235, z=24)
    tag(572, 428, "H₂O", ice, 120, z=40)
    # Bounce-back arrow showing electroneutrality pulls Na+ back to left side
    arrow_r(406, 392, 358, 392, gold, 3.6, 10)
    tag(435, 582, "P¹⁵⁻ 过不了膜；Na⁺ 虽能过膜，却被电中性死死留在左侧", gold, 620, fast_cue(4), 25)
    tag(435, 630, "1 份大离子 + 15 份 Na⁺ = 每分子变成 16 个溶质粒子", ice, 620, fast_cue(4), 25)

    box(825, 228, 680, 448, "0c2c42", 20)
    box(825, 228, 680, 448, gold, 20, 2.4, 0.82)
    tag(1165, 286, "水中解离方程（以蛋白质钠盐为例）", mint, 600, z=31)
    tag(1165, 376, "Na_z P  →  z Na⁺  +  Pᶻ⁻", gold, 600, fast_cue(2), 42)
    tag(1165, 456, "取 z = 15：1 个大分子 → z + 1 = 16 个粒子", PEARL, 600, fast_cue(3), 31)
    line(885, 512, 1445, 512, gray, 2, 0.48)
    tag(1165, 568, "半透膜拦住 Pᶻ⁻，反离子 Na⁺ 不能独自抛下负电荷溜走", SOFT_ICE, 610, fast_cue(4), 25)
    tag(1165, 620, "粒子总数暴增 (z + 1) 倍 → 渗透压随之暴涨", gold, 600, fast_cue(4), 27)


def s06():
    # Eq. (14.30): Π_2 = (z + 1) c_2 R T -> 16x osmotic pressure, 1/16 apparent molar mass
    tag(800, 164, "课本式 (14.30)：渗透压暴涨十六倍，摩尔质量缩水十六倍", gold, 1140, z=38)

    box(95, 230, 665, 446, "0c2c42", 20)
    box(95, 230, 665, 446, gold, 20, 2.4, 0.82)
    tag(428, 284, "课本式 (14.30) · 无外盐聚电解质渗透压", mint, 595, z=30)
    tag(428, 368, "Π₂ = (z + 1) · c₂ R T", gold, 590, fast_cue(2), 46)
    tag(428, 446, "z = 15 时：Π₂ = 16 Π₁ = 39.66 kPa", PEARL, 590, fast_cue(2), 34)
    line(150, 502, 705, 502, gray, 2, 0.48)
    tag(428, 556, "依数性只数粒子个数、不管粒子大小", SOFT_ICE, 590, fast_cue(3), 27)
    tag(428, 614, "表观摩尔质量仅剩真实值的 1 / (z + 1) = 1 / 16！", red, 600, fast_cue(4), 28)

    # Right: Bar comparison at exact 1 : 16 scale (15 px vs 240 px, drawn full length for fixed values)
    box(810, 230, 695, 446, "0b283d", 20)
    box(810, 230, 695, 446, PEARL, 20, 2.3, 0.78)
    tag(1158, 280, "直接用无盐渗透压反推摩尔质量的后果", ice, 620, z=30)

    tag(938, 354, "中性 Π₁", AMBER, 150, z=26)
    box(1030, 337, 15, 34, AMBER, 4)
    txt(1062, 354, "2.48 kPa (1×)", 25, AMBER, -1, 1, maxw=220)

    with layer(opacity=max(0.25, fast_cue(2))):
        tag(938, 418, "无盐 Π₂", PEARL, 150, z=26)
        box(1030, 401, 240, 34, PEARL, 6)
        txt(1286, 418, "39.66 kPa (16×)", 25, PEARL, -1, 1, maxw=205)

    line(860, 470, 1455, 470, gray, 1.8, 0.45)
    tag(1158, 516, "真实摩尔质量 M = 20.0 kg/mol", AMBER, 560, fast_cue(3), 29)
    tag(1158, 570, "按 Π₂ 误算：M_表观 = 1.25 kg/mol（偏小 16 倍）", red, 610, fast_cue(4), 28)
    tag(1158, 626, "且膜两侧电荷不等产生膜电势，干扰渗透压测定", SOFT_ICE, 610, fast_cue(4), 24)


def s07():
    # Case (3) & Redraw textbook Fig. 14.29(a): before membrane equilibrium
    tag(800, 164, "情况（3）课本图 14.29(a)：在右室加入小分子电解质 NaCl", mint, 1140, z=38)

    box(115, 228, 755, 448, "0b283d", 20)
    box(115, 228, 755, 448, ice, 20, 2.3, 0.80)
    tag(492, 276, "图 14.29(a)  膜平衡前的起始离子浓度（等体积 V_左 = V_右）", mint, 690, z=28)

    box(175, 326, 635, 236, "082032", 10)
    poly([(177, 352), (483, 352), (483, 560), (177, 560)], PEARL, a=0.20)
    poly([(501, 352), (808, 352), (808, 560), (501, 560)], blue, a=0.20)
    box(175, 326, 635, 236, ice, 10, 2.6, 0.88)
    draw_membrane_strip(492, 326, 236)

    tag(330, 396, "Pᶻ⁻ (c₂)", PEARL, 260, z=34)
    tag(330, 458, "z Na⁺ (z c₂)", gold, 260, z=34)
    tag(330, 518, "Cl⁻：0（起初无氯）", gray, 270, z=24)

    tag(652, 412, "Na⁺ (c₁)", gold, 260, z=34)
    tag(652, 482, "Cl⁻ (c₁)", PEARL, 260, z=34)

    tag(492, 614, "半透膜只允许 Na⁺、Cl⁻ 和水通过，完全挡住大离子 Pᶻ⁻", SOFT_ICE, 690, z=25)

    box(920, 228, 585, 448, "0c2c42", 20)
    box(920, 228, 585, 448, gold, 20, 2.4, 0.82)
    tag(1212, 282, "代入开场实验的起始读数", gold, 510, z=32)
    tag(1212, 360, "左室：c₂ = 1.0 mmol/L，z = 15", PEARL, 520, fast_cue(3), 29)
    tag(1212, 418, "左室原有 Na⁺：z c₂ = 15.0 mmol/L", gold, 520, fast_cue(3), 29)
    line(975, 468, 1450, 468, gray, 1.8, 0.48)
    tag(1212, 524, "右室初加 NaCl：c₁ = 15.0 mmol/L", ice, 520, fast_cue(4), 30)
    tag(1212, 584, "此时左室没有 Cl⁻ → 扩散即将启动", SOFT_ICE, 520, fast_cue(4), 26)


def s08():
    # Redraw textbook Fig. 14.29(b): paired Na+ & Cl- diffusion x to reach membrane equilibrium
    tag(800, 164, "课本图 14.29(b)：Cl⁻ 与 Na⁺ 成对向左扩散，维持电中性", PEARL, 1140, z=38)

    box(110, 228, 825, 448, "0b283d", 20)
    box(110, 228, 825, 448, PEARL, 20, 2.4, 0.82)
    tag(522, 276, "图 14.29(b)  膜平衡后的两侧离子浓度（转移浓度 x）", PEARL, 750, z=29)

    box(160, 324, 725, 250, "082032", 10)
    poly([(162, 350), (513, 350), (513, 572), (162, 572)], PEARL, a=0.22)
    poly([(531, 350), (883, 350), (883, 572), (531, 572)], blue, a=0.20)
    box(160, 324, 725, 250, ice, 10, 2.6, 0.88)
    draw_membrane_strip(522, 324, 250)

    # Animated paired transfer arrows across membrane
    sh = 28 * during(1, 4)
    arrow_r(590 - sh, 412, 465 - sh, 412, gold, 3.8, 11)
    arrow_r(590 - sh, 492, 465 - sh, 492, PEARL, 3.8, 11)

    tag(318, 386, "[Pᶻ⁻]_左 = c₂", ice, 270, z=30)
    tag(318, 452, "[Na⁺]_左 = z c₂ + x", gold, 285, fast_cue(3), 31)
    tag(318, 518, "[Cl⁻]_左 = x", PEARL, 270, fast_cue(3), 31)

    tag(715, 422, "[Na⁺]_右 = c₁ − x", gold, 285, fast_cue(3), 31)
    tag(715, 496, "[Cl⁻]_右 = c₁ − x", PEARL, 285, fast_cue(3), 31)

    tag(522, 620, "左室无 Cl⁻ 驱动 Cl⁻ 左移；为保电中性，等量 Na⁺ 必须成对同行！", gold, 770, fast_cue(2), 25)

    box(975, 228, 530, 448, "0c2c42", 20)
    box(975, 228, 530, 448, gold, 20, 2.4, 0.82)
    tag(1240, 284, "电中性账本逐项核对", mint, 460, z=32)
    tag(1240, 366, "左室负电荷：z c₂ + x", PEARL, 470, fast_cue(3), 30)
    tag(1240, 426, "左室正电荷：z c₂ + x", gold, 470, fast_cue(3), 30)
    line(1025, 478, 1455, 478, gray, 1.8, 0.48)
    tag(1240, 534, "右室正负电荷均为：c₁ − x", ice, 470, fast_cue(3), 29)
    tag(1240, 598, "只剩一个未知数：转移量 x 停在哪？", gold, 475, fast_cue(4), 27)


def s09():
    # Thermodynamic equilibrium condition: μ(NaCl, 左) = μ(NaCl, 右) => [Na+]_L [Cl-]_L = [Na+]_R [Cl-]_R
    tag(800, 164, "热力学膜平衡判据：可透膜组分 NaCl 在两侧化学势相等", mint, 1140, z=38)

    box(210, 228, 1180, 450, "0b283d", 22)
    box(210, 228, 1180, 450, gold, 22, 2.5, 0.82)

    tag(800, 290, "μ(NaCl, 左)  =  μ(NaCl, 右)", ice, 920, fast_cue(2), 44)
    tag(800, 368, "R T ln a(NaCl, 左) = R T ln a(NaCl, 右)   ⇒   (a_Na⁺ · a_Cl⁻)_左 = (a_Na⁺ · a_Cl⁻)_右", SOFT_ICE, 1080, fast_cue(2), 28)
    line(290, 420, 1310, 420, gray, 2, 0.48)

    tag(800, 466, "稀溶液近似：设两侧离子的活度因子均为 γ = 1", mint, 960, fast_cue(3), 28)

    box(330, 506, 940, 122, "082032", 18)
    box(330, 506, 940, 122, PEARL, 18, 2.8, 0.92)
    tag(800, 568, "[Na⁺]_左 · [Cl⁻]_左  =  [Na⁺]_右 · [Cl⁻]_右", gold, 880, fast_cue(4), 46)


def s10():
    # Solve (x + z c_2) x = (c_1 - x)^2 -> cancel x^2 -> x = c_1^2 / (z c_2 + 2 c_1)
    tag(800, 164, "代入乘积式消去平方项：一步解出等体积转移浓度 x", gold, 1120, z=38)

    box(105, 228, 835, 450, "0b283d", 20)
    box(105, 228, 835, 450, PEARL, 20, 2.4, 0.82)
    tag(522, 286, "将图 14.29(b) 平衡浓度代入离子积相等式", mint, 760, z=29)
    tag(522, 362, "(x + z c₂) · x  =  (c₁ − x)²", ice, 740, fast_cue(1), 40)

    with layer(opacity=fast_cue(3)):
        tag(522, 444, "x² + z c₂ x  =  c₁² − 2 c₁ x + x²", SOFT_ICE, 740, z=36)
        # Calibrated red cancellation slashes centered directly over left x² and right x²
        line(232, 458, 274, 428, red, 4.0)
        line(774, 458, 816, 428, red, 4.0)

    with layer(opacity=fast_cue(4)):
        box(215, 504, 615, 134, "082032", 16)
        box(215, 504, 615, 134, gold, 16, 2.6, 0.9)
        tag(522, 570, "x  =  c₁² / (z c₂ + 2 c₁)", gold, 570, z=44)

    box(985, 228, 515, 450, "0c2c42", 20)
    box(985, 228, 515, 450, gold, 20, 2.3, 0.80)
    tag(1242, 286, "公式成立的三项前提", gold, 450, z=32)
    tag(1242, 372, "① 左右两室等体积且锁容不变", ice, 465, fast_cue(2), 27)
    tag(1242, 448, "② 稀溶液理想近似（活度因子 γ = 1）", PEARL, 465, fast_cue(3), 26)
    tag(1242, 524, "③ 半透膜严密拦住大离子 Pᶻ⁻", SOFT_ICE, 465, fast_cue(4), 27)
    line(1035, 576, 1450, 576, gray, 1.8, 0.45)
    tag(1242, 624, "固定电荷 z c₂ 越大，能进左室的 x 越少", gold, 465, fast_cue(4), 25)


def s11():
    # Quantitative reveal: x = 225 / 45 = 5.0 mmol/L -> Left Cl- 5.0 vs Right Cl- 10.0, Left Na+ 20.0!
    tag(800, 164, "揭晓读数：左室氯离子只有 5.0，右室留着 10.0 mmol/L！", PEARL, 1140, z=38)

    box(95, 228, 635, 450, "0c2c42", 20)
    box(95, 228, 635, 450, gold, 20, 2.4, 0.84)
    tag(412, 280, "代入 c₁ = 15.0，z c₂ = 15.0 mmol/L", mint, 575, z=30)
    tag(412, 356, "x = 15.0² ÷ (15.0 + 30.0) = 225 ÷ 45", ice, 580, fast_cue(2), 30)
    tag(412, 424, "转移量 x = 5.0 mmol/L", gold, 560, fast_cue(3), 42)
    line(150, 476, 675, 476, gray, 2, 0.48)
    tag(412, 528, "左室：Cl⁻ = 5.0 mM，Na⁺ = 20.0 mM", PEARL, 580, fast_cue(4), 31)
    tag(412, 584, "右室：Cl⁻ = 10.0 mM，Na⁺ = 10.0 mM", AMBER, 580, fast_cue(4), 31)
    tag(412, 638, "离子积检验：20.0 × 5.0 = 10.0 × 10.0 = 100", SOFT_ICE, 580, fast_cue(5), 25)

    # Right: Visual bar + equal-product area comparison
    box(775, 228, 730, 450, "0b283d", 20)
    box(775, 228, 730, 450, PEARL, 20, 2.4, 0.82)
    tag(1140, 278, "平衡后膜两侧可透膜离子浓度分布（mmol/L）", ice, 660, z=29)

    bars = [
        ("左 Na⁺", 20.0, gold, 915),
        ("左 Cl⁻", 5.0, PEARL, 1055),
        ("右 Na⁺", 10.0, gold, 1235),
        ("右 Cl⁻", 10.0, PEARL, 1375),
    ]
    line(1145, 320, 1145, 600, gray, 2.4, 0.65)
    line(845, 585, 1445, 585, ice, 2.4, 0.8)
    grow = max(0.25, fast_cue(4))
    for lbl, val, col, bx in bars:
        bh = int(val * 11.0 * grow)
        box(bx - 36, 585 - bh, 72, bh, col, 8, a=0.88)
        tag(bx, 585 - bh - 24, f"{val:.1f}", col, 100, z=27)
        tag(bx, 616, lbl, SOFT_ICE, 110, z=25)
    tag(1140, 654, "（注：与外液恒维持 10.0 mM 大盐浴的平衡态完全一致）", SOFT_ICE, 660, fast_cue(5), 22)


def s12():
    # Physical mechanism: concentration gradient push vs Donnan membrane potential push
    tag(800, 164, "为什么能过膜还停在 5 : 10？浓度推力与膜电势推力对冲", mint, 1140, z=38)

    box(115, 228, 760, 450, "0b283d", 20)
    box(115, 228, 760, 450, PEARL, 20, 2.4, 0.82)
    tag(495, 278, "放大半透膜界面：两股相反推力同时作用在 Cl⁻ 上", ice, 690, z=28)

    box(175, 316, 640, 270, "082032", 12)
    draw_membrane_strip(495, 316, 270)
    # Chamber Cl- concentrations cleanly at top corners
    tag(320, 344, "左室 Cl⁻ = 5.0 mM", SOFT_ICE, 240, z=24)
    tag(670, 344, "右室 Cl⁻ = 10.0 mM", SOFT_ICE, 240, z=24)

    # Fixed macromolecule on far left + interface polarization signs placed only in non-arrow gaps
    dot(232, 462, 34, PEARL, a=0.88)
    tag(232, 462, "P¹⁵⁻", "061826", 76, z=26)
    for yy in (462, 566):
        tag(464, yy, "−", PEARL, 34, z=28)
        tag(526, yy, "+", gold, 34, z=28)

    # Opposing arrows on Cl- with pill backdrops so labels never collide with membrane hatching or signs
    with layer(opacity=max(0.25, fast_cue(3))):
        box(345, 370, 380, 34, "0c2a3e", 8, a=0.94)
        tag(535, 387, "浓度差推力：从浓 (10) 推向稀 (5)", PEARL, 365, z=22)
        arrow_r(675, 424, 365, 424, PEARL, 4.5, 13)

        arrow_r(365, 496, 675, 496, gold, 4.5, 13)
        box(325, 514, 420, 34, "0c2a3e", 8, a=0.94)
        tag(535, 531, "膜电势推力：左负右正 (−17.8 mV) 排斥 Cl⁻", gold, 405, z=21)

    tag(495, 626, "两股推力等大反号 → 电化学势相等，来回穿膜净迁移为零", ice, 700, fast_cue(4), 25)

    box(920, 228, 585, 450, "0c2c42", 20)
    box(920, 228, 585, 450, gold, 20, 2.4, 0.82)
    tag(1212, 284, "反离子与共离子的镜像命运", gold, 510, z=32)
    tag(1212, 368, "反离子 Na⁺（与大离子异号）", gold, 510, z=29)
    tag(1212, 414, "被负电势吸引富集：左 20.0 > 右 10.0 mM", SOFT_ICE, 520, fast_cue(2), 25)
    line(975, 464, 1450, 464, gray, 1.8, 0.48)
    tag(1212, 516, "共离子 Cl⁻（与大离子同号）", PEARL, 510, z=29)
    tag(1212, 562, "被负电势排斥亏空：左 5.0 < 右 10.0 mM", SOFT_ICE, 520, fast_cue(3), 25)
    tag(1212, 626, "分不匀不是没走完，而是热力学真平衡！", mint, 520, fast_cue(4), 26)


def s13():
    # Derive Eq. (14.31) from total particle difference across semipermeable membrane
    tag(800, 164, "由两侧总溶质粒子差，导出课本式 (14.31) 渗透压通式", gold, 1140, z=38)

    box(145, 228, 1310, 450, "0b283d", 22)
    box(145, 228, 1310, 450, PEARL, 22, 2.4, 0.82)

    tag(800, 286, "Π₃ = [ (c₂ + z c₂ + x + x)_左  −  2 (c₁ − x)_右 ] · R T", ice, 1180, fast_cue(2), 36)
    tag(800, 360, "=  (c₂ + z c₂ − 2 c₁ + 4 x) · R T", SOFT_ICE, 980, fast_cue(2), 36)
    line(235, 414, 1365, 414, gray, 2, 0.48)
    tag(800, 458, "代入 x = c₁² / (z c₂ + 2 c₁) 通分化简，得课本式 (14.31)：", mint, 1060, fast_cue(3), 28)

    box(255, 496, 1090, 138, "082032", 18)
    box(255, 496, 1090, 138, gold, 18, 2.8, 0.92)
    tag(800, 566, "Π₃ = [ (z c₂² + 2 c₁ c₂ + z² c₂²) / (z c₂ + 2 c₁) ] · R T", gold, 1030, fast_cue(3), 38)


def s14():
    # Numerical check at moderate salt c_1 = 15.0 mM: 26.0 - 20.0 = 6.0 mM -> Π_3 = 14.87 kPa
    tag(800, 164, "中等盐度复算：渗透压从十六倍（39.66 kPa）回落到六倍（14.87 kPa）", PEARL, 1180, z=36)

    box(95, 228, 665, 450, "0b283d", 20)
    box(95, 228, 665, 450, PEARL, 20, 2.4, 0.82)
    tag(428, 280, "膜两侧总溶质粒子账本（c₁ = 15.0 mM）", mint, 600, z=30)
    tag(428, 356, "左室总粒子：1.0 (P¹⁵⁻) + 20.0 (Na⁺) + 5.0 (Cl⁻) = 26.0", PEARL, 615, fast_cue(2), 25)
    tag(428, 416, "右室总粒子：10.0 (Na⁺) + 10.0 (Cl⁻) = 20.0", AMBER, 600, fast_cue(2), 26)
    line(150, 466, 705, 466, gray, 2, 0.48)
    tag(428, 520, "净粒子浓度差 Δc = 26.0 − 20.0 = 6.0 mmol/L", gold, 605, fast_cue(3), 29)
    tag(428, 578, "式 (14.31) 核验：(15 + 30 + 225) ÷ 45 = 6.0 mmol/L", SOFT_ICE, 605, fast_cue(3), 25)
    tag(428, 634, "Π₃ = 6.0 × R T = 14.87 kPa（中性值的 6 倍）", gold, 605, fast_cue(4), 28)

    box(805, 228, 700, 450, "0c2c42", 20)
    box(805, 228, 700, 450, gold, 20, 2.4, 0.82)
    tag(1155, 280, "三种情况的渗透压台阶对比（25 ℃）", ice, 620, z=30)

    # Exact 16 : 6 : 1 bar widths (256 px : 96 px : 16 px) matching Shot 6 scale
    rows = [
        ("无盐 Π₂ (c₁ = 0)", 39.66, 256, red, 370),
        ("加盐 Π₃ (15 mM)", 14.87, 96, PEARL, 468),
        ("中性 Π₁ (等电点)", 2.48, 16, AMBER, 566),
    ]
    for lbl, val, bw, col, ry in rows:
        tag(930, ry, lbl, SOFT_ICE, 200, z=25)
        box(1045, ry - 18, bw, 36, col, 6, a=0.88)
        txt(1045 + bw + 16, ry, f"{val:.2f} kPa", 25, col, -1, 1, maxw=165)
    tag(1155, 636, "继续加大外盐浓度 c₁，额外渗透压还会往哪走？", mint, 620, fast_cue(4), 25)


def s15():
    # Core quantitative curve: Π_3 / (c_2 R T) vs c_1 showing Eq. (14.32) low-salt & Eq. (14.33) high-salt limits
    tag(800, 160, "式 (14.32) 与式 (14.33)：从低盐十六倍平台滑向高盐真实基线", mint, 1140, z=38)

    xy = graph(
        155, 608, 650, 355,
        [(0, "0"), (150, "150"), (300, "300"), (450, "450"), (600, "600")],
        [(1, "1"), (6, "6"), (11, "11"), (16, "16")],
        "右室初始盐浓度 c₁ / (mmol·L⁻¹)", "渗透压倍数 Π₃ / (c₂RT)", 0, 600, 0, 17,
    )

    # Asymptotic baseline Π_1 = c_2 R T (ratio = 1.0)
    x0, y1 = xy(0, 1.0)
    x1, _ = xy(600, 1.0)
    dash(x0, y1, x1, y1, AMBER, 2.6, 0.85)
    tag(*xy(455, 2.3), "式 (14.33) 极限：Π₃ ≈ c₂RT (1×)", AMBER, 310, z=24)

    # Main decay curve
    pts = []
    for k in range(0, 121):
        c1 = 600.0 * ((k / 120.0) ** 2)
        ratio = m.equal_volume_state(c1, 1.0, 15.0)["ratio_to_pi1"]
        pts.append(xy(c1, ratio))
    ribbon(pts, PEARL, 4.5)

    point(*xy(0, 16.0), red, 10)
    txt(*xy(34, 15.8), "式 (14.32)：c₁ ≪ zc₂ → (z+1)c₂RT", 23, red, -1, 1, maxw=360)
    point(*xy(15.0, 6.0), gold, 10)
    txt(*xy(36, 6.2), "c₁ = 15 mM (6.0×)", 24, gold, -1, 1, maxw=240)

    # Strictly sync state dot & c_now readout to spoken clauses:
    # Cues 1-2: baseline 15.0 mM; Cues 3-5 (low-salt limit): 15.0 -> 0.5 mM; Cues 6-8 (high-salt limit): 15.0 -> 500.0 mM
    if cue(6) > 0:
        c_now = 15.0 + 485.0 * during(6, 8)
    elif cue(3) > 0:
        c_now = 15.0 - 14.5 * during(3, 5)
    else:
        c_now = 15.0
    r_now = m.equal_volume_state(c_now, 1.0, 15.0)["ratio_to_pi1"]
    point(*xy(c_now, r_now), PEARL, 11)

    box(885, 226, 620, 444, "0c2c42", 20)
    box(885, 226, 620, 444, gold, 20, 2.4, 0.82)
    tag(1195, 278, "课本第 490 页两个经典近似", gold, 550, z=31)
    tag(1195, 350, "低盐极限（c₁ ≪ z c₂）· 式 (14.32)", red, 555, fast_cue(3), 28)
    tag(1195, 398, "Π₃ ≈ (z + 1) c₂ R T（摩尔质量严重偏低）", SOFT_ICE, 565, fast_cue(3), 25)
    line(935, 446, 1455, 446, gray, 1.8, 0.48)
    tag(1195, 496, "高盐极限（c₁ ≫ z c₂）· 式 (14.33)", AMBER, 555, fast_cue(6), 28)
    tag(1195, 546, "Π₃ ≈ c₂ R T（与等电点中性公式相同！）", PEARL, 565, fast_cue(6), 26)
    tag(1195, 616, f"当前 c₁ = {c_now:5.1f} mM  →  倍数 {r_now:4.2f}×", gold, 560, z=28)


def s16():
    # Experimental application: adding abundant small electrolyte accurately measures M_n without coagulation
    tag(800, 164, "实验设计妙招：外加足量小分子盐，准确测出聚电解质摩尔质量", gold, 1160, z=37)

    box(95, 230, 665, 446, "0b283d", 20)
    box(95, 230, 665, 446, red, 20, 2.3, 0.78)
    tag(428, 282, "方案 A：硬调 pH 到等电点（z = 0）", red, 580, z=31)
    box(155, 338, 545, 150, "082032", 14)
    # Coagulated protein clumps at bottom of cell
    for cx, cy in [(310, 448), (342, 456), (326, 430), (495, 452), (522, 442), (510, 460)]:
        dot(cx, cy, 16, AMBER, a=0.78)
    tag(428, 376, "失去电荷排斥，蛋白质聚团沉淀", AMBER, 490, z=26)
    tag(428, 544, "大分子稀溶液本来渗透压就小", SOFT_ICE, 580, fast_cue(3), 27)
    tag(428, 602, "一旦凝聚析出，浓度失真、实验误差极大", red, 590, fast_cue(3), 26)

    box(810, 230, 695, 446, "0c2c42", 20)
    box(810, 230, 695, 446, PEARL, 20, 2.5, 0.86)
    tag(1158, 282, "方案 B：加较多小分子盐（课本第 490 页推荐）", PEARL, 630, z=30)
    box(865, 338, 585, 150, "082032", 14)
    tag(1158, 382, "c₁ = 500 mM：Δc = 1.22 mM，Π₃ = 3.03 kPa", gold, 540, fast_cue(2), 28)
    tag(1158, 438, "c₁ = 1500 mM：Δc = 1.07 mM → 贴近 c₂ = 1.00 mM", PEARL, 550, fast_cue(2), 26)
    tag(1158, 544, "蛋白质保持带电稳定溶解，唐南额外项被高盐压平", ice, 625, fast_cue(3), 26)
    tag(1158, 602, "直接套用不解离渗透压式 (Π/ρ → c→0) 测准数均摩尔质量", gold, 635, fast_cue(4), 24)


def s17():
    # Real-life application (pcx-776): Superabsorbent polyacrylate hydrogel bead shrinks upon adding salt
    tag(800, 164, "生活里的唐南平衡：为什么一撮食盐能让吸水胶珠缩回去？", PEARL, 1140, z=38)

    # Left dish: pure water -> huge Donnan counterion osmotic pressure swells bead
    with layer(420, 452):
        box(-315, -222, 630, 446, "0b283d", 20)
        box(-315, -222, 630, 446, PEARL, 20, 2.3, 0.80)
        tag(0, -174, "左盘：泡在清水里的聚丙烯酸钠胶珠", PEARL, 560, z=30)
        box(-210, 86, 420, 26, "1d4c66", 10)
        dot(0, 2, 92, PEARL, a=0.38)
        dot(0, 2, 92, PEARL, 3.5, 0.92)
        for k in range(8):
            ang = 2 * pi * k / 8.0
            tag(48 * cos(ang), 2 + 48 * sin(ang), "−", ice, 28, z=22)
            point(26 * cos(ang + 0.4), 2 + 26 * sin(ang + 0.4), gold, 5)
        tag(0, 146, "网上固定负电留住大批 Na⁺", gold, 540, z=27)
        tag(0, 188, "巨大内外离子压差驱动水涌入，撑得滚圆", SOFT_ICE, 560, z=24)

    # Right dish: salt water -> external salt swamps Δc_ion, bead expels water and shrinks
    with layer(1180, 452, opacity=max(0.3, fast_cue(3))):
        box(-315, -222, 630, 446, "0c2c42", 20)
        box(-315, -222, 630, 446, gold, 20, 2.4, 0.84)
        tag(0, -174, "右盘：撒入食盐水后的同批胶珠", gold, 540, z=30)
        box(-210, 86, 420, 26, "1d4c66", 10)
        # Expelled ring of water around shrunken bead base
        poly([(-135, 86), (135, 86), (115, 74), (-115, 74)], blue, a=0.55)
        r_sh = 92 - int(34 * max(0.35, during(3, 5)))
        dot(0, 86 - r_sh, r_sh, AMBER, a=0.42)
        dot(0, 86 - r_sh, r_sh, gold, 3.5, 0.95)
        arrow_r(-r_sh - 8, 28, -r_sh - 56, 28, blue, 3.4, 10)
        arrow_r(r_sh + 8, 28, r_sh + 56, 28, blue, 3.4, 10)
        tag(0, 146, "外盐升高 → 胶内外离子浓度差骤减", PEARL, 540, z=27)
        tag(0, 188, "吸水驱动力折落，胶珠吐出一圈亮水缩矮", SOFT_ICE, 560, z=24)


def s18():
    # Physiology & History: 1911 F. G. Donnan, plasma colloid osmotic pressure & tissue edema
    tag(800, 164, "生理与科学史：1911 年 Donnan 膜平衡与血浆胶体渗透压", mint, 1140, z=38)

    box(95, 228, 745, 448, "0b283d", 20)
    box(95, 228, 745, 448, PEARL, 20, 2.3, 0.80)
    tag(468, 278, "毛细血管半透壁：血浆白蛋白锁住血管水分", PEARL, 670, z=30)

    # Capillary tube cross-section
    box(155, 346, 625, 136, "2a1c2e", 16)
    dash(155, 346, 780, 346, red, 3.0, 0.85)
    dash(155, 482, 780, 482, red, 3.0, 0.85)
    for px in (245, 385, 535, 675):
        dot(px, 414, 22, PEARL, a=0.88)
        tag(px, 414, "Alb⁻", "061826", 56, z=18)
        point(px + 28, 386, gold, 5)
        point(px - 26, 442, gold, 5)
    arrow_r(360, 532, 360, 474, blue, 3.8, 11)
    arrow_r(575, 532, 575, 474, blue, 3.8, 11)
    tag(468, 566, "带负电血浆蛋白 + 唐南反离子 → 贡献约 3.3 kPa 胶体渗透压", gold, 685, fast_cue(2), 24)
    tag(468, 622, "血浆蛋白大量流失时：吸水力不足 → 水分滞留组织间隙引发水肿", red, 690, fast_cue(3), 23)

    box(885, 228, 620, 448, "0c2c42", 20)
    box(885, 228, 620, 448, gold, 20, 2.4, 0.82)
    tag(1195, 282, "1911 年 · Frederick G. Donnan", gold, 550, z=32)
    tag(1195, 364, "从热力学化学势与电中性出发", ice, 550, fast_cue(2), 28)
    tag(1195, 418, "首次定量解开生物膜、皮革染色", SOFT_ICE, 550, fast_cue(2), 27)
    tag(1195, 468, "与蛋白质透析中的小离子不均分布", SOFT_ICE, 550, fast_cue(2), 27)
    line(940, 522, 1450, 522, gray, 1.8, 0.48)
    tag(1195, 576, "成为细胞静息膜电势、离子交换膜", PEARL, 555, fast_cue(3), 26)
    tag(1195, 624, "与聚电解质物理化学的共同基石", PEARL, 555, fast_cue(3), 26)


def s19():
    # Three strict validity boundaries / counterexamples
    tag(800, 164, "套用唐南公式前，先核对这三条适用边界", gold, 1080, z=39)

    cards = [
        (
            310, AMBER, "边界 ①：体积是否锁定？",
            "等体积式 x = c₁²/(zc₂+2c₁)",
            "假定左右液室刚性锁容不变",
            "柔性透析袋若吸水鼓胀变稀",
            "须按平衡后的终态体积重算浓度",
            1,
        ),
        (
            800, PEARL, "边界 ②：是否仍算理想稀溶液？",
            "推导时设全部离子活度因子 γ = 1",
            "且忽略大分子第二维里项 A₂ρ²",
            "高浓盐区离子强度大、甚至盐析时",
            "须引入活度修正与 Π/ρ 外推截距",
            3,
        ),
        (
            1290, red, "边界 ③：半透膜是否严密拦大分子？",
            "全部差额都靠 Pᶻ⁻ 过不了膜",
            "若膜孔过大或大分子降解漏出",
            "两侧固定电荷差随时间慢慢抹平",
            "小离子终将回到左右完全均分",
            5,
        ),
    ]
    for cx, col, head, l1, l2, l3, l4, ck in cards:
        with layer(cx, 452, opacity=max(0.28, fast_cue(ck))):
            box(-218, -222, 436, 446, "0b283d", 20)
            box(-218, -222, 436, 446, col, 20, 2.4, 0.84)
            tag(0, -168, head, col, 390, z=30)
            line(-175, -122, 175, -122, gray, 1.8, 0.48)
            tag(0, -64, l1, ice, 390, z=25)
            tag(0, -10, l2, SOFT_ICE, 390, z=24)
            line(-160, 44, 160, 44, gray, 1.5, 0.40)
            tag(0, 102, l3, gold, 390, z=25)
            tag(0, 158, l4, col, 395, z=25)


def s20():
    two_pools_stage(answered=True, show_right_panel=True)


def s21():
    # Positive-order narrative bridge directly into EP148 (*§14.12 流变学简介)!
    # Keep bottom <= 644 so closing_note() at bottom never overlaps!
    tag(800, 164, "从静止盐水里的聚电解质，走进外力推动的流变学", mint, 1120, z=38)

    # Left: Resting polyelectrolyte & colloid dispersion from §14.11
    box(95, 228, 610, 410, "0b283d", 20)
    box(95, 228, 610, 410, PEARL, 20, 2.3, 0.78)
    tag(400, 276, "本节 §14.11：静止态的膜平衡与渗透压", PEARL, 550, z=29)
    chain = [(165 + k * 46, 418 + (20 if k % 2 == 0 else -20)) for k in range(11)]
    ribbon(chain, PEARL, 4.5)
    for px, py in chain[1::2]:
        dot(px, py, 10, gold, a=0.9)
    tag(400, 514, "盐浓度调控大分子链的电荷屏蔽与舒展形态", gold, 555, z=25)
    tag(400, 576, "一旦把大分子与胶体乳液夹进两块板间推动呢？", SOFT_ICE, 555, z=25)

    # Right: Preview of EP148 (*§14.12 Rheology: 0.50 mm parallel plates, 4x speed: honey 0.80 N vs sunscreen ? N)
    with layer(opacity=max(0.35, fast_cue(3))):
        box(755, 228, 750, 410, "0c2c42", 20)
        box(755, 228, 750, 410, gold, 20, 2.5, 0.88)
        tag(1130, 276, "下一集 EP148 · *§14.12 流变学简介", gold, 680, z=31)

        # Mini honey plate vs mini sunscreen plate
        box(815, 336, 280, 142, "082032", 14)
        poly([(845, 386), (1065, 386), (1045, 430), (825, 430)], AMBER, a=0.52)
        box(840, 374, 230, 12, "c5deea", 3)
        box(820, 430, 235, 12, "3c5a6e", 3)
        tag(955, 354, "无晶蜂蜜：0.20 → 0.80 N", AMBER, 255, z=23)
        tag(955, 458, "提速 4 倍 · 拉力翻 4 倍", SOFT_ICE, 250, z=21)

        box(1155, 336, 290, 142, "082032", 14)
        poly([(1185, 386), (1415, 386), (1395, 430), (1165, 430)], PEARL, a=0.52)
        box(1180, 374, 240, 12, "c5deea", 3)
        box(1160, 430, 245, 12, "3c5a6e", 3)
        tag(1300, 354, "防晒乳液：0.20 → ? N", PEARL, 265, z=24)
        tag(1300, 458, "提速 4 倍 · 也会翻 4 倍吗？", gold, 265, z=22)

        tag(1130, 536, "推快四倍，蜂蜜和防晒乳的阻力都翻四倍吗？", ice, 695, fast_cue(4), 31)
        tag(1130, 592, "半毫米平行板剪切 · 进入胶体与大分子的流动世界", SOFT_ICE, 685, fast_cue(4), 24)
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
    txt(526, 110, f"胶体与界面　{PLAN['section']} 唐南平衡与渗透压", 36, ice, -1)
    txt(1502, 109, f"EP. {NUMBER:03}", 35, gray, 1, 1)
    line(98, 178, 1500, 178, gray, 2, 0.46)
    one, two, question = PLAN["cover"]
    txt(92, 328, one, 108, ice, -1, 1, maxw=760, serif=True)
    txt(92, 505, two, 104, gold, -1, 1, maxw=768, serif=True)
    line(100, 615, 834, 615, gray, 2, 0.52)
    txt(98, 713, question, 38, ice, -1, 1, maxw=750)

    tag(1222, 232, "右室同加 15.0 mM NaCl · 静置到平衡", mint, 560, z=32)
    with layer(1056, 494, 0.76):
        membrane_cell(0, 0, "中性蛋白池", "等体积半透膜池", AMBER, "7.5 mM", "7.5 mM", ask=False, charged=False)
    with layer(1388, 494, 0.76):
        membrane_cell(0, 0, "带电蛋白池", "聚电解质溶液", PEARL, "? mM", "? mM", ask=True, charged=True)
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

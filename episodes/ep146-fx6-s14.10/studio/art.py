"""第 146 集（§14.10 大分子溶液）· 原创动画（第六版下册第 480–488 页）。

请从本集目录 `episodes/ep146-fx6-s14.10` 运行。每镜仅使用镜内局部时间，不依赖上一镜状态。
"""

from math import atan2, cos, log10, pi, sin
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
CORAL = "f07a56"

PURE = m.binary_blend_state(0.0, 100.0, alpha=0.70)
CASE_SHORT = m.binary_blend_state(1.0, 1.0, alpha=0.70)
CASE_LONG = m.binary_blend_state(1.0, 10000.0, alpha=0.70)


def fast_cue(which=1):
    """Ensure fixed readings and callouts reach full opacity on the first spoken frame."""
    return cue(which, seconds=0.14, advance=0.16)


def patch_header():
    if not getattr(g, "voiced_cut", False):
        txt(1215, 65, "无声校读版", 23, g.sub, 1, 1)


def arrow_r(x0, y0, x1, y1, q=gold, w=4.0, head=13, a=1.0):
    line(x0, y0, x1, y1, q, w, a)
    ang = atan2(y1 - y0, x1 - x0)
    p1 = (x1 - head * cos(ang - 0.48), y1 - head * sin(ang - 0.48))
    p2 = (x1 - head * cos(ang + 0.48), y1 - head * sin(ang + 0.48))
    poly([(x1, y1), p1, p2], q, a=a)


def draw_coil(cx, cy, rad=34, lobes=5, phase=0.0, q=gold, w=3.4, a=1.0, head_dot=False):
    """Draw a smooth single-molecule polymer random coil without phase boundary."""
    pts = []
    steps = 44
    for k in range(steps + 1):
        th = 2.0 * pi * k / steps * 1.35 + phase
        rr = rad * (0.56 + 0.36 * sin(lobes * th * 0.72 + phase))
        px = cx + rr * cos(th)
        py = cy + 0.76 * rr * sin(th + 0.35)
        pts.append((px, py))
    path(pts, q, w, a)
    if head_dot and pts:
        dot(pts[0][0], pts[0][1], 5.2, AMBER, 0, a)


def draw_blue_grid_beaker(x, y, w, h, add_short=False, hazy=False):
    """Transparent polymer solution beaker sitting over a sharp blue grid (pcx-766 motif)."""
    gx0, gy0, gw, gh = x + 22, y + 26, w - 44, h - 42
    box(gx0, gy0, gw, gh, "071b2c", 14)
    grid_a = 0.14 if hazy else 0.46
    for vx in range(int(gx0) + 26, int(gx0 + gw), 32):
        line(vx, gy0 + 8, vx, gy0 + gh - 8, "3ca4dc", 1.6, grid_a)
    for hy in range(int(gy0) + 24, int(gy0 + gh), 32):
        line(gx0 + 8, hy, gx0 + gw - 8, hy, "3ca4dc", 1.6, grid_a)

    liq_top = gy0 + 28
    box(gx0 + 4, liq_top, gw - 8, gy0 + gh - liq_top - 4, "165c82", 10, a=0.22 if not hazy else 0.58)
    line(gx0 + 6, liq_top, gx0 + gw - 6, liq_top, GLASS, 2.5, 0.78)
    box(gx0, gy0, gw, gh, "8bc4d8", 14, l=3.0, a=0.72)

    if hazy:
        centers = [
            (gx0 + gw * 0.24, liq_top + 48),
            (gx0 + gw * 0.54, liq_top + 68),
            (gx0 + gw * 0.77, liq_top + 44),
            (gx0 + gw * 0.36, liq_top + 118),
            (gx0 + gw * 0.67, liq_top + 122),
        ]
        for cx, cy in centers:
            dot(cx, cy, 19, "d8e6ee", 0, 0.82)
            dot(cx, cy, 19, gold, 2.5, 0.92)
            for j in range(5):
                ang = j * 2 * pi / 5
                dot(cx + 8 * cos(ang), cy + 8 * sin(ang), 3.6, navy, 0, 0.75)
        return

    wob = 0.16 * sin(g.T * 1.4)
    coils = [
        (gx0 + gw * 0.23, liq_top + 48, 26, 0.3 + wob),
        (gx0 + gw * 0.52, liq_top + 56, 28, 1.4 - wob),
        (gx0 + gw * 0.79, liq_top + 48, 25, 2.5 + wob),
        (gx0 + gw * 0.35, liq_top + 112, 27, 3.6 - wob),
        (gx0 + gw * 0.68, liq_top + 114, 26, 4.7 + wob),
    ]
    for cx, cy, rr, ph in coils:
        draw_coil(cx, cy, rr, 5, ph, PEARL, 3.1, 0.92, head_dot=True)

    if add_short:
        shorts = [
            (gx0 + gw * 0.16, liq_top + 86),
            (gx0 + gw * 0.42, liq_top + 34),
            (gx0 + gw * 0.62, liq_top + 86),
            (gx0 + gw * 0.86, liq_top + 96),
            (gx0 + gw * 0.22, liq_top + 132),
            (gx0 + gw * 0.52, liq_top + 136),
        ]
        for sx, sy in shorts:
            line(sx - 8, sy - 3, sx + 8, sy + 3, gold, 3.6, 0.96)
            dot(sx - 8, sy - 3, 4.0, CORAL, 0, 0.96)


def draw_two_bottles_scene(y_top=128, card_h=454, stage_reveal=True, solved=False):
    """Shared two-bottle comparison for Shots 1, 2, 20."""
    a_pure = fast_cue(4) if stage_reveal else 1.0
    a_mm2 = fast_cue(6) if stage_reveal else 1.0
    a_mn2 = fast_cue(7) if stage_reveal else 1.0

    lx, lw = 88, 690
    box(lx, y_top, lw, card_h, "0d2438", 20)
    box(lx, y_top, lw, card_h, PEARL, 20, l=2.5, a=0.55)
    txt(lx + lw / 2, y_top + 36, "甲瓶 · 纯均一长链透明胶液", 29, PEARL, b=1)
    txt(lx + lw / 2, y_top + 72, "100 g 主链（M₁ = 100 kg/mol，1.00 mmol）", 23, SOFT_ICE, b=1)
    draw_blue_grid_beaker(lx + 36, y_top + 92, lw - 72, 210, add_short=False, hazy=False)

    ry = y_top + 318
    box(lx + 26, ry, 308, 114, "081928", 14, a=a_pure)
    box(lx + 26, ry, 308, 114, PEARL, 14, l=2, a=0.5 * a_pure)
    txt(lx + 180, ry + 34, "光散射（质均 Mₘ）", 22, SOFT_ICE, b=1, a=a_pure)
    txt(lx + 180, ry + 80, "100.0 kg/mol", 32, PEARL, b=1, a=a_pure)

    box(lx + 356, ry, 308, 114, "081928", 14, a=a_pure)
    box(lx + 356, ry, 308, 114, PEARL, 14, l=2, a=0.5 * a_pure)
    txt(lx + 510, ry + 34, "渗透压（数均 Mₙ）", 22, SOFT_ICE, b=1, a=a_pure)
    txt(lx + 510, ry + 80, "100.0 kg/mol", 32, PEARL, b=1, a=a_pure)

    rx, rw = 822, 690
    box(rx, y_top, rw, card_h, "0d2438", 20)
    box(rx, y_top, rw, card_h, gold, 20, l=2.8, a=0.78)
    txt(rx + rw / 2, y_top + 36, "乙瓶 · 只掺 1 g 短链（质量 0.99%）", 29, gold, b=1)
    txt(rx + rw / 2, y_top + 72, "100 g 主链 + 1 g 短链（M₂ = 1.0 kg/mol）", 23, SOFT_ICE, b=1)
    draw_blue_grid_beaker(rx + 36, y_top + 92, rw - 72, 210, add_short=True, hazy=False)

    box(rx + 26, ry, 308, 114, "081928", 14, a=a_mm2)
    box(rx + 26, ry, 308, 114, PEARL, 14, l=2, a=0.6 * a_mm2)
    txt(rx + 180, ry + 34, "光散射（质均 Mₘ）", 22, SOFT_ICE, b=1, a=a_mm2)
    txt(rx + 180, ry + 80, f"{CASE_SHORT['mm']:.2f} kg/mol", 32, PEARL, b=1, a=a_mm2)

    q_mn = CORAL if solved else gold
    box(rx + 356, ry, 308, 114, "1c1824" if solved else "081928", 14, a=a_mn2)
    box(rx + 356, ry, 308, 114, q_mn, 14, l=2.8, a=0.9 * a_mn2)
    txt(rx + 510, ry + 34, "渗透压（数均 Mₙ）", 22, SOFT_ICE, b=1, a=a_mn2)
    val_txt = f"{CASE_SHORT['mn']:.1f} kg/mol" if solved else "? kg/mol"
    txt(rx + 510, ry + 80, val_txt, 34, q_mn, b=1, a=a_mn2)


def s01():
    """镜 1：两瓶透明胶液，100 g 主链 vs 只掺 1 g 短链，提出数均读数问题。"""
    patch_header()
    draw_two_bottles_scene(y_top=126, card_h=454, stage_reveal=True, solved=False)

    a_bar = cue(5)
    box(88, 606, 1424, 136, "0a1f31", 18, a=0.95)
    box(88, 606, 1424, 136, gold, 18, l=2, a=0.55 * a_bar)
    txt(800, 650, "两瓶胶液同样清澈见底（蓝格无雾化），掺入的短链按质量算还不到 1%", 29, ice, b=1)
    txt(800, 702, "光散射读数只从 100.0 微降到 99.02 kg/mol —— 渗透压测出的数均会是多少？", 28, gold, b=1, a=a_bar)


def s02():
    """镜 2：锁住 25 ℃ 良溶剂与零浓度外推条件，并列两种猜法留白。"""
    # Dedicated non-overlapping top condition banner strictly inside y = 128..174 (y >= 118, 390px legible!)
    a1 = fast_cue(1)
    box(88, 128, 1424, 46, "102d44", 14, a=0.35 + 0.65 * a1)
    box(88, 128, 1424, 46, PEARL, 14, l=2, a=0.75 * a1)
    txt(800, 151, "锁定条件：25 ℃ 恒温  ·  同一良溶剂真溶液  ·  ρ → 0 零浓度外推", 26, PEARL, b=1)

    # Keep all Shot 1 readings steady (stage_reveal=False) across cut, scaled cleanly into y = 184..582
    with layer(80, 184, 0.90):
        draw_two_bottles_scene(y_top=0, card_h=442, stage_reveal=False, solved=False)

    a_g1 = cue(4)
    a_g2 = cue(6)
    box(88, 594, 690, 152, "0b2236", 18, a=0.30 + 0.70 * a_g1)
    box(88, 594, 690, 152, PEARL, 18, l=2.5, a=0.80 * a_g1)
    txt(433, 636, "猜法一：也贴近 99 kg/mol", 31, PEARL, b=1, a=0.35 + 0.65 * a_g1)
    txt(433, 682, "毕竟短链只有 1 g，占总质量 0.99%", 24, SOFT_ICE, b=1, a=a_g1)
    txt(433, 718, "对平均值应该只是挠痒痒？", 22, g.sub, a=a_g1)

    box(822, 594, 690, 152, "1c1a27", 18, a=0.30 + 0.70 * a_g2)
    box(822, 594, 690, 152, CORAL, 18, l=2.8, a=0.88 * a_g2)
    txt(1167, 636, "猜法二：直接掉一半（约 50 kg/mol）", 31, CORAL, b=1, a=0.35 + 0.65 * a_g2)
    txt(1167, 682, "短链个头只有主链百分之一，条数可不少", 24, SOFT_ICE, b=1, a=a_g2)
    txt(1167, 718, "渗透压数的究竟是克数还是条数？", 22, gold, b=1, a=a_g2)


def s03():
    """镜 3：米色书页路标（第六版下册 §14.10，pp. 480–488）与 Staudinger 大分子界定。"""
    # Left: Beige textbook signpost (only textbook, section, title, pages + subtle text rules)
    box(102, 206, 596, 456, "efe4cf", 22)
    box(102, 206, 596, 456, "8f7450", 22, 3, 0.78)
    tag(400, 272, "傅献彩《物理化学》第六版下册", "5b452a", 520, z=28)
    line(162, 312, 638, 312, "b49d79", 2)
    tag(400, 382, "§14.10  大分子溶液", "1a2a36", 520, z=42)
    tag(400, 454, "第十四章　胶体分散系统和大分子溶液", "3a4a56", 530, z=25)
    tag(400, 514, "印刷页：第 480 – 488 页", "7a5628", 500, z=29)
    line(182, 570, 618, 570, "c5b397", 3.2)
    line(222, 598, 578, 598, "cfc0a7", 3.2)

    # Right: Staudinger M_r > 10^4 scale & natural/synthetic macromolecules on paper card
    rx, ry, rw, rh = 744, 206, 756, 456
    box(rx, ry, rw, rh, "f4ecdc", 22)
    box(rx, ry, rw, rh, "247488", 22, 3, 0.75)
    a3 = fast_cue(3)
    a4 = fast_cue(4)
    a5 = fast_cue(5)
    tag(rx + rw / 2, ry + 48, "Staudinger 大分子界定：相对分子质量 > 10⁴", "184c5e", 680, z=31)

    ax0, ax1, ay = rx + 64, rx + rw - 64, ry + 148
    line(ax0, ay, ax1, ay, "5b452a", 3.5)
    ticks = [
        (0.0, "10²", "小分子 < 500"),
        (0.42, "10⁴", "大分子门槛"),
        (0.72, "10⁵", "合成树脂/化纤"),
        (1.0, "10⁷", "几百万巨链"),
    ]
    for frac, top_lbl, bot_lbl in ticks:
        tx = ax0 + frac * (ax1 - ax0)
        qc = "9c431b" if frac >= 0.42 else "184c5e"
        line(tx, ay - 12, tx, ay + 12, qc, 3.2)
        tag(tx, ay - 30, top_lbl, qc, 120, z=24)
        tag(tx, ay + 32, bot_lbl, "3a4a56", 155, z=20)
    box(ax0, ay - 6, (ax1 - ax0) * 0.36, 12, "247488", 5, a=0.55 * a3)
    box(ax0 + (ax1 - ax0) * 0.42, ay - 6, (ax1 - ax0) * 0.58, 12, "c96b22", 5, a=0.75 * a4)

    box(rx + 36, ry + 232, 326, 192, "ebe0c9", 16, a=a5)
    box(rx + 36, ry + 232, 326, 192, "247488", 16, 2, 0.7 * a5)
    tag(rx + 199, ry + 268, "天然生物大分子", "184c5e", 290, a5, 26)
    tag(rx + 199, ry + 318, "蛋白质 · 核酸 · 淀粉", "1f2d38", 290, a5, 22)
    tag(rx + 199, ry + 362, "纤维素 · 天然橡胶", "1f2d38", 290, a5, 22)

    box(rx + 394, ry + 232, 326, 192, "ebe0c9", 16, a=a5)
    box(rx + 394, ry + 232, 326, 192, "9c6b30", 16, 2, 0.75 * a5)
    tag(rx + 557, ry + 268, "人工合成聚合物", "8a431b", 290, a5, 26)
    tag(rx + 557, ry + 318, "1909 酚醛树脂 → 合成橡胶", "1f2d38", 295, a5, 21)
    tag(rx + 557, ry + 362, "合成树脂、化纤与功能高分子", "1f2d38", 295, a5, 21)


def s04():
    """镜 4：同样 1–100 nm，憎液溶胶有相界面强散射 vs 大分子单分子线团无界面真溶液。"""
    # Both cards visible from frame 0 so spoken clause [1] immediately shows the 1–100 nm macromolecular coil!
    a3 = fast_cue(3)
    a6 = cue(6)

    lx, ly, lw, lh = 88, 132, 686, 610
    box(lx, ly, lw, lh, "0d2235", 20)
    box(lx, ly, lw, lh, CORAL, 20, l=2.4, a=0.68)
    txt(lx + lw / 2, ly + 42, "憎液溶胶 · 粒子 1–100 nm", 30, CORAL, b=1)
    txt(lx + lw / 2, ly + 80, "成千上万小分子抱团 → 有清晰相界面", 24, SOFT_ICE, b=1)
    draw_blue_grid_beaker(lx + 44, ly + 105, lw - 88, 250, add_short=False, hazy=True)
    poly([(lx + 52, ly + 225), (lx + lw - 52, ly + 188), (lx + lw - 52, ly + 266)], gold, 0, 0.34)
    txt(lx + lw / 2, ly + 398, "强丁达尔光锥 · 蓝格发雾模糊", 27, gold, b=1)
    txt(lx + lw / 2, ly + 452, "• 多相高表面能：热力学不稳定系统", 24, ice)
    txt(lx + lw / 2, ly + 498, "• 加少量电解质即不可逆聚沉", 24, SOFT_ICE)
    box(lx + 80, ly + 534, lw - 160, 50, "281822", 12)
    txt(lx + lw / 2, ly + 560, "本质：多分子聚集体 + 固液/液液相界面", 23, CORAL, b=1)

    rx, ry, rw, rh = 826, 132, 686, 610
    box(rx, ry, rw, rh, "0d2235", 20)
    box(rx, ry, rw, rh, PEARL, 20, l=2.6, a=0.82)
    txt(rx + rw / 2, ry + 42, "大分子良溶剂溶液 · 线团 1–100 nm", 30, PEARL, b=1)
    txt(rx + rw / 2, ry + 80, "一条长链就是一个分子 → 与溶剂无相界面", 24, SOFT_ICE, b=1)
    draw_blue_grid_beaker(rx + 44, ry + 105, rw - 88, 250, add_short=False, hazy=False)
    line(rx + 52, ry + 228, rx + rw - 52, ry + 228, gold, 3, 0.16)
    txt(rx + rw / 2, ry + 398, "散射极微弱 · 蓝格清澈见底", 27, PEARL, b=1, a=0.40 + 0.60 * a3)
    txt(rx + rw / 2, ry + 452, "• 单分子溶剂化穿插：热力学稳定真溶液", 24, ice, a=0.35 + 0.65 * a6)
    txt(rx + rw / 2, ry + 498, "• 盐析沉淀后再加良溶剂可自动复溶", 24, SOFT_ICE, a=0.35 + 0.65 * a6)
    box(rx + 80, ry + 534, rw - 160, 50, "082b34", 12, a=0.40 + 0.60 * a6)
    txt(rx + rw / 2, ry + 560, "本质：单分子真溶液（非多相亲液溶胶）", 23, PEARL, b=1, a=0.40 + 0.60 * a6)


def s05():
    """镜 5：完整重绘课本表 14.10（三类分散系统 8 项性质比较，突出大分子双重性）。"""
    patch_header()
    tx0, ty0, tw, th = 86, 126, 1428, 622
    box(tx0, ty0, tw, th, "0b2033", 20)
    box(tx0, ty0, tw, th, gold, 20, l=2.2, a=0.55)
    txt(800, ty0 + 34, "课本表 14.10　憎液胶体、大分子溶液和小分子溶液性质的比较（第 481 页）", 27, gold, b=1)

    cols_x = [tx0 + 165, tx0 + 505, tx0 + 915, tx0 + 1275]
    headers = ["比较性质", "憎液胶体", "大分子溶液（双重性）", "小分子溶液"]
    hy = ty0 + 78
    box(tx0 + 20, hy - 22, tw - 40, 44, "14344f", 10)
    for cx, h_txt in zip(cols_x, headers):
        txt(cx, hy, h_txt, 23, PEARL if "双重" not in h_txt else gold, b=1)

    rows = [
        ("粒子大小", "1 ~ 100 nm", "1 ~ 100 nm（似溶胶）", "< 1 nm", "colloid"),
        ("分散相存在单元", "许多分子组成的胶粒", "单分子（似真溶液）", "单分子", "true"),
        ("能否通过半透膜", "不能", "不能（似溶胶）", "能", "colloid"),
        ("热力学稳定系统", "不是（多相不稳定）", "是（单相真溶液）", "是", "true"),
        ("丁达尔效应强弱", "强", "微弱（似真溶液）", "微弱", "true"),
        ("黏度大小", "小，与分散介质相似", "大（长链缠结阻力大）", "小，与溶剂相似", "colloid"),
        ("对外加电解质敏感度", "敏感，少量即聚沉", "不太敏感，大量才盐析", "不敏感", "true"),
        ("聚沉后再加介质复原", "不可逆", "可逆复溶（似真溶液）", "可逆", "true"),
    ]
    a_true = cue(3)
    a_col = cue(5)
    for idx, (p_name, v_sol, v_mac, v_mol, kind) in enumerate(rows):
        ry = ty0 + 128 + idx * 60
        if idx % 2 == 1:
            box(tx0 + 20, ry - 24, tw - 40, 52, "102940", 8, a=0.55)
        hi_a = a_true if kind == "true" else a_col
        hi_q = PEARL if kind == "true" else AMBER
        box(tx0 + 706, ry - 22, 418, 46, "0b333c" if kind == "true" else "2b2214", 9, a=0.85 * hi_a)
        box(tx0 + 706, ry - 22, 418, 46, hi_q, 9, l=1.8, a=0.75 * hi_a)
        txt(cols_x[0], ry, p_name, 21, SOFT_ICE, b=1)
        txt(cols_x[1], ry, v_sol, 20, g.sub)
        txt(cols_x[2], ry, v_mac, 21, hi_q, b=1)
        txt(cols_x[3], ry, v_mol, 20, SOFT_ICE)


def s06():
    """镜 6：聚合度 n 参差不齐（多分散混合体）及短链过多对纺丝、橡胶硫化的危害。"""
    a5 = cue(5)
    a6 = cue(6)

    lx, ly, lw, lh = 88, 132, 742, 610
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.2, a=0.58)
    txt(lx + lw / 2, ly + 42, "多分散性：同一瓶聚合物里聚合度 n 参差不齐", 27, PEARL, b=1)
    txt(lx + lw / 2, ly + 78, "对数尺度示意条（线型 / 支链型 / 交联型，合成条件定分布）", 21, SOFT_ICE)

    chains_demo = [
        ("短链低聚物", 20, 0.24, CORAL, "n ≈ 10 ~ 30"),
        ("中等偏短链", 50, 0.56, gold, "n ≈ 200"),
        ("主力骨架链", 88, 1.00, PEARL, "n ≈ 1000"),
        ("较长高分子", 118, 0.64, blue, "n ≈ 2500"),
        ("极少数巨链", 148, 0.22, VIOLET, "n > 8000"),
    ]
    for idx, (lbl, seg_len, wt, qc, n_txt) in enumerate(chains_demo):
        cy = ly + 150 + idx * 88
        txt(lx + 30, cy, lbl, 22, SOFT_ICE, align=-1, b=1)
        x_start = lx + 178
        # Keep max bar width <= 274 so right-hand label stays well inside lx + lw = 830!
        bar_w = seg_len * 1.82
        box(x_start, cy - 14, bar_w, 28, qc, 12, a=0.88)
        dot(x_start + 8, cy, 5, navy)
        txt(x_start + bar_w + 14, cy, f"{n_txt}（{int(wt*38)}%）", 20, qc, align=-1, b=1)

    txt(lx + lw / 2, ly + 575, "准确分级极繁琐 → 常借不同“平均摩尔质量”表征", 22, gold, b=1)

    rx, rw = 864, 648
    b5 = 0.30 + 0.70 * a5
    box(rx, 132, rw, 288, "1a1c2b", 20, a=b5)
    box(rx, 132, rw, 288, CORAL, 20, l=2.4, a=0.8 * b5)
    txt(rx + rw / 2, 178, "工程警报 ①：纤维素短链过多", 29, CORAL, b=1, a=b5)
    for k in range(4):
        yy = 232 + k * 22
        line(rx + 78, yy, rx + 250, yy, PEARL, 4, a=b5)
        line(rx + 275, yy, rx + 330, yy, CORAL, 4, a=b5)
        line(rx + 356, yy, rx + 560, yy, PEARL, 4, a=b5)
    txt(rx + rw / 2, 344, "短链搭不起连续受力骨架，拉伸易断", 24, ice, b=1, a=b5)
    txt(rx + rw / 2, 384, "课本 p. 482：不适宜做纺织纺丝原料", 22, SOFT_ICE, a=b5)

    b6 = 0.30 + 0.70 * a6
    box(rx, 454, rw, 288, "1a1c2b", 20, a=b6)
    box(rx, 454, rw, 288, gold, 20, l=2.4, a=0.8 * b6)
    txt(rx + rw / 2, 500, "工程警报 ②：天然橡胶低摩尔质量物多", 28, gold, b=1, a=b6)
    for k in range(3):
        yy = 556 + k * 28
        path([(rx + 90 + j * 38, yy + 7 * sin(j + k)) for j in range(12)], PEARL, 3.5, b6)
    for sx in (rx + 185, rx + 340, rx + 475):
        line(sx, 554, sx + 12, 614, gold, 3.5, b6)
        dot(sx + 30, 585, 6, CORAL, 0, b6)
    txt(rx + rw / 2, 666, "游离短链形成悬挂死端，消耗硫磺却不承力", 23, ice, b=1, a=b6)
    txt(rx + rw / 2, 706, "课本 p. 482：生胶的硫化交联效果显著变差", 22, SOFT_ICE, a=b6)


def s07():
    """镜 7：式 (14.23) 数均摩尔质量 Mₙ —— 按分子个数（链头）一人一票。"""
    a3 = fast_cue(3)
    a6 = cue(6)
    b3 = 0.34 + 0.66 * a3
    b6 = 0.34 + 0.66 * a6

    # Left: Chain-head voting board matching pcx-766 & spoken "100 段 vs 10 段"
    lx, ly, lw, lh = 88, 132, 664, 610
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.2, a=0.6)
    txt(lx + lw / 2, ly + 42, "按链头个数计票：一条链 = 一张选票", 28, PEARL, b=1)
    txt(lx + lw / 2, ly + 78, "不管身后拖 100 段还是 10 段，链头权重完全相同", 22, SOFT_ICE)

    box(lx + 32, ly + 114, lw - 64, 210, "081827", 16, a=b6)
    txt(lx + 52, ly + 150, "长链分子：每条 100 段（1 个链头）", 23, PEARL, align=-1, b=1, a=b6)
    draw_coil(lx + 204, ly + 238, 50, 6, 0.4, PEARL, 4.0, b6, head_dot=True)
    arrow_r(lx + 312, ly + 238, lx + 422, ly + 238, gold, 4, 13, b6)
    box(lx + 438, ly + 198, 164, 80, "1a3548", 14, a=b6)
    txt(lx + 520, ly + 238, "计 1 票", 32, gold, b=1, a=b6)

    box(lx + 32, ly + 350, lw - 64, 232, "1c1826", 16, a=b6)
    box(lx + 32, ly + 350, lw - 64, 232, CORAL, 16, l=2, a=0.78 * b6)
    txt(lx + 52, ly + 388, "短链分子：每条 10 段（也是 1 个链头）", 23, CORAL, align=-1, b=1, a=b6)
    line(lx + 162, ly + 468, lx + 242, ly + 468, CORAL, 6, b6)
    dot(lx + 162, ly + 468, 7, gold, 0, b6)
    arrow_r(lx + 312, ly + 468, lx + 422, ly + 468, CORAL, 4, 13, b6)
    box(lx + 438, ly + 428, 164, 80, "341d26", 14, a=b6)
    txt(lx + 520, ly + 468, "也计 1 票！", 30, CORAL, b=1, a=b6)
    txt(lx + lw / 2, ly + 548, "同样 1000 段：100 段一串仅 10 票，10 段一串有 100 票", 21, gold, b=1, a=b6)

    # Right: Eq. (14.23) formula card with exact non-overlapping fraction geometry!
    rx, ry, rw, rh = 784, 132, 728, 610
    box(rx, ry, rw, rh, "0c2235", 20, a=b3)
    box(rx, ry, rw, rh, gold, 20, l=2.5, a=0.78 * b3)
    txt(rx + rw / 2, ry + 46, "1. 数均摩尔质量 · 课本式 (14.23)", 30, gold, b=1, a=b3)
    txt(rx + rw / 2, ry + 82, "（画面以 Mₙ、Mₘ、M_Z、M_η 简记课本带上划线平均值）", 19, SOFT_ICE, a=b3)

    # Inner formula box: rx+32 = 816 .. rx+rw-32 = 1480 (width 664)
    box(rx + 32, ry + 106, rw - 64, 224, "071726", 16, a=b3)
    # Zone 1 (842..938): M̄ₙ =   (M sits at 842..872, overbar centered right over M at y = ry + 190!)
    line(rx + 59, ry + 190, rx + 89, ry + 190, gold, 3.2, b3)
    txt(rx + 58, ry + 218, "Mₙ =", 36, gold, align=-1, b=1, a=b3)
    # Zone 2 (956..1268): fraction bar strictly separated from both '=' signs!
    f_left, f_right = rx + 174, rx + 482
    f_mid = (f_left + f_right) / 2
    txt(f_mid, ry + 176, "N₁M₁ + N₂M₂ + ··· + NᵢMᵢ", 24, ice, b=1, a=b3)
    line(f_left, ry + 218, f_right, ry + 218, SOFT_ICE, 2.8, b3)
    txt(f_mid, ry + 258, "N₁ + N₂ + ··· + Nᵢ", 24, PEARL, b=1, a=b3)
    # Zone 3 (1286..1458 <= 1480): = ∑ xᵢ Mᵢ strictly inside inner dark box!
    txt(rx + 502, ry + 218, "= ∑ xᵢ Mᵢ", 33, gold, align=-1, b=1, a=b3)

    txt(rx + 48, ry + 388, "• Nᵢ：第 i 组分分子数（对应物质的量 nᵢ）", 23, ice, align=-1, b=1, a=b3)
    txt(rx + 48, ry + 440, "• xᵢ = Nᵢ / ∑ Nᵢ：第 i 组分的摩尔分数", 23, PEARL, align=-1, b=1, a=b3)
    txt(rx + 48, ry + 492, "• 物理实质：样品总质量 ∑ mᵢ ÷ 总物质的量 ∑ nᵢ", 23, SOFT_ICE, align=-1, b=1, a=b3)
    box(rx + 44, ry + 534, rw - 88, 54, "291a22", 12, a=b6)
    txt(rx + rw / 2, ry + 561, "特征：对低摩尔质量（短链）部分最敏感", 25, CORAL, b=1, a=b6)


def s08():
    """镜 8：式 (14.24) 质均 Mₘ、式 (14.25) Z 均 M_Z 与式 (14.26) 黏均 M_η。"""
    patch_header()
    cards = [
        (
            128,
            cue(1),
            PEARL,
            "2. 质均（重均）摩尔质量 · 式 (14.24)",
            "Mₘ = (∑ Nᵢ Mᵢ²) / (∑ Nᵢ Mᵢ) = (∑ mᵢ Mᵢ) / (∑ mᵢ) = ∑ wᵢ Mᵢ",
            "按质量分数 wᵢ = mᵢ / ∑ mᵢ 加权（一克投一票），重链话语权显著放大",
        ),
        (
            340,
            cue(6),
            VIOLET,
            "3. Z 均摩尔质量 · 式 (14.25)",
            "M_Z = (∑ Nᵢ Mᵢ³) / (∑ Nᵢ Mᵢ²) = (∑ mᵢ Mᵢ²) / (∑ mᵢ Mᵢ) = (∑ Zᵢ Mᵢ) / (∑ Zᵢ)",
            "定义 Zᵢ = mᵢ Mᵢ，按摩尔质量三次方 Nᵢ Mᵢ³ 加权，对极少数超长巨链最敏感",
        ),
        (
            552,
            cue(7),
            gold,
            "4. 黏均摩尔质量 · 式 (14.26)",
            "M_η = [ (∑ Nᵢ Mᵢ^(α+1)) / (∑ Nᵢ Mᵢ) ]^(1/α) = ( ∑ wᵢ Mᵢ^α )^(1/α)",
            "α 为特性黏度式 [η] = K M^α 指数（常见 0.5 ~ 1.0；当 α = 1 时 M_η 退化为 Mₘ）",
        ),
    ]
    for cy, ap, qc, title_s, eq_s, desc_s in cards:
        box(88, cy, 1424, 192, "0c2235", 18, a=ap)
        box(88, cy, 1424, 192, qc, 18, l=2.5, a=0.78 * ap)
        txt(126, cy + 40, title_s, 27, qc, align=-1, b=1, a=ap)
        box(122, cy + 66, 1356, 64, "071726", 12, a=ap)
        txt(800, cy + 98, eq_s, 28, ice, b=1, a=ap)
        txt(126, cy + 158, desc_s, 23, SOFT_ICE, align=-1, b=1, a=ap)


def s09():
    """镜 9：完整重绘课本表 14.11（四种平均摩尔质量及各自匹配的物理化学测定方法）。"""
    txt(800, 146, "课本表 14.11　四种平均摩尔质量与对应测定方法（第 484 页）", 30, gold, b=1)

    # Show all 4 quadrants from frame 0 at base opacity 0.34 so Table 14.11 is immediately visible on clause [1]!
    quads = [
        (88, 184, 0.34 + 0.66 * fast_cue(2), CORAL, "数均摩尔质量 Mₙ", "Mₙ = ∑ Nᵢ Mᵢ / ∑ Nᵢ = ∑ xᵢ Mᵢ", "依数性测定法（渗透压）· 端基分析法", "只数溶质粒子数或末端基团个数"),
        (820, 184, 0.34 + 0.66 * fast_cue(4), PEARL, "质均摩尔质量 Mₘ", "Mₘ = ∑ mᵢ Mᵢ / ∑ mᵢ = ∑ wᵢ Mᵢ", "光散射法（瑞利散射光强）", "散射光强正比于 ρᵢ Mᵢ，天然按质量加权"),
        (88, 476, 0.34 + 0.66 * fast_cue(6), VIOLET, "Z 均摩尔质量 M_Z", "M_Z = ∑ Nᵢ Mᵢ³ / ∑ Nᵢ Mᵢ² = ∑ Zᵢ Mᵢ / ∑ Zᵢ", "超离心沉降平衡法", "沉降浓度梯度对巨链高度敏感"),
        (820, 476, 0.34 + 0.66 * fast_cue(7), gold, "黏均摩尔质量 M_η", "M_η = ( ∑ wᵢ Mᵢ^α )^(1/α)", "毛细管黏度法（乌氏黏度计）", "测量稀溶液特性黏度 [η] = K M_η^α"),
    ]
    for qx, qy, ap, qc, head_s, eq_s, meth_s, why_s in quads:
        box(qx, qy, 692, 266, "0c2235", 20, a=ap)
        box(qx, qy, 692, 266, qc, 20, l=2.6, a=0.82 * ap)
        txt(qx + 34, qy + 44, head_s, 29, qc, align=-1, b=1, a=ap)
        box(qx + 30, qy + 72, 632, 60, "071726", 12, a=ap)
        txt(qx + 346, qy + 102, eq_s, 24, ice, b=1, a=ap)
        txt(qx + 34, qy + 172, "测定尺子：" + meth_s, 24, qc, align=-1, b=1, a=ap)
        txt(qx + 34, qy + 220, "物理依据：" + why_s, 22, SOFT_ICE, align=-1, a=ap)


def s10():
    """镜 10：揭晓课本例 14.2(1) —— 1 g 短链分子数追平 100 g 主链，Mₙ 直接腰斩到 50.5！"""
    # Reveal 1.0 mmol on fast_cue(2) right when spoken clause [2] says "一百克主链是一毫摩尔"!
    a2 = fast_cue(2)
    a5 = fast_cue(5)
    a6 = cue(6)

    lx, ly, lw, lh = 88, 130, 636, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, CORAL, 20, l=2.5, a=0.75)
    txt(lx + lw / 2, ly + 42, "课本例 14.2(1)　掺入 1 g 短链（1.0 kg/mol）", 27, gold, b=1)

    box(lx + 28, ly + 78, lw - 56, 174, "071726", 14)
    txt(lx + 48, ly + 112, "按质量看（一克一票 → 决定 Mₘ）：", 22, PEARL, align=-1, b=1)
    box(lx + 48, ly + 138, 390, 30, PEARL, 8, a=0.88)
    txt(lx + 452, ly + 153, "主链 100 g", 21, PEARL, align=-1, b=1)
    box(lx + 48, ly + 186, 5, 30, CORAL, 3, a=0.95)
    txt(lx + 68, ly + 201, "短链 1 g（仅占总质量 0.99%）", 21, CORAL, align=-1, b=1)

    # Mole-count box: compact 150px bars so labels stay >= 70px inside inner orange border!
    b_mol = 0.34 + 0.66 * a2
    box(lx + 28, ly + 272, lw - 56, 228, "1c1726", 14, a=b_mol)
    box(lx + 28, ly + 272, lw - 56, 228, CORAL, 14, l=2, a=0.82 * b_mol)
    txt(lx + 48, ly + 308, "按分子个数看（一条一票 → 决定 Mₙ）：", 22, gold, align=-1, b=1, a=b_mol)
    box(lx + 48, ly + 338, 148, 32, PEARL, 8, a=0.92 * b_mol)
    txt(lx + 210, ly + 354, "主链 n₁ = 1.00 mmol（占 50%）", 21, PEARL, align=-1, b=1, a=b_mol)
    b_s2 = 0.32 + 0.68 * a5
    box(lx + 48, ly + 392, 148, 32, CORAL, 8, a=0.95 * b_s2)
    txt(lx + 210, ly + 408, "短链 n₂ = 1.00 mmol（占 50%）", 21, CORAL, align=-1, b=1, a=b_s2)
    txt(lx + lw / 2, ly + 464, "1 g 短链的分子条数，与 100 g 主链完全相等！", 22, gold, b=1, a=b_s2)

    b_ans = 0.30 + 0.70 * a6
    box(lx + 28, ly + 518, lw - 56, 70, "082636", 12, a=b_ans)
    txt(lx + lw / 2, ly + 553, "Mₙ = 0.101 kg ÷ 0.002 mol = 50.5 kg/mol", 25, CORAL, b=1, a=b_ans)

    # Right: True-scale horizontal bars (0 to 100 kg/mol, compact 315px width so labels never touch right border)
    rx, ry, rw, rh = 758, 130, 754, 612
    box(rx, ry, rw, rh, "0c2235", 20)
    box(rx, ry, rw, rh, PEARL, 20, l=2.2, a=0.55)
    txt(rx + rw / 2, ry + 44, "例 14.2(1) 各平均摩尔质量真比例对比", 28, PEARL, b=1)
    txt(rx + rw / 2, ry + 80, "线性标尺：0 ~ 100 kg·mol⁻¹（黏均取 α = 0.70 示例）", 21, SOFT_ICE)

    bx0, max_bw = rx + 174, 316
    bars = [
        ("纯主链基线", 100.00, g.sub, 1.0),
        ("数均 Mₙ", CASE_SHORT["mn"], CORAL, b_ans),
        ("黏均 M_η", CASE_SHORT["meta"], gold, b_ans),
        ("质均 Mₘ", CASE_SHORT["mm"], PEARL, b_ans),
        ("Z 均 M_Z", CASE_SHORT["mz"], VIOLET, b_ans),
    ]
    for idx, (lbl, val, qc, ap) in enumerate(bars):
        by = ry + 148 + idx * 92
        txt(bx0 - 18, by, lbl, 24, qc if idx == 1 else SOFT_ICE, align=1, b=1, a=ap)
        box(bx0, by - 20, max_bw, 40, "081827", 8, a=ap)
        w_true = max_bw * (val / 100.0)
        box(bx0, by - 20, w_true, 40, qc, 8, a=0.9 * ap)
        suffix = " kg/mol（腰斩）" if idx == 1 else " kg/mol"
        txt(bx0 + w_true + 14, by, f"{val:.2f}{suffix}" if idx > 1 else f"{val:.1f}{suffix}", 22, qc, align=-1, b=1, a=ap)

    txt(rx + rw / 2, ry + 576, "结论：少量低摩尔质量组分混入 → Mₙ 骤降，Mₘ 与 M_Z 基本不变", 21, gold, b=1, a=b_ans)


def s11():
    """镜 11：课本例 14.2(2) 反转 —— 改掺 1 g 10⁴ kg/mol 超长链，质均翻倍、Z 均暴涨 50 倍！"""
    a3 = fast_cue(3)
    a4 = fast_cue(4)
    a7 = cue(7)
    a8 = cue(8)

    lx, ly, lw, lh = 88, 130, 636, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, VIOLET, 20, l=2.5, a=0.75)
    txt(lx + lw / 2, ly + 42, "课本例 14.2(2)　改掺 1 g 超长链（10⁴ kg/mol）", 26, gold, b=1)

    items = [
        (
            0.35 + 0.65 * a3,
            PEARL,
            "分子数仅千万分之一 mol（占比万分之一）：",
            "主链 n₁ = 10⁻³ mol · 超长链 n₂ = 10⁻⁷ mol",
            "数均 Mₙ = 100.99 kg/mol（几乎不动）",
        ),
        (
            0.32 + 0.68 * a7,
            gold,
            "质量乘摩尔质量 mᵢMᵢ 追平主链：",
            "m₁M₁ = 10  ·  m₂M₂ = 0.001 × 10⁴ = 10",
            "质均 Mₘ = 20 ÷ 0.101 = 198.02 kg/mol",
        ),
        (
            0.32 + 0.68 * a8,
            VIOLET,
            "再乘一次摩尔质量 mᵢMᵢ² 压倒主链百倍：",
            "m₁M₁² = 1000  ·  m₂M₂² = 100000（1 : 100）",
            "Z 均 M_Z = 5050 kg/mol（暴涨 50 倍！）",
        ),
    ]
    for idx, (ap, qc, h1, h2, h3) in enumerate(items):
        cy = ly + 86 + idx * 170
        box(lx + 28, cy, lw - 56, 150, "071726", 14, a=ap)
        box(lx + 28, cy, lw - 56, 150, qc, 14, l=1.8, a=0.75 * ap)
        txt(lx + 46, cy + 34, h1, 21, qc, align=-1, b=1, a=ap)
        txt(lx + 46, cy + 76, h2, 20, SOFT_ICE, align=-1, b=1, a=ap)
        txt(lx + 46, cy + 118, h3, 22, ice, align=-1, b=1, a=ap)

    rx, ry, rw, rh = 758, 130, 754, 612
    box(rx, ry, rw, rh, "0c2235", 20)
    box(rx, ry, rw, rh, gold, 20, l=2.2, a=0.6)
    txt(rx + rw / 2, ry + 44, "例 14.2(2) 对数标尺对比（10 ~ 10⁴ kg/mol）", 27, gold, b=1)
    bx0, max_bw = rx + 174, 340
    for lg_v, lbl in [(1, "10"), (2, "100"), (3, "1000"), (4, "10⁴")]:
        tx = bx0 + max_bw * ((lg_v - 1.0) / 3.0)
        line(tx, ry + 96, tx, ry + 516, g.sub, 1.5, 0.28)
        txt(tx, ry + 84, lbl, 19, SOFT_ICE, b=1)

    bars2 = [
        ("纯主链基线", 100.00, g.sub, 1.0),
        ("数均 Mₙ", CASE_LONG["mn"], CORAL, 0.35 + 0.65 * a4),
        ("黏均 M_η", CASE_LONG["meta"], gold, 0.32 + 0.68 * a7),
        ("质均 Mₘ", CASE_LONG["mm"], PEARL, 0.32 + 0.68 * a7),
        ("Z 均 M_Z", CASE_LONG["mz"], VIOLET, 0.32 + 0.68 * a8),
    ]
    for idx, (lbl, val, qc, ap) in enumerate(bars2):
        by = ry + 148 + idx * 88
        txt(bx0 - 18, by, lbl, 24, qc if idx >= 3 else SOFT_ICE, align=1, b=1, a=ap)
        box(bx0, by - 20, max_bw, 40, "081827", 8, a=ap)
        w_log = max_bw * ((log10(val) - 1.0) / 3.0)
        box(bx0, by - 20, w_log, 40, qc, 8, a=0.92 * ap)
        val_s = f"{val:.0f} kg/mol" if val >= 1000 else f"{val:.2f} kg/mol"
        txt(bx0 + w_log + 14, by, val_s, 22, qc, align=-1, b=1, a=ap)

    txt(rx + rw / 2, ry + 572, "结论：少量超长链混入 → Mₙ 几乎不动，Mₘ 翻倍、M_Z 暴涨", 22, VIOLET, b=1, a=0.35 + 0.65 * a8)


def s12():
    """镜 12：多分散顺序 M_Z > Mₘ > M_η > Mₙ (0<α<1) 及两瓶相反样品 Mₘ/Mₙ 同为 1.96 的盲区。"""
    a6 = cue(6)
    b6 = 0.34 + 0.66 * a6

    box(88, 128, 1424, 152, "0c2235", 20)
    box(88, 128, 1424, 152, gold, 20, l=2.4, a=0.78)
    txt(800, 174, "多分散聚合物铁律：M_Z  >  Mₘ  >  M_η  >  Mₙ  （0 < α < 1）", 35, gold, b=1)
    txt(800, 234, "仅当单分散时四者全等（Mₘ/Mₙ = 1.00；若 α = 1 则 M_η = Mₘ）", 23, PEARL, b=1)

    lx, rx, cy, cw, ch = 88, 824, 306, 688, 436
    box(lx, cy, cw, ch, "0c2235", 20, a=b6)
    box(lx, cy, cw, ch, CORAL, 20, l=2.5, a=0.82 * b6)
    txt(lx + cw / 2, cy + 44, "例 14.2(1) 掺 1% 短链样品", 29, CORAL, b=1, a=b6)
    txt(lx + cw / 2, cy + 92, "Mₘ = 99.02  ÷  Mₙ = 50.50 kg/mol", 25, ice, b=1, a=b6)
    box(lx + 150, cy + 122, cw - 300, 68, "2b1822", 14, a=b6)
    txt(lx + cw / 2, cy + 156, f"Mₘ / Mₙ = {CASE_SHORT['pdi']:.2f}", 34, gold, b=1, a=b6)
    line(lx + 70, cy + 355, lx + cw - 70, cy + 355, SOFT_ICE, 2.5, b6)
    pts_l = [(lx + 90 + j * 11, cy + 355 - (56 if 3 <= j <= 6 else 0) - int(125 * pow(2.718, -((j - 32) / 4.5) ** 2))) for j in range(48)]
    path(pts_l, CORAL, 4, b6)
    txt(lx + 135, cy + 275, "低聚短链尖峰", 21, CORAL, b=1, a=b6)
    txt(lx + 445, cy + 215, "100 主链峰", 21, PEARL, b=1, a=b6)
    txt(lx + cw / 2, cy + 398, "隐患：短链拉低纺丝强度与硫化网络", 22, SOFT_ICE, a=b6)

    box(rx, cy, cw, ch, "0c2235", 20, a=b6)
    box(rx, cy, cw, ch, VIOLET, 20, l=2.5, a=0.82 * b6)
    txt(rx + cw / 2, cy + 44, "例 14.2(2) 掺 1% 超长链样品", 29, VIOLET, b=1, a=b6)
    txt(rx + cw / 2, cy + 92, "Mₘ = 198.02  ÷  Mₙ = 100.99 kg/mol", 25, ice, b=1, a=b6)
    box(rx + 150, cy + 122, cw - 300, 68, "1f1934", 14, a=b6)
    txt(rx + cw / 2, cy + 156, f"Mₘ / Mₙ = {CASE_LONG['pdi']:.2f}（完全相同！）", 31, gold, b=1, a=b6)
    line(rx + 70, cy + 355, rx + cw - 70, cy + 355, SOFT_ICE, 2.5, b6)
    pts_r = [(rx + 90 + j * 11, cy + 355 - (56 if 40 <= j <= 43 else 0) - int(125 * pow(2.718, -((j - 16) / 4.5) ** 2))) for j in range(48)]
    path(pts_r, VIOLET, 4, b6)
    txt(rx + 265, cy + 215, "100 主链峰", 21, PEARL, b=1, a=b6)
    txt(rx + 545, cy + 275, "10⁴ 超长链尾", 21, VIOLET, b=1, a=b6)
    txt(rx + cw / 2, cy + 398, "课本 p. 485：单靠 Mₘ/Mₙ 看不清完整分布曲线", 22, gold, b=1, a=b6)


def s13():
    """镜 13：测定方法 1 —— 端基分析法与式 (14.27) 聚己内酰胺酸碱滴定。"""
    # Top structure card visible from frame 0 (zero empty screen!)
    b4 = 0.34 + 0.66 * fast_cue(4)
    b6 = 0.32 + 0.68 * cue(6)

    box(88, 128, 1424, 248, "0c2235", 20)
    box(88, 128, 1424, 248, PEARL, 20, l=2.4, a=0.72)
    txt(800, 172, "测定方法 1：端基分析法（课本第 485 页 · 聚己内酰胺结构式）", 29, PEARL, b=1)

    box(135, 222, 235, 76, "0b333c", 14)
    box(135, 222, 235, 76, PEARL, 14, l=2)
    txt(252, 260, "H₂N(CH₂)₅CO─", 27, PEARL, b=1)
    txt(252, 326, "碱性氨基端（可滴定）", 21, PEARL, b=1)

    box(392, 222, 740, 76, "081928", 14)
    txt(762, 260, "─[ NH(CH₂)₅CO ]ₙ─   （重复链段 n 次）", 28, ice, b=1)

    box(1154, 222, 312, 76, "2c1922", 14)
    box(1154, 222, 312, 76, CORAL, 14, l=2)
    txt(1310, 260, "─NH(CH₂)₅COOH", 27, CORAL, b=1)
    txt(1310, 326, "酸性羧基端（可滴定）", 21, CORAL, b=1)

    box(88, 404, 700, 338, "0c2235", 20, a=b4)
    box(88, 404, 700, 338, gold, 20, l=2.5, a=0.82 * b4)
    txt(438, 448, "课本式 (14.27) · 数均摩尔质量", 28, gold, b=1, a=b4)
    box(138, 480, 600, 108, "071726", 14, a=b4)
    txt(438, 534, "Mₙ  =  m  /  ( nᵢ / x )", 40, gold, b=1, a=b4)
    txt(138, 628, "• m：样品总质量 · nᵢ：滴定测得端基物质的量", 23, ice, align=-1, b=1, a=b4)
    txt(138, 674, "• x：每条大分子链上被测端基个数（单端滴定 x = 1）", 23, SOFT_ICE, align=-1, a=b4)
    txt(138, 714, "• 算例：2.50 g 样品测出 0.100 mmol 羧基 → Mₙ = 25.0 kg/mol", 21, PEARL, align=-1, b=1, a=b4)

    box(816, 404, 696, 338, "1b1826", 20, a=b6)
    box(816, 404, 696, 338, CORAL, 20, l=2.5, a=0.82 * b6)
    txt(1164, 448, "适用边界：链越长，端基越稀薄", 28, CORAL, b=1, a=b6)
    txt(862, 514, "• 只知道化学结构与端基数 x 的线型链才适用", 24, ice, align=-1, b=1, a=b6)
    txt(862, 568, "• 摩尔质量超过约 2×10⁴ ~ 10⁵ 时端基浓度极低", 24, gold, align=-1, b=1, a=b6)
    txt(862, 622, "• 滴定终点误差急剧放大，无法测更高分子量聚合物", 23, SOFT_ICE, align=-1, a=b6)
    box(862, 662, 604, 52, "2d1822", 12, a=b6)
    txt(1164, 688, "端基只数链头 → 测出的严格是数均 Mₙ", 24, CORAL, b=1, a=b6)


def s14():
    """镜 14：测定方法 2 —— 课本第 486 页四项依数性数量级对比（为什么唯独选渗透压 98 Pa）。"""
    txt(800, 146, "课本第 486 页算例：Mᵣ = 5 × 10⁴、质量分数 1% 时四项依数性对比", 29, gold, b=1)

    # All 4 cards visible at base opacity 0.34 from frame 0 so no 5.2s blank void!
    b4 = 0.34 + 0.66 * fast_cue(4)
    b5 = 0.34 + 0.66 * fast_cue(5)
    b7 = 0.34 + 0.66 * fast_cue(7)

    cards = [
        (88, 190, b4, g.sub, "蒸气压下降 Δp", "≈ 0.04 Pa", "液柱差不到 0.004 mm", "信号极微弱，无法常规测准", False),
        (820, 190, b5, g.sub, "沸点升高 ΔT_b", "≈ 5 × 10⁻⁴ K", "万分之五摄氏度波动", "完全淹没在气压与温控噪声里", False),
        (88, 466, b5, g.sub, "凝固点降低 ΔT_f", "≈ 0.001 K", "千分之一摄氏度温差", "常规精密温度计也难以分辨", False),
        (820, 466, b7, PEARL, "渗透压 Π（胜出！）", "≈ 98 Pa", "折合约 10 mm 水柱高度差！", "毛细液柱清晰可读（适用 Mᵣ < 10⁵）", True),
    ]
    for qx, qy, ap, qc, name_s, val_s, eqv_s, note_s, win in cards:
        box(qx, qy, 692, 250, "0c2a34" if win else "0c2235", 20, a=ap)
        box(qx, qy, 692, 250, gold if win else qc, 20, l=3.2 if win else 2.0, a=(0.95 if win else 0.48) * ap)
        txt(qx + 38, qy + 46, name_s, 29, gold if win else SOFT_ICE, align=-1, b=1, a=ap)
        txt(qx + 654, qy + 52, val_s, 38, PEARL if win else CORAL, align=1, b=1, a=ap)
        line(qx + 38, qy + 88, qx + 654, qy + 88, qc, 1.8, 0.4 * ap)
        txt(qx + 38, qy + 138, "直观尺度：" + eqv_s, 24, ice, align=-1, b=1, a=ap)
        txt(qx + 38, qy + 192, "实验评语：" + note_s, 23, gold if win else g.sub, align=-1, b=1 if win else 0, a=ap)


def s15():
    """镜 15：核心图 —— 式 (14.28) Π/ρ 对 ρ 线性外推图（24.79 vs 49.09 J/kg）。"""
    a4 = fast_cue(4)
    a7 = fast_cue(7)
    a8 = cue(8)

    px, py, pw, ph = 88, 130, 885, 612
    box(px, py, pw, ph, "0b2033", 20)
    box(px, py, pw, ph, PEARL, 20, l=2.2, a=0.58)
    txt(px + pw / 2, py + 40, "式 (14.28) 零浓度外推图（25.0 ℃，示例 A₂ = 1.20 Pa·m⁶·kg⁻²）", 24, gold, b=1)

    ox, oy = px + 118, py + 518
    gw, gh = 700, 390
    line(ox, oy, ox + gw, oy, SOFT_ICE, 3)
    line(ox, oy, ox, oy - gh, SOFT_ICE, 3)
    txt(ox + gw / 2, oy + 66, "质量浓度 ρ / (kg·m⁻³ = g·L⁻¹)", 23, SOFT_ICE, b=1)
    txt(ox - 54, oy - gh - 22, "Π / ρ  (J·kg⁻¹)", 22, SOFT_ICE, align=-1, b=1)

    for rv in (0, 2, 4, 6, 8, 10, 12):
        tx = ox + gw * (rv / 12.0)
        line(tx, oy, tx, oy + 9, SOFT_ICE, 2)
        if rv > 0:
            line(tx, oy, tx, oy - gh, g.sub, 1, 0.16)
        txt(tx, oy + 30, str(rv), 20, SOFT_ICE, b=1)

    y_max = 70.0
    for yv in (0, 20, 40, 60):
        ty = oy - gh * (yv / y_max)
        line(ox - 9, ty, ox, ty, SOFT_ICE, 2)
        if yv > 0:
            line(ox, ty, ox + gw, ty, g.sub, 1, 0.16)
        txt(ox - 18, ty, str(yv), 20, SOFT_ICE, align=1, b=1)

    def pt_xy(rho_v, mn_v):
        val = m.reduced_osmotic_pi_over_rho(rho_v, mn_v)
        return (ox + gw * (rho_v / 12.0), oy - gh * (val / y_max))

    # Pure 100 kg/mol measured line visible from frame 0 so plot is NEVER empty!
    p0_pure = pt_xy(0.0, 100.0)
    p2_pure = pt_xy(2.0, 100.0)
    p11_pure = pt_xy(11.0, 100.0)
    line(p2_pure[0], p2_pure[1], p11_pure[0], p11_pure[1], PEARL, 4.2, 1.0)
    for rv in (2.5, 5.0, 7.5, 10.0):
        cx, cy = pt_xy(rv, 100.0)
        dot(cx, cy, 6.5, PEARL, 0, 1.0)
    dash(p0_pure[0], p0_pure[1], p2_pure[0], p2_pure[1], PEARL, 3.2, 0.35 + 0.65 * a7)
    dot(p0_pure[0], p0_pure[1], 8.5, PEARL, 0, 0.35 + 0.65 * a7)
    txt(p0_pure[0] + 18, p0_pure[1] + 22, "截距 24.79 J/kg → Mₙ = 100.0", 21, PEARL, align=-1, b=1, a=0.35 + 0.65 * a7)

    p0_mix = pt_xy(0.0, CASE_SHORT["mn"])
    p2_mix = pt_xy(2.0, CASE_SHORT["mn"])
    p11_mix = pt_xy(11.0, CASE_SHORT["mn"])
    line(p2_mix[0], p2_mix[1], p11_mix[0], p11_mix[1], CORAL, 4.2, a8)
    dash(p0_mix[0], p0_mix[1], p2_mix[0], p2_mix[1], CORAL, 3.2, 0.95 * a8)
    for rv in (2.5, 5.0, 7.5, 10.0):
        cx, cy = pt_xy(rv, CASE_SHORT["mn"])
        dot(cx, cy, 6.5, CORAL, 0, a8)
    dot(p0_mix[0], p0_mix[1], 9.0, gold, 0, a8)
    txt(p0_mix[0] + 18, p0_mix[1] + 22, "截距 49.09 J/kg → Mₙ = 50.5！", 22, gold, align=-1, b=1, a=a8)

    rx, rw = 1002, 510
    box(rx, py, rw, ph, "0c2235", 20)
    box(rx, py, rw, ph, gold, 20, l=2.4, a=0.75)
    txt(rx + rw / 2, py + 44, "课本式 (14.28)", 30, gold, b=1)
    b4 = 0.38 + 0.62 * a4
    box(rx + 28, py + 76, rw - 56, 98, "071726", 14, a=b4)
    txt(rx + rw / 2, py + 125, "Π / ρ  =  R T / Mₙ  +  A₂ ρ", 31, gold, b=1, a=b4)

    txt(rx + 34, py + 216, "• 非理想根源：大分子线团占体积大，", 22, ice, align=-1, b=1)
    txt(rx + 34, py + 252, "  稀溶液里链与溶剂作用项 A₂ρ 仍显著", 22, SOFT_ICE, align=-1)
    txt(rx + 34, py + 306, "• 纵轴截距（ρ → 0）：R T / Mₙ", 23, PEARL, align=-1, b=1, a=0.35 + 0.65 * a7)
    txt(rx + 34, py + 346, "  消去 A₂ρ 干扰，直求真实数均 Mₙ", 22, SOFT_ICE, align=-1, a=0.35 + 0.65 * a7)

    b8 = 0.28 + 0.72 * a8
    box(rx + 28, py + 392, rw - 56, 192, "1c1726", 14, a=b8)
    box(rx + 28, py + 392, rw - 56, 192, CORAL, 14, l=2, a=0.82 * b8)
    txt(rx + rw / 2, py + 430, "25 ℃ 零浓度截距对比", 25, gold, b=1, a=b8)
    txt(rx + rw / 2, py + 478, "甲瓶纯主链：24.79 J/kg → 100.0", 23, PEARL, b=1, a=b8)
    txt(rx + rw / 2, py + 522, "乙瓶掺 1% 短链：49.09 J/kg → 50.5", 23, CORAL, b=1, a=b8)
    txt(rx + rw / 2, py + 562, "截距翻倍 = 数均摩尔质量减半", 21, SOFT_ICE, a=b8)


def s16():
    """镜 16：测定方法 3 —— 黏度法、课本表 14.12 四种黏度定义与双线零浓度外推。"""
    # Left Table 14.12 visible from frame 0 (zero 1.8s blank screen!)
    b6 = 0.34 + 0.66 * cue(6)
    a9 = cue(9)
    b9 = 0.35 + 0.65 * a9

    lx, ly, lw, lh = 88, 130, 686, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.3, a=0.68)
    txt(lx + lw / 2, ly + 42, "课本表 14.12　黏度的几种表示法（第 487 页）", 26, gold, b=1)

    v_rows = [
        ("相对黏度 ηᵣ", "η / η₀", "溶液黏度 ÷ 纯溶剂黏度（无量纲）"),
        ("增比黏度 ηₛₚ", "(η − η₀) / η₀ = ηᵣ − 1", "溶质带来的相对黏度净增幅"),
        ("比浓黏度 ηₛₚ/c", "(ηᵣ − 1) / c", "课本 c：100 cm³ 溶液含溶质克数"),
        ("特性黏度 [η]", "lim(c→0) ηₛₚ/c = lim(c→0) (ln ηᵣ)/c", "无限稀释单分子线团流体力学体积"),
    ]
    for idx, (vn, veq, vdesc) in enumerate(v_rows):
        ry = ly + 92 + idx * 124
        hi = idx == 3
        box(lx + 26, ry, lw - 52, 108, "122f3b" if hi else "071726", 14)
        if hi:
            box(lx + 26, ry, lw - 52, 108, gold, 14, l=2, a=0.85 * b9)
        txt(lx + 46, ry + 34, vn, 24, gold if hi else PEARL, align=-1, b=1)
        txt(lx + lw - 46, ry + 34, veq, 22, ice, align=1, b=1)
        txt(lx + 46, ry + 78, vdesc, 20, SOFT_ICE, align=-1)

    rx, ry, rw, rh = 806, 130, 706, 612
    box(rx, ry, rw, rh, "0c2235", 20, a=b6)
    box(rx, ry, rw, rh, gold, 20, l=2.4, a=0.78 * b6)
    txt(rx + rw / 2, ry + 42, "乌氏黏度计双线外推求特性黏度 [η]", 27, gold, b=1, a=b6)

    ox, oy = rx + 108, ry + 432
    gw, gh = 530, 290
    line(ox, oy, ox + gw, oy, SOFT_ICE, 3, b6)
    line(ox, oy, ox, oy - gh, SOFT_ICE, 3, b6)
    # Exact parenthesized textbook unit [g · (100 cm³)⁻¹] (= g/dL), never g · 100 cm⁻³!
    txt(ox + gw / 2, oy + 46, "浓度 c / [g · (100 cm³)⁻¹]", 22, SOFT_ICE, b=1, a=b6)

    y_int = oy - gh * 0.56
    line(ox + 90, y_int - 24, ox + gw - 35, y_int - 106, CORAL, 4, b6)
    dash(ox, y_int, ox + 90, y_int - 24, CORAL, 3, 0.9 * b6)
    txt(ox + 345, y_int - 108, "比浓黏度 ηₛₚ / c", 22, CORAL, b=1, a=b6)

    line(ox + 90, y_int + 14, ox + gw - 35, y_int + 62, PEARL, 4, b6)
    dash(ox, y_int, ox + 90, y_int + 14, PEARL, 3, 0.9 * b6)
    txt(ox + 355, y_int + 82, "(ln ηᵣ) / c", 22, PEARL, b=1, a=b6)

    dot(ox, y_int, 9, gold, 0, b9)
    txt(ox - 16, y_int, "[η]", 28, gold, align=1, b=1, a=b9)
    txt(ox + 150, y_int + 6, "← 零浓度公共截距", 22, gold, align=-1, b=1, a=b9)

    box(rx + 36, ry + 500, rw - 72, 88, "071726", 14, a=b9)
    box(rx + 36, ry + 500, rw - 72, 88, gold, 14, l=2, a=0.8 * b9)
    txt(rx + rw / 2, ry + 544, "[η]  =  K · M_η^α   （测定设备简单、最常用）", 26, gold, b=1, a=b9)


def s17():
    """镜 17：聚合物的分级三法与凝胶色谱法（GPC）多孔柱“大线团走捷径先出”机理。"""
    a4 = cue(4)
    a7 = cue(7)
    b4 = 0.32 + 0.68 * a4

    lx, ly, lw, lh = 88, 130, 462, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.2, a=0.58)
    txt(lx + lw / 2, ly + 44, "聚合物分级三种途径", 28, PEARL, b=1)

    m_cards = [
        ("① 溶解度分级", "利用溶解度随分子量减小：", "沉淀分级、柱上溶解、梯度淋洗", g.sub, 1.0),
        ("② 动力性质分级", "利用沉降速率差异：", "超离心沉降法测分布", SOFT_ICE, 1.0),
        ("③ 凝胶色谱法（GPC）", "多孔凝胶体积排除作用：", "最方便、最快速，高度自动化", gold, b4),
    ]
    for idx, (mt, m1, m2, qc, ap) in enumerate(m_cards):
        cy = ly + 92 + idx * 166
        hi = idx == 2
        box(lx + 24, cy, lw - 48, 144, "1d261a" if hi else "071726", 14, a=ap)
        if hi:
            box(lx + 24, cy, lw - 48, 144, gold, 14, l=2.4, a=0.85 * ap)
        txt(lx + 42, cy + 36, mt, 24, qc, align=-1, b=1, a=ap)
        txt(lx + 42, cy + 78, m1, 20, ice, align=-1, a=ap)
        txt(lx + 42, cy + 114, m2, 20, gold if hi else SOFT_ICE, align=-1, b=1 if hi else 0, a=ap)

    rx, ry, rw, rh = 582, 130, 930, 612
    box(rx, ry, rw, rh, "0c2235", 20, a=b4)
    box(rx, ry, rw, rh, gold, 20, l=2.5, a=0.78 * b4)
    txt(rx + rw / 2, ry + 42, "凝胶色谱柱（GPC）体积排除机理：为什么大分子反而最先出柱？", 26, gold, b=1, a=b4)

    cx0, cy0, cw, ch = rx + 58, ry + 86, 370, 480
    box(cx0, cy0, cw, ch, "071726", 18, a=b4)
    box(cx0, cy0, cw, ch, "8bc4d8", 18, l=3, a=0.75 * b4)

    beads = [
        (cx0 + 92, cy0 + 95, 56),
        (cx0 + 275, cy0 + 95, 56),
        (cx0 + 184, cy0 + 225, 58),
        (cx0 + 92, cy0 + 355, 56),
        (cx0 + 275, cy0 + 355, 56),
    ]
    for bx, by, br in beads:
        dot(bx, by, br, "1a3c54", 0, 0.92 * b4)
        dot(bx, by, br, SOFT_ICE, 2.2, 0.55 * b4)
        dot(bx - 18, by - 10, 14, "071726", 0, b4)
        dot(bx + 16, by + 12, 9, "071726", 0, b4)
        dot(bx + 12, by - 20, 8, "071726", 0, b4)

    prog = during(6, 9)
    gy_big = cy0 + 55 + 425 * prog
    path([(cx0 + 184, cy0 + 32), (cx0 + 52, cy0 + 195), (cx0 + 184, cy0 + 340), (cx0 + 184, cy0 + 492)], gold, 3.5, 0.78 * a7, True)
    draw_coil(cx0 + 184 if prog > 0.65 else cx0 + 118, min(cy0 + 490, gy_big), 26, 5, 0.6, gold, 3.8, a7)
    draw_coil(cx0 + 258, cy0 + 92 + 185 * prog, 15, 4, 1.2, PEARL, 3.2, a7)
    for sx, sy in [(cx0 + 76, cy0 + 86 + 75 * prog), (cx0 + 288, cy0 + 106 + 65 * prog)]:
        line(sx - 7, sy - 3, sx + 7, sy + 3, CORAL, 4.2, a7)

    # Strictly gate all right-legend boxes AND text together on a7 so zero bare floating text or early spoiler!
    ex_x = cx0 + cw + 38
    explain = [
        (gold, "大分子线团（最早淋出）", "体积大于全部孔径，进不了任何孔", "只能走颗粒间隙捷径直冲柱底！"),
        (PEARL, "中等分子线团（居中淋出）", "进不了小孔，但能进出较大微孔", "路程变长，淋出时间居中"),
        (CORAL, "短链小分子（最后淋出）", "能钻进所有大孔和小孔迷宫", "柱内逗留路程最长，最后洗脱"),
    ]
    for idx, (qc, t1, t2, t3) in enumerate(explain):
        ey = cy0 + 22 + idx * 158
        ap_e = a7
        box(ex_x, ey, 428, 138, "071726", 14, a=ap_e)
        box(ex_x, ey, 428, 138, qc, 14, l=2, a=0.85 * ap_e)
        txt(ex_x + 22, ey + 34, t1, 23, qc, align=-1, b=1, a=ap_e)
        txt(ex_x + 22, ey + 74, t2, 20, ice, align=-1, a=ap_e)
        txt(ex_x + 22, ey + 110, t3, 20, SOFT_ICE, align=-1, b=1, a=ap_e)


def s18():
    """镜 18：GPC 淋出体积标定线与十几分钟自动绘出完整微分摩尔质量分布曲线。"""
    # Left card and elution curve visible at a=1.0 from frame 0 so 03:35.0 never flashes bare empty axes!
    a6 = cue(6)
    b6 = 0.30 + 0.70 * a6

    lx, ly, lw, lh = 88, 130, 684, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.3, a=0.68)
    txt(lx + lw / 2, ly + 42, "色谱柱出口：浓度信号与 lg M 标定曲线", 26, PEARL, b=1)

    ox, oy = lx + 86, ly + 492
    gw, gh = 536, 336
    line(ox, oy, ox + gw, oy, SOFT_ICE, 3)
    line(ox, oy, ox, oy - gh, SOFT_ICE, 3)
    txt(ox + gw / 2, oy + 52, "淋出体积 V_e（小 → 大：大链先出、短链后出）", 21, SOFT_ICE, b=1)
    txt(ox - 18, oy - gh - 18, "检测器浓度", 20, PEARL, align=-1, b=1)

    el_pts = []
    for j in range(90):
        u_x = j / 89.0
        sig = (
            0.22 * pow(2.718, -((u_x - 0.20) / 0.055) ** 2)
            + 0.84 * pow(2.718, -((u_x - 0.48) / 0.105) ** 2)
            + 0.32 * pow(2.718, -((u_x - 0.82) / 0.05) ** 2)
        )
        el_pts.append((ox + gw * u_x, oy - gh * sig))
    path(el_pts, PEARL, 4, 1.0)
    txt(ox + gw * 0.19, oy - gh * 0.30, "大链最先出", 20, gold, b=1)
    txt(ox + gw * 0.48, oy - gh * 0.91, "主链峰", 21, PEARL, b=1)
    txt(ox + gw * 0.82, oy - gh * 0.41, "短链最后出", 20, CORAL, b=1)

    # Calibration dashed line lg M vs V_e with framed upper-right legend swatch (zero curve crossing!)
    dash(ox + 42, oy - gh * 0.86, ox + gw - 32, oy - gh * 0.16, gold, 3, 0.92 * a6)
    box(ox + gw - 236, oy - gh * 0.94, 228, 36, "142334", 8, a=0.92 * a6)
    dash(ox + gw - 224, oy - gh * 0.94 + 18, ox + gw - 194, oy - gh * 0.94 + 18, gold, 3, a6)
    txt(ox + gw - 18, oy - gh * 0.94 + 18, "标定线 lg M(V_e)", 18, gold, align=1, b=1, a=a6)

    rx, ry, rw, rh = 804, 130, 708, 612
    box(rx, ry, rw, rh, "0c2235", 20, a=b6)
    box(rx, ry, rw, rh, gold, 20, l=2.4, a=0.78 * b6)
    txt(rx + rw / 2, ry + 42, "换算输出：微分摩尔质量分布曲线（第 488 页）", 26, gold, b=1, a=b6)

    ox2, oy2 = rx + 96, ry + 492
    gw2, gh2 = 540, 336
    line(ox2, oy2, ox2 + gw2, oy2, SOFT_ICE, 3, b6)
    line(ox2, oy2, ox2, oy2 - gh2, SOFT_ICE, 3, b6)
    txt(ox2 + gw2 / 2, oy2 + 52, "摩尔质量对数 lg M（低聚短链 → 超长巨链）", 21, SOFT_ICE, b=1, a=b6)
    txt(ox2 - 20, oy2 - gh2 - 18, "dw / d(lg M)", 20, gold, align=-1, b=1, a=b6)

    dist_pts = []
    for j in range(90):
        u_x = j / 89.0
        sig = (
            0.32 * pow(2.718, -((u_x - 0.18) / 0.05) ** 2)
            + 0.84 * pow(2.718, -((u_x - 0.50) / 0.105) ** 2)
            + 0.22 * pow(2.718, -((u_x - 0.80) / 0.055) ** 2)
        )
        dist_pts.append((ox2 + gw2 * u_x, oy2 - gh2 * sig))
    path(dist_pts, gold, 4.2, b6)
    txt(ox2 + gw2 * 0.18, oy2 - gh2 * 0.41, "1% 短链峰", 20, CORAL, b=1, a=b6)
    txt(ox2 + gw2 * 0.50, oy2 - gh2 * 0.91, "主力分子量分布", 21, gold, b=1, a=b6)
    txt(ox2 + gw2 * 0.80, oy2 - gh2 * 0.30, "超长链尾", 20, VIOLET, b=1, a=b6)
    txt(rx + rw / 2, ry + 580, "高速 GPC 十几分钟自动完成测定，揪出平均值掩盖的杂质峰", 21, PEARL, b=1, a=b6)


def s19():
    """镜 19：三条不能乱套公式的实验边界。"""
    txt(800, 146, "用渗透压与黏度法测大分子摩尔质量：三条严禁乱套的边界", 29, gold, b=1)

    # All 3 cards visible at base opacity 0.34 from frame 0 so no 2.0s empty screen!
    cards = [
        (
            88,
            0.34 + 0.66 * fast_cue(2),
            CORAL,
            "边界 ①：单点渗透压不外推",
            "大分子稀溶液 A₂ρ 项不可忽略",
            "例：Mₙ = 100.0 kg/mol，示例斜率",
            "A₂ = 1.20 Pa·m⁶·kg⁻²，ρ = 10 g/L",
            "单点直算会误得 67.4 kg/mol！",
            "正解：多浓度测 Π/ρ 外推到 ρ → 0",
        ),
        (
            568,
            0.34 + 0.66 * fast_cue(5),
            gold,
            "边界 ②：半透膜漏过低聚短链",
            "式 (14.28) 要求半透膜拦住全部溶质链",
            "若 1.0 kg/mol 的短链穿膜漏去溶剂侧",
            "渗透压就漏数了占一半票数的短链",
            "测出的表观 Mₙ 会严重虚高失真！",
            "正解：按截留分子量选致密半透膜",
        ),
        (
            1048,
            0.34 + 0.66 * fast_cue(8),
            PEARL,
            "边界 ③：跨体系乱套 K 与 α",
            "[η] = K M_η^α 是经验标定方程",
            "常数 K 与指数 α 强烈依赖：",
            "• 聚合物种类与支化度",
            "• 所用溶剂良劣与恒温温度",
            "正解：查同溶剂同温度适用区间参数",
        ),
    ]
    for cx, ap, qc, t0, l1, l2, l3, l4, ok_s in cards:
        box(cx, 188, 464, 554, "0c2235", 20, a=ap)
        box(cx, 188, 464, 554, qc, 20, l=2.5, a=0.82 * ap)
        txt(cx + 232, 236, t0, 26, qc, b=1, a=ap)
        line(cx + 32, 268, cx + 432, 268, qc, 1.8, 0.45 * ap)
        txt(cx + 32, 318, l1, 22, ice, align=-1, b=1, a=ap)
        txt(cx + 32, 376, l2, 21, SOFT_ICE, align=-1, a=ap)
        txt(cx + 32, 424, l3, 21, SOFT_ICE, align=-1, a=ap)
        txt(cx + 32, 474, l4, 22, qc, align=-1, b=1, a=ap)
        box(cx + 26, 524, 412, 86, "071726", 12, a=ap)
        txt(cx + 232, 567, ok_s, 21, PEARL if qc != PEARL else gold, b=1, a=ap)


def s20():
    """镜 20：回到开头两瓶透明胶液，填入 50.5 kg/mol 并列明四项成立条件。"""
    patch_header()
    draw_two_bottles_scene(y_top=124, card_h=450, stage_reveal=False, solved=True)

    a_cond = cue(2)
    a_ans = cue(5)
    box(88, 596, 1424, 150, "0a1f31", 18, a=a_cond)
    box(88, 596, 1424, 150, gold, 18, l=2.4, a=0.8 * a_ans)
    txt(800, 638, "成立条件：25 ℃ 恒温 · 良溶剂单分子真溶液 · 半透膜不漏短链 · ρ → 0 零浓度外推", 25, PEARL, b=1, a=a_cond)
    txt(800, 688, "1 g 短链（1.0 mmol）与 100 g 主链（1.0 mmol）分子数 1 : 1 平分选票 → 数均 Mₙ 腰斩到 50.5 kg/mol", 25, gold, b=1, a=a_ans)
    txt(800, 726, "光散射按质量份额一克一票 → 质均 Mₘ 仍稳在 99.02 kg/mol（测法不同，盯紧的尾巴不同）", 22, SOFT_ICE, a=a_ans)


def s21():
    """镜 21：正序衔接下一集 EP147（§14.11 Donnan 平衡和聚电解质溶液的渗透压）。"""
    a3 = cue(3)
    b3 = 0.32 + 0.68 * a3
    a6 = cue(6)

    # Keep all visuals <= y=622 so thermal.closing_note() (y=655..720) never overlaps!
    lx, ly, lw, lh = 88, 128, 632, 492
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.72)
    txt(lx + lw / 2, ly + 44, "本节 §14.10 渗透压公式的隐含前提", 27, PEARL, b=1)
    txt(lx + lw / 2, ly + 84, "聚合物不带净电荷（z = 0，中性大分子 P）", 23, SOFT_ICE, b=1)

    box(lx + 48, ly + 118, lw - 96, 232, "071726", 16)
    line(lx + lw / 2, ly + 128, lx + lw / 2, ly + 340, gold, 4)
    draw_coil(lx + 185, ly + 190, 28, 5, 0.5, PEARL, 3.4)
    box(lx + 118, ly + 236, 134, 34, "0d2b3a", 8)
    txt(lx + 185, ly + 253, "中性大分子 P", 19, PEARL, b=1)
    txt(lx + 185, ly + 312, "左室 Cl⁻ = 7.5 mM", 22, PEARL, b=1)
    txt(lx + lw - 185, ly + 312, "右室 Cl⁻ = 7.5 mM", 22, PEARL, b=1)
    txt(lx + lw / 2, ly + 392, "右室加 15.0 mM 食盐水（等体积）→ 两侧平分", 22, ice, b=1)
    txt(lx + lw / 2, ly + 440, "Π / ρ = R T / Mₙ + A₂ ρ 直接成立", 24, PEARL, b=1)

    arrow_r(734, 374, 804, 374, gold, 5, 15, b3)

    rx, ry, rw, rh = 820, 128, 692, 492
    box(rx, ry, rw, rh, "181828", 20, a=b3)
    box(rx, ry, rw, rh, gold, 20, l=2.8, a=0.88 * b3)
    txt(rx + rw / 2, ry + 44, "下一节 §14.11　如果大分子带上了电荷？", 28, gold, b=1, a=b3)
    txt(rx + rw / 2, ry + 84, "蛋白质钠盐 Na₁₅P → P¹⁵⁻ + 15 Na⁺（聚电解质）", 23, CORAL, b=1, a=b3)

    box(rx + 48, ry + 118, rw - 96, 232, "071726", 16, a=b3)
    line(rx + rw / 2, ry + 128, rx + rw / 2, ry + 340, gold, 4, b3)
    # Place coil strictly at y = ry + 186 and P¹⁵⁻ pill strictly below coil at y = ry + 236..270 (ZERO overlap!)
    draw_coil(rx + 195, ry + 184, 27, 5, 1.1, CORAL, 3.6, b3)
    box(rx + 116, ry + 236, 158, 34, "2d1a22", 8, a=b3)
    box(rx + 116, ry + 236, 158, 34, gold, 8, l=1.5, a=0.8 * b3)
    txt(rx + 195, ry + 253, "P¹⁵⁻（不过膜）", 20, gold, b=1, a=b3)
    txt(rx + 195, ry + 312, "左室 Cl⁻ = ? mM", 24, gold, b=1, a=b3)
    txt(rx + rw - 195, ry + 312, "右室 Cl⁻ = ? mM", 24, gold, b=1, a=b3)
    txt(rx + rw / 2, ry + 392, "右室同加 15.0 mM 食盐水，自由过膜的 Cl⁻ 却分不匀！", 22, ice, b=1, a=b3)
    txt(rx + rw / 2, ry + 440, "下一集 §14.11：唐南平衡与聚电解质渗透压", 25, gold, b=1, a=0.35 + 0.65 * a6)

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
    txt(526, 110, f"胶体与界面　{PLAN['section']} 大分子溶液", 36, ice, -1)
    txt(1502, 109, f"EP. {NUMBER:03}", 35, gray, 1, 1)
    line(98, 178, 1500, 178, gray, 2, 0.46)
    one, two, question = PLAN["cover"]
    txt(92, 328, one, 102, ice, -1, 1, maxw=760, serif=True)
    txt(92, 505, two, 98, gold, -1, 1, maxw=768, serif=True)
    line(100, 615, 834, 615, gray, 2, 0.52)
    txt(98, 713, question, 37, ice, -1, 1, maxw=750)

    # Large, mobile-thumbnail-legible two-bottle contrast cards on right!
    tag(1200, 236, "25 ℃ 透明胶液对照（底格清晰无雾）", mint, 600, z=31)
    box(892, 276, 616, 206, "0b2236", 18)
    box(892, 276, 616, 206, PEARL, 18, 2.4, 0.72)
    tag(1200, 322, "甲瓶 · 100 g 均一长链（100 kg/mol）", PEARL, 560, z=28)
    tag(1200, 378, "光散射 Mₘ = 100.0 kg/mol", ice, 550, z=29)
    tag(1200, 434, "渗透压 Mₙ = 100.0 kg/mol", PEARL, 550, z=29)

    box(892, 510, 616, 224, "161a2b", 18)
    box(892, 510, 616, 224, gold, 18, 2.8, 0.88)
    tag(1200, 558, "乙瓶 · 只掺 1 g 短链（< 1% 质量）", gold, 560, z=29)
    tag(1200, 618, "光散射 Mₘ = 99.02 kg/mol", PEARL, 550, z=30)
    tag(1200, 680, "渗透压 Mₙ =   ?   kg/mol", CORAL, 550, z=35)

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

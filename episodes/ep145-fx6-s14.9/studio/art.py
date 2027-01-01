"""第 145 集（§14.9 凝胶）· 原创动画（第六版下册第 476–480 页）。

请从本集目录 `episodes/ep145-fx6-s14.9` 运行。每镜仅使用镜内局部时间，不依赖上一镜状态。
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
CORAL = "f07a56"
ROSE_GEL = "e87461"
CHROMATE = "d89c2b"
BRICK_AG = "b83c2e"

GEL_OK = m.tree_gel_state(4, 0.40, 5)
SOL_LOW = m.tree_gel_state(4, 0.30, 5)
RINGS = m.liesegang_rings(6.0, 0.28, 5)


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


def draw_mesh_patch(x, y, w, h, q_net=gold, q_liq="17658a", dense=True, broken=False, a=1.0):
    """Draw a bicontinuous gel mesh patch (continuous polymer strands + continuous water channels)."""
    box(x, y, w, h, q_liq, 14, a=0.30 * a)
    cols = 5 if dense else 4
    rows = 4 if dense else 3
    dx = w / cols
    dy = h / rows
    wob = 2.4 * sin(g.T * 1.6)
    pts_grid = []
    for r in range(rows + 1):
        row_pts = []
        for c_idx in range(cols + 1):
            ox = 0.0 if c_idx in (0, cols) else wob * sin(r * 1.3 + c_idx)
            oy = 0.0 if r in (0, rows) else wob * cos(c_idx * 1.1 - r)
            row_pts.append((x + c_idx * dx + ox, y + r * dy + oy))
        pts_grid.append(row_pts)

    for r in range(rows + 1):
        for c_idx in range(cols):
            if broken and (r + c_idx) % 2 == 1:
                continue
            p0 = pts_grid[r][c_idx]
            p1 = pts_grid[r][c_idx + 1]
            if r in (0, rows):
                continue
            line(p0[0], p0[1], p1[0], p1[1], q_net, 3.0, 0.86 * a)
    for c_idx in range(1, cols):
        for r in range(rows):
            if broken and (r + c_idx) % 2 == 0:
                continue
            p0 = pts_grid[r][c_idx]
            p1 = pts_grid[r + 1][c_idx]
            line(p0[0], p0[1], p1[0], p1[1], q_net, 3.0, 0.86 * a)
    for r in range(1, rows):
        for c_idx in range(1, cols):
            px, py = pts_grid[r][c_idx]
            dot(px, py, 4.6, ice if not broken else CORAL, 0, 0.92 * a)


def draw_tilted_jelly_cup(cx, cy, state="gel45", a=1.0):
    """Draw a sealed cup tilted at 45 deg on a bench.

    state: 'gel45' (surface holds 45 deg parallel to rim),
           'flow0' (liquid levels horizontally to 0 deg),
           'mystery' (both ghost lines + ? deg badge, no spoiler).
    """
    # Horizontal bench reference line
    line(cx - 142, cy + 104, cx + 142, cy + 104, "5e8299", 2.6, 0.72 * a)
    # 45 deg wedge support block under tilted cup
    poly([(cx - 88, cy + 104), (cx - 16, cy + 104), (cx - 88, cy + 32)], "173248", a=0.88 * a)
    txt(cx - 63, cy + 84, "45°", 18, SOFT_ICE, b=1, a=a)

    c = g.c
    c.save()
    c.translate(cx, cy - 4)
    c.rotate(-pi / 4.0)
    cw, ch = 128, 152
    x0, y0 = -cw / 2.0, -ch / 2.0

    if state == "gel45":
        # Solid hydrogel block stays flush with cup walls: free surface is parallel to cup rim (45 deg to bench!)
        box(x0 + 7, y0 + 34, cw - 14, ch - 41, AMBER, 10, a=0.72 * a)
        # Subtle internal network grid showing intact spanning network
        for gx in (-34, 0, 34):
            line(gx, y0 + 40, gx, y0 + ch - 12, gold, 1.8, 0.55 * a)
        for gy in (y0 + 62, y0 + 94, y0 + 124):
            line(x0 + 12, gy, x0 + cw - 12, gy, gold, 1.8, 0.55 * a)
        line(x0 + 8, y0 + 34, x0 + cw - 8, y0 + 34, ice, 3.6, 0.96 * a)
    elif state == "flow0":
        # In cup-rotated coords (+45 deg = horizontal bench!), draw clipped horizontal liquid pool
        c.save()
        c.rectangle(x0 + 6, y0 + 18, cw - 12, ch - 24)
        c.clip()
        c.rotate(pi / 4.0)
        box(-130, -6, 260, 140, CORAL, 4, a=0.68 * a)
        line(-125, -6, 125, -6, ice, 3.4, 0.95 * a)
        c.restore()
    else:
        # Mystery state: translucent neutral fill + both 45 deg and 0 deg dashed candidate planes
        box(x0 + 7, y0 + 38, cw - 14, ch - 45, "2b4b63", 10, a=0.45 * a)
        dash(x0 + 10, y0 + 36, x0 + cw - 10, y0 + 36, gold, 2.6, 0.85 * a)
        c.save()
        c.rectangle(x0 + 6, y0 + 18, cw - 12, ch - 24)
        c.clip()
        c.rotate(pi / 4.0)
        dash(-110, -4, 110, -4, PEARL, 2.6, 0.85 * a)
        c.restore()

    # Outer glass cup walls + airtight lid locking 100 g mass
    box(x0, y0 + 12, cw, ch - 12, "9ad0e4", 12, l=3.2, a=0.84 * a)
    box(x0 - 6, y0, cw + 12, 16, PEARL, 6, a=0.88 * a)
    c.restore()

    if state == "gel45":
        tag(cx + 88, cy - 72, "胶面 45.0°", gold, 152, a, z=21)
    elif state == "flow0":
        tag(cx + 88, cy - 72, "液面 0.0°", CORAL, 148, a, z=21)
    else:
        tag(cx + 88, cy - 72, "胶面  ? °", gold, 148, a, z=22)


def draw_two_cups_top(solved=False):
    """Pixel-locked upper two-cup comparison card pair shared across Shots 1, 2, and 20."""
    y_top, card_h = 128, 444
    # Left card: Chilled original cup (8 deg C, always 45 deg)
    lx, lw = 88, 690
    box(lx, y_top, lw, card_h, "0c2235", 20)
    box(lx, y_top, lw, card_h, PEARL, 20, l=2.4, a=0.76)
    txt(lx + lw / 2, y_top + 40, "甲杯 · 冷藏原杯（一直保持 8 ℃）", 27, PEARL, b=1)
    txt(lx + lw / 2, y_top + 76, "密封 100 g 明胶果冻（含水 96%，明胶 4%）", 21, SOFT_ICE)

    draw_tilted_jelly_cup(lx + 210, y_top + 246, state="gel45", a=1.0)

    rx_info = lx + 378
    box(rx_info, y_top + 126, 282, 214, "071726", 14)
    txt(rx_info + 141, y_top + 164, "杯身倾角：45.0°", 22, ice, b=1)
    txt(rx_info + 141, y_top + 210, "实测胶面：45.0°", 25, PEARL, b=1)
    txt(rx_info + 141, y_top + 258, "状态：稳稳站住不流动", 21, gold, b=1)
    txt(rx_info + 141, y_top + 302, "双连续网架锁住 96% 水", 19, SOFT_ICE)
    txt(lx + lw / 2, y_top + 404, "虽然九成六都是液态水，外观却具备固体的几何形状与弹性", 20, SOFT_ICE, b=1)

    # Right card: Warmed to 40 deg C (melted to 0 deg liquid), then re-chilled to 8 deg C
    rx, rw = 822, 690
    q_right = gold if solved else CORAL
    box(rx, y_top, rw, card_h, "141b2d", 20)
    box(rx, y_top, rw, card_h, q_right, 20, l=2.6, a=0.86)
    txt(rx + rw / 2, y_top + 40, "乙杯 · 先 40 ℃ 化水 → 再回 8 ℃ 冷透", 27, gold, b=1)
    txt(rx + rw / 2, y_top + 76, "同批密封 100 g（40 ℃ 时已化成 0° 平流稀水）", 21, SOFT_ICE)

    draw_tilted_jelly_cup(rx + 210, y_top + 246, state="gel45" if solved else "mystery", a=1.0)

    bx_info = rx + 378
    box(bx_info, y_top + 126, 282, 214, "071726", 14)
    box(bx_info, y_top + 126, 282, 214, q_right, 14, l=1.8, a=0.75)
    txt(bx_info + 141, y_top + 164, "40 ℃ 曾化成：0.0° 液体", 21, CORAL, b=1)
    if solved:
        txt(bx_info + 141, y_top + 214, "8 ℃ 复冷胶面：45.0°！", 25, gold, b=1)
        txt(bx_info + 141, y_top + 262, "稳稳重回果冻态站住", 22, PEARL, b=1)
        txt(bx_info + 141, y_top + 304, "物理结点重建 p > p_c", 19, SOFT_ICE)
        txt(rx + rw / 2, y_top + 404, "温和受热仅拆开链间物理结点，冷透跨过门槛即重建整张网！", 20, gold, b=1)
    else:
        txt(bx_info + 141, y_top + 216, "8 ℃ 复冷胶面： ?  °", 27, gold, b=1)
        txt(bx_info + 141, y_top + 266, "重回 45° 还是滑回 0°？", 21, ice, b=1)
        txt(bx_info + 141, y_top + 306, "加盖严锁水分未蒸发", 19, SOFT_ICE)
        txt(rx + rw / 2, y_top + 404, "同一杯果冻隔温水彻底融化后，放回冰箱还能凝回来吗？", 20, gold, b=1)


def draw_coil(cx, cy, rad=26, lobes=5, phase=0.0, q=gold, w=3.2, a=1.0):
    """Smooth single-molecule polymer random coil for swelling/dissolution bridge."""
    pts = []
    steps = 40
    for k in range(steps + 1):
        th = 2.0 * pi * k / steps * 1.35 + phase
        rr = rad * (0.56 + 0.35 * sin(lobes * th * 0.72 + phase))
        pts.append((cx + rr * cos(th), cy + 0.76 * rr * sin(th + 0.35)))
    path(pts, q, w, a)


def s01():
    """镜 1：两只倾斜 45° 的密封明胶果冻杯反差开场。"""
    draw_two_cups_top(solved=False)
    a5 = 0.36 + 0.64 * fast_cue(5)
    box(88, 594, 1424, 146, "0a1f31", 18, a=a5)
    box(88, 594, 1424, 146, gold, 18, l=2.2, a=0.75 * a5)
    txt(800, 638, "实验基准：同一批含水 96% 的明胶果冻 · 加盖锁住 100 g 总质量 · 终态均在 8 ℃ 冷透后倾斜 45°", 24, PEARL, b=1, a=a5)
    txt(800, 692, "反差悬念：乙杯在 40 ℃ 温水里明明已化成 0° 平流的液体，放回 8 ℃ 冷透再倾 45°，会停在几度？", 25, gold, b=1, a=a5)


def s02():
    """镜 2：保持两杯读数像素级零闪跳，下方亮出两种猜法并留白。"""
    draw_two_cups_top(solved=False)
    b6 = 0.38 + 0.62 * fast_cue(6)
    b7 = 0.38 + 0.62 * fast_cue(7)

    box(88, 594, 690, 146, "0c2538", 18, a=b6)
    box(88, 594, 690, 146, PEARL, 18, l=2.4, a=0.82 * b6)
    txt(433, 640, "猜法 A：重回 45° 稳稳站住", 27, PEARL, b=1, a=b6)
    txt(433, 694, "冷却后链段重新拉手成网，恢复果冻固体弹性", 22, ice, a=b6)

    box(822, 594, 690, 146, "1d1929", 18, a=b7)
    box(822, 594, 690, 146, CORAL, 18, l=2.4, a=0.82 * b7)
    txt(1167, 640, "猜法 B：滑回 0° 水平流平", 27, CORAL, b=1, a=b7)
    txt(1167, 694, "既然 40 ℃ 已彻底化成稀水，网架破了就回不去", 22, ice, a=b7)


def s03():
    """镜 3：米色书页路标（第六版下册 §14.9 第 476–480 页）与固液双连续网架定义。"""
    # Left: Beige textbook signpost (strictly textbook, section, title, pages + subtle decorative lines)
    box(100, 198, 584, 466, "efe4cf", 22)
    box(100, 198, 584, 466, "8f7450", 22, 3, 0.78)
    tag(392, 266, "傅献彩《物理化学》第六版下册", "5b452a", 510, z=28)
    line(160, 308, 624, 308, "b49d79", 2)
    tag(392, 382, "§14.9　凝　胶", "1a2a36", 510, z=44)
    tag(392, 456, "第十四章　胶体分散系统和大分子溶液", "3a4a56", 520, z=24)
    tag(392, 518, "印刷页：第 476 – 480 页", "7a5628", 490, z=29)
    line(178, 574, 606, 574, "c5b397", 3.2)
    line(218, 604, 566, 604, "cfc0a7", 3.2)

    # Right: Bicontinuous gel network & >95% water hydrogel card on matching warm paper surface
    rx, ry, rw, rh = 724, 198, 776, 466
    b5 = 0.38 + 0.62 * fast_cue(5)
    b8 = 0.38 + 0.62 * fast_cue(8)
    box(rx, ry, rw, rh, "f4ecdc", 22)
    box(rx, ry, rw, rh, "247488", 22, 3, 0.76)
    tag(rx + rw / 2, ry + 46, "胶凝成冻：固-液（或固-气）两相均连续！", "184c5e", 700, z=30)

    # Bicontinuous mesh box on warm paper
    mx, my, mw, mh = rx + 36, ry + 86, 332, 266
    box(mx, my, mw, mh, "d6ebf2", 16, a=b5)
    box(mx, my, mw, mh, "247488", 16, 2.2, 0.8 * b5)
    for gx in range(1, 5):
        px = mx + gx * (mw / 5.0)
        line(px, my + 16, px, my + mh - 16, "9c431b", 3.2, 0.85 * b5)
    for gy in range(1, 4):
        py = my + gy * (mh / 4.0)
        line(mx + 16, py, mx + mw - 16, py, "9c431b", 3.2, 0.85 * b5)
        for gx in range(1, 5):
            dot(mx + gx * (mw / 5.0), py, 5.2, "184c5e", 0, b5)
    txt(mx + mw / 2, my + mh + 26, "三维网架连续 + 网眼水道连续", 21, "184c5e", b=1, a=b5)

    ix = rx + 394
    items = [
        ("8a431b", "新制水凝胶含水 > 95%", "既有固体外形弹性，又保盐桥电导"),
        ("184c5e", "脱水后称干凝胶（xerogel）", "如硅胶干燥剂、干明胶、阿拉伯胶"),
        ("5b452a", "工业与生命处处是凝胶", "催化剂、橡胶、豆腐、肉类、细胞膜"),
    ]
    for idx, (qc, t1, t2) in enumerate(items):
        cy_c = ry + 88 + idx * 104
        ap = b5 if idx == 0 else b8
        box(ix, cy_c, 348, 88, "ebe0c9", 14, a=ap)
        box(ix, cy_c, 348, 88, qc, 14, 2, 0.72 * ap)
        txt(ix + 18, cy_c + 30, t1, 21, qc, align=-1, b=1, a=ap)
        txt(ix + 18, cy_c + 64, t2, 18, "1f2d38", align=-1, a=ap)


def s04():
    """镜 4：凝胶的分类（第 477 页）——弹性可逆凝胶 vs 刚性不可逆凝胶。"""
    b3 = 0.36 + 0.64 * fast_cue(3)
    b7 = 0.36 + 0.64 * fast_cue(7)

    # Left: Elastic / reversible gel
    lx, ly, lw, lh = 88, 130, 690, 610
    box(lx, ly, lw, lh, "0c2235", 20, a=b3)
    box(lx, ly, lw, lh, PEARL, 20, l=2.5, a=0.82 * b3)
    txt(lx + lw / 2, ly + 44, "(1) 弹性凝胶（可逆凝胶 reversible gel）", 27, PEARL, b=1, a=b3)
    txt(lx + lw / 2, ly + 82, "代表：明胶、琼脂、橡胶（柔性线型大分子连网）", 21, SOFT_ICE, b=1, a=b3)

    # Cycle diagram: swollen mesh <-> shrunken non-porous xerogel
    draw_mesh_patch(lx + 46, ly + 122, 224, 156, q_net=PEARL, q_liq="1b6f94", dense=True, a=b3)
    txt(lx + 158, ly + 302, "水凝胶（撑开富水）", 20, PEARL, b=1, a=b3)

    arrow_r(lx + 290, ly + 184, lx + 412, ly + 184, gold, 3.6, 11, b3)
    txt(lx + 351, ly + 162, "干燥脱水", 18, gold, b=1, a=b3)
    arrow_r(lx + 412, ly + 226, lx + 290, ly + 226, PEARL, 3.6, 11, b3)
    txt(lx + 351, ly + 252, "吸液升降温复原", 18, PEARL, b=1, a=b3)

    # Shrunken compact xerogel block
    box(lx + 448, ly + 154, 148, 96, "285d72", 12, a=b3)
    box(lx + 448, ly + 154, 148, 96, PEARL, 12, l=2.4, a=b3)
    txt(lx + 522, ly + 202, "体积显著干缩", 20, ice, b=1, a=b3)
    txt(lx + 522, ly + 302, "弹性干凝胶（紧密无孔）", 20, SOFT_ICE, b=1, a=b3)

    box(lx + 38, ly + 346, lw - 76, 232, "071726", 16, a=b3)
    txt(lx + lw / 2, ly + 386, "核心特征：可逆复凝 + 吸收液体有严格选择性", 23, gold, b=1, a=b3)
    txt(lx + 64, ly + 438, "• 明胶：在水中溶胀成胶，在苯中完全不溶胀", 21, ice, align=-1, a=b3)
    txt(lx + 64, ly + 486, "• 橡胶：吸收苯而溶胀成胶，却完全不吸水", 21, ice, align=-1, a=b3)
    txt(lx + 64, ly + 536, "• 干缩后再吸良溶剂并适当加热冷却，即可复原", 21, PEARL, align=-1, b=1, a=b3)

    # Right: Rigid / irreversible gel
    rx, ry, rw, rh = 822, 130, 690, 610
    box(rx, ry, rw, rh, "141b2d", 20, a=b7)
    box(rx, ry, rw, rh, CORAL, 20, l=2.5, a=0.84 * b7)
    txt(rx + rw / 2, ry + 44, "(2) 刚性凝胶（不可逆凝胶 irreversible gel）", 27, CORAL, b=1, a=b7)
    txt(rx + rw / 2, ry + 82, "代表：SiO₂（硅胶）、TiO₂、Al₂O₃、V₂O₅ 等无机微粒", 21, SOFT_ICE, b=1, a=b7)

    # Porous rigid bead framework: wet vs dry SAME volume!
    for idx_b, (bx, fill_q, cap_s) in enumerate([(rx + 56, "1b5c7a", "含水硅酸凝胶"), (rx + 422, "091724", "多孔干硅胶（体积不变）")]):
        box(bx, ry + 124, 212, 154, fill_q, 14, a=0.72 * b7)
        box(bx, ry + 124, 212, 154, CORAL, 14, l=2.4, a=0.88 * b7)
        for r_i in range(3):
            for c_i in range(4):
                dot(bx + 36 + c_i * 46, ry + 156 + r_i * 44, 15, "c49a6c", 0, 0.88 * b7)
                dot(bx + 36 + c_i * 46, ry + 156 + r_i * 44, 15, gold, 1.6, 0.75 * b7)
        txt(bx + 106, ry + 302, cap_s, 20, CORAL if idx_b else SOFT_ICE, b=1, a=b7)

    arrow_r(rx + 286, ry + 190, rx + 404, ry + 190, CORAL, 3.8, 11, b7)
    txt(rx + 345, ry + 166, "脱水定型", 18, gold, b=1, a=b7)
    txt(rx + 345, ry + 234, "× 加水不复凝", 19, CORAL, b=1, a=b7)

    box(rx + 38, ry + 346, rw - 76, 232, "071726", 16, a=b7)
    txt(rx + rw / 2, ry + 386, "核心特征：骨架刚性不可逆 + 毛细孔非选择吸液", 23, CORAL, b=1, a=b7)
    txt(rx + 64, ry + 438, "• 干燥脱水后刚性骨架不塌陷，总体积基本不变", 21, ice, align=-1, a=b7)
    txt(rx + 64, ry + 486, "• 干硅胶吸液靠毛细管作用：凡能润湿的液体都吸", 21, ice, align=-1, a=b7)
    txt(rx + 64, ry + 536, "• 再加水升温冷却也回不到原来的水凝胶（不可逆）", 21, CORAL, align=-1, b=1, a=b7)


def s05():
    """镜 5：揭晓暖化明胶复冷重回 45° 站住，以及 Flory-Stockmayer 树状成网判据。"""
    b4 = 0.34 + 0.66 * fast_cue(4)
    b6 = 0.34 + 0.66 * fast_cue(6)

    # Left: Solved 45 deg cup + physical vs covalent explanation
    lx, ly, lw, lh = 88, 130, 650, 610
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, gold, 20, l=2.6, a=0.86)
    txt(lx + lw / 2, ly + 44, "揭晓：乙杯 8 ℃ 冷透再倾 45° → 稳稳站回 45.0°！", 26, gold, b=1)

    draw_tilted_jelly_cup(lx + 206, ly + 228, state="gel45", a=1.0)
    box(lx + 362, ly + 124, 256, 198, "071726", 14)
    txt(lx + 490, ly + 164, "40 ℃ 温水：", 21, CORAL, b=1)
    txt(lx + 490, ly + 200, "只拆开氢键物理结点", 21, ice)
    txt(lx + 490, ly + 248, "8 ℃ 冷藏：", 21, PEARL, b=1)
    txt(lx + 490, ly + 284, "共价主链完好重连成网", 21, gold, b=1)

    box(lx + 34, ly + 368, lw - 68, 212, "071726", 16, a=b4)
    txt(lx + lw / 2, ly + 410, "为什么明胶能反复“化水 ↔ 成冻”？", 23, PEARL, b=1, a=b4)
    txt(lx + 56, ly + 462, "• 明胶肽链靠氢键与螺旋微区结成物理交联点（非共价死锁）", 20, ice, align=-1, a=b4)
    txt(lx + 56, ly + 508, "• 40 ℃ 热运动拆开物理结点 → 变成 0° 流动的大分子溶液", 20, SOFT_ICE, align=-1, a=b4)
    txt(lx + 56, ly + 552, "• 回到 8 ℃ 接通率 p 重新跨过门槛，整杯水再次被网架锁住", 20, gold, align=-1, b=1, a=b4)

    # Right: Flory-Stockmayer tree model diagram
    rx, ry, rw, rh = 770, 130, 742, 610
    box(rx, ry, rw, rh, "131b2e", 20, a=b6)
    box(rx, ry, rw, rh, PEARL, 20, l=2.5, a=0.84 * b6)
    txt(rx + rw / 2, ry + 44, "Flory-Stockmayer 树状网络模型（无环近似）", 27, PEARL, b=1, a=b6)
    txt(rx + rw / 2, ry + 82, "设每个交联结点有 f 个接口，每个接口独立接通概率为 p", 21, SOFT_ICE, a=b6)

    # Tree branching schematic (1 incoming -> f-1 = 3 outgoing)
    box(rx + 40, ry + 114, rw - 80, 250, "071726", 16, a=b6)
    jx, jy = rx + 250, ry + 240
    arrow_r(rx + 84, jy, jx - 22, jy, CORAL, 4.2, 13, b6)
    txt(rx + 150, jy - 24, "占去 1 个来路接口", 19, CORAL, b=1, a=b6)
    dot(jx, jy, 20, gold, 0, b6)
    txt(jx, jy, "f=4", 18, navy, b=1, a=b6)

    targets = [
        (rx + 476, ry + 158, True, "向外口 ①（接通 p）"),
        (rx + 476, ry + 240, True, "向外口 ②（接通 p）"),
        (rx + 476, ry + 322, False, "向外口 ③（未接 1−p）"),
    ]
    for tx, ty, alive, lbl in targets:
        if alive:
            arrow_r(jx + 20, jy, tx - 16, ty, PEARL, 3.8, 12, b6)
            dot(tx, ty, 13, PEARL, 0, b6)
            txt(tx + 26, ty, lbl, 20, PEARL, align=-1, b=1, a=b6)
        else:
            dash(jx + 20, jy, tx - 16, ty, gray, 2.8, 0.75 * b6)
            dot(tx, ty, 11, gray, 2.2, 0.75 * b6)
            txt(tx + 26, ty, lbl, 20, SOFT_ICE, align=-1, a=b6)

    box(rx + 40, ry + 392, rw - 80, 188, "081828", 16, a=b6)
    box(rx + 40, ry + 392, rw - 80, 188, gold, 16, l=2.2, a=0.85 * b6)
    txt(rx + rw / 2, ry + 436, "每步向外平均新增支路数：B = (f − 1) · p", 27, gold, b=1, a=b6)
    txt(rx + rw / 2, ry + 490, "贯通成胶条件：B > 1   ⟺   p > p_c = 1 / (f − 1)", 26, PEARL, b=1, a=b6)
    txt(rx + rw / 2, ry + 544, "（注：无环树状模型值用于定量判别成网阈值，真实凝胶含局部环路）", 19, SOFT_ICE, a=b6)


def s06():
    """镜 6：四接口模型定量账——p = 0.40（B = 1.20 成胶）vs p = 0.30（B = 0.90 流平）。"""
    b5 = 0.36 + 0.64 * fast_cue(5)
    b8 = 0.36 + 0.64 * fast_cue(8)

    # Left comparison cards
    lx, ly, lw, lh = 88, 130, 636, 610
    box(lx, ly, lw, 136, "0c2235", 18)
    box(lx, ly, lw, 136, gold, 18, l=2.2, a=0.8)
    txt(lx + lw / 2, ly + 44, "四接口模型（f = 4）：向外剩 f − 1 = 3 个口", 25, gold, b=1)
    txt(lx + lw / 2, ly + 94, f"临界接通概率  p_c = 1 / (4 − 1) = 1/3 ≈ {GEL_OK['p_c']:.3f}", 25, ice, b=1)

    # Card A: p = 0.40
    box(lx, ly + 158, lw, 212, "0b2638", 18, a=b5)
    box(lx, ly + 158, lw, 212, PEARL, 18, l=2.4, a=0.85 * b5)
    txt(lx + 28, ly + 200, "足量冷藏：p = 0.40 > 0.333", 25, PEARL, align=-1, b=1, a=b5)
    txt(lx + 28, ly + 248, f"• 平均新增支路 B = 3 × 0.40 = {GEL_OK['B']:.2f} > 1", 22, ice, align=-1, b=1, a=b5)
    txt(lx + 28, ly + 292, f"• 第 5 层支路数 B⁵ = {GEL_OK['B_pow_k']:.2f}（越长越广）", 21, SOFT_ICE, align=-1, a=b5)
    txt(lx + 28, ly + 336, f"• 贯通凝胶份额 {GEL_OK['gel_pct']:.1f}% → 斜 45° 稳住 45.0°", 21, gold, align=-1, b=1, a=b5)

    # Card B: p = 0.30
    box(lx, ly + 392, lw, 218, "1b1828", 18, a=b8)
    box(lx, ly + 392, lw, 218, CORAL, 18, l=2.4, a=0.85 * b8)
    txt(lx + 28, ly + 434, "冲稀或升温：p = 0.30 < 0.333", 25, CORAL, align=-1, b=1, a=b8)
    txt(lx + 28, ly + 482, f"• 平均新增支路 B = 3 × 0.30 = {SOL_LOW['B']:.2f} < 1", 22, ice, align=-1, b=1, a=b8)
    txt(lx + 28, ly + 526, f"• 第 5 层支路数 B⁵ = {SOL_LOW['B_pow_k']:.2f}（逐层断绝）", 21, SOFT_ICE, align=-1, a=b8)
    txt(lx + 28, ly + 570, "• 贯通网络 0%（孤立溶胶团）→ 滑回 0.0° 水平面", 21, CORAL, align=-1, b=1, a=b8)

    # Right quantitative plot: B^k vs generation k (drawn from frame 0 so zero bare empty axes!)
    rx, ry, rw, rh = 758, 130, 754, 610
    box(rx, ry, rw, rh, "0c2235", 20)
    box(rx, ry, rw, rh, PEARL, 20, l=2.3, a=0.74)
    txt(rx + rw / 2, ry + 42, "树状模型第 k 层期望支路数 B^k（f = 4）", 26, gold, b=1)

    ox, oy = rx + 96, ry + 506
    gw, gh = 590, 360
    line(ox, oy, ox + gw, oy, SOFT_ICE, 3)
    line(ox, oy, ox, oy - gh, SOFT_ICE, 3)
    txt(ox + gw / 2, oy + 58, "向外追踪层数 k（步数）", 22, SOFT_ICE, b=1)
    txt(ox - 16, oy - gh - 20, "平均支路数 B^k", 20, PEARL, align=-1, b=1)

    ymax = 3.2
    for yv in (0.0, 1.0, 2.0, 3.0):
        py = oy - gh * (yv / ymax)
        line(ox - 8, py, ox, py, SOFT_ICE, 2)
        txt(ox - 18, py, f"{yv:.1f}", 19, SOFT_ICE, align=1)
    for kv in range(0, 7):
        px = ox + gw * (kv / 6.0)
        line(px, oy, px, oy + 8, SOFT_ICE, 2)
        txt(px, oy + 26, str(kv), 19, SOFT_ICE)

    # Critical threshold horizontal line B^k = 1.0 (always visible at a=1.0)
    yc = oy - gh * (1.0 / ymax)
    dash(ox, yc, ox + gw, yc, gold, 2.8, 0.92)
    txt(ox + gw - 12, yc - 18, "临界线 p_c = 1/3（B = 1.00）", 19, gold, align=1, b=1)

    # Curve 1: p = 0.40 (B = 1.20, visible from frame 0!)
    pts_hi = [(ox + gw * (kv / 6.0), oy - gh * ((1.20 ** kv) / ymax)) for kv in range(7)]
    path(pts_hi, PEARL, 4.2, 1.0)
    for px, py in pts_hi:
        dot(px, py, 5.8, PEARL, 0, 1.0)
    txt(pts_hi[5][0] - 20, pts_hi[5][1] - 26, "p = 0.40（B = 1.20 成胶）", 20, PEARL, align=1, b=1)

    # Curve 2: p = 0.30 (B = 0.90, highlights on b8, label placed cleanly below curve inside card!)
    pts_lo = [(ox + gw * (kv / 6.0), oy - gh * ((0.90 ** kv) / ymax)) for kv in range(7)]
    path(pts_lo, CORAL, 4.0, b8)
    for px, py in pts_lo:
        dot(px, py, 5.5, CORAL, 0, b8)
    txt(ox + gw - 12, oy - 30, "p = 0.30（B = 0.90 断绝流平）", 20, CORAL, align=1, b=1, a=b8)


def s07():
    """镜 7：凝胶的形成（第 478 页）——分散法与凝聚法前两项（升降温、转换溶剂）。"""
    b2 = 0.36 + 0.64 * fast_cue(2)
    b4 = 0.36 + 0.64 * fast_cue(4)
    b7 = 0.36 + 0.64 * fast_cue(7)

    # Top banner: Dispersion method vs Condensation method
    box(88, 128, 1424, 154, "0c2235", 18, a=b2)
    box(88, 128, 1424, 154, gold, 18, l=2.4, a=0.82 * b2)
    txt(380, 168, "途径一：分散法（第 478 页）", 26, gold, b=1, a=b2)
    txt(380, 214, "固态聚合物直接吸收适宜良溶剂膨胀分散成胶", 21, ice, a=b2)
    txt(380, 252, "实例：干橡胶吸收一定体积的苯 → 橡胶凝胶", 21, PEARL, b=1, a=b2)
    line(748, 148, 748, 262, SOFT_ICE, 2, 0.35 * b2)
    txt(1130, 168, "途径二：凝聚法（胶凝过程，四种促凝手段）", 26, PEARL, b=1, a=b2)
    txt(1130, 214, "使溶液或溶胶中的分散颗粒相互联结成空间网架：", 21, ice, a=b2)
    txt(1130, 252, "(1) 改变温度 · (2) 转换溶剂 · (3) 加电解质 · (4) 化学/交联反应", 20, gold, b=1, a=b2)

    # Bottom Left: (1) Changing temperature
    lx, ly, lw, lh = 88, 306, 690, 434
    box(lx, ly, lw, lh, "0c2235", 20, a=b4)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.82 * b4)
    txt(lx + lw / 2, ly + 44, "凝聚法 (1)　改变温度（降温或升温交联）", 26, PEARL, b=1, a=b4)

    box(lx + 36, ly + 86, lw - 72, 174, "071726", 14, a=b4)
    txt(lx + 162, ly + 132, "热溶胶 / 热溶液", 22, CORAL, b=1, a=b4)
    txt(lx + 162, ly + 174, "琼脂、明胶、肥皂水", 20, SOFT_ICE, a=b4)
    txt(lx + 162, ly + 216, "（受热溶解分散）", 19, SOFT_ICE, a=b4)
    arrow_r(lx + 292, ly + 172, lx + 402, ly + 172, PEARL, 4.2, 13, b4)
    txt(lx + 347, ly + 146, "冷却降温", 19, gold, b=1, a=b4)
    draw_mesh_patch(lx + 422, ly + 106, 204, 132, q_net=PEARL, q_liq="1a6c90", dense=True, a=b4)

    txt(lx + 44, ly + 306, "• 降温成胶：溶解度下降，分散颗粒相互联结成网", 21, ice, align=-1, a=b4)
    txt(lx + 44, ly + 354, "• 升温成胶：有些溶液或溶胶在受热时发生交联反应成胶", 21, gold, align=-1, b=1, a=b4)
    txt(lx + 44, ly + 398, "  （如蛋白质受热变性交联凝固、热固性体系交联）", 19, SOFT_ICE, align=-1, a=b4)

    # Bottom Right: (2) Solvent exchange
    rx, ry, rw, rh = 822, 306, 690, 434
    box(rx, ry, rw, lh, "141b2d", 20, a=b7)
    box(rx, ry, rw, lh, AMBER, 20, l=2.4, a=0.84 * b7)
    txt(rx + rw / 2, ry + 44, "凝聚法 (2)　转换溶剂（加入不良溶剂）", 26, gold, b=1, a=b7)

    box(rx + 36, ry + 86, rw - 72, 174, "071726", 14, a=b7)
    box(rx + 64, ry + 114, 176, 118, "145a78", 12, a=0.82 * b7)
    txt(rx + 152, ry + 156, "高级脂肪酸铜", 21, PEARL, b=1, a=b7)
    txt(rx + 152, ry + 196, "水溶液（溶胶）", 20, ice, a=b7)
    arrow_r(rx + 260, ry + 172, rx + 394, ry + 172, gold, 4.2, 13, b7)
    txt(rx + 327, ry + 142, "+ 乙醇 C₂H₅OH", 19, CORAL, b=1, a=b7)
    txt(rx + 327, ry + 204, "替换原良溶剂", 18, SOFT_ICE, a=b7)
    draw_mesh_patch(rx + 416, ry + 106, 212, 132, q_net=PEARL, q_liq="185f68", dense=True, a=b7)

    txt(rx + 44, ry + 306, "• 原理：用分散相溶解度较小的溶剂替换原有良溶剂", 21, ice, align=-1, a=b7)
    txt(rx + 44, ry + 354, "• 课本实例：高级脂肪酸铜水溶液中加入乙醇 → 迅速胶凝", 21, PEARL, align=-1, b=1, a=b7)
    txt(rx + 44, ry + 398, "• 溶剂变差迫使分散颗粒脱溶剂化、彼此搭接成三维网架", 19, SOFT_ICE, align=-1, a=b7)


def s08():
    """镜 8：凝聚法 (3) 加入电解质与完整 9 离子 Hofmeister 感胶离子序（第 478 页）。"""
    b2 = 0.38 + 0.62 * fast_cue(2)
    b4 = 0.36 + 0.64 * fast_cue(4)
    b6 = 0.34 + 0.66 * fast_cue(6)
    b7 = 0.34 + 0.66 * fast_cue(7)

    box(88, 128, 1424, 118, "0c2235", 18, a=b2)
    box(88, 128, 1424, 118, gold, 18, l=2.3, a=0.82 * b2)
    txt(800, 168, "凝聚法 (3)　加入大量电解质（盐析效应）与 Hofmeister 感胶离子序（第 478 页）", 27, gold, b=1, a=b2)
    txt(800, 212, "大分子溶液胶凝主要受阴离子影响，排序与离子的水化能力一致：", 22, SOFT_ICE, a=b2)

    # Full 9-anion Hofmeister scale strip
    anions = [
        ("SO₄²⁻", "硫酸根", "left"),
        ("C₄H₄O₆²⁻", "酒石酸根", "left"),
        ("CH₃COO⁻", "醋酸根", "left"),
        ("Cl⁻", "氯离子（分界）", "mid"),
        ("NO₃⁻", "硝酸根", "right"),
        ("ClO₃⁻", "氯酸根", "right"),
        ("Br⁻", "溴离子", "right"),
        ("I⁻", "碘离子", "right"),
        ("SCN⁻", "硫氰酸根", "right"),
    ]
    sx0 = 92
    card_w = 142
    step_x = 159
    sy = 278
    for idx, (sym, cname, zone) in enumerate(anions):
        cx = sx0 + idx * step_x
        if zone == "left":
            qc, bg = PEARL, "0b2a3c"
        elif zone == "mid":
            qc, bg = gold, "262015"
        else:
            qc, bg = CORAL, "251622"
        box(cx, sy, card_w, 134, bg, 14, a=b4)
        box(cx, sy, card_w, 134, qc, 14, l=2.6 if zone == "mid" else 2.0, a=0.88 * b4)
        txt(cx + card_w / 2, sy + 48, sym, 22 if len(sym) > 6 else 26, qc, b=1, a=b4)
        txt(cx + card_w / 2, sy + 98, cname, 17 if len(cname) > 4 else 19, ice, b=(zone == "mid"), a=b4)
        if idx < len(anions) - 1:
            txt(cx + card_w + 8.5, sy + 52, ">", 24, gold, b=1, a=b4)

    # Short pointer stem from Cl- card bottom to opaque-backed pill + dashed divider in gap midpoint (x=737)
    cl_center = sx0 + 3 * step_x + card_w / 2
    line(cl_center, sy + 134, cl_center, 425, gold, 3.0, 0.85 * b6)
    box(cl_center - 94, 425, 188, 34, "141b2d", 17, a=b6)
    tag(cl_center, 442, "Cl⁻ 分界基准", gold, 184, b6, z=20)
    dash(737, 482, 737, 730, gold, 2.4, 0.65 * b6)

    # Left explanation box: before Cl- accelerates gelation
    box(88, 474, 594, 264, "0b2538", 18, a=b6)
    box(88, 474, 594, 264, PEARL, 18, l=2.4, a=0.85 * b6)
    txt(385, 520, "排在 Cl⁻ 以前：强水化离子 → 加速胶凝", 25, PEARL, b=1, a=b6)
    txt(116, 574, "• 代表：SO₄²⁻、酒石酸根 C₄H₄O₆²⁻、CH₃COO⁻", 21, ice, align=-1, a=b6)
    txt(116, 622, "• 机理：强烈夺取大分子周围的水化层（盐析脱稳）", 21, SOFT_ICE, align=-1, a=b6)
    txt(116, 670, "• 结果：暴露的大分子链段更容易彼此搭接成网！", 21, PEARL, align=-1, b=1, a=b6)

    # Right explanation box: after Cl- inhibits gelation
    box(792, 474, 720, 264, "1d1625", 18, a=b7)
    box(792, 474, 720, 264, CORAL, 18, l=2.4, a=0.85 * b7)
    txt(1152, 520, "排在 Cl⁻ 以后：弱水化离子 → 阻止胶凝", 25, CORAL, b=1, a=b7)
    txt(820, 574, "• 代表：NO₃⁻、ClO₃⁻、Br⁻、I⁻、SCN⁻（盐溶倾向强）", 21, ice, align=-1, a=b7)
    txt(820, 622, "• 机理：易吸附在链段上并扰乱水的氢键网，阻碍物理交联", 21, SOFT_ICE, align=-1, a=b7)
    txt(820, 670, "• 结果：明胶中若加大量 KI 或 KSCN，冷到室温也难凝成冻！", 21, CORAL, align=-1, b=1, a=b7)


def s09():
    """镜 9：凝聚法 (4) 化学反应 Ba(SCN)₂ + MgSO₄ → BaSO₄ 三档浓度对照与交联反应（第 478 页）。"""
    box(88, 128, 1424, 86, "0c2235", 16)
    box(88, 128, 1424, 86, gold, 16, l=2.2, a=0.8)
    txt(800, 171, "凝聚法 (4)　化学反应浓度调控：Ba(SCN)₂ + MgSO₄ → BaSO₄ + Mg(SCN)₂（第 478 页）", 26, gold, b=1)

    tiers = [
        (
            88,
            0.36 + 0.64 * fast_cue(3),
            PEARL,
            "① 极稀浓度档",
            "10⁻⁵ ~ 10⁻⁴ mol · dm⁻³",
            "sol",
            "得到：BaSO₄ 溶胶",
            "成核数量少、粒子间距远",
            "双电层排斥稳定分散不沉不凝",
        ),
        (
            568,
            0.36 + 0.64 * fast_cue(4),
            AMBER,
            "② 较大（中等）浓度档",
            "0.02 ~ 0.1 mol · dm⁻³",
            "crystal",
            "得到：结晶状 BaSO₄ 沉淀",
            "过饱和适中，利于晶核有序长大",
            "重晶粒直接沉入杯底分相",
        ),
        (
            1048,
            0.36 + 0.64 * fast_cue(6),
            CORAL,
            "③ 极高浓度档",
            "2 ~ 3 mol · dm⁻³",
            "gel",
            "得到：半固体 BaSO₄ 凝胶！",
            "瞬间爆发海量胶核、间距极近",
            "来不及长晶就原地连网锁死全部水",
        ),
    ]
    for cx, ap, qc, title_s, conc_s, mode, res_s, l1, l2 in tiers:
        box(cx, 234, 464, 404, "0c2235", 20, a=ap)
        box(cx, 234, 464, 404, qc, 20, l=2.5, a=0.85 * ap)
        txt(cx + 232, 274, title_s, 26, qc, b=1, a=ap)
        tag(cx + 232, 318, conc_s, qc, 360, ap, z=21)

        # Beaker illustration inside each card
        bx, by, bw, bh = cx + 112, 352, 240, 140
        box(bx, by, bw, bh, "071726", 12, a=ap)
        box(bx + 4, by + 20, bw - 8, bh - 24, "15506e" if mode != "gel" else "7a483b", 8, a=0.45 * ap)
        box(bx, by, bw, bh, "93c8dc", 12, l=2.6, a=0.82 * ap)
        if mode == "sol":
            for dx, dy in [(45, 52), (102, 74), (168, 48), (74, 106), (146, 104), (198, 86)]:
                dot(bx + dx, by + dy, 5.2, PEARL, 0, 0.92 * ap)
        elif mode == "crystal":
            for dx in range(28, 214, 28):
                poly([(bx + dx, by + 112), (bx + dx + 12, by + 122), (bx + dx, by + 132), (bx + dx - 12, by + 122)], gold, a=0.92 * ap)
        else:
            draw_mesh_patch(bx + 8, by + 22, bw - 16, bh - 28, q_net=CORAL, q_liq="355b6e", dense=True, a=ap)

        txt(cx + 232, 524, res_s, 23, qc, b=1, a=ap)
        txt(cx + 232, 564, l1, 20, ice, a=ap)
        txt(cx + 232, 602, l2, 19, SOFT_ICE, a=ap)

    box(88, 656, 1424, 84, "081928", 16)
    box(88, 656, 1424, 84, PEARL, 16, l=2.0, a=0.72)
    txt(800, 698, "交联反应（crosslinking reaction）：用化学键把分子链相互连接成网，是大分子溶液或溶胶胶凝的主要手段", 23, PEARL, b=1)


def s10():
    """镜 10：凝胶性质 (1) 溶胀作用（有限 vs 无限溶胀）与古代“湿木裂石”（第 478–479 页）。"""
    b3 = 0.36 + 0.64 * fast_cue(3)
    b6 = 0.36 + 0.64 * fast_cue(6)

    # Left: Limited vs unlimited swelling
    lx, ly, lw, lh = 88, 130, 690, 610
    box(lx, ly, lw, lh, "0c2235", 20, a=b3)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.82 * b3)
    txt(lx + lw / 2, ly + 44, "性质 (1)　膨胀（溶胀 swelling）：有限 vs 无限", 26, PEARL, b=1, a=b3)

    # Stage 1: dry gel -> Stage 2: limited swelling -> Stage 3: unlimited swelling
    box(lx + 38, ly + 104, 150, 144, "244c60", 12, a=b3)
    draw_mesh_patch(lx + 46, ly + 112, 134, 128, q_net=PEARL, q_liq="12384c", dense=True, a=b3)
    txt(lx + 113, ly + 274, "干明胶块", 20, SOFT_ICE, b=1, a=b3)

    arrow_r(lx + 198, ly + 176, lx + 244, ly + 176, PEARL, 3.6, 10, b3)
    draw_mesh_patch(lx + 254, ly + 88, 190, 176, q_net=gold, q_liq="1c6e92", dense=True, a=b3)
    txt(lx + 349, ly + 288, "冷水：有限溶胀", 20, gold, b=1, a=b3)
    txt(lx + 349, ly + 318, "（网架撑开不解体）", 18, SOFT_ICE, a=b3)

    arrow_r(lx + 454, ly + 176, lx + 500, ly + 176, CORAL, 3.6, 10, b3)
    box(lx + 510, ly + 88, 146, 176, "134e6f", 14, a=0.65 * b3)
    box(lx + 510, ly + 88, 146, 176, CORAL, 14, l=2.0, a=0.82 * b3)
    draw_coil(lx + 558, ly + 138, 22, 5, 0.4, CORAL, 3.0, b3)
    draw_coil(lx + 608, ly + 212, 22, 5, 1.8, gold, 3.0, b3)
    txt(lx + 583, ly + 288, "升温：无限溶胀", 20, CORAL, b=1, a=b3)
    txt(lx + 583, ly + 318, "（网破彻底溶解）", 18, SOFT_ICE, a=b3)

    box(lx + 36, ly + 356, lw - 72, 224, "071726", 16, a=b3)
    txt(lx + 56, ly + 398, "• 溶胀是放热过程：仅从热力学看升温溶胀度本应减小", 21, ice, align=-1, a=b3)
    txt(lx + 56, ly + 448, "• 但升温削弱网络交联强度，可把明胶从有限溶胀推向无限溶胀", 21, gold, align=-1, b=1, a=b3)
    txt(lx + 56, ly + 498, "• 选择性铁律：明胶吸水溶胀不吸苯；橡胶吸苯不吸水", 21, PEARL, align=-1, a=b3)
    txt(lx + 56, ly + 544, "• 溶胀受阻时对外产生极大的压力 —— 溶胀压！", 21, CORAL, align=-1, b=1, a=b3)

    # Right: Ancient Chinese "湿木裂石" (splitting rock with wet wooden wedge)
    rx, ry, rw, rh = 822, 130, 690, 610
    box(rx, ry, rw, rh, "141b2d", 20, a=b6)
    box(rx, ry, rw, rh, gold, 20, l=2.6, a=0.86 * b6)
    txt(rx + rw / 2, ry + 44, "溶胀压的威力：我国古代“湿木裂石”（第 479 页）", 26, gold, b=1, a=b6)

    # Granite blocks + central expanding wooden wedge + water droplets + outward force arrows
    cx_rock = rx + rw / 2
    spread = 10.0 + 8.0 * fast_cue(7)
    # Left rock half
    poly(
        [
            (rx + 68, ry + 132),
            (cx_rock - 46 - spread, ry + 132),
            (cx_rock - 18 - spread, ry + 324),
            (cx_rock - 8 - spread, ry + 432),
            (rx + 68, ry + 432),
        ],
        "495866",
        a=b6,
    )
    # Right rock half
    poly(
        [
            (cx_rock + 46 + spread, ry + 132),
            (rx + rw - 68, ry + 132),
            (rx + rw - 68, ry + 432),
            (cx_rock + 8 + spread, ry + 432),
            (cx_rock + 18 + spread, ry + 324),
        ],
        "495866",
        a=b6,
    )
    # Swollen wooden wedge inside crack
    poly(
        [
            (cx_rock - 42 - spread * 0.6, ry + 124),
            (cx_rock + 42 + spread * 0.6, ry + 124),
            (cx_rock + 15 + spread * 0.4, ry + 334),
            (cx_rock - 15 - spread * 0.4, ry + 334),
        ],
        "b8773a",
        a=b6,
    )
    txt(cx_rock, ry + 162, "干木楔", 21, "1d1208", b=1, a=b6)
    txt(cx_rock, ry + 194, "吸水溶胀", 18, "1d1208", b=1, a=b6)

    # Water drops pouring onto wooden wedge
    for dx, dy in [(-24, 92), (0, 84), (24, 94)]:
        dot(cx_rock + dx, ry + dy, 7, PEARL, 0, b6)
    txt(cx_rock + 122, ry + 96, "注水润湿木质纤维", 20, PEARL, b=1, a=b6)

    # Huge outward swelling pressure arrows cleanly below text + propagating crack at bottom
    arrow_r(cx_rock - 34, ry + 252, cx_rock - 148, ry + 252, CORAL, 5.2, 16, b6)
    arrow_r(cx_rock + 34, ry + 252, cx_rock + 148, ry + 252, CORAL, 5.2, 16, b6)
    txt(rx + 156, ry + 214, "溶胀压 P", 23, CORAL, b=1, a=b6)
    txt(rx + rw - 156, ry + 214, "溶胀压 P", 23, CORAL, b=1, a=b6)
    path([(cx_rock, ry + 336), (cx_rock - 12, ry + 378), (cx_rock + 10, ry + 412), (cx_rock - 4, ry + 444)], CORAL, 4.0, b6)

    box(rx + 42, ry + 468, rw - 84, 112, "071726", 14, a=b6)
    txt(rx + rw / 2, ry + 504, "干木楔打入岩石裂缝再浇水 → 木质纤维凝胶吸水有限溶胀", 21, ice, b=1, a=b6)
    txt(rx + rw / 2, ry + 548, "受岩石约束产生高达数十兆帕的溶胀压，将巨石生生劈裂！", 22, gold, b=1, a=b6)


def s11():
    """镜 11：性质 (2) 离浆现象（老化脱液收缩“出汗”，第 479 页）。"""
    b3 = 0.36 + 0.64 * fast_cue(3)
    b6 = 0.36 + 0.64 * fast_cue(6)

    # Left: Microscopic aging & syneresis mechanism
    lx, ly, lw, lh = 88, 130, 724, 610
    box(lx, ly, lw, lh, "0c2235", 20, a=b3)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.82 * b3)
    txt(lx + lw / 2, ly + 44, "性质 (2)　离浆现象（desizing / 脱液收缩“出汗”）", 26, PEARL, b=1, a=b3)

    # Fresh gel vs Aged gel squeezing out top & side water layer
    draw_mesh_patch(lx + 46, ly + 118, 248, 214, q_net=PEARL, q_liq="1c6e92", dense=False, a=b3)
    txt(lx + 170, ly + 362, "新制凝胶（网架松散饱水）", 21, PEARL, b=1, a=b3)

    arrow_r(lx + 312, ly + 224, lx + 412, ly + 224, gold, 4.2, 13, b3)
    txt(lx + 362, ly + 194, "久置老化", 20, gold, b=1, a=b3)

    # Outer cup with exuded liquid layer around slightly contracted ordered gel block
    box(lx + 432, ly + 118, 248, 214, "19648a", 16, a=0.46 * b3)
    box(lx + 432, ly + 118, 248, 214, "8ec5da", 16, l=2.4, a=0.82 * b3)
    draw_mesh_patch(lx + 456, ly + 154, 200, 166, q_net=gold, q_liq="184c68", dense=True, a=b3)
    txt(lx + 556, ly + 136, "析出清液层（“出汗”）", 18, PEARL, b=1, a=b3)
    txt(lx + 556, ly + 362, "老化凝胶（外形基本不变）", 21, gold, b=1, a=b3)

    box(lx + 38, ly + 402, lw - 76, 178, "071726", 16, a=b3)
    txt(lx + 50, ly + 444, "• 胶凝后性质仍在持续变化（老化）：弹性明胶与刚性硅酸水凝胶都有", 19, ice, align=-1, maxw=lw - 100, a=b3)
    txt(lx + 50, ly + 492, "• 网架颗粒相互进一步收缩靠近、排列更有序，挤出一部分包裹液体", 19, gold, align=-1, b=1, maxw=lw - 100, a=b3)
    txt(lx + 50, ly + 540, "• 课本指出：研究生物体中的离浆现象，对了解人体衰老过程有重要意义", 19, PEARL, align=-1, maxw=lw - 100, a=b3)

    # Right: Three textbook & everyday examples
    rx, ry, rw, rh = 844, 130, 668, 610
    examples = [
        (gold, "实例 ①　夏夜久置的稀饭与开盖酸奶", "米汤淀粉凝胶与酪蛋白凝胶静置收缩", "表面汪出一层清亮水分，正是典型离浆析水"),
        (CORAL, "实例 ②　久置冬瓜与西瓜腐烂“流水”", "果肉细胞与果胶部分网架老化腐烂收缩", "液体从网眼中流出并破壳而出，更易招细菌侵袭"),
        (PEARL, "实例 ③　刚性硅酸水凝胶与生物组织老化", "并非干涸蒸发，加盖密封同样会挤出液珠", "组织胶原网架随年龄有序收缩脱液 → 皮肤与软骨失水"),
    ]
    for idx, (qc, t1, t2, t3) in enumerate(examples):
        cy_e = ry + idx * 208
        box(rx, cy_e, rw, 186, "0c2235", 18, a=b6)
        box(rx, cy_e, rw, 186, qc, 18, l=2.4, a=0.84 * b6)
        txt(rx + 30, cy_e + 44, t1, 24, qc, align=-1, b=1, a=b6)
        txt(rx + 30, cy_e + 96, t2, 21, ice, align=-1, a=b6)
        txt(rx + 30, cy_e + 142, t3, 20, SOFT_ICE, align=-1, b=1, a=b6)


def s12():
    """镜 12：性质 (3) 定温触变现象——课本第 479 页可逆式“凝胶 ⇌ 溶胶”与油漆刷涂。"""
    b3 = 0.36 + 0.64 * fast_cue(3)
    b6 = 0.36 + 0.64 * fast_cue(6)

    # Top textbook isothermal reversible equation box (p. 479)
    box(88, 128, 1424, 212, "0c2235", 20)
    box(88, 128, 1424, 212, gold, 20, l=2.6, a=0.88)
    txt(800, 168, "性质 (3)　触变现象（thixotropy，第 479 页）—— 定温下的机械可逆转变", 27, gold, b=1)

    # Exact textbook equation: 凝胶  ⇌  溶胶  with top/bottom conditions
    txt(520, 256, "凝　胶", 42, PEARL, b=1, serif=True)
    txt(1080, 256, "溶　胶", 42, CORAL, b=1, serif=True)
    # Upper harpoon ->
    line(642, 244, 958, 244, CORAL, 4.0)
    poly([(958, 244), (936, 230), (936, 244)], CORAL)
    txt(800, 218, "摇动（发生触变）", 23, CORAL, b=1)
    # Lower harpoon <-
    line(642, 268, 958, 268, PEARL, 4.0)
    poly([(642, 268), (664, 282), (664, 268)], PEARL)
    txt(800, 304, "静止（发生胶凝）", 23, PEARL, b=1)

    # Bottom Left: Microscopic rod-particle network breaking & re-forming
    lx, ly, lw, lh = 88, 364, 690, 376
    box(lx, ly, lw, lh, "0c2235", 20, a=b3)
    box(lx, ly, lw, lh, PEARL, 20, l=2.3, a=0.82 * b3)
    txt(lx + lw / 2, ly + 42, "典型体系：泥浆、油漆、药膏、Al(OH)₃、V₂O₅、白土", 23, PEARL, b=1, a=b3)

    # Rested rod house-of-cards mesh vs stirred aligned rods
    box(lx + 36, ly + 78, 276, 186, "071726", 14, a=b3)
    rods_mesh = [
        (72, 118, 162, 148), (144, 106, 116, 198), (178, 128, 268, 114),
        (194, 108, 232, 214), (82, 210, 196, 188), (168, 232, 278, 196),
    ]
    for x0, y0, x1, y1 in rods_mesh:
        line(lx + x0, ly + y0, lx + x1, ly + y1, PEARL, 5.0, b3)
    txt(lx + 174, ly + 292, "静止：线状粒子搭成网架", 20, PEARL, b=1, a=b3)
    txt(lx + 174, ly + 326, "（不流动的凝胶）", 19, SOFT_ICE, a=b3)

    arrow_r(lx + 326, ly + 156, lx + 372, ly + 156, CORAL, 3.6, 10, b3)
    arrow_r(lx + 372, ly + 190, lx + 326, ly + 190, PEARL, 3.6, 10, b3)

    box(lx + 384, ly + 78, 270, 186, "071726", 14, a=b3)
    for ry_i in (114, 148, 182, 216):
        line(lx + 414, ly + ry_i, lx + 504, ly + ry_i, CORAL, 5.0, b3)
        line(lx + 534, ly + ry_i + 8, lx + 624, ly + ry_i + 8, CORAL, 5.0, b3)
    txt(lx + 519, ly + 292, "搅动：网破粒子离散顺流", 20, CORAL, b=1, a=b3)
    txt(lx + 519, ly + 326, "（易流动的溶胶）", 19, SOFT_ICE, a=b3)

    # Bottom Right: Brushing paint application (strictly padded inside inner dark box!)
    rx, ry, rw, rh = 822, 364, 690, 376
    box(rx, ry, rw, lh, "141b2d", 20, a=b6)
    box(rx, ry, rw, lh, CORAL, 20, l=2.4, a=0.84 * b6)
    txt(rx + rw / 2, ry + 42, "工程妙用：刷油漆、抹药膏与钻井泥浆", 25, gold, b=1, a=b6)

    box(rx + 40, ry + 84, rw - 80, 146, "071726", 14, a=b6)
    txt(rx + 56, ry + 128, "① 涂抹瞬间（剪切搅动）：网架拆散变稀溶胶，顺滑摊平无刷痕", 19, CORAL, align=-1, b=1, maxw=rw - 112, a=b6)
    txt(rx + 56, ry + 182, "② 停刷静置（剪切消失）：粒子重连成凝胶，停在竖墙不流挂！", 19, PEARL, align=-1, b=1, maxw=rw - 112, a=b6)

    txt(rx + rw / 2, ry + 278, "关键区分：触变全程在“恒定温度”下靠外力摇动/静止循环", 22, gold, b=1, a=b6)
    txt(rx + rw / 2, ry + 324, "（而明胶果冻化水复凝靠的是“升温/降温”，切勿把热可逆误叫触变！）", 20, SOFT_ICE, a=b6)


def s13():
    """镜 13：性质 (4) 多孔干硅胶强力吸附与性质 (5) 凝胶网眼扩散筛分（第 479 页）。"""
    b2 = 0.36 + 0.64 * fast_cue(2)
    b6 = 0.36 + 0.64 * fast_cue(6)

    # Left: Property (4) Adsorption
    lx, ly, lw, lh = 88, 130, 690, 610
    box(lx, ly, lw, lh, "0c2235", 20, a=b2)
    box(lx, ly, lw, lh, gold, 20, l=2.4, a=0.84 * b2)
    txt(lx + lw / 2, ly + 44, "性质 (4)　吸附作用：刚性干胶 vs 弹性干胶", 26, gold, b=1, a=b2)

    # Porous silica xerogel adsorbing vapor dots vs non-porous dry gelatin block
    box(lx + 42, ly + 96, 286, 232, "071726", 16, a=b2)
    box(lx + 42, ly + 96, 286, 232, PEARL, 16, l=2.2, a=0.85 * b2)
    for r_i in range(3):
        for c_i in range(4):
            bx_p = lx + 82 + c_i * 64
            by_p = ly + 144 + r_i * 64
            dot(bx_p, by_p, 19, "b68f66", 0, 0.88 * b2)
            dot(bx_p + 24, by_p + 18, 4.5, PEARL, 0, 0.95 * b2)
    txt(lx + 185, ly + 356, "刚性干凝胶（如硅胶干燥剂）", 21, PEARL, b=1, a=b2)
    txt(lx + 185, ly + 392, "满身毛细孔 · 巨大比表面积", 19, ice, a=b2)

    box(lx + 362, ly + 96, 286, 232, "071726", 16, a=b2)
    box(lx + 414, ly + 146, 182, 132, "3a5266", 12, a=0.92 * b2)
    txt(lx + 505, ly + 212, "链段紧密堆积", 21, SOFT_ICE, b=1, a=b2)
    txt(lx + 505, ly + 356, "弹性干凝胶（如干明胶块）", 21, CORAL, b=1, a=b2)
    txt(lx + 505, ly + 392, "干燥收缩塌陷 · 基本无孔", 19, SOFT_ICE, a=b2)

    box(lx + 42, ly + 436, lw - 84, 144, "071726", 14, a=b2)
    txt(lx + lw / 2, ly + 478, "刚性干胶保留完整多孔毛细管骨架 → 极强的气体与溶质吸附能力", 21, gold, b=1, a=b2)
    txt(lx + lw / 2, ly + 528, "广泛用作实验室防潮硅胶、催化剂载体与色谱吸附填料", 20, SOFT_ICE, a=b2)

    # Right: Property (5) Diffusion & Sieving action (non-overlapping lanes!)
    rx, ry, rw, rh = 822, 130, 690, 610
    box(rx, ry, rw, lh, "141b2d", 20, a=b6)
    box(rx, ry, rw, lh, PEARL, 20, l=2.4, a=0.84 * b6)
    txt(rx + rw / 2, ry + 44, "性质 (5)　凝胶中的扩散与筛分作用（sieve effect）", 25, PEARL, b=1, a=b6)

    sx, sy, sw, sh = rx + 42, ry + 96, rw - 84, 248
    box(sx, sy, sw, sh, "071726", 16, a=b6)
    # Title sits in clear space sy+22 above mesh starting at sy+44!
    txt(sx + 304, sy + 22, "凝胶骨架网孔筛", 19, gold, b=1, a=b6)
    draw_mesh_patch(sx + 206, sy + 44, 196, sh - 56, q_net=gold, q_liq="196182", dense=True, a=b6)

    # Fast small ions in dedicated upper/middle through-lanes (py_i = 74, 150)
    txt(sx + 102, sy + 42, "小离子快穿", 18, PEARL, b=1, a=b6)
    for py_i in (74, 150):
        dot(sx + 74, sy + py_i, 6.5, PEARL, 0, b6)
        arrow_r(sx + 92, sy + py_i, sx + 510, sy + py_i, PEARL, 2.8, 10, b6)
        dot(sx + 534, sy + py_i, 6.5, PEARL, 0, b6)

    # Large macromolecule coils in dedicated unobstructed lanes (py_c = 112, 192)
    for py_c, ph_c in [(112, 0.5), (192, 1.7)]:
        draw_coil(sx + 98, sy + py_c, 21, 5, ph_c, CORAL, 3.2, b6)
        arrow_r(sx + 128, sy + py_c, sx + 194, sy + py_c, CORAL, 2.8, 9, b6)
    txt(sx + 114, sy + 228, "大分子受阻分级", 18, CORAL, b=1, a=b6)

    box(rx + 42, ry + 368, rw - 84, 212, "071726", 16, a=b6)
    txt(rx + 54, ry + 412, "• 大分子扩散速率直接取决于凝胶骨架空隙（网眼）大小", 20, ice, align=-1, maxw=rw - 108, a=b6)
    txt(rx + 54, ry + 462, "• 应用 ①：火棉胶膜、醋酸纤维膜等半透膜，靠凝胶网孔实现渗析纯化", 19, PEARL, align=-1, b=1, maxw=rw - 108, a=b6)
    txt(rx + 54, ry + 512, "• 应用 ②：凝胶色谱法（gel chromatography）按分子尺寸分级大分子", 19, gold, align=-1, b=1, maxw=rw - 108, a=b6)
    txt(rx + 54, ry + 554, "  （这正是下一节 §14.10 高速测定聚合物摩尔质量分布的利器！）", 18, SOFT_ICE, align=-1, maxw=rw - 108, a=b6)


def s14():
    """镜 14：性质 (6) 无对流化学反应——完整重绘课本第 480 页图 14.27 Liesegang 环。"""
    b2 = 0.40 + 0.60 * fast_cue(2)
    b7 = 0.40 + 0.60 * fast_cue(7)

    box(88, 126, 1424, 84, "0c2235", 16)
    box(88, 126, 1424, 84, gold, 16, l=2.2, a=0.82)
    txt(800, 168, "性质 (6) 无对流化学反应 · 课本图 14.27 Liesegang 环（2 AgNO₃ + K₂Cr₂O₇ → Ag₂Cr₂O₇↓ + 2 KNO₃）", 24, gold, b=1)

    # Left panel: Test tube stratified bands (lights up at cue 2 when Fig. 14.27 is named!)
    lx, ly, lw, lh = 88, 228, 668, 514
    box(lx, ly, lw, lh, "0c2235", 20, a=b2)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.82 * b2)
    txt(lx + lw / 2, ly + 40, "图 14.27（左）　试管中自上而下周期沉淀带", 25, PEARL, b=1, a=b2)

    tx, ty, tw, th = lx + 124, ly + 82, 136, 382
    y_arc = ty + th - 68
    # Clip all fills and precipitate bands strictly inside the U-shaped glass tube!
    c = g.c
    c.save()
    c.new_path()
    c.move_to(tx + 3, ty + 8)
    c.line_to(tx + 3, y_arc)
    c.arc(tx + tw / 2, y_arc, tw / 2 - 3, pi, 0, )
    c.close_path()
    c.restore()

    # Exact U-interior clip path (counter-clockwise bottom semicircle 0 -> pi)
    c.save()
    c.new_path()
    c.move_to(tx + 3, ty + 8)
    c.line_to(tx + tw - 3, ty + 8)
    c.line_to(tx + tw - 3, y_arc)
    c.arc(tx + tw / 2, y_arc, tw / 2 - 3, 0, pi)
    c.close_path()
    c.clip()

    box(tx + 2, ty + 54, tw - 4, th + 10, CHROMATE, 0, a=0.26 * b2)
    box(tx + 2, ty + 18, tw - 4, 42, "3c7ca0", 0, a=0.65 * b2)
    for hx in range(int(tx) + 10, int(tx + tw) - 8, 16):
        line(hx, ty + 58, hx + 14, ty + 20, ice, 1.8, 0.72 * b2)
    line(tx + 2, ty + 60, tx + tw - 2, ty + 60, ice, 2.5, b2)

    # All 6 downward-widening Ag2Cr2O7 bands sit cleanly inside cylindrical shaft (above y_arc!)
    band_ys = [
        (ty + 80, 7),
        (ty + 106, 9),
        (ty + 140, 11),
        (ty + 184, 14),
        (ty + 238, 17),
        (ty + 302, 20),
    ]
    for by_band, bh_band in band_ys:
        box(tx + 3, by_band, tw - 6, bh_band, BRICK_AG, 2, a=0.94 * b2)
    c.restore()

    # Test tube glass U-outline
    line(tx, ty + 6, tx, y_arc, "a8d8ea", 3.4, b2)
    line(tx + tw, ty + 6, tx + tw, y_arc, "a8d8ea", 3.4, b2)
    path(
        [(tx + tw / 2 + (tw / 2) * cos(pi * k / 24), y_arc + (tw / 2) * sin(pi * k / 24)) for k in range(25)],
        "a8d8ea",
        3.4,
        b2,
    )

    # Exact textbook Fig. 14.27 callouts on right of tube
    cx_lbl = tx + tw + 34
    line(tx + tw - 14, ty + 38, cx_lbl - 8, ty + 38, SOFT_ICE, 2, b2)
    txt(cx_lbl, ty + 38, "AgNO₃ 溶液（上部滴加）", 21, ice, align=-1, b=1, a=b2)

    line(tx + tw - 14, band_ys[2][0] + 6, cx_lbl - 8, band_ys[2][0] + 6, CORAL, 2, b2)
    txt(cx_lbl, band_ys[2][0] + 6, "Ag₂Cr₂O₇ 沉淀带", 22, CORAL, align=-1, b=1, a=b2)

    blank_y = (band_ys[3][0] + band_ys[3][1] + band_ys[4][0]) / 2
    line(tx + tw - 22, blank_y, cx_lbl - 8, blank_y, gold, 2, b2)
    txt(cx_lbl, blank_y - 12, "空白区", 22, gold, align=-1, b=1, a=b2)
    txt(cx_lbl, blank_y + 20, "（明胶内含 K₂Cr₂O₇）", 19, SOFT_ICE, align=-1, a=b2)
    txt(lx + lw / 2, ly + 486, "凝胶锁死对流：反应仅靠扩散推进，沉淀留在原位不沉降", 20, SOFT_ICE, b=1, a=b2)

    # Right panel: Petri dish concentric Liesegang rings (培养皿同心环向外扩展)
    rx, ry, rw, rh = 786, 228, 726, 514
    box(rx, ry, rw, rh, "141b2d", 20, a=b7)
    box(rx, ry, rw, rh, gold, 20, l=2.5, a=0.86 * b7)
    txt(rx + rw / 2, ry + 40, "图 14.27（右）　培养皿中同心环状 Liesegang 环", 25, gold, b=1, a=b7)

    px, py = rx + 244, ry + 274
    dish_r = 178
    dot(px, py, dish_r, CHROMATE, 0, 0.18 * b7)
    dot(px, py, dish_r, "a8d8ea", 3.2, 0.88 * b7)

    # Scale model ring radii onto Petri dish radius cleanly
    max_rmm = RINGS[-1]["r_mm"]
    for r_info in RINGS:
        rad_px = 28 + (dish_r - 46) * (r_info["r_mm"] / max_rmm)
        w_px = 2.6 + 2.8 * (r_info["width_mm"] / RINGS[-1]["width_mm"])
        dot(px, py, rad_px, BRICK_AG, w_px, 0.94 * b7)
    # Central AgNO3 drop
    dot(px, py, 11, VIOLET, 0, 0.96 * b7)
    dot(px, py, 11, ice, 2.0, 0.9 * b7)

    # Exact textbook Fig. 14.27 callouts for Petri dish
    lx_call = px + dish_r + 30
    line(px + 6, py - 4, lx_call - 10, ry + 128, VIOLET, 2.0, b7)
    txt(lx_call, ry + 128, "中心滴加 AgNO₃ 溶液", 21, VIOLET, align=-1, b=1, a=b7)

    r3_px = 28 + (dish_r - 46) * (RINGS[2]["r_mm"] / max_rmm)
    line(px + r3_px * 0.82, py - r3_px * 0.57, lx_call - 10, ry + 214, CORAL, 2.0, b7)
    txt(lx_call, ry + 214, "Ag₂Cr₂O₇ 同心沉淀环", 21, CORAL, align=-1, b=1, a=b7)

    r_blank = 0.5 * (
        (28 + (dish_r - 46) * (RINGS[3]["r_mm"] / max_rmm))
        + (28 + (dish_r - 46) * (RINGS[4]["r_mm"] / max_rmm))
    )
    line(px + r_blank, py + 12, lx_call - 10, ry + 308, gold, 2.0, b7)
    txt(lx_call, ry + 308, "空白区（耗尽未达过饱和）", 21, gold, align=-1, b=1, a=b7)
    txt(lx_call, ry + 374, "越往外：环距渐大", 20, PEARL, align=-1, b=1, a=b7)
    txt(lx_call, ry + 410, "　　　　环变宽而模糊", 20, SOFT_ICE, align=-1, a=b7)
    txt(rx + rw / 2, ry + 486, "1896 年 R. E. Liesegang 首次系统报道这一无对流周期沉淀奇观", 20, SOFT_ICE, a=b7)


def s15():
    """镜 15：图 14.27 成因图解——过饱和门槛与紧邻区域重铬酸根扩散耗料空白区（第 480 页）。"""
    b6 = 0.34 + 0.66 * fast_cue(6)
    b8 = 0.34 + 0.66 * fast_cue(8)

    lx, ly, lw, lh = 88, 128, 868, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.78)
    txt(lx + lw / 2, ly + 42, "Liesegang 环成因：过饱和成核门槛 + 邻区扩散耗料（第 480 页）", 25, gold, b=1)

    ox, oy = lx + 92, ly + 506
    gw, gh = 716, 356
    line(ox, oy, ox + gw, oy, SOFT_ICE, 3)
    line(ox, oy, ox, oy - gh, SOFT_ICE, 3)
    txt(ox + gw / 2, oy + 58, "离开滴加中心的扩散距离 r（无对流明胶介质）", 21, SOFT_ICE, b=1)
    txt(ox - 16, oy - gh - 18, "局部离子浓度积 / 阈值", 20, PEARL, align=-1, b=1)

    # Critical supersaturation threshold line K_ss (visible from frame 0!)
    y_ss = oy - gh * 0.68
    dash(ox, y_ss, ox + gw, y_ss, gold, 3.0, 0.92)
    box(ox + gw - 252, y_ss - 42, 244, 34, "172638", 8)
    txt(ox + gw - 130, y_ss - 25, "过饱和成核门槛 Q_ss", 19, gold, b=1)

    # Depleted blank zone shading between Ring 1 (u=0.22) and Ring 2 (u=0.58)
    x_r1 = ox + gw * 0.22
    x_r2 = ox + gw * 0.58
    box(x_r1 + 22, oy - gh + 16, x_r2 - x_r1 - 44, gh - 20, "241926", 8, a=0.52 * b6)

    # Primary sawtooth-wave concentration product curve (drawn at a=1.0 from frame 0!)
    pts_q = []
    for j in range(120):
        u = j / 119.0
        if u <= 0.22:
            yv = 0.88 - 0.18 * (u / 0.22)
        elif u <= 0.36:
            yv = 0.70 - 0.52 * ((u - 0.22) / 0.14)
        elif u <= 0.58:
            yv = 0.18 + 0.53 * ((u - 0.36) / 0.22)
        elif u <= 0.72:
            yv = 0.71 - 0.46 * ((u - 0.58) / 0.14)
        else:
            yv = 0.25 + 0.34 * ((u - 0.72) / 0.28)
        pts_q.append((ox + gw * u, oy - gh * yv))
    path(pts_q, PEARL, 4.2, 1.0)

    # Place blank-zone callout cleanly inside open V-trough (strictly clear of both V-arms and Q_ss!)
    bx_mid = ox + gw * 0.384
    box(bx_mid - 72, oy - gh * 0.65, 144, 53, "141b2d", 10, a=0.94 * b6)
    txt(bx_mid, oy - gh * 0.595, "空白区", 20, gold, b=1, a=b6)
    txt(bx_mid, oy - gh * 0.528, "Cr₂O₇²⁻ 被抽空", 16, SOFT_ICE, a=b6)

    # Ring 1 and Ring 2 vertical band markers
    box(x_r1 - 12, oy - gh * 0.74, 24, gh * 0.74, BRICK_AG, 4, a=0.88)
    txt(x_r1, oy - gh * 0.81, "第一环析出", 20, CORAL, b=1)

    box(x_r2 - 15, oy - gh * 0.74, 30, gh * 0.74, BRICK_AG, 4, a=0.92 * b8)
    txt(x_r2, oy - gh * 0.81, "第二环析出", 20, CORAL, b=1, a=b8)

    # Right 3-step causal chain cards (two crisp z=20 lines per card, zero maxw squashing!)
    rx, ry, rw = 984, 128, 528
    steps = [
        (1.0, PEARL, "① 跨过过饱和才成核", "高浓 Ag⁺ 向外扩散遇重铬酸根 Cr₂O₇²⁻，", "须达到过饱和门槛 Q_ss 才析出第一环沉淀。"),
        (b6, gold, "② 长晶抽空紧邻重铬酸根", "第一环生长把紧随其后的 Cr₂O₇²⁻ 反向吸走，", "局部浓度跌破门槛，留出一圈空白区。"),
        (b8, CORAL, "③ 越过空白区再生第二环", "Ag⁺ 继续向外扩散越过耗竭空白地带，", "遇远处充足 Cr₂O₇²⁻ 再次达标，析出第二环！"),
    ]
    for idx, (ap, qc, t0, line1_s, line2_s) in enumerate(steps):
        sy_c = ry + idx * 210
        box(rx, sy_c, rw, 192, "0c2235", 18, a=ap)
        box(rx, sy_c, rw, 192, qc, 18, l=2.4, a=0.84 * ap)
        txt(rx + 26, sy_c + 42, t0, 24, qc, align=-1, b=1, a=ap)
        txt(rx + 26, sy_c + 98, line1_s, 20, ice, align=-1, a=ap)
        txt(rx + 26, sy_c + 142, line2_s, 20, SOFT_ICE, align=-1, b=1, a=ap)


def s16():
    """镜 16：向外环距递增、环变宽模糊的定量规律与自然界玛瑙、结石、年轮（第 480 页）。"""
    b6 = 0.36 + 0.64 * fast_cue(6)

    # Left quantitative spacing chart (bars drawn at a=1.0 from frame 0!)
    lx, ly, lw, lh = 88, 128, 732, 612
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.8)
    txt(lx + lw / 2, ly + 42, "图 14.27 空间规律：离中心越远，环距 Δr 越大、环越宽", 25, PEARL, b=1)
    txt(lx + lw / 2, ly + 80, "（Jablczynski 间距比模型示范：r₁ = 6.0 mm，间距系数 p_L = 0.28）", 19, SOFT_ICE)

    ox, oy = lx + 98, ly + 496
    gw, gh = 568, 320
    line(ox, oy, ox + gw, oy, SOFT_ICE, 3)
    line(ox, oy, ox, oy - gh, SOFT_ICE, 3)
    txt(ox + gw / 2, oy + 58, "相邻沉淀环序号（由内向外 1→2 至 4→5）", 21, SOFT_ICE, b=1)
    txt(ox - 16, oy - gh - 28, "环间距 Δr / mm", 20, gold, align=-1, b=1)

    max_gap = 4.0
    for yv in (0.0, 1.0, 2.0, 3.0, 4.0):
        py = oy - gh * (yv / max_gap)
        line(ox - 8, py, ox, py, SOFT_ICE, 2)
        txt(ox - 18, py, f"{yv:.1f}", 18, SOFT_ICE, align=1)

    for idx_g, r_info in enumerate(RINGS[1:]):
        bx = ox + 52 + idx_g * 134
        bh_px = gh * (r_info["gap_mm"] / max_gap)
        bw_px = 58 + idx_g * 8
        box(bx, oy - bh_px, bw_px, bh_px, BRICK_AG, 8, a=0.88)
        box(bx, oy - bh_px, bw_px, bh_px, gold, 8, l=2.0, a=0.9)
        txt(bx + bw_px / 2, oy - bh_px - 22, f"{r_info['gap_mm']:.2f}", 20, gold, b=1)
        txt(bx + bw_px / 2, oy + 26, f"环 {idx_g + 1}→{idx_g + 2}", 19, ice, b=1)

    txt(lx + lw / 2, ly + 578, "原因：越往外扩散浓度梯度越平缓，跨过空白区重新达过饱和的路程越长", 19, gold, b=1)

    # Right: Porous capillary media & natural banded structures
    rx, ry, rw, rh = 852, 128, 660, 612
    box(rx, ry, rw, rh, "141b2d", 20, a=b6)
    box(rx, ry, rw, rh, gold, 20, l=2.5, a=0.86 * b6)
    txt(rx + rw / 2, ry + 42, "无对流多孔介质与自然界周期条纹（第 480 页）", 25, gold, b=1, a=b6)

    # Agate concentric banded mineral illustration
    ax_c, ay_c = rx + 170, ry + 214
    agate_cols = [("5b3924", 104), ("c97a53", 86), ("e8c496", 70), ("8d4932", 52), ("53a2a8", 34), ("f2e2c4", 16)]
    for col_q, rad_a in agate_cols:
        dot(ax_c, ay_c, rad_a, col_q, 0, 0.92 * b6)
    txt(ax_c, ry + 344, "天然玛瑙与宝石环纹", 21, gold, b=1, a=b6)

    box(rx + 314, ry + 110, 312, 248, "071726", 16, a=b6)
    txt(rx + 334, ry + 152, "课本第 480 页拓展：", 22, PEARL, align=-1, b=1, a=b6)
    txt(rx + 334, ry + 198, "• 不限于明胶：多孔毛细管", 20, ice, align=-1, a=b6)
    txt(rx + 334, ry + 236, "  等一切无对流系统皆可发生", 20, SOFT_ICE, align=-1, a=b6)
    txt(rx + 334, ry + 282, "• 动物体内的结石层纹", 20, CORAL, align=-1, b=1, a=b6)
    txt(rx + 334, ry + 322, "• 树木年轮等美丽周期结构", 20, gold, align=-1, b=1, a=b6)

    box(rx + 36, ry + 392, rw - 72, 188, "071726", 16, a=b6)
    txt(rx + rw / 2, ry + 436, "共同物理前提：没有宏观对流搅乱浓度场！", 23, PEARL, b=1, a=b6)
    txt(rx + rw / 2, ry + 486, "一旦在普通烧杯水溶液中搅拌反应，对流瞬间抹平耗竭带，", 20, ice, a=b6)
    txt(rx + rw / 2, ry + 528, "就只能得到一团均匀浑浊的沉淀，长不出任何周期条带。", 20, CORAL, b=1, a=b6)


def s17():
    """镜 17：四象限总对照——分清热可逆凝胶、定温触变、无限溶胀与刚性不可逆干胶。"""
    quads = [
        (
            88, 130, 0.36 + 0.64 * fast_cue(3), PEARL,
            "① 热可逆弹性凝胶（明胶 / 琼脂）",
            "触发变量：温度升降（40 ℃ ↔ 8 ℃）",
            "微观机制：拆合链段间氢键物理结点",
            "结果：降温 p > p_c 重建网架，稳回 45° 果冻",
        ),
        (
            822, 130, 0.36 + 0.64 * fast_cue(5), gold,
            "② 定温机械触变（油漆 / 泥浆 / V₂O₅）",
            "触发变量：恒温下摇动搅动 ↔ 静止放置",
            "微观机制：剪切拆散弱搭接网 ↔ 静置重连",
            "结果：凝胶 ⇌ 溶胶反复循环（刷顺停稳）",
        ),
        (
            88, 448, 0.36 + 0.64 * fast_cue(7), CORAL,
            "③ 无限溶胀彻底溶解（升温 + 过量良溶剂）",
            "触发变量：吸收越来越多的良溶剂并加热",
            "微观机制：三维网架越撑越大直至彻底解体",
            "结果：散成单分子线团真溶液（接 §14.10！）",
        ),
        (
            822, 448, 0.36 + 0.64 * fast_cue(9), VIOLET,
            "④ 刚性干凝胶不可逆（SiO₂ 硅胶干燥剂）",
            "触发变量：刚性无机水凝胶彻底脱水定型",
            "微观机制：多孔刚性微粒骨架体积固定锁死",
            "结果：毛细孔强力吸附，但加水再不复凝成冻",
        ),
    ]
    for qx, qy, ap, qc, t0, l1, l2, l3 in quads:
        box(qx, qy, 690, 292, "0c2235", 20, a=ap)
        box(qx, qy, 690, 292, qc, 20, l=2.5, a=0.86 * ap)
        txt(qx + 34, qy + 48, t0, 25, qc, align=-1, b=1, a=ap)
        line(qx + 34, qy + 80, qx + 656, qy + 80, qc, 1.8, 0.45 * ap)
        txt(qx + 34, qy + 128, l1, 22, ice, align=-1, b=1, a=ap)
        txt(qx + 34, qy + 182, l2, 21, SOFT_ICE, align=-1, a=ap)
        box(qx + 28, qy + 216, 634, 54, "071726", 10, a=ap)
        txt(qx + 345, qy + 243, l3, 21, qc, b=1, a=ap)


def s18():
    """镜 18：电化学实验琼脂 KCl 盐桥——双连续结构的绝妙工程应用（第 477 页）。"""
    b4 = 0.36 + 0.64 * fast_cue(4)
    b7 = 0.36 + 0.64 * fast_cue(7)

    # Left: Electrochemical two-beaker cell bridged by inverted U-tube agar-KCl salt bridge
    lx, ly, lw, lh = 88, 130, 724, 610
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.82)
    txt(lx + lw / 2, ly + 44, "双连续水凝胶代表作：KCl + 琼脂电化学盐桥（第 477 页）", 25, PEARL, b=1)

    # Left ZnSO4 half-cell & right CuSO4 half-cell beakers
    box(lx + 68, ly + 312, 224, 212, "10344d", 14)
    box(lx + 68, ly + 312, 224, 212, "8bc4d8", 14, l=2.8)
    txt(lx + 180, ly + 486, "左半电池溶液", 20, SOFT_ICE, b=1)

    box(lx + 432, ly + 312, 224, 212, "134c72", 14)
    box(lx + 432, ly + 312, 224, 212, "8bc4d8", 14, l=2.8)
    txt(lx + 544, ly + 486, "右半电池溶液", 20, SOFT_ICE, b=1)

    # Inverted U-shaped agar + KCl hydrogel salt bridge
    # Left leg, top arch, right leg
    box(lx + 196, ly + 152, 54, 272, AMBER, 16, a=0.78)
    box(lx + 474, ly + 152, 54, 272, AMBER, 16, a=0.78)
    box(lx + 196, ly + 132, 332, 56, AMBER, 22, a=0.82)
    box(lx + 196, ly + 132, 332, 56, gold, 22, l=2.6, a=0.92)
    txt(lx + 362, ly + 160, "饱和 KCl + 琼脂水凝胶盐桥", 21, "1c1206", b=1)

    # Ion migration arrows down the two legs (aligned away from salt-bridge legs!)
    arrow_r(lx + 223, ly + 230, lx + 223, ly + 398, CORAL, 3.8, 12, b4)
    txt(lx + 184, ly + 276, "Cl⁻ 高速迁移", 20, CORAL, align=1, b=1, a=b4)
    arrow_r(lx + 501, ly + 230, lx + 501, ly + 398, PEARL, 3.8, 12, b4)
    txt(lx + 540, ly + 276, "K⁺ 高速迁移", 20, PEARL, align=-1, b=1, a=b4)

    txt(lx + lw / 2, ly + 568, "既导通离子电流消除液接电势，又严防两杯溶液对流互串！", 21, gold, b=1, a=b7)

    # Right: Magnified bicontinuous cross-section inside the salt bridge
    rx, ry, rw, rh = 844, 130, 668, 610
    box(rx, ry, rw, rh, "141b2d", 20, a=b4)
    box(rx, ry, rw, rh, gold, 20, l=2.4, a=0.85 * b4)
    txt(rx + rw / 2, ry + 44, "盐桥显微剖面：两相各司其职", 26, gold, b=1, a=b4)

    draw_mesh_patch(rx + 46, ry + 92, rw - 92, 224, q_net=gold, q_liq="1c759c", dense=True, a=b4)
    # Fast K+ and Cl- ions zipping through open water channels
    for ix_i, iy_i, sym_i, qc_i in [
        (136, 148, "K⁺", PEARL), (318, 152, "Cl⁻", CORAL), (496, 146, "K⁺", PEARL),
        (216, 244, "Cl⁻", CORAL), (412, 246, "K⁺", PEARL),
    ]:
        dot(rx + ix_i, ry + iy_i, 18, "071726", 0, b4)
        dot(rx + ix_i, ry + iy_i, 18, qc_i, 2.2, b4)
        txt(rx + ix_i, ry + iy_i, sym_i, 17, qc_i, b=1, a=b4)

    box(rx + 42, ry + 344, rw - 84, 108, "071726", 14, a=b4)
    txt(rx + 54, ry + 382, "① > 95% 贯通液态水道：K⁺、Cl⁻ 扩散电导几乎与同浓度水溶液相等！", 19, PEARL, align=-1, b=1, maxw=rw - 108, a=b4)
    txt(rx + 54, ry + 424, "   （课本第 477 页：小离子穿过水分子通道阻力极小）", 18, SOFT_ICE, align=-1, maxw=rw - 108, a=b4)

    box(rx + 42, ry + 472, rw - 84, 110, "071726", 14, a=b7)
    txt(rx + 54, ry + 510, "② ~3%–4% 连续琼脂网架：赋予固体形状，彻底锁死重力虹吸与对流！", 19, gold, align=-1, b=1, maxw=rw - 108, a=b7)
    txt(rx + 54, ry + 552, "   （豆腐、隐形眼镜水凝胶、凝胶电泳同样靠这套双连续分工）", 18, SOFT_ICE, align=-1, maxw=rw - 108, a=b7)


def s19():
    """镜 19：三条不能乱套“可逆复凝与周期沉淀”的失效边界。"""
    txt(800, 146, "判断凝胶能否复凝与长环：三条严禁乱套的物理化学边界", 28, gold, b=1)

    cards = [
        (
            88,
            0.34 + 0.66 * fast_cue(3),
            CORAL,
            "边界 ①：切断了大分子共价主链",
            "可逆复凝要求共价长链本身完好！",
            "若把明胶久沸酸解，或加进含蛋白酶",
            "的生菠萝汁、猕猴桃汁切碎蛋白质主链",
            "链长与接口 f 崩塌 → 冷到 0 ℃ 也不凝！",
            "正解：温和受热（≤50 ℃），生果酶先煮沸失活",
        ),
        (
            568,
            0.34 + 0.66 * fast_cue(7),
            gold,
            "边界 ②：刚性无机干胶加水不复凝",
            "并非所有凝胶脱水后加水都能复原！",
            "SiO₂、Al₂O₃、TiO₂ 等刚性水凝胶",
            "烘干成多孔干凝胶后骨架已刚性锁死",
            "再加水只能毛细吸湿，回不到整块果冻！",
            "正解：严格区分弹性可逆胶与刚性不可逆胶",
        ),
        (
            1048,
            0.34 + 0.66 * fast_cue(9),
            PEARL,
            "边界 ③：对流或阻凝盐破坏网与环",
            "• 加大量 I⁻、SCN⁻（Cl⁻ 之后离子）",
            "  会强烈阻止明胶物理交联成网",
            "• 凝胶若破裂或换普通水溶液出现对流",
            "  耗竭空白区被搅匀 → Liesegang 环消失！",
            "正解：无对流完整凝胶 + 避开强阻凝电解质",
        ),
    ]
    for cx, ap, qc, t0, l1, l2, l3, l4, ok_s in cards:
        box(cx, 188, 464, 554, "0c2235", 20, a=ap)
        box(cx, 188, 464, 554, qc, 20, l=2.5, a=0.84 * ap)
        txt(cx + 232, 234, t0, 24, qc, b=1, a=ap)
        line(cx + 28, 266, cx + 436, 266, qc, 1.8, 0.45 * ap)
        txt(cx + 28, 314, l1, 21, ice, align=-1, b=1, a=ap)
        txt(cx + 28, 368, l2, 20, SOFT_ICE, align=-1, a=ap)
        txt(cx + 28, 414, l3, 20, SOFT_ICE, align=-1, a=ap)
        txt(cx + 28, 466, l4, 21, qc, align=-1, b=1, a=ap)
        box(cx + 22, 518, 420, 92, "071726", 12, a=ap)
        txt(cx + 232, 564, ok_s, 19, PEARL if qc != PEARL else gold, b=1, maxw=396, a=ap)


def s20():
    """镜 20：回到开头两只 45° 明胶果冻杯，补齐重回 45.0° 读数与三项成立条件。"""
    draw_two_cups_top(solved=True)

    b2 = 0.36 + 0.64 * fast_cue(2)
    b5 = 0.36 + 0.64 * fast_cue(5)
    box(88, 594, 1424, 148, "0a1f31", 18, a=b2)
    box(88, 594, 1424, 148, gold, 18, l=2.4, a=0.84 * b5)
    txt(800, 628, "成立条件：加盖锁住 96% 水分不干缩 · 40 ℃ 未断蛋白质共价主链 · 未加 SCN⁻ / I⁻ 等阻凝离子", 23, PEARL, b=1, a=b2)
    txt(800, 674, "8 ℃ 冷透使物理结点接通率 p 跨过 p_c = 1/(f − 1)（B > 1）→ 重建固液双连续网架，再倾 45° 稳站 45.0°！", 23, gold, b=1, a=b5)
    txt(800, 714, "既有固体的几何外形与弹性，网眼内 96% 贯通液态水又保留接近同浓度水溶液的离子扩散与电导", 20, SOFT_ICE, a=b5)


def s21():
    """镜 21：正序衔接下一集 EP146（§14.10 大分子溶液）——从无限溶胀网架解体到掺 1% 短链悬念。"""
    # Strictly keep all visuals <= y=622 so thermal.closing_note() (y=655..720) never overlaps!
    b3 = 0.34 + 0.66 * fast_cue(3)
    b5 = 0.34 + 0.66 * fast_cue(5)

    lx, ly, lw, lh = 88, 128, 636, 492
    box(lx, ly, lw, lh, "0c2235", 20)
    box(lx, ly, lw, lh, PEARL, 20, l=2.4, a=0.78)
    txt(lx + lw / 2, ly + 42, "本节 §14.9 延伸：推向“无限溶胀”", 27, PEARL, b=1)
    txt(lx + lw / 2, ly + 82, "继续升温 + 补足过量良溶剂", 22, SOFT_ICE, b=1)

    box(lx + 42, ly + 116, lw - 84, 232, "071726", 16)
    draw_mesh_patch(lx + 62, ly + 140, 206, 180, q_net=gold, q_liq="185c7e", dense=False, broken=True, a=1.0)
    arrow_r(lx + 286, ly + 230, lx + 356, ly + 230, CORAL, 4.2, 13, b3)
    for cx_c, cy_c, ph_c in [(lx + 422, ly + 178, 0.4), (lx + 522, ly + 190, 1.6), (lx + 468, ly + 276, 2.7)]:
        draw_coil(cx_c, cy_c, 26, 5, ph_c, PEARL, 3.3, b3)

    txt(lx + lw / 2, ly + 390, "三维交联网架彻底松手解体！", 23, gold, b=1, a=b3)
    txt(lx + lw / 2, ly + 440, "散成无相界面的单分子长链线团（真溶液）", 22, PEARL, b=1, a=b3)

    arrow_r(738, 374, 806, 374, gold, 5.0, 15, b5)

    rx, ry, rw, rh = 820, 128, 692, 492
    box(rx, ry, rw, rh, "161a2c", 20, a=b5)
    box(rx, ry, rw, rh, gold, 20, l=2.8, a=0.88 * b5)
    txt(rx + rw / 2, ry + 42, "下一节 §14.10　大分子溶液（第 480 页）", 27, gold, b=1, a=b5)
    txt(rx + rw / 2, ry + 82, "蓝格底板上的两瓶清澈透明胶液", 22, PEARL, b=1, a=b5)

    # Blue-grid transparent polymer solution preview linking straight to EP146 Shot 1!
    gx, gy, gw_b, gh_b = rx + 46, ry + 116, rw - 92, 232
    box(gx, gy, gw_b, gh_b, "071b2c", 16, a=b5)
    for vx in range(int(gx) + 28, int(gx + gw_b), 36):
        line(vx, gy + 10, vx, gy + gh_b - 10, "3ca4dc", 1.5, 0.42 * b5)
    for hy in range(int(gy) + 24, int(gy + gh_b), 36):
        line(gx + 10, hy, gx + gw_b - 10, hy, "3ca4dc", 1.5, 0.42 * b5)

    box(gx + 26, gy + 26, 256, 180, "0b2236", 12, a=0.92 * b5)
    box(gx + 26, gy + 26, 256, 180, PEARL, 12, l=2.0, a=0.85 * b5)
    txt(gx + 154, gy + 64, "100 g 均一长链", 21, PEARL, b=1, a=b5)
    txt(gx + 154, gy + 110, "光散射：100.0 kg/mol", 19, ice, a=b5)
    txt(gx + 154, gy + 154, "渗透压：100.0 kg/mol", 19, PEARL, b=1, a=b5)

    box(gx + 318, gy + 26, 256, 180, "1b182a", 12, a=0.94 * b5)
    box(gx + 318, gy + 26, 256, 180, gold, 12, l=2.2, a=0.88 * b5)
    txt(gx + 446, gy + 64, "只掺 1 g 短链（<1%）", 21, gold, b=1, a=b5)
    txt(gx + 446, gy + 110, "光散射：99.02 kg/mol", 19, ice, a=b5)
    txt(gx + 446, gy + 154, "渗透压：50.5 kg/mol？！", 20, CORAL, b=1, a=b5)

    txt(rx + rw / 2, ry + 390, "只掺入不到 1% 质量的短链，平均摩尔质量怎就掉了一半？", 22, ice, b=1, a=b5)
    txt(rx + rw / 2, ry + 440, "下一集 §14.10：大分子真溶液与四种平均摩尔质量", 24, gold, b=1, a=b5)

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
    txt(526, 110, f"胶体与界面　{PLAN['section']} 凝胶", 36, ice, -1)
    txt(1502, 109, f"EP. {NUMBER:03}", 35, gray, 1, 1)
    line(98, 178, 1500, 178, gray, 2, 0.46)
    one, two, question = PLAN["cover"]
    txt(92, 328, one, 102, ice, -1, 1, maxw=760, serif=True)
    txt(92, 505, two, 96, gold, -1, 1, maxw=768, serif=True)
    line(100, 615, 834, 615, gray, 2, 0.52)
    txt(98, 713, question, 36, ice, -1, 1, maxw=750)

    # Signature 45-deg tilted jelly cups + mobile-thumbnail-legible contrast tags on right (STYLE.md)
    tag(1200, 232, "密封 100 g 明胶果冻（含水 96%）倾 45°", mint, 608, z=29)
    box(892, 270, 616, 214, "0b2236", 18)
    box(892, 270, 616, 214, PEARL, 18, 2.4, 0.76)
    with layer(998, 378, 0.68):
        draw_tilted_jelly_cup(0, 0, state="gel45", a=1.0)
    tag(1312, 318, "甲杯 · 冷藏原杯（8 ℃）", PEARL, 356, z=25)
    tag(1312, 378, "双连续网架锁住 96% 水", ice, 356, z=24)
    tag(1312, 438, "倾 45° → 稳在 45.0°", PEARL, 356, z=28)

    box(892, 506, 616, 228, "161a2b", 18)
    box(892, 506, 616, 228, gold, 18, 2.8, 0.88)
    with layer(998, 622, 0.68):
        draw_tilted_jelly_cup(0, 0, state="mystery", a=1.0)
    tag(1312, 556, "乙杯 · 40 ℃ 化水 → 回 8 ℃", gold, 364, z=24)
    tag(1312, 618, "曾彻底化成 0° 平流稀水", ice, 356, z=24)
    tag(1312, 682, "再倾 45° → 停在  ? °", CORAL, 356, z=31)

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

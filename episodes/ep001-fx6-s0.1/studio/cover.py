"""Illustrated title page composed from the same objects as the film."""

import art as g
import cairo
from settings import OUT, STYLE


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, g.W, g.H)
    g.c = cairo.Context(s)
    c = g.c
    c.scale(g.W / 1600, g.H / 900)
    c.set_line_cap(1)
    g.i, g.T, g.u = 0, 2.1, 0.2
    g.ink, g.sub, g.accent = g.ice, g.gray, g.mint
    g.box(0, 0, 1600, 900, g.grad(0, 0, 1600, 810, *g.palette["cover"]))
    for x in range(0, 1601, 50):
        g.line(x, 0, x, 900, g.ice, 1, 0.045)
    for y in range(0, 901, 50):
        g.line(0, y, 1600, y, g.ice, 1, 0.045)
    g.glow(1122, 369, 600, "166785", 0.48)
    g.txt(102, 112, STYLE["series"], 42, g.mint, -1, 1)
    g.line(474, 90, 474, 134, g.gray, 2)
    g.txt(516, 112, "绪论   0.1", 34, g.ice, -1)
    g.txt(1500, 112, "EP. 001", 35, g.gray, 1, 1)
    g.line(100, 180, 1497, 180, g.gray, 1, 0.4)
    g.txt(94, 342, "蜡烛烧短了", g.layout["cover_title_size"], g.ice, -1, 1, serif=True)
    g.txt(
        94, 520, "针筒压顶了", g.layout["cover_title_size"], g.gold, -1, 1, serif=True
    )
    g.line(106, 656, 176, 656, g.mint, 6)
    g.txt(103, 742, "总质量不变，气压会下降吗？", 43, g.ice, -1, 1)
    g.line(1155, 497, 1334, 497, "84bdd0", 13)
    g.candle(1005, 524, 1.08, True, 1, 0.42, "Δm = 0")
    g.gauge(1358, 490, 159, -1.8, "?")
    s.write_to_png(str(OUT / "cover.png"))


if __name__ == "__main__":
    main()

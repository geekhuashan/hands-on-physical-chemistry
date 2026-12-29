"""Build the second cover from the same coffee glasses and type as the film."""
import cairo
from art import COFFEE, cup, g
from settings import OUT, STYLE


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, g.W, g.H)
    g.c = c = cairo.Context(s)
    c.scale(g.W / 1600, g.H / 900)
    c.set_line_cap(1)
    g.ink, g.sub, g.accent = g.ice, g.gray, g.mint
    g.box(0, 0, 1600, 900, g.grad(0, 0, 1600, 810, *g.palette["cover"]))
    for x in range(0, 1601, 50):
        g.line(x, 0, x, 900, g.ice, 1, .045)
    for y in range(0, 901, 50):
        g.line(0, y, 1600, y, g.ice, 1, .045)
    g.glow(1130, 478, 595, "187086", .55)
    g.txt(102, 112, STYLE["series"], 42, g.mint, -1, 1)
    g.line(474, 90, 474, 134, g.gray, 2)
    g.txt(516, 112, "绪论   0.2", 34, g.ice, -1)
    g.txt(1500, 112, "EP. 002", 35, g.gray, 1, 1)
    g.line(100, 180, 1497, 180, g.gray, 2, .4)
    g.txt(94, 342, "搅得快", g.layout["cover_title_size"], g.ice, -1, 1, serif=True)
    g.txt(94, 520, "就多溶糖？", g.layout["cover_title_size"], g.gold, -1, 1, serif=True)
    g.line(106, 656, 176, 656, g.mint, 6)
    g.txt(103, 742, "五分钟和等到最后，答案一样吗？", 39, g.ice, -1, 1)
    cup(1040, 463, .89, 1.74, 3.28, .27, COFFEE, steam=.68)
    cup(1282, 603, 1.14, 1.27, .35, .75, COFFEE, steam=.65)
    s.write_to_png(str(OUT / "cover.png"))


if __name__ == "__main__":
    main()

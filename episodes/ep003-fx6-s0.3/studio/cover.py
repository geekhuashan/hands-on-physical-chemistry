"""The third reading stays closed even in a small thumbnail."""
import cairo
from art import cup, g, sealed
from settings import OUT, STYLE


def main():
    OUT.mkdir(exist_ok=True, parents=True)
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, g.W, g.H)
    g.c = c = cairo.Context(s)
    c.scale(g.W / 1600, g.H / 900)
    c.set_line_cap(1)
    g.ink, g.sub, g.accent = g.ice, g.gray, g.mint
    g.T = 1.7
    g.box(0, 0, 1600, 900, g.grad(0, 0, 1600, 810, *g.palette["cover"]))
    for x in range(0, 1601, 50):
        g.line(x, 0, x, 900, g.ice, 1, .045)
    for y in range(0, 901, 50):
        g.line(0, y, 1600, y, g.ice, 1, .045)
    g.glow(1130, 478, 595, "187086", .55)
    g.txt(102, 112, STYLE["series"], 42, g.mint, -1, 1)
    g.line(474, 90, 474, 134, g.gray, 2)
    g.txt(516, 112, "绪论   0.3", 34, g.ice, -1)
    g.txt(1500, 112, "EP. 003", 35, g.gray, 1, 1)
    g.line(100, 180, 1497, 180, g.gray, 2, .4)
    g.txt(94, 331, "只量两次", g.layout["cover_title_size"], g.ice, -1, 1, serif=True)
    g.txt(94, 497, "能猜中茶温吗？", g.layout["cover_title_size"], g.gold,
          -1, 1, maxw=798, serif=True)
    cup(1169, 582, 1.17, 62, mixflow=.8)
    for k, (time, reading) in enumerate([("开始", "80 ℃"), ("5 分钟", "62 ℃"), ("10 分钟", "")]):
        x = 198 + k*277
        g.txt(x, 649, time, 31, g.gray, b=1)
        g.line(x-94, 692, x+94, 692, g.mint if k<2 else g.gold, 3)
        if k<2:
            g.txt(x, 763, reading, 57, g.ice, b=1)
        else:
            sealed(x, 767, w=190, h=101)
    s.write_to_png(str(OUT / "cover.png"))


if __name__ == "__main__":
    main()

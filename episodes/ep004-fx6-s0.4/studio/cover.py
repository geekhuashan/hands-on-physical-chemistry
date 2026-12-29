"""A sealed thermometer keeps the temperature question open."""
import cairo
from art import flask, g, sealed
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
    g.txt(516, 112, "绪论   0.4", 34, g.ice, -1)
    g.txt(1500, 112, "EP. 004", 35, g.gray, 1, 1)
    g.line(100, 180, 1497, 180, g.gray, 2, .4)
    g.txt(94, 333, "保温杯里", g.layout["cover_title_size"], g.ice, -1, 1, serif=True)
    g.txt(94, 504, "茶会更烫吗？", g.layout["cover_title_size"], g.gold,
          -1, 1, maxw=796, serif=True)
    flask(1203, 796, 1.11, .84, 1, 50)
    g.line(1235, 574, 1235, 265, g.ice, 9)
    g.dot(1235, 574, 12, g.ice)
    g.box(1092, 211, 284, 109, "173841", 18)
    g.box(1092, 211, 284, 109, g.mint, 18, 4)
    sealed(1235, 265, w=258, h=89)
    g.line(100, 618, 866, 618, g.gray, 2, .4)
    g.txt(102, 716, "70 ℃", 80, g.ice, -1, 1)
    g.arr(409, 716, 548, 716, g.mint, 7)
    g.txt(593, 716, "？ ℃", 76, g.mint, -1, 1)
    s.write_to_png(str(OUT / "cover.png"))


if __name__ == "__main__":
    main()

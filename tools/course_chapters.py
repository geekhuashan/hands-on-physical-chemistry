"""Edition and episode coordinates. Article numbers are editorial choices, not episode offsets."""
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Unit:
    number: int
    label: str
    title: str
    first: int
    articles: tuple[int, ...]

    @property
    def episodes(self):
        return range(self.first, self.first + len(self.articles))

    @property
    def stem(self):
        return f"ch{self.number:02}"

    @property
    def heading(self):
        return self.label + "　" + self.title

    def slug(self, n):
        if n not in self.episodes:
            raise ValueError("本章无此集")
        return f"pcx-{self.articles[n-self.first]:03}"

    def section(self, n):
        if n not in self.episodes:
            raise ValueError("本章无此集")
        return f"{self.number}.{n-self.first+1}"


GAS = Unit(1, "第一章", "气体", 5, (6,13,14,17,21,22,25,29,33,35,36))
HEAT = Unit(2, "第二章", "热力学第一定律", 16,
            (37,40,41,48,52,53,55,60,64,67,71,74,81,84,86,89,91,92))
UNITS = {item.number: item for item in (
    GAS, HEAT,
    Unit(3, "第三章", "热力学第二定律", 34,
         (93, 94, 96, 97, 98, 100, 102, 109, 111, 114, 116, 118, 121, 131, 136, 138, 146)),
    Unit(4, "第四章", "多组分系统热力学及其在溶液中的应用", 51,
         (149, 150, 155, 160, 164, 169, 170, 172, 174, 180, 181, 185, 189, 193, 197)),
    Unit(5, "第五章", "化学平衡", 66,
         (264, 272, 287, 289, 295, 297, 298, 300)),
    Unit(6, "第六章", "相平衡", 74,
         (198, 199, 200, 203, 213, 240, 254, 257)),
    Unit(7, "第七章", "统计热力学基础", 82,
         (307, 312, 318, 324, 334, 348, 352, 353)),
    Unit(8, "第八章", "电解质溶液", 90,
         (357, 360, 367, 386, 392)),
    Unit(9, "第九章", "可逆电池的电动势及其应用", 95,
         (407, 414, 417, 420, 428, 434, 439, 455)),
    Unit(10, "第十章", "电解与极化作用", 103,
         (459, 462, 476, 487, 502, 525)),
    Unit(11, "第十一章", "化学动力学基础（一）", 109,
         (532, 534, 538, 543, 554, 560, 562, 567, 572, 581)),
    Unit(12, "第十二章", "化学动力学基础（二）", 119,
         (586, 590, 595, 598, 606, 611, 615, 632, 640)),
    Unit(13, "第十三章", "表面物理化学", 128,
         (655, 661, 665, 667, 676, 680, 687, 701, 714)),
    Unit(14, "第十四章", "胶体分散系统和大分子溶液", 137,
         (720, 722, 728, 734, 737, 741, 744, 751, 759, 766, 775, 777, 787)),
)}


def chapter(n):
    for item in UNITS.values():
        if n in item.episodes:
            return item
    raise ValueError("请选择正文章节的集数（第 5 至 149 集）")


def location(n, root=ROOT):
    return root / "episodes" / f"ep{n:03}-fx6-s{chapter(n).section(n)}"


def numeral(n):
    if not 1 <= n < 100:
        raise ValueError(n)
    digits = "零一二三四五六七八九"
    tens, units = divmod(n,10)
    return ((digits[tens] if tens > 1 else "") + ("十" if tens else "")
            + (digits[units] if units else ""))


def describe(unit):
    return {
        "number": unit.number, "label": unit.label, "title": unit.title,
        "heading": unit.heading, "stem": unit.stem,
        "count": numeral(len(unit.articles)),
        "rows": [{"episode": location(n).name, "section": unit.section(n), "number": f"{n:03}",
                  "slug": unit.slug(n)} for n in unit.episodes],
    }


if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="从全章清单导出集号、教材小节和文章号。")
    parser.add_argument("chapter",type=int,choices=UNITS)
    print(json.dumps(describe(UNITS[parser.parse_args().chapter]),ensure_ascii=False))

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
UNITS = {item.number:item for item in (GAS,HEAT)}


def chapter(n):
    for item in UNITS.values():
        if n in item.episodes:
            return item
    raise ValueError("请选择已纳入分镜修订流程的第 5 至 33 集")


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

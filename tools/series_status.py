"""Read the public production ledger. No Drive, credentials, or unpublished sources needed."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

from course_chapters import UNITS, chapter

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "episodes"))
from pipeline.contract import chapter_map

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "episodes/series.json"
TABLE = DATA.with_name("STATUS.md")
STAGES = {"released": "已公开", "review": "私有审读", "silent": "无声校读", "production": "制作中",
          "planned": "已登记"}
UNCUT = {"production", "planned"}
INTRO = ("pcx-001", "pcx-003", "pcx-004", "pcx-005")
BASE = {"episode", "section", "article", "title", "stage"}
COUNTS = {"frames", "shots", "captions", "chapters"}


def validate(data):
    if set(data) != {"fps", "episodes", "supplements"}:
        raise ValueError("仅接受帧率、主线和补充稿")
    fps = json.loads(DATA.with_name("style.json").read_text(encoding="utf8"))["video"]["fps"]
    if data["fps"] != fps:
        raise ValueError("帧率与风格文件不符")
    rows = data["episodes"]
    if len(rows) != len(INTRO) + sum(len(u.articles) for u in UNITS.values()):
        raise ValueError("主线集数与章节表不符")
    articles = set()
    for i, row in enumerate(rows, 1):
        code = f"EP{i:03}"
        section, slug = ((f"0.{i}", INTRO[i-1]) if i <= len(INTRO)
                         else (chapter(i).section(i), chapter(i).slug(i)))
        if (row["episode"], row["section"], row["article"]) != (code, section, slug) or slug in articles:
            raise ValueError(f"{code} 集号、节号或文章号有误")
        articles.add(slug)
        if row["stage"] not in STAGES or not row["title"].strip() or re.search(r"[\n\r|\[\]<>]|://", row["title"]):
            raise ValueError(f"{code} 状态或标题有误")
        expected = BASE
        if row["stage"] not in UNCUT:
            expected = BASE | COUNTS
            if any(type(row[k]) is not int or row[k] < 1 for k in COUNTS):
                raise ValueError(f"{code} 缺成片数据")
            if not row["chapters"] <= row["shots"] <= row["captions"] <= row["frames"]:
                raise ValueError(f"{code} 检查章节、镜数、字幕数与帧数")
            if "version" in row or row["stage"] in ("released", "silent"):
                version = r"v\d+\.\d+\.\d+"
                if row["stage"] == "silent":
                    version += r"-rc\.[1-9]\d*"
                if not re.fullmatch(version, row.get("version", "")):
                    raise ValueError(f"{code} 缺少版本号")
                expected |= {"version"}
        if "releasedVersion" in row:
            if (row["stage"] != "review" or "version" not in row or
                    not re.fullmatch(r"v\d+\.\d+\.\d+", row["releasedVersion"]) or
                    row["releasedVersion"] == row["version"]):
                raise ValueError(f"{code} 请区分既有播放版与待审版")
            expected |= {"releasedVersion"}
        if set(row) != expected:
            raise ValueError(f"{code} 请核对公开字段")
    supplements = data["supplements"]
    if supplements.get("pcx-002") != "EP001":
        raise ValueError("蜡烛补充稿应挂在第一集")
    for slug, code in supplements.items():
        if not re.fullmatch("pcx-[0-9]{3}", slug) or slug in articles or code not in {r["episode"] for r in rows}:
            raise ValueError("补充稿与主线冲突")
    for slug in articles | supplements.keys():
        if not (ROOT / "editorial/physical-chemistry/articles" / (slug + ".mdx")).is_file():
            raise ValueError(f"文章入口不存在 {slug}")


def describe(row, fps):
    if "frames" not in row:
        return "—"
    minutes, tenths = divmod(round(row["frames"] * 10 / fps), 600)
    return f"{minutes:02}:{tenths / 10:04.1f} · {row['shots']} 镜 · {row['captions']} 条"


def markdown(data):
    rows = data["episodes"]
    counts = Counter(r["stage"] for r in rows)
    counts["released"] += sum("releasedVersion" in r for r in rows)
    out = ["# 主线视频与文章对照", "",
           "　·　".join(f"**{label} {counts[k]} 集**" for k, label in STAGES.items()), "",
           "单镜修订已接入，见[修订命令和三次演练](PRODUCTION.md#单镜另存新版)。影片的发布状态与修订状态分开记录。", "",
           "用 EP 编号找视频，用 pcx 编号找文章。正文在博客上已有旧稿时，仍按这里的同步制作状态判断进度。", "",
           "- **已公开**　可点文章号和播放版。已有播放版又有私有修订的集数，两栏各计一次。表中成片数据属于私有修订。",
           "- **私有审读**　同步正文、成片、封面和字幕已归档。原件按集号保存在项目附件夹，公开文章可能仍是旧稿。",
           "- **无声校读**　有字幕和章节的无声片，制作方自查通过后才配音。表中时长为校读片时长。",
           "- **制作中**　已有选题与制作材料，尚未完成配音成片验收。",
           "- **已登记**　只确认教材节号、集号和候选主稿，标题暂用选题。制作前查重，旧稿未经本集复核。", "",
           "第六版第五章为化学平衡，第六章为相平衡。文章沿用原网址，不能从文章号推算节号。", "",
           "成片数据依次列出分秒、镜头数和字幕条数。时长按实际帧数换算，精确到 0.1 秒。", ""]
    for unit, name in [(0, "绪论")] + [(u.number, u.heading) for u in UNITS.values()]:
        out += ["## " + name, "", "| 集号 | 小节 | 文章号 | 本集问题 | 状态 | 成片数据 |",
                "| --- | --- | --- | --- | --- | --- |"]
        for r in rows:
            if int(r["section"].split(".")[0]) != unit:
                continue
            code, slug = r["episode"], r["article"]
            status = STAGES[r["stage"]]
            if r["stage"] == "released" or "releasedVersion" in r:
                slug = f"[{slug}](https://www.geekhuashan.com/blog/{slug})"
                tag = code.lower() + "-" + r.get("releasedVersion", r["version"])
                status = f"[播放版](https://github.com/geekhuashan/hands-on-physical-chemistry/releases/tag/{tag})"
                if "releasedVersion" in r:
                    status += " " + r["releasedVersion"] + " · 私有审读 " + r["version"]
            elif "version" in r:
                status += " " + r["version"]
            out.append(f"| {code} | §{r['section']} | {slug} | {r['title']} | {status} | {describe(r, data['fps'])} |")
        out.append("")
        for slug, code in data["supplements"].items():
            if any(r["episode"] == code and r["section"].startswith(f"{unit}.") for r in rows):
                out += [f"补充阅读　[{slug}](../editorial/physical-chemistry/articles/{slug}.mdx) 属于 {code}，保留原网址，不另占主线集号。", ""]
    out += ["## 查找和更新", "",
            "运行 `python3 -B tools/series_status.py EP002` 、`python3 -B tools/series_status.py pcx-002` 或 `python3 -B tools/series_status.py §14.13` 查询。"
            "更新[数据](series.json)后运行 `python3 -B tools/series_status.py --write` 重建本页。"
            "改一处画面、台词或公式时，参看[制作与修订](PRODUCTION.md)。", ""]
    return "\n".join(out)


def query(data, q):
    q = q.strip().lower()
    slug = q if q.startswith("pcx-") else None
    code = data["supplements"].get(slug) or q.upper()
    if re.fullmatch(r"(ep)?[0-9]{1,3}", q):
        code = f"EP{int(q.removeprefix('ep')):03}"
    section = q.removeprefix("§")
    for row in data["episodes"]:
        if row["episode"] == code or row["article"] == slug or row["section"] == section:
            prefix = f"{slug} 是 {code} 的补充稿。主线为 " if slug in data["supplements"] else ""
            if "releasedVersion" in row:
                prefix += f"已公开 {row['releasedVersion']}，私有审读 {row['version']}。"
            return prefix + " · ".join((row["episode"], "§"+row["section"], row["article"],
                                         row["title"], STAGES[row["stage"]], describe(row, data["fps"])))
    raise ValueError("未列入当前主线或补充稿")


def check_studio(row, fps, root=ROOT):
    """Validate the public sources for a cut without opening a private rendering directory."""
    def read(path):
        return json.loads(path.read_text(encoding="utf8"))

    code, slug = row["episode"], row["article"]
    ep = root / "episodes" / f"{code.lower()}-fx6-s{row['section']}"
    studio = ep / "studio"
    for script_name in ("art.py", "test_studio.py"):
        if not (studio / script_name).is_file():
            raise ValueError(f"缺少 studio/{script_name}")
    plan = read(studio / "production.json")
    for key, value in (("episode", ep.name), ("slug", slug), ("title", row["title"]),
                       ("section", row["section"])):
        if plan[key] != value:
            raise ValueError(f"镜头表和主线的 {key} 不符")
    if "version" in plan and plan["version"] != row.get("version"):
        raise ValueError("镜头表和主线的版本不符")
    script = [s.split("\t") for s in (studio / "script.tsv").read_text(encoding="utf8").splitlines()]
    if any(len(line) != 3 or not all(cell.strip() for cell in line) for line in script):
        raise ValueError("逐镜稿缺时长、口播或画面")
    suffix = "-silent" if row["stage"] == "silent" else ""
    beats = read(ep / "timeline" / f"beats{suffix}.json")
    if row["stage"] == "released":
        editorial = root / "editorial/physical-chemistry"
        stored = read(editorial / "videos" / (slug + ".json"))
        article = (editorial / "articles" / (slug + ".mdx")).read_text(encoding="utf8")
        headings = re.findall(r"^## (.+)$", article, re.M)
    else:
        stored = read(ep / "timeline" / f"chapters{suffix}.json")
        # The public article may belong to an earlier edition. Only compare the reviewed cut.
        headings = plan.get("headings") or [c["heading"] for c in stored["chapters"]]
    if chapter_map(plan, headings, beats, script, fps) != stored:
        raise ValueError("章节起点或标题与时间线不符")
    sizes = dict(frames=sum(b["frames"] for b in beats), shots=len(beats),
                 captions=sum(len(b["cues"]) for b in beats), chapters=len(headings))
    if any(row[k] != v for k, v in sizes.items()):
        raise ValueError("帧数、镜数、字幕数或章数与主线不符")


def check():
    try:
        data = json.loads(DATA.read_text(encoding="utf8"))
        validate(data)
        if TABLE.read_text(encoding="utf8") != markdown(data):
            return ["主线表与数据不符，请运行 python3 -B tools/series_status.py --write"]
        problems = []
        for row in data["episodes"]:
            if row["stage"] in UNCUT:
                continue
            try:
                check_studio(row, data["fps"])
            except (ValueError, KeyError, IndexError, TypeError, AttributeError, OSError) as exc:
                problems.append(f"{row['episode']} 工程检查失败 {exc}")
        return problems
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, OSError) as exc:
        return [f"主线表检查失败 {exc}"]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true")
    group.add_argument("--write", action="store_true")
    group.add_argument("key", nargs="?", help="例如 EP002、2、pcx-003 或 §14.13")
    args = parser.parse_args()
    if args.check:
        errors = check()
        if errors:
            raise SystemExit("\n".join(errors))
        print("主线表与数据一致")
        return
    data = json.loads(DATA.read_text(encoding="utf8"))
    validate(data)
    if args.write:
        TABLE.write_text(markdown(data), encoding="utf8")
    elif args.key:
        print(query(data, args.key))
    else:
        print(markdown(data), end="")


if __name__ == "__main__":
    try:
        main()
    except ValueError as exc:
        sys.exit(str(exc))

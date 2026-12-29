"""Offline timing and chapter rules shared by the renderer and course checks."""
import itertools
import re


def validate_timing(rows, script, fps, chapters):
    count = len(script)
    if not count or len(rows) != count or [r["id"] for r in rows] != list(range(1, count + 1)):
        raise ValueError("镜头编号必须完整且连续")
    if not chapters or chapters[0][0] != 1 or not all(
        a[0] < b[0] <= count for a, b in itertools.pairwise(chapters)
    ):
        raise ValueError("章节起点不正确")
    pos = 0
    for r, (_, text, _) in zip(rows, script):
        i = r["id"]
        if (
            abs(r["start"] - pos / fps) > 1e-7
            or not isinstance(r["frames"], int)
            or r["frames"] < 1
        ):
            raise ValueError(f"beat-{i:02} 起点或帧数错误")
        previous = 0
        for start, end, caption in r["cues"]:
            if not previous <= start < end <= r["frames"] / fps or not caption.strip():
                raise ValueError(f"beat-{i:02} 字幕重叠、为空或超出画面")
            previous = end
        joined = "".join(c[2] for c in r["cues"])
        if re.sub("[，。]", "", joined) != re.sub("[，。]", "", text):
            raise ValueError(f"beat-{i:02} 字幕与旁白文稿不一致，请重新构建时间线")
        pos += r["frames"]
    return pos


def chapter_map(plan, headings, rows, script, fps):
    """Derive start times from the spoken cut. Article numbers are independent."""
    chapters = plan["chapters"]
    frames = validate_timing(rows, script, fps, chapters)
    if not script or len(chapters) != len(headings) or len(set(headings)) != len(headings):
        raise ValueError("每章须有一个独立的正文二级标题")
    if any(type(i) is not int or not title.strip() for i, title in chapters):
        raise ValueError("章节起始镜头和标题无效")
    return {
        "episode": plan["episode"],
        "slug": plan["slug"],
        "durationMs": round(frames * 1000 / fps),
        "chapters": [
            dict(beat=i, startMs=round(rows[i-1]["start"] * 1000), title=title, heading=heading)
            for (i, title), heading in zip(chapters, headings)
        ],
    }

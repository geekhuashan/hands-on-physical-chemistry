"""Make a paginated shot list from the checked silent or voiced film. No hosted services needed."""

import argparse
import base64
from html import escape
import json
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit

import cut

SAMPLE = [
    0.93,
    0.80,
    0.90,
    0.93,
    0.53,
    0.85,
    0.94,
    0.90,
    0.84,
    0.93,
    0.94,
    0.95,
    0.90,
    0.87,
    0.93,
    0.86,
    0.95,
    0.71,
    0.95,
    0.92,
    0.93,
]
HEADINGS = [
    "同样三千克水，兑完怎么差了八度多？",
    "从一滴水，退回到秤和温度计",
    "把两份热水分开，一格一格算",
    "在温标上读出八度多，再换一只厚盆",
    "知道最后几度，还缺哪一步？",
    "从盆里的水到瓶里的反应",
]
TIPS = [
    "两支温度计亮出读数后，先留一拍。等书页翻过去，再揭开秤上的数字。",
    "看清圈内的两份水，再听条件。温标上的一格，对应一千克水升高一度所需的能量。",
    "留意镜 09 落下的两格。换成两份冷水后，温度升降的比例跟着反过来。",
    "同一总质量下，读出两点间的温差。镜 15 加出的 0.20 kg 是盆的水当量。",
    "镜 16 换成两边各 1.5 kg。反向箭头是一种假设。搅动和静置用同一配方。",
    "镜 18a 只勾两条。镜 19 换回开场两种配方，镜 20 把盆换成汤勺。",
]
IDS = cut.PLAN["shotIds"]
# Start a page at a change of experiment. Extra pictures continue on the next page.
ANCHORS = ["1", "5", "9", "12", "16", "18a"]
PAGES = []
for index, key in enumerate(IDS):
    if not PAGES or key in ANCHORS or len(PAGES[-1]) == 4:
        PAGES.append([])
    PAGES[-1].append(index)


def span(j):
    first, last = PAGES[j][0], PAGES[j][-1]
    return IDS[first].zfill(2) + "–" + IDS[last].zfill(2)


CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
:root{--ink:#122d40;--sub:#3c5a68;--blue:#116860;--red:#a04123;--rule:#b8cdcb}
html,body{width:210mm;max-width:none;margin:0;padding:0;background:white;color:var(--ink)}
body{font:18px/1.72 'Noto Sans CJK SC',sans-serif;line-break:strict;overflow-wrap:normal}
.sheet{position:relative;width:210mm;height:296.8mm;break-after:page;padding:42px 56px 52px}
.sheet:last-child{break-after:auto}
.sheet h1{font-family:'Noto Serif CJK SC',serif;line-height:1.44;
font-weight:700;color:#092a3c;letter-spacing:.01em}
.sheet h1{font-size:35px;margin:0 0 .42em}
.sheet p{margin:.72em 0;text-wrap:pretty;orphans:2;widows:2}
.sheet .head,.sheet .tail{display:flex;justify-content:space-between;gap:10px;align-items:center;
font-size:13.2px;letter-spacing:.032em;color:var(--sub);font-variant-numeric:tabular-nums}
.sheet .head{border-bottom:1px solid #99beba;padding-bottom:12px;margin-bottom:23px}
.sheet .head b{font-size:15.5px;color:var(--blue)}
.sheet .tail{position:absolute;left:56px;right:56px;bottom:32px;
border-top:1px solid var(--rule);padding-top:11px;font-size:12.6px}
.sheet .tail b{font-size:13px;color:var(--blue)}

.sheet img{display:block;max-width:100%;width:100%;height:auto}
.sheet{padding:39px 51px 38px}
.sheet .head{margin-bottom:17px}
.sheet .tail{left:51px;right:51px}
.mast{display:flex;align-items:center;justify-content:space-between;line-height:1.35}
.mast b{color:#15736b;font-size:16px}
nav{font-size:13.8px;display:flex;gap:15px}
a{color:#126b67;text-decoration:none;border-bottom:1px solid #84b8ad}
.sheet h1{font-size:32.5px;line-height:1.26;margin:10px 0 8px;letter-spacing:-.15px}
.gaze{font-size:15px;color:#385863;line-height:1.67;margin:0;height:55px}
.track{display:flex;gap:4px;height:5px;margin-bottom:9px}
.track i{display:block;background:#d1e3df;flex:1}
.track .on{background:#d18b36}
.panel{height:185px;display:grid;grid-template-columns:287px 1fr;gap:23px;align-items:center;border-bottom:1px solid #bfd4cf}
.panel img{border-radius:4.5px}
.info{min-width:0}
.clock{font-size:14px;font-weight:500;color:#496371;display:flex;align-items:center;line-height:1.42;gap:13px}
.clock b{font-size:14px;background:#126761;color:white;border-radius:2.5px;padding:3px 9px;font-weight:700}
.clock span{margin-left:auto;color:#465d6d}
.copy{font:500 17px/1.60 'Noto Sans CJK SC',sans-serif;letter-spacing:.04px;margin:8px 0 0;line-break:strict;overflow-wrap:break-word}
.copy strong{color:#08625c;font-weight:700}
.tipline{margin:14px 0 0;font-size:14px;color:#526b76}
.tipline b{font-weight:700;color:#8b4d15}
"""

NAV = {"film": "无声片", "pdf": "图文稿", "html": "离线批注"}


def clock(time):
    minutes, ms = divmod(round(time * 1000), 60000)
    return f"{minutes:02}:{ms / 1000:06.3f}"


def get_links(path):
    """By default the PDF is self-contained and has no external links."""
    if path is None:
        return {}
    links = json.loads(path.read_text(encoding="utf8"))
    if not isinstance(links, dict) or set(links) != set(NAV):
        raise ValueError("链接表只需 film、pdf、html 三项")
    for url in links.values():
        if not isinstance(url, str) or not re.fullmatch(r"https://[A-Za-z0-9.-]+/[A-Za-z0-9._~/-]+", url):
            raise ValueError("请提供不含凭证和参数的 HTTPS 原件链接")
        if not urlsplit(url).hostname:
            raise ValueError("缺少主机名")
    if len(set(links.values())) != len(NAV):
        raise ValueError("校读片、图文稿和离线批注要分别提供")
    return links


def sample_time(row):
    offset = int((row["frames"] - 1) * SAMPLE[row["id"] - 1])
    return row["start"] + offset / cut.FPS


def still(src, row):
    raw = subprocess.check_output(
        [
            "ffmpeg",
            "-nostdin",
            "-v",
            "error",
            "-threads",
            "1",
            "-ss",
            f"{sample_time(row):.6f}",
            "-i",
            str(src),
            "-frames:v",
            "1",
            "-vf",
            "scale=1024:576",
            "-threads",
            "1",
            "-c:v",
            "mjpeg",
            "-q:v",
            "2",
            "-f",
            "image2pipe",
            "-",
        ]
    )
    if not raw.startswith(b"\xff\xd8"):
        raise ValueError(f"镜 {row['id']} 取帧失败")
    return "data:image/jpeg;base64," + base64.b64encode(raw).decode("ascii")


def panel(row, text, image):
    n = row["id"]
    alt = escape(cut.PLAN["shots"][n - 1][0])
    return f"""<div class='panel'>
       <img alt='{alt}' src='{image}'>
       <div class='info'><div class="clock"><b>镜 {IDS[n - 1].zfill(2)}</b>{clock(row["start"])}
       <span>{row["frames"] / cut.FPS:.1f} 秒</span></div>
       <p class='copy'>{escape(text)}</p></div></div>"""


def page_html(j, panels, links, *, voiced=False):
    label = "逐镜审听" if voiced else "逐镜校读"
    version = cut.PLAN["version"] + ("" if voiced else "-rc.1")
    stage = "配音审听版" if voiced else "无声校读版"
    script = "实录旁白" if voiced else "待录的原稿"
    buttons = {**NAV, "film": "配音片"} if voiced else NAV
    nav = "".join(
        f'<a href="{escape(links[k])}">{title}</a>' for k, title in buttons.items() if k in links
    )
    track = "".join('<i class="on"></i>' if i in PAGES[j] else "<i></i>" for i in range(len(panels)))
    frames = "".join(panels[i] for i in PAGES[j] if i < len(panels))
    return f"""<section class="sheet">
    <div class="head"><b>动手学物理化学　/　花衫</b>
    <span>第二章　热力学第一定律　 ·　§2.1　/　EP. 016　/　文章 037</span></div>
    <div class="mast"><b>{label}　/　{span(j)}</b><nav>{nav}</nav></div>
    <h1>{HEADINGS[j]}</h1><p class="gaze">{TIPS[j]}</p><div class="track">{track}</div>
    {frames}
    <p class='tipline'><b>修改时</b>　写下镜号、原话和希望调整的地方。左侧为片中截图，右侧为{script}。</p>
    <div class="tail"><span>{stage}　·　私有　·　{escape(version)}　/　镜头起点以分、秒标记</span><b>{j + 1:02}　/　{len(PAGES):02}</b></div>
    </section>"""


def print_pages(chromium, html, lines):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chromium, headless=True)
        ctx = browser.new_context(
            offline=True,
            service_workers="block",
            locale="zh-CN",
            viewport={"width": 1280, "height": 1140},
        )
        page = ctx.new_page()
        page.emulate_media(media="print")
        page.set_content(
            f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><style>{CSS}</style><body>{html}</body></html>'
        )
        page.evaluate("document.fonts.ready")
        if page.locator(".copy").all_text_contents() != lines or not page.locator("img").evaluate_all(
            "xs=>xs.every(x=>x.complete&&x.naturalWidth>0)"
        ):
            raise ValueError("缺图或口播文字不同")
        heights = page.locator(".info").evaluate_all("xs=>xs.map(e=>Math.round(e.offsetHeight))")
        room = page.locator(".sheet").evaluate_all(
            "xs=>xs.map(e=>e.querySelector('.tail').getBoundingClientRect().top"
            "-e.querySelector('.tipline').getBoundingClientRect().bottom)"
        )
        if max(heights) > 178 or min(room) <= 8:
            raise ValueError("改动后文字过长，请调整版面")
        return page.pdf(print_background=True, prefer_css_page_size=True, tagged=True, outline=True)


def compact(s):
    return re.sub(r"\s", "", s)


def save_checked(raw, rows, lines, links, target, *, voiced=False):
    import pymupdf as pdf

    # Leave a previously reviewed PDF intact on any failure.
    with TemporaryDirectory(dir=target.parent) as tmp:
        draft = Path(tmp) / target.name
        with pdf.open(stream=raw, filetype="pdf") as doc:
            if len(doc) != len(HEADINGS):
                raise ValueError("分页不符")
            label = "逐镜审听" if voiced else "逐镜校读"
            doc.set_metadata({"title": f"第 16 集 · {label} · 热力学概论", "author": "花衫"})
            doc.set_toc(
                [[1, f"镜 {span(j)}　{t}", j + 1] for j, t in enumerate(HEADINGS)]
            )
            doc.save(draft, garbage=4, deflate=True)
        with pdf.open(draft) as doc:
            for i, page in enumerate(doc):
                if len(page.get_images()) != len(PAGES[i]) or sorted(
                    x.get("uri", "") for x in page.get_links()
                ) != sorted(links.values()):
                    raise ValueError(f"第 {i + 1} 页图片数或链接不符")
                text = compact(page.get_text())
                for j in PAGES[i]:
                    if compact(lines[j]) not in text or clock(rows[j]["start"]) not in text:
                        raise ValueError(f"镜 {j + 1} 口播或起点不符")
        draft.replace(target)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chromium", help="本机 Chromium 路径，默认使用 Playwright 的浏览器")
    parser.add_argument("--links", type=Path, help="私有链接 JSON，省略则仅排印镜头与文稿")
    parser.add_argument("--voiced", action="store_true", help="从配音成片取帧，使用实录时间")
    args = parser.parse_args()
    links = get_links(args.links)
    import verify

    if args.voiced:
        import release

        rows = release.final_rows()
        folder = release.MASTER
    else:
        rows = cut.estimated()
        folder = cut.OUT
    if len(rows) != len(SAMPLE) or len(PAGES) != len(HEADINGS) or len(HEADINGS) != len(TIPS):
        raise ValueError("镜数变化，请先检查每页提示和截图位置")
    verify.check(folder, voiced=args.voiced)
    lines = [r[1] for r in cut.read_script()]
    src = folder / ("ep16.mp4" if args.voiced else "ep16-silent.mp4")
    panels = [panel(r, text, still(src, r)) for r, text in zip(rows, lines, strict=True)]
    html = "".join(page_html(j, panels, links, voiced=args.voiced) for j in range(len(HEADINGS)))
    target = folder / "ep16-script.pdf"
    save_checked(print_pages(args.chromium, html, lines), rows, lines, links, target, voiced=args.voiced)
    print(f"{target.name}　{len(HEADINGS)} 页，核对 {len(rows)} 镜截图、原话、时码与链接")


if __name__ == "__main__":
    main()

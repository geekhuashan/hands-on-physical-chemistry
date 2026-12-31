"""Assemble immutable source clips, export timecodes and produce an offline change sheet."""

from base64 import b64encode
from concurrent.futures import ThreadPoolExecutor
from html import escape
import json
import subprocess as sp
from revision import FPS, RATE, stem, write, reflow
from shotrender import FF, presentation
from shotvoice import audiochain


def probe(path):
    return json.loads(
        sp.check_output(["ffprobe", "-v", "error", "-show_chapters", "-show_streams", "-of", "json", path])
    )


def validate_video(path, n):
    info = probe(path)
    video = info["streams"][0]
    if (
        video["codec_name"],
        video["width"],
        video["height"],
        video["r_frame_rate"],
        int(video["nb_frames"]),
    ) != ("h264", 1920, 1080, "30/1", n):
        raise ValueError(f"画面格式或帧数不符 {path.name}")
    if abs(float(video["duration"]) - n / FPS) > 0.001:
        raise ValueError(f"片段时长异常 {path.name}")
    return info


def validate_av(file, frames, plan=None, rows=None):
    info = validate_video(file, frames)
    audio = info["streams"][1]
    if (
        audio["codec_name"] != "aac"
        or int(audio["sample_rate"]) != RATE
        or abs(float(audio["duration"]) - frames / FPS) > 1 / FPS
    ):
        raise ValueError(f"音轨时长异常 {file.name}")
    if plan:
        for c, (k, title) in zip(info["chapters"], plan["chapters"], strict=True):
            if c["tags"]["title"] != title or abs(float(c["start_time"]) - rows[k - 1]["start"]) > 0.001:
                raise ValueError(f"内嵌章节异常 {title}")


def files(plan, rows, master):
    from timeline import captions

    number = int(plan["episode"][2:5])
    for ext in ("srt", "vtt"):
        (master / f"ep{number:02}.{ext}").write_text(captions(rows, ext), encoding="utf8")
    frames = reflow(rows)
    meta = [";FFMETADATA1", "title=动手学物理化学 " + f"{number:03} · " + plan["title"]]
    for j, (k, title) in enumerate(plan["chapters"]):
        start = round(rows[k - 1]["start"] * FPS)
        end = (
            round(rows[plan["chapters"][j + 1][0] - 1]["start"] * FPS)
            if j + 1 < len(plan["chapters"])
            else frames
        )
        meta += ["[CHAPTER]", f"TIMEBASE=1/{FPS}", f"START={start}", f"END={end}", f"title={title}"]
    (master / "chapters.txt").write_text("\n".join(meta) + "\n", encoding="utf8")
    write(master / "timeline.json", rows)
    return number, frames


def clip(job):
    picture, film, target, row = job
    sp.run(
        FF
        + [
            "-i",
            picture,
            "-ss",
            f"{row['start']:.9f}",
            "-i",
            film,
            "-map",
            "0:v:0",
            "-map",
            "1:a:0",
            "-map_chapters",
            "-1",
            "-map_metadata",
            "-1",
            "-t",
            f"{row['frames'] / FPS:.9f}",
            "-c:v",
            "copy",
            "-c:a",
            "aac",
            "-b:a",
            "160k",
            "-movflags",
            "+faststart",
            target,
        ],
        check=True,
    )
    validate_av(target, row["frames"])


def finish(out, plan, lock, rows, jobs, silent=False):
    from gas_mix import levels

    master = out / "master"
    number, frames = files(plan, rows, master)
    shots = presentation(out, lock, rows, number, jobs)
    order = lock["order"]
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(validate_video, shots, [r["frames"] for r in rows]))
    lines = "".join(f"file '{p.relative_to(out).as_posix()}'\n" for p in shots)
    (out / "list.txt").write_text(lines, encoding="utf8")
    film = master / f"ep{number:02}.mp4"
    cmd = FF + ["-f", "concat", "-safe", "0", "-i", out / "list.txt"]
    if not silent:
        audio, chain = audiochain(out, lock, rows)
        cmd += audio + [
            "-i",
            master / "chapters.txt",
            "-map",
            "0:v",
            "-map",
            "1:a",
            "-map_metadata",
            "2",
            "-map_chapters",
            "2",
            "-af",
            chain,
            "-ar",
            str(RATE),
            "-c:a",
            "aac",
            "-b:a",
            "160k",
        ]
    else:
        cmd += [
            "-i",
            master / "chapters.txt",
            "-map",
            "0:v",
            "-map_metadata",
            "1",
            "-map_chapters",
            "1",
            "-an",
        ]
    sp.run(cmd + ["-c:v", "copy", "-movflags", "+faststart", film], check=True)
    (master / "levels.f32").unlink(missing_ok=True)
    validate_video(film, frames)
    if not silent:
        validate_av(film, frames, plan, rows)
        loud, peak = levels(film)
        print(f"整片 {loud} LUFS，真峰值 {peak} dBTP", flush=True)
        if abs(loud + 16) > 0.7 or peak > -1.5:
            raise ValueError("混音超出范围，请复核补录的增益和峰值")
        write(out / "meter.json", dict(integratedLUFS=loud, truePeakDBTP=peak))
        (out / "clips").mkdir()
        work = [
            (src, film, out / "clips" / (stem(i) + ".mp4"), r)
            for i, src, r in zip(order, shots, rows, strict=True)
        ]
        with ThreadPoolExecutor(jobs) as pool:
            list(pool.map(clip, work))
    sp.run(FF + ["-xerror", "-threads", "3", "-i", film, "-f", "null", "-"], check=True)
    return film


def compare(before, after, oldrows, rows, actions, remixed=False):
    metrics = {"segment": [], "recording": [], "pcm": [], "gain": [], "timing": []}
    if after.get("silent"):
        metrics = {"segment": [], "timing": []}
    shifts = {}
    old = dict(zip(before["order"], oldrows, strict=True))
    for i, r in zip(after["order"], rows, strict=True):
        if i not in old:
            if "insert" not in actions.get(i, set()):
                raise ValueError("未声明的新镜头")
            continue
        a, b = before["shots"][i], after["shots"][i]
        shifts[i] = round((r["start"] - old[i]["start"]) * FPS)
        kinds = actions.get(i, set())
        for key in metrics:
            if a[key] == b[key]:
                metrics[key].append(i)
            elif (
                (not kinds and key != "gain")
                or (key == "gain" and not remixed and "voice" not in kinds)
                or (key == "recording" and "voice" not in kinds)
                or (key in ("pcm", "timing") and not kinds & {"voice", "length"})
            ):
                raise ValueError(f"镜 {i} 的 {key} 意外变更")
        if not kinds and (old[i]["cues"] != r["cues"] or old[i]["frames"] != r["frames"]):
            raise ValueError(f"镜 {i} 字幕未整体平移")
    for i in old.keys() - set(after["order"]):
        if "delete" not in actions.get(i, set()):
            raise ValueError("未声明的删除")
    return dict(identical=metrics, shiftFrames=shifts, actions={i: sorted(a) for i, a in actions.items()})


def still(src, row, fraction=0.77):
    at = min((row["frames"] - 1) / FPS, max(0, row["frames"] / FPS * fraction))
    buf = sp.check_output(
        FF
        + [
            "-ss",
            f"{at:.6f}",
            "-i",
            src,
            "-frames:v",
            "1",
            "-vf",
            "scale=570:-2",
            "-q:v",
            "3",
            "-f",
            "image2pipe",
            "-vcodec",
            "mjpeg",
            "-",
        ]
    )
    if not buf:
        raise ValueError("对照帧取图失败")
    return "data:image/jpeg;base64," + b64encode(buf).decode()


def report(out, base, before, after, oldrows, rows, actions, stats, points):
    from timeline import stamp

    old = dict(zip(before["order"], oldrows, strict=True))
    new = dict(zip(after["order"], rows, strict=True))
    labels = dict(picture="画面", voice="旁白", length="时长", caption="字幕", delete="删除", insert="新增")
    title = f"{after['episode'][:5].upper()}　{before['version']} → {after['version']}"
    content = [
        '<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">',
        f"<title>{title}</title>",
        """<style>
       body{font:16px/1.6 system-ui,sans-serif;margin:auto;padding:2vw;max-width:1180px;background:#fbfaf6;color:#10374c}
       article{display:grid;grid-template-columns:1fr 1fr;gap:10px;break-inside:avoid}
       img{width:100%;display:block;border-radius:6px;margin:5px 0}figure{margin:0;font-variant-numeric:tabular-nums}
       h1{font:700 1.65em serif}h2{font-size:1.1em;border-top:1px solid #8bb;padding-top:10px}
       strong{color:#007567}details{overflow-wrap:anywhere}small{color:#476572}a{color:#0a5681}
       @media(max-width:640px){article{grid-template-columns:1fr}}</style>""",
        f"<h1>{title}</h1>",
    ]
    group = stats["identical"]
    if after.get("silent"):
        content.append(
            f"<strong>无声校读　相同画面 {len(group['segment'])}　相同时长及句点 {len(group['timing'])}</strong>"
        )
        labels["voice"] = "重排口播时长"
    else:
        content.append(
            f"<strong>逐镜相同　画面 {len(group['segment'])}　原录音 {len(group['recording'])}　混音前 PCM {len(group['pcm'])}　固定增益 {len(group['gain'])}</strong>"
        )


    content.append(
        "<p>画面按源片段的 SHA-256 核对。增删镜头后，播放副本另行更新角标和进度条。时码随前镜长度平移。</p>"
    )
    for i in dict.fromkeys([*after["order"], *before["order"]]):
        if i not in actions:
            continue
        name = stem(i) + ".mp4"
        content.append(f"<h2>镜 {i} · {'、'.join(labels[k] for k in sorted(actions[i]))}</h2><article>")
        for table, root, tag in [(old, base, "原版"), (new, out, "本版")]:
            if i not in table:
                content.append("<div>此版无该镜</div>")
                continue
            r = table[i]
            src = root / "master" / name
            frame = still(src, r, points.get(i, 0.77))
            content.append(f"""<figure>{tag}　{stamp(r["start"])[3:]} – {stamp(r["start"] + r["frames"] / FPS)[3:]}
              <img src="{frame}" alt="{tag}镜 {i}"><small>{escape("，".join(c[2] for c in r["cues"]))}</small></figure>""")
        content.append("</article>")
    content.append("<details><summary>逐镜相同的镜号</summary>")
    for k, values in group.items():
        content.append(f"<p>{k}　{' · '.join(values)}</p>")
    content.append("</details></html>")
    (out / "compare.html").write_text("\n".join(content), encoding="utf8")

"""Edit a private version by permanent shot ID. No network without --record."""

import argparse
from copy import deepcopy
import json
import os
from pathlib import Path
from shutil import copyfile
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PIPE = ROOT / "episodes/pipeline"
sys.path.insert(0, str(PIPE))
from revision import (
    load_sources,
    load,
    write,
    uid,
    stem,
    check_sources,
    chapters,
    seal,
    version,
    cut_order,
    verify_media,
    baseline,
    restructure,
    reflow,
    fp,
    digest,
)
from shotfinish import finish, report, compare
from shotvoice import assemble, estimate


def parse(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("episode", type=int)
    p.add_argument("--shot", nargs="+", type=uid, default=[])
    for op in ("picture", "voice", "caption", "length"):
        p.add_argument("--" + op, action="store_true")
        p.add_argument("--" + op + "-ids", nargs="+", type=uid, default=[])
    p.add_argument("--insert-after", type=uid)
    p.add_argument("--id", type=uid)
    p.add_argument("--delete", type=uid)
    p.add_argument("--all-pictures", action="store_true")
    p.add_argument("--plan", action="store_true")
    p.add_argument("--baseline", action="store_true", help="仅用于首建逐镜记录")
    p.add_argument("--new", action="store_true", help="没有旧片的新集")
    p.add_argument("--silent", action="store_true", help="先做无声校读片，绝不联网")
    p.add_argument("--base", type=Path, help="旧版 renders 目录")
    p.add_argument("--out", type=Path, help="新版本目录，不得已存在")
    p.add_argument("--version", help="默认升一个修订号")
    p.add_argument("--accept", type=Path, help="将已审的新版本元数据写回工程，不复制私有文件")
    p.add_argument("--take", action="append", default=[], metavar="ID=FILE")
    p.add_argument("--at", action="append", default=[], metavar="ID=FRACTION", help="对照图在镜内的位置")
    p.add_argument(
        "--record", action="store_true", help="仅经本人授权，在核过无声片后合成所选镜头，可能计费"
    )
    p.add_argument("--cache", type=Path)
    p.add_argument("--edit", type=Path, help="JSON，每镜可提供 tempo、phrases、cuts_seconds、gain_db 或 quiet_gaps")
    p.add_argument("--model", type=Path, help="本地 SenseVoice 文件夹")
    p.add_argument("--second-model", type=Path)
    p.add_argument("--threads", type=int, default=1)
    p.add_argument("--draw-python", default=sys.executable)
    p.add_argument("--jobs", type=int, choices=(1, 2, 3, 4), default=2)
    p.add_argument("--master-gain", type=float, help="仅供从无固定增益的旧版首次转入")
    a = p.parse_args(argv)
    if a.record and (a.silent or a.plan or a.baseline or a.accept):
        p.error("--record 不与预览、无声、建档或接收并用")
    if bool(a.id) != bool(a.insert_after):
        p.error("须同时提供 --insert-after 与 --id")

    def pairs(items, convert):
        result = {}
        for pair in items:
            i, raw = pair.split("=", 1)
            if uid(i) in result:
                raise ValueError("重复的镜号")
            result[i] = convert(raw)
        return result

    a.takes = pairs(a.take, lambda s: Path(s).resolve(strict=True))
    a.points = pairs(a.at, float)
    if a.edit:
        a.edit = a.edit.resolve(strict=True)
    return a


def selection(args, lock):
    order = lock["order"]
    todo = {}
    for op in ("picture", "caption", "voice", "length"):
        chosen = set(getattr(args, op + "_ids"))
        if getattr(args, op):
            if not args.shot:
                raise ValueError("请用 --shot 点名")
            chosen.update(args.shot)
        if op == "picture" and args.all_pictures:
            chosen.update(order)
        for i in chosen:
            if i not in order:
                raise ValueError(f"找不到镜 {i}")
            todo.setdefault(i, set()).add(op)
    if set(args.shot) - todo.keys():
        raise ValueError("请指定改动类型")
    if args.id:
        if args.id in order + lock.get("retired", []) or args.insert_after not in order:
            raise ValueError("镜号已占用、停用或插入位置不存在")
        todo[args.id] = {"insert", "voice", "picture"}
    if args.delete:
        if args.delete not in order or args.delete in todo:
            raise ValueError("删除镜号无效")
        todo[args.delete] = {"delete"}
    return todo


def approve(ep, out):
    """Only metadata is adopted; starting a new render can never overwrite a previous one."""
    lock = load(out / "timeline/revisions.json")
    silent = lock.get("silent", False)
    suffix = "-silent" if silent else ""
    prev = ep / f"timeline/revisions{suffix}.json"
    if silent and (ep / "timeline/revisions.json").exists():
        raise ValueError("已有配音版，无声预览不能替换它")
    if silent and "-rc." not in lock["version"]:
        raise ValueError("无声校读版请指定 -rc. 序号")
    cut_order(lock["version"])
    meta = load(out / "source.json")
    plan, script, _ = load_sources(ep)
    if meta["source"] != fp([plan, script]):
        raise ValueError("审阅期间稿件发生变化")
    if meta["lock"] != (digest(prev) if prev.exists() else None):
        raise ValueError("上一版记录已变")
    plan = load(out / "studio/production.json")
    rows = load(out / "timeline/beats.json")
    written = (out / "studio/script.tsv").read_text(encoding="utf8")
    script = [s.split("\t") for s in written.splitlines()]
    if lock["episode"] != ep.name or (
        prev.exists() and cut_order(lock["version"]) <= cut_order(load(prev)["version"])
    ):
        raise ValueError("请核对集号和版号")
    if chapters(plan, script, rows, ep) != load(out / "timeline/chapters.json"):
        raise ValueError("章节不符")
    _, drift = check_sources(ep, lock, plan, script, rows, {})
    if len(drift) == len(rows):
        raise ValueError("共享画法与本次渲染不符")
    verify_media(out, lock, rows)
    for name in (
        "studio/production.json",
        "studio/script.tsv",
        "timeline/beats.json",
        "timeline/chapters.json",
        "timeline/revisions.json",
    ):
        target = ep / (name.replace(".json", suffix + ".json") if name.startswith("timeline/") else name)
        target.parent.mkdir(exist_ok=True)
        tmp = target.with_suffix(".accept")
        copyfile(out / name, tmp)
        tmp.replace(target)
    print("已接收元数据", lock["version"])


def run(args):
    (ep,) = list((ROOT / "episodes").glob(f"ep{args.episode:03}-*"))
    plan, script, order = load_sources(ep)
    lockpath = ep / "timeline/revisions.json"
    if args.accept:
        approve(ep, args.accept.resolve())
        return
    silent_base = args.silent and not lockpath.exists()
    if silent_base:
        lockpath = ep / "timeline/revisions-silent.json"
    v = plan.get("version", "v1.0.0")
    root = ep / "renders"
    default = root / "versions" / (v + ("-silent" if silent_base else ""))
    base = (args.base or (default if default.is_dir() else root)).resolve()
    if args.baseline:
        if args.plan:
            raise ValueError("建档与预览不可同时进行")
        rec = baseline(ep, base)
        print("已记录", len(rec["shots"]), "镜")
        return
    if args.new:
        if lockpath.exists():
            raise ValueError("已有版本，不可整集覆盖")
        oldrows = []
        lock = dict(order=[], shots={}, retired=[], version="初稿")
        todo = {i: {"insert", "voice", "picture"} for i in order}
        drift = []
        rows = [{} for _ in order]
        release = v.partition("-")[0]
        next_v = args.version or (release + "-rc.1" if args.silent else release)
        cut_order(next_v)
    else:
        lock = load(lockpath)
        oldrows = load(ep / ("timeline/beats-silent.json" if silent_base else "timeline/beats.json"))
        todo = selection(args, lock)
        rows = deepcopy(oldrows)
        changes, drift = check_sources(ep, lock, plan, script, rows, todo)
        if changes:
            print("源文件变化", changes)
        a, b, c = version(v)
        default_v = f"v{a}.{b}.{c + 1}"
        if silent_base:
            default_v = f"v{a}.{b}.{c}-rc.{cut_order(v)[-1] + 1}"
        next_v = args.version or default_v
        if cut_order(next_v) <= cut_order(v):
            raise ValueError("新版本号必须递增")
    if silent_base and "-rc." not in next_v:
        raise ValueError("无声校读请使用 -rc. 序号")
    if args.silent and (args.master_gain is not None or args.takes):
        raise ValueError("无声校读不接收录音或增益")
    if any("voice" not in todo.get(i, set()) for i in args.takes):
        raise ValueError("未点名的录音")
    if args.master_gain is not None and any(s["gain"] is not None for s in lock["shots"].values()):
        raise ValueError("已有逐镜增益，请只调补录镜")
    print(
        ep.name,
        lock["version"],
        "→",
        next_v,
        "改动",
        {k: sorted(t) for k, t in todo.items()},
        "复用",
        len(set(order) - todo.keys()),
    )
    if drift:
        print(f"有 {len(drift)} 镜来自另一版共享画法，未点名的片段仍保留原版")
    if args.plan:
        return
    if not todo:
        raise ValueError("没有选中镜头，可先用 --plan")
    if not args.new:
        # Timing changes in beats.json are requests. Read the old frame counts from the checked backup.
        original = load(base / "master/timeline.json")
        if len(original) != len(oldrows):
            raise ValueError("原件镜数不一致")
        for i, r in zip(lock["order"], original):
            ref = lock["shots"][i]
            if fp([c[2] for c in r["cues"]]) != ref["captions"]:
                raise ValueError(f"镜 {i} 原件字幕不一致")
        oldrows = original
        verify_media(base, lock, oldrows)
    source = dict(source=fp([plan, script]), lock=digest(lockpath) if lockpath.exists() else None)
    item = None
    if args.id:
        item = (args.insert_after, args.id, load(ep / "studio/shots" / (stem(args.id) + ".json")))
    order = restructure(plan, script, rows, item, args.delete)
    plan["version"] = next_v
    if not order:
        raise ValueError("不能删除最后一镜")
    output = (args.out or root / "versions" / (next_v + ("-silent" if args.silent else ""))).resolve()
    if output.exists():
        raise ValueError(f"保留已有版本，请另选空目录 {output.name}")
    output.parent.mkdir(parents=True, exist_ok=True)
    args.cache = (args.cache or root / "pickups" / next_v).resolve()
    os.chdir(ep)
    # Always stage atomically. No preview, encode failure, or alignment error modifies a live cut.
    with TemporaryDirectory(dir=output.parent, prefix=".build-") as tmp:
        out = Path(tmp)
        for d in ("master", "studio", "timeline"):
            (out / d).mkdir()
        write(out / "source.json", source)
        write(out / "studio/production.json", plan)
        (out / "studio/script.tsv").write_text(
            "".join("\t".join(s) + "\n" for s in script), encoding="utf8"
        )
        if args.silent:
            for j, i in enumerate(order):
                if "voice" in todo.get(i, set()):
                    hold = plan["holds"][j] if "holds" in plan else 0.5
                    rows[j] = estimate(script[j], hold, j == 0)
        else:
            gains = assemble(base, out, lock, oldrows, order, script, plan, rows, todo, args)
        reflow(rows)
        mapping = chapters(plan, script, rows, ep)
        write(out / "timeline/beats.json", rows)
        write(out / "timeline/chapters.json", mapping)
        targets = {}
        repairs = load(args.edit) if args.edit and not args.silent else {}
        for i in order:
            name = stem(i) + ".mp4"
            path = out / "master" / name
            # A repaired pause keeps the original frames, captions and display index.
            audio_only = "quiet_gaps" in repairs.get(i, {}) and todo.get(i) == {"voice"}
            if i in todo and not audio_only:
                targets[i] = str(path)
            else:
                copyfile(base / "master" / name, path)
        command = dict(ep=str(ep), plan=plan, order=order, rows=rows, targets=targets, jobs=args.jobs)
        command["plan"] = dict(plan, _silent=args.silent)
        env = dict(os.environ)
        if args.draw_python != sys.executable:
            env.pop("PYTHONPATH", None)
        subprocess.run(
            [args.draw_python, "-B", str(PIPE / "shotrender.py")],
            input=json.dumps(command),
            text=True,
            env=env,
            check=True,
        )
        new = seal(
            ep, plan, script, rows, out, None if args.silent else gains,
            lock, targets, [args.delete] if args.delete else [],
        )
        stats = compare(lock, new, oldrows, rows, todo, args.master_gain is not None)
        write(out / "timeline/revisions.json", new)
        write(out / "changes.json", stats)
        report(out, base, lock, new, oldrows, rows, todo, stats, args.points)
        print("与旧版相同", {k: len(v) for k, v in stats["identical"].items()}, flush=True)


        film = finish(out, plan, new, rows, args.jobs, args.silent)
        print(output.name, film.name, mapping["durationMs"], "ms")
        out.rename(output)


if __name__ == "__main__":
    try:
        run(parse())
    except (ValueError, FileNotFoundError) as exc:
        raise SystemExit(str(exc))

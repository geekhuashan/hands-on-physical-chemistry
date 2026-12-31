"""An offline edit decision list. IDs are permanent, positions and time are derived.

No audio libraries, Cairo or network are needed to inspect a cut. The public lock
contains only paths relative to a shot, hashes, gain and provenance, never media.
"""

import ast
from hashlib import sha256
import re
import wave

from contract import chapter_map
from gasclips import digest, fingerprint as fp, load, write

FPS, RATE = 30, 48000
SAMPLES = RATE // FPS
SOURCE = ("spoken", "picture", "numbers", "captions", "timing")
MEDIA = ("recording", "pcm", "segment", "gain")
VERSION = re.compile(r"v(\d+)\.(\d+)\.(\d+)(?:-[a-z0-9.-]+)?$")


def version(s):
    m = VERSION.fullmatch(s)
    if not m:
        raise ValueError("版号须形如 v2.1.0")
    return tuple(map(int, m.groups()))


def cut_order(tag):
    """Sort numbered silent cuts before the voiced release with the same base."""
    core = version(tag)
    suffix = tag.partition("-")[2]
    if suffix and not re.fullmatch(r"rc\.[1-9]\d*", suffix):
        raise ValueError("校读版须形如 v1.0.0-rc.1")
    return (*core, int(suffix[3:]) if suffix else float("inf"))


def uid(s):
    s = str(s)
    if not re.fullmatch(r"[1-9][0-9]{0,3}[a-z]{0,3}", s):
        raise ValueError(f"无效镜号 {s!r}")
    return s


def stem(i):
    return re.sub(r"^\d+", lambda m: m.group(0).zfill(2), uid(i))


def ids(plan, count):
    order = [uid(i) for i in plan.get("shotIds", range(1, count + 1))]
    if len(order) != count or len(set(order)) != count:
        raise ValueError("镜号重复或行数不符")
    return order


def maybe(path):
    return digest(path) if path.is_file() else None


def parts(spoken, cues):
    """Recover recording punctuation while leaving displayed line breaks intact."""
    result, cursor = [], 0
    for _, _, line in cues:
        if not spoken.startswith(line, cursor):
            raise ValueError("分句与旁白不一致")
        stop = cursor + len(line)
        if spoken[stop : stop + 1] in ("，", "。"):
            stop += 1
        result.append(spoken[cursor:stop])
        cursor = stop
    if cursor != len(spoken):
        raise ValueError("有口播未分句")
    return result


def load_sources(ep):
    plan = load(ep / "studio/production.json")
    lines = (ep / "studio/script.tsv").read_text(encoding="utf8").splitlines()
    script = [s.split("\t") for s in lines]
    if not script or any(len(s) != 3 or not all(s) for s in script):
        raise ValueError("逐镜稿每行需有时长、口播和画面")
    for field in ("shots", "holds"):
        if field in plan and len(plan[field]) != len(lines):
            raise ValueError(f"{field} 与镜数不同")
    return plan, script, ids(plan, len(script))


def chapters(plan, script, rows, ep):
    headings = plan.get("headings")
    if not headings and (ep / "timeline/chapters.json").exists():
        headings = [c["heading"] for c in load(ep / "timeline/chapters.json")["chapters"]]
    return chapter_map(plan, headings or [c[1] for c in plan["chapters"]], rows, script, FPS)


def source_tree(node):
    # Python 3.13 omits empty lists by default, which would invalidate older cuts.
    import sys
    return ast.dump(node, show_empty=True) if sys.version_info >= (3, 13) else ast.dump(node)


class DrawSources:
    """For a legacy monolith, lock each function in its dispatch table.

    Pre-table episodes can opt into shots/NN.py individually. Shared helpers
    are tracked separately, with their rendered version kept on each shot.
    """

    def __init__(self, ep):
        self.studio = ep / "studio"
        self.bodies = {}
        self.names = {}
        self.model = maybe(self.studio / "model.py")
        shared = {}
        instruments = []
        main = "cut.py" if ep.name.startswith("ep013-") else "art.py"
        path = self.studio / main
        if path.is_file():
            tree = ast.parse(path.read_text(encoding="utf8"))
            for node in tree.body:
                if isinstance(node, ast.ImportFrom) and node.module == "thermal":
                    instruments.append(maybe(ep.parent / "pipeline/thermal.py"))
                if isinstance(node, ast.Assign) and isinstance(node.value, (ast.List, ast.Tuple)):
                    if getattr(node.targets[0], "id", None) in ("FN", "SHOTS"):
                        self.names.update(
                            {
                                str(j): n.id
                                for j, n in enumerate(node.value.elts, 1)
                                if isinstance(n, ast.Name)
                            }
                        )
            for node in tree.body:
                key = getattr(node, "name", None)
                if key in self.names.values():
                    self.bodies[key] = fp(source_tree(node))
            shared[main] = fp(
                [source_tree(n) for n in tree.body if getattr(n, "name", None) not in self.bodies]
            )
        if main != "art.py":
            shared["art.py"] = maybe(self.studio / "art.py")
        common = ep.parent / "pipeline"
        self.shared = fp(
            [shared, maybe(ep.parent / "style.json")] + instruments
            + [
                maybe(common / x)
                for x in ("gasboard.py", "graphics.py", "settings.py", "shotrender.py", "lesson.py")
            ]
        )

    def source(self, i, script, row, shot=None, hold=None):
        path = self.studio / "shots" / stem(i)
        fn = self.names.get(i)
        return dict(
            spoken=fp(script[1]),
            picture=fp([fn, self.bodies.get(fn), script[2], shot, maybe(path.with_suffix(".py"))]),
            numbers=fp([self.model, maybe(path.with_suffix(".json"))]),
            captions=fp([c[2] for c in row["cues"]]),
            timing=fp([script[0], hold, row["frames"], [c[:2] for c in row["cues"]]]),
        )


def collect(ep, plan, script, rows):
    order = ids(plan, len(script))
    if len(rows) != len(order):
        raise ValueError("镜数与时间线不同，请通过插入或删除命令调整")
    drawing = DrawSources(ep)
    data = {}
    for k, i in enumerate(order):
        shot = plan["shots"][k] if "shots" in plan else None
        hold = plan["holds"][k] if "holds" in plan else None
        data[i] = drawing.source(i, script[k], rows[k], shot, hold)
    return drawing.shared, data


def pcm_blocks(renders, order, rows):
    with wave.open(str(renders / "master/voice.wav")) as stream:
        if stream.getparams()[:3] != (1, 2, RATE):
            raise ValueError("整轨应为单声道 48 kHz PCM16")
        for i, r in zip(order, rows, strict=True):
            count = r["frames"] * SAMPLES
            buf = stream.readframes(count)
            if len(buf) != count * 2:
                raise ValueError(f"镜 {i} 音频过短")
            yield i, buf
        if stream.readframes(1):
            raise ValueError("片尾有多余的采样")


def media_hash(renders, order, rows, gains):
    if gains is None:
        for i in order:
            yield i, dict(segment=digest(renders / "master" / (stem(i) + ".mp4")))
        return
    for i, pcm in pcm_blocks(renders, order, rows):
        yield (
            i,
            dict(
                recording=digest(renders / "voice" / (stem(i) + ".wav")),
                pcm=sha256(pcm).hexdigest(),
                segment=digest(renders / "master" / (stem(i) + ".mp4")),
                gain=gains[i],
            ),
        )


def seal(ep, plan, script, rows, renders, gains, old=None, redrawn=(), removed=()):
    shared, data = collect(ep, plan, script, rows)
    v = plan.get("version", "v1.0.0")
    version(v)
    result = {}
    retired = set((old or {}).get("retired", [])) | set(removed)
    for i, media in media_hash(renders, list(data), rows, gains):
        if i in retired:
            raise ValueError(f"镜 {i} 已停用")
        before = (old or {}).get("shots", {}).get(i, {})
        now = {**data[i], **media}
        now["shared"] = shared if i in redrawn or not before else before["shared"]
        now["from"] = {k: (before["from"][k] if k in before and now[k] == before[k] else v) for k in now}
        now["display"] = (
            [list(data).index(i) + 1, len(data)] if not before or i in redrawn else before["display"]
        )
        result[i] = now
    return dict(
        schema=1,
        **({"silent": True} if gains is None else {}),
        episode=plan["episode"],
        version=v,
        order=list(data),
        retired=sorted(retired),
        shots=result,
    )


def verify_media(renders, lock, rows):
    gains = None if lock.get("silent") else {i: r["gain"] for i, r in lock["shots"].items()}
    for i, m in media_hash(renders, lock["order"], rows, gains):
        for key, val in m.items():
            if lock["shots"][i][key] != val:
                raise ValueError(f"原镜 {i} 的 {key} 与记录不符，请取回 {lock['version']} 的原件")


def baseline(ep, renders):
    plan, script, order = load_sources(ep)
    rows = load(ep / "timeline/beats.json")
    chapters(plan, script, rows, ep)
    if load(renders / "master/timeline.json") != rows:
        raise ValueError("所选备份和时间线不同")
    mix = renders / "master/mix.json"
    datum = load(mix) if mix.exists() else {}
    gain = datum.get("gain_db")
    if gain is not None and digest(renders / "master/voice.wav") != datum["wav_sha256"]:
        raise ValueError("增益与源音轨不匹配")
    lock = seal(ep, plan, script, rows, renders, dict.fromkeys(order, gain))
    path = ep / "timeline/revisions.json"
    if path.exists() and load(path) != lock:
        raise ValueError("不可用重新建档来覆盖旧记录")
    write(path, lock)
    return lock


def check_sources(ep, lock, plan, script, rows, actions):
    if plan["episode"] != lock["episode"] or plan.get("version", "v1.0.0") != lock["version"]:
        raise ValueError("基线不符。用 --version 另存新版，勿直接改版号")
    shared, data = collect(ep, plan, script, rows)
    if list(data) != lock["order"]:
        raise ValueError("不得重排固定镜号，增删镜请用专用参数")
    allow = {
        "spoken": "voice",
        "captions": "caption",
        "timing": "length",
        "picture": "picture",
        "numbers": "picture",
    }
    changes = {}
    for k, (i, now) in enumerate(data.items()):
        old = lock["shots"][i]
        for key, val in now.items():
            if old[key] != val:
                changes.setdefault(i, []).append(key)
                mask = actions.get(i, set())
                if (
                    allow[key] not in mask
                    and not (key in ("captions", "timing") and "voice" in mask)
                    and not (key == "spoken" and "caption" in mask and old["captions"] != now["captions"])
                ):
                    raise ValueError(f"未授权的变化：镜 {i} {key}。请点名或撤回该改动")
        if rows[k]["id"] != k + 1:
            raise ValueError("请勿手工修改镜头序号")
    return changes, [i for i in data if lock["shots"][i]["shared"] != shared]


def reflow(rows):
    pos = 0
    for k, row in enumerate(rows, 1):
        row.update(id=k, start=pos / FPS)
        pos += row["frames"]
    return pos


def restructure(plan, script, rows, insert=None, remove=None):
    order = ids(plan, len(script))
    if insert:
        after, i, item = insert
        if i in order or after not in order:
            raise ValueError("插入位置不存在或镜号已占用")
        k = order.index(after) + 1
        script.insert(k, [str(item["seconds"]), item["spoken"], item["drawing"]])
        if "shots" in plan:
            plan["shots"].insert(k, item.get("shot", [item["title"], "", ""]))
        if "holds" in plan:
            plan["holds"].insert(k, item.get("hold", 0.55))
        rows.insert(k, {})
        order.insert(k, i)
        for ch in plan["chapters"]:
            if ch[0] > k:
                ch[0] += 1
    if remove:
        k = order.index(remove)
        if k + 1 in [c[0] for c in plan["chapters"]]:
            raise ValueError("删除章首镜前，请先移交该章起点")
        for group in [script, rows, order] + [plan[x] for x in ("holds", "shots") if x in plan]:
            group.pop(k)
        for ch in plan["chapters"]:
            if ch[0] > k + 1:
                ch[0] -= 1
    if insert or remove:
        plan["shotIds"] = order
    return order

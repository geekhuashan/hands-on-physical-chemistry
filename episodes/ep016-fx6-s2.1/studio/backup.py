"""Create and verify a local EP016 v2 archive. Private recordings must stay out of Git."""

from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import wave
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

import release

EP = release.EP
ROOT = EP.parents[1]
MASTER = release.MASTER
RENDERS = MASTER.parent
FILE = MASTER / "ep16-studio.zip"
INDEX = "SHA256SUMS"


def digest(data):
    return sha256(data).hexdigest()


def require(value, message):
    if not value:
        raise ValueError(message)


def chunks(rows, src):
    """Partition PCM at the next cue onset. Keep all leading and trailing pauses."""
    table = ["id\tfirst_sample\tend_sample\tcaption"]
    with wave.open(str(src)) as track:
        require(track.getparams()[:3] == (1, 2, 48000), "独立音轨应为 48 kHz 单声道 16 位 PCM")
        for row in rows:
            first = round(row["start"] * 48000)
            require(track.tell() == first, "镜头边界与音轨不符")
            ends = [first + round(c[0] * 48000) for c in row["cues"][1:]]
            ends.append(first + row["frames"] * 1600)
            for i, ((_, _, text), end) in enumerate(zip(row["cues"], ends, strict=True), 1):
                start = track.tell()
                key = f"{row['id']:02}-{i:02}"
                buf = BytesIO()
                require(start < end <= track.getnframes(), "分句超出轨道")
                with wave.open(buf, "wb") as part:
                    part.setparams((1, 2, 48000, 0, "NONE", "NONE"))
                    block = track.readframes(end - start)
                    require(len(block) == (end - start) * 2, "旁白末尾截断")
                    part.writeframes(block)
                table.append(f"{key}\t{start}\t{end}\t{text}")
                yield key + ".wav", buf.getvalue()
        require(track.tell() == track.getnframes(), "分句没有覆盖完整音轨")
    yield "index.tsv", ("\n".join(table) + "\n").encode()


def inputs(rows):
    # Enumerate only the files used to reconstruct this cut, never an entire working tree.
    yield ROOT / "episodes/style.json"
    for name in ("contract", "finish", "gasboard", "graphics", "qc", "settings", "timeline", "voice"):
        yield EP.parent / "pipeline" / (name + ".py")
    for name in (
        "art.py",
        "model.py",
        "script.tsv",
        "cut.py",
        "production.json",
        "overrides.json",
        "release.py",
        "test_studio.py",
        "check_overlay.py",
        "edit_voice.py",
        "proof.py",
        "verify.py",
        "backup.py",
        "practice.json",
    ):
        yield EP / "studio" / name
    yield EP.parent / "ep013-fx6-s1.9/studio/edit_voice.py"
    for name in ("beats-silent.json", "chapters-silent.json", "beats.json", "chapters.json"):
        yield EP / "timeline" / name
    yield EP / "README.md"
    for name in (
        "voice.wav",
        "mix.json",
        "lines.tsv",
        "timeline.json",
        "chapters.json",
        "ep16.srt",
        "ep16.vtt",
        "cover.png",
    ):
        yield MASTER / name
    yield RENDERS / "audio-sha256.txt"
    for row in rows:
        key = f"{row['id']:02}"
        yield RENDERS / "voice" / (key + ".wav")
        yield MASTER / (key + ".mp4")
    for name in (
        "selected.json",
        "selection.json",
        "splices.json",
        "manual.json",
        "levels.json",
        "cue-checks/inspection.json",
    ):
        path = RENDERS / "editing" / name
        if path.is_file():
            yield path
    selected = release.load(RENDERS / "editing/selected.json")
    chosen = {item["path"] for item in selected.values()}
    # Keep every original source and only the edits actually used in this version.
    for path in sorted((RENDERS / "recordings").glob("*.wav")):
        require(re.fullmatch(r"\d{2}-\d{2}-[0-9a-f]{12}-t\d{2}\.wav", path.name), "请检查原录次文件名")
        meta = path.with_suffix(".json")
        info = release.load(meta)
        if "edit" in info and str(path.relative_to(RENDERS)) not in chosen:
            continue
        require(
            info["episode"] == EP.name and info["file_sha256"] == digest(path.read_bytes()),
            "原录次不完整",
        )
        yield path
        yield meta


def archive(path, rows):
    hashes = {}
    with ZipFile(path, "w") as z:

        def put(key, data):
            require(key not in hashes, "重复文件")
            if key.endswith((".json", ".txt", ".tsv", ".md")):
                require(
                    not re.search(
                        rb'AIza[0-9A-Za-z_-]{32,}|"(?:api_key|voice_id|access_token)"\s*:', data, re.I
                    ),
                    "请核查私有配置",
                )
            hashes[key] = digest(data)
            item = ZipInfo(key)
            item.external_attr = 0o600 << 16
            z.writestr(item, data, compress_type=ZIP_DEFLATED, compresslevel=4)

        for source in inputs(rows):
            require(source.resolve() == source, "不接受链接")
            put(source.relative_to(ROOT).as_posix(), source.read_bytes())
        folder = (RENDERS / "phrases").relative_to(ROOT)
        for name, data in chunks(rows, MASTER / "voice.wav"):
            put((folder / name).as_posix(), data)
        expected = digest((MASTER / "ep16.mp4").read_bytes())
        put("master.sha256", (expected + "  ep16.mp4\n").encode())
        put(INDEX, "".join(f"{d}  {k}\n" for k, d in sorted(hashes.items())).encode())
    return hashes


def restore_test(path, hashes, rows):
    """Only execute bytes from this build, verified against its in-memory allowlist."""
    with TemporaryDirectory(dir=RENDERS) as tmp, ZipFile(path) as z:
        target = Path(tmp)
        require(sorted(z.namelist()) == sorted(hashes), "归档目录不符")
        for key, digest_value in hashes.items():
            dest = target / key
            require(dest.resolve().is_relative_to(target), "越界路径")
            data = z.read(key)
            require(digest(data) == digest_value, "归档校验未通过")
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_bytes(data)
        home = target / EP.relative_to(ROOT)
        dst = home / "renders/master"
        phrases = home / "renders/phrases"
        with wave.open(str(MASTER / "voice.wav")) as voice:
            cues = [(f"{r['id']:02}-{j:02}", c[2]) for r in rows for j, c in enumerate(r["cues"], 1)]
            index = (phrases / "index.tsv").read_text(encoding="utf8").splitlines()[1:]
            for line, (name, caption) in zip(index, cues, strict=True):
                key, start, end, text = line.split("\t")
                require(key == name and text == caption and int(start) == voice.tell(), "分句索引不符")
                with wave.open(str(phrases / (name + ".wav"))) as part:
                    count = int(end) - int(start)
                    require(
                        part.getnframes() == count and part.getparams()[:3] == voice.getparams()[:3],
                        "逐句音轨规格不符",
                    )
                    require(part.readframes(count) == voice.readframes(count), "逐句 PCM 不一致")
            require(voice.tell() == voice.getnframes(), "逐句音轨遗漏尾部")
        tests = [["studio/test_studio.py"]]
        if (home / "renders/editing/splices.json").is_file():
            tests.append(["studio/edit_voice.py"])
        for args in tests:
            subprocess.run([sys.executable, "-B", *args], cwd=home, check=True)
        selected = release.load(home / "renders/editing/selected.json")
        for row in rows:
            n = row["id"]
            selected_take = selected[str(n)]
            source = home / "renders" / selected_take["path"]
            isolated = home / "renders/voice" / f"{n:02}.wav"
            require(source.resolve().is_relative_to(home / "renders/recordings"), "请检查选录路径")
            require(
                digest(source.read_bytes()) == digest(isolated.read_bytes()) == selected_take["sha256"],
                "选定剪辑和入选分轨不一致",
            )
        for args in [
            ["../pipeline/voice.py"],
            ["studio/release.py", "accept"],
            ["studio/release.py", "mux"],
        ]:
            subprocess.run([sys.executable, "-B", *args], cwd=home, check=True)
        for name in (
            "voice.wav",
            "mix.json",
            "timeline.json",
            "chapters.json",
            "lines.tsv",
            "ep16.srt",
            "ep16.vtt",
            "ep16.mp4",
        ):
            require(
                digest((MASTER / name).read_bytes()) == digest((dst / name).read_bytes()),
                "重建后不一致 " + name + "，请核对录次与 README 中的音频依赖版本",
            )


def main():
    require(Path.cwd() == EP, "请从 ep016-fx6-s2.1 目录执行")
    rows = release.final_rows()
    scratch = FILE.with_suffix(".part")
    hashes = archive(scratch, rows)
    restore_test(scratch, hashes, rows)
    if FILE.exists():
        require(digest(scratch.read_bytes()) == digest(FILE.read_bytes()), "保留已有归档，请另存新版本")
        scratch.unlink()
    else:
        scratch.replace(FILE)
    print(f"已从空目录复原 {len(hashes)} 项，整片、音轨、字幕和 124 条分句均匹配")


if __name__ == "__main__":
    main()

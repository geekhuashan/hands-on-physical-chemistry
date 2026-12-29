"""Plan grouped Mandarin takes without making a request. Use --generate only with voice consent.

The only input to speech generation is column 2 of studio/script.tsv. No IDs or API responses
are written to logs or to recording metadata. Keep renders/ entirely private.
"""
import argparse
import hashlib
import json
import logging
import os
import re
import sys
import time
import wave
from pathlib import Path

from course_chapters import chapter, location

ROOT = Path(__file__).resolve().parents[1]
MODEL = "gemini-3.8-flash-tts"


def episode(n):
    return location(n, ROOT)


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read(ep):
    lines = (ep/"studio/script.tsv").read_text(encoding="utf8").splitlines()
    script = {}
    for j, line in enumerate(lines, 1):
        _, text, _ = line.split("\t")
        if not re.fullmatch(r'[\u3400-\u9fff，。？！、；：…“”‘’（）]+[。！？]',text):
            raise ValueError(f"请检查第 {j} 镜的口播文稿")
        script[j] = text
    return script


def group(script, indices, chapters, max_chars=305, *, batch_pickups=False):
    """Minimise awkward cuts. Prefer chapter boundaries and short related passages."""
    n = len(indices)
    if not n:
        return []
    dp = [(0, [])]
    for end in range(1,n+1):
        choices = []
        for start in range(end-1,-1,-1):
            batch = indices[start:end]
            if not batch_pickups and batch[-1]-batch[0]+1 != len(batch):
                break
            length = len("\n\n".join(script[j] for j in batch))
            if length>max_chars and len(batch)>1:
                break
            previous, groups = dp[start]
            cost = 1.25+(1-length/(max_chars*.84))**2*2
            if batch[-1]+1 not in chapters and end<n:
                cost += .15
            choices.append((cost+previous,groups+[batch]))
        dp.append(min(choices))
    result = dp[-1][1]
    assert sum(result,[])==indices
    return result


def spec(ep, group, text, take):
    hashes = {str(j):sha(text[j]) for j in group}
    spoken = "\n\n".join(text[j] for j in group)
    name = f"{group[0]:02}-{group[-1]:02}-{sha(spoken)[:12]}-t{take:02}"
    path = ep / "renders/recordings" / f"{name}.wav"
    meta = {"episode": ep.name, "model": MODEL, "take": take, "spoken_sha256":sha(spoken),
            "scripts": hashes}
    return spoken,path,meta


def validate(path):
    with wave.open(str(path)) as w:
        if w.getnchannels()!=1 or w.getsampwidth()!=2 or w.getframerate()<16000:
            raise ValueError("录音格式异常")
        duration = w.getnframes()/w.getframerate()
        if duration<.25 or len(w.readframes(w.getnframes()))!=w.getnframes()*2:
            raise ValueError("空录音或不完整的 WAV")
    return duration


def requests(n, shots=None, max_chars=305, take=1, *, batch_pickups=False):
    # Retake non-neighbouring lines together only on explicit request. Metadata always
    # carries the actual shot IDs in reading order. A range in a filename is not a list.
    if batch_pickups and (not shots or take<2):
        raise ValueError("合并补录时请明确指定镜号和新录次")
    ep = episode(n)
    plan = json.loads((ep/"studio/production.json").read_text(encoding="utf8"))
    if plan["episode"]!=ep.name or plan["slug"]!=chapter(n).slug(n):
        raise ValueError("请先核对目录和文章号")
    texts = read(ep)
    selected = sorted(shots or texts)
    if not selected or not set(selected).issubset(texts) or len(set(selected))!=len(selected):
        raise ValueError("请检查镜头编号")
    saved = set()
    if not shots:
        # Preserve individually recorded shots, including shots from an earlier session.
        for j in selected:
            path = ep / "renders/synthesized" / f"{j:02}.wav"
            if path.exists():
                if path.with_suffix(".txt").read_text().strip()!=sha(texts[j]):
                    # A different script cannot reuse this take. Never overwrite the old file.
                    continue
                validate(path)
                saved.add(j)
        # Reuse matching shots of an earlier batch only if the sample selections still exist.
        selection=ep/"renders/editing/selected.json"
        approved=json.loads(selection.read_text(encoding="utf8")) if selection.is_file() else {}
        for f in sorted((ep/"renders/recordings").glob("*.json")):
            meta = json.loads(f.read_text())
            if meta["episode"]!=ep.name or meta["model"]!=MODEL:
                raise ValueError(f"录音批次与本集不符 {f.name}")
            if not f.with_suffix(".wav").is_file():
                continue
            if hashlib.sha256(f.with_suffix(".wav").read_bytes()).hexdigest()!=meta["file_sha256"]:
                raise ValueError(f"原始录音发生变更 {f.name}")
            valid={shot for shot,check in meta["scripts"].items()
                   if int(shot) in texts and check==sha(texts[int(shot)])}
            source=str(f.with_suffix(".wav").relative_to(ep/"renders"))
            for shot in valid:
                if len(valid)==len(meta["scripts"]) or approved.get(shot,{}).get("path")==source:
                    saved.add(int(shot))
    todo = [j for j in selected if j not in saved]
    for batch in group(texts,todo,{p for p,_ in plan["chapters"]},max_chars,batch_pickups=batch_pickups):
        spoken,path,meta = spec(ep,batch,texts,take)
        if path.exists():
            old = json.loads(path.with_suffix(".json").read_text())
            if (not all(old.get(k)==v for k,v in meta.items())
                or hashlib.sha256(path.read_bytes()).hexdigest()!=old.get("file_sha256")):
                raise ValueError(f"原始录音批次有误 {path.name}")
            validate(path)
            continue
        yield n, batch, spoken, path, meta


def record(client, voice, synth, jobs):
    for n, batch, spoken, path, meta in jobs:
        if path.exists():
            continue
        path.parent.mkdir(exist_ok=True,parents=True)
        started = time.monotonic()
        print(f"EP{n:02} {batch[0]:02}–{batch[-1]:02}　{len(spoken)} 字符",flush=True)
        audio = synth(client, voice, spoken)
        tmp = path.with_suffix(".part")
        tmp.write_bytes(audio)
        duration = validate(tmp)
        meta["file_sha256"] = hashlib.sha256(audio).hexdigest()
        meta["duration"] = round(duration,6)
        path.with_suffix(".json").write_text(json.dumps(meta,indent=2)+"\n")
        tmp.replace(path)
        print(f"已保存 {duration:.2f} s　用时 {time.monotonic()-started:.2f} s",flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("episodes",type=int,nargs="+")
    p.add_argument("--shots",type=int,nargs="+",help="单集补录，原始录音保留")
    p.add_argument("--take",type=int,default=1)
    p.add_argument("--batch-pickups",action="store_true",help="仅合并明确指定的补录台词，按原镜号拆回，不改中间镜头")
    p.add_argument("--max-chars",type=int,default=305)
    p.add_argument("--limit",type=int,help="本次最多处理几批")
    p.add_argument("--generate",action="store_true",help="使用已获授权的项目和音色，可能计费")
    args = p.parse_args()
    if args.shots and len(args.episodes)!=1:
        p.error("补录只接受一集")
    if not 1<=args.take<100 or not 90<=args.max_chars<=700 or (args.limit is not None and args.limit<1):
        p.error("请核对批次参数")
    jobs = [work for n in dict.fromkeys(args.episodes)
            for work in requests(n, args.shots, args.max_chars,args.take,batch_pickups=args.batch_pickups)][:args.limit]
    print("本次",len(jobs),"批",sum(len(job[1]) for job in jobs),"镜",flush=True)
    if not args.generate:
        for n, batch, spoken, _, _ in jobs:
            print(f"EP{n:02} {batch[0]:02}–{batch[-1]:02}　{len(spoken)} 字符")
        print("只读规划，未联网。")
        return
    if not jobs:
        return
    key = os.environ["GEMINI_API_KEY"]
    if not (os.getenv("GEMINI_VOICE_NAME") or os.getenv("GEMINI_VOICE_ID")):
        raise ValueError("缺少音色配置")
    if not key:
        raise ValueError("缺少授权")
    logging.disable(logging.CRITICAL)
    os.chdir(episode(jobs[0][0]))
    sys.path.insert(0,str(ROOT/"episodes/pipeline"))
    from gemini_tts import resolve, synth
    from google import genai
    with genai.Client(api_key=key, http_options={"api_version":"v1beta","timeout":180000,
                                                "retry_options":{"attempts":1}}) as client:
        voice = resolve(client)
        if not voice:
            raise LookupError("没有匹配音色")
        record(client,voice,synth,jobs)


if __name__=="__main__":
    try:
        main()
    except Exception as e:
        # Never log response payloads, identifiers, URLs, API keys or client configuration.
        status = getattr(e,"status_code",None) or getattr(e,"code",None)
        timeout = getattr(getattr(e,"response",None),"headers",{}).get("retry-after","")
        print("已中止，保留已完成的录音",type(e).__name__,status if type(status)==int else "")
        if re.fullmatch(r"[0-9.]+",str(timeout)):
            print("服务提示等待秒数",timeout)
        sys.exit(1)

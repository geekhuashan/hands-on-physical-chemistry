"""Render only invalidated silent shots. Validate individual files before reusing them."""
from concurrent.futures import ProcessPoolExecutor, as_completed
import argparse
import json
from pathlib import Path
import os
import subprocess
import sys

from hashlib import sha256


def fingerprint(value):
    serialized=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"))
    return sha256(serialized.encode("utf8")).hexdigest()


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def digest(path):
    with path.open("rb") as f:
        h=sha256()
        while data:=f.read(2097152):
            h.update(data)
        return h.hexdigest()


def write(path,value):
    path.parent.mkdir(exist_ok=True,parents=True)
    tmp=path.with_suffix(".partial")
    tmp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+"\n",encoding="utf8")
    tmp.replace(path)


def shared_dir(ep):
    return ep if (ep/"pipeline").is_dir() else ep.parent


def identity(ep):
    shared=shared_dir(ep)
    tools=[ep/"studio/art.py",shared/"style.json"]
    if (ep/"studio/model.py").exists():tools.append(ep/"studio/model.py")
    tools.extend(shared/"pipeline"/s for s in ("graphics.py","gasboard.py","settings.py","timeline.py","gasclips.py"))
    fonts=set(load(shared/"style.json")["fonts"].values())
    binary=subprocess.check_output(["ffmpeg","-version"],text=True).splitlines()[0]
    fonts=sorted({subprocess.check_output(["fc-match","-f","%{file}",f"{f}:style={weight}"],text=True)
                  for f in fonts for weight in ("Regular","Bold")})
    return fingerprint([binary,sys.version,[digest(p) for p in tools],[digest(Path(p)) for p in fonts]])


def launch_encoder(args):
    # A 1920×1080 BGR0 frame is 8.3 MB. A larger pipe reduces handoffs on Linux.
    # It affects only the transport. Retain the same input format and x264 settings.
    if sys.platform.startswith("linux") and sys.version_info>=(3,10):
        try:
            return subprocess.Popen(args,stdin=subprocess.PIPE,pipesize=1024*1024)
        except OSError as exc:
            import errno
            if exc.errno not in (errno.EPERM,errno.EINVAL,errno.ENOMEM,errno.ENOSYS):
                raise
    return subprocess.Popen(args,stdin=subprocess.PIPE)


def encode(row,key,path):
    # A worker owns its Cairo context. No frames cross process-pool queues.
    import art
    from finish import probe,video_ok
    from settings import VIDEO,FPS

    temp=path.with_suffix(".part.mp4")
    args=["ffmpeg","-filter_threads","1","-loglevel","error","-nostdin","-y",
          "-f","rawvideo","-pix_fmt","bgr0","-s",f"{VIDEO['width']}x{VIDEO['height']}",
          "-r",str(FPS),"-i","-","-threads","3","-c:v","libx264",
          "-crf",str(VIDEO["crf"]),"-preset",VIDEO["preset"],"-pix_fmt","yuv420p",str(temp)]
    with launch_encoder(args) as proc:
        for k in range(row["frames"]):
            surface=art.frame(row,k/FPS)
            proc.stdin.write(surface.get_data())
        proc.stdin.close()
        if proc.wait():
            raise subprocess.CalledProcessError(proc.returncode,args)
    if not video_ok(probe(temp)["streams"][0],row["frames"]):
        raise ValueError(f"第 {row['id']} 镜帧数或格式异常")
    temp.replace(path)
    return str(row["id"]),dict(key=key,frames=row["frames"],sha256=digest(path))


def render(ep,jobs=1,only=None,plan_only=False):
    ep=ep.resolve()
    record=ep/"timeline/revisions.json"
    if record.is_file() and load(record).get("schema")==1:
        # Use per-shot locks and an immutable output even through the historic entry point.
        tool=ep.parents[1]/"tools/revise.py"
        command=[sys.executable,"-B",tool,ep.name[2:5],"--jobs",str(jobs)]
        if only:
            command+=["--picture-ids",*map(str,only)]
        if plan_only:
            command+=["--plan"]
        if not only and not plan_only:
            raise ValueError("本集已逐镜建档，请用 tools/revise.py 点名或显式 --all-pictures")
        subprocess.run(command,check=True)
        return
    os.chdir(ep)
    sys.path.insert(0,str(shared_dir(ep)/"pipeline"))
    sys.path.insert(0,str(ep/"studio"))
    from timeline import load as timeline
    master=ep/"renders/master"
    master.mkdir(exist_ok=True,parents=True)
    rows=timeline(ep/"timeline/beats.json")
    if (master/"timeline.json").exists() and rows!=load(master/"timeline.json"):
        raise ValueError("工作剪辑和核准时间线不同")
    plan=load(ep/"studio/production.json")
    source=identity(ep)
    base={k:v for k,v in plan.items() if k not in {"shots","cover","version","title","headings"}}
    cache=ep/"renders/editing/rendered.json"
    index=load(cache) if cache.exists() else {}
    if only is not None and not set(only)<=set(range(1,len(rows)+1)):
        raise ValueError("镜头编号有误")
    needed=[]
    force=set(only or [])
    for row in rows:
        j=row["id"]
        path=master/f"{j:02}.mp4"
        # Animation and captions use local seconds, so shifting a preceding shot does not
        # invalidate this one. Any changed code or visual assumptions invalidate all by default.
        key=fingerprint([source,base,len(rows),j,plan.get("shots", [None]*len(rows))[j-1],row["frames"],row["cues"]])
        ref=index.get(str(j),{})
        if j not in force and ref.get("key")==key and path.is_file() and digest(path)==ref["sha256"]:
            continue
        needed.append((j,row["frames"],key,path))
    print(plan["episode"],"需渲染",[a[0] for a in needed],"复用",len(rows)-len(needed),flush=True)
    if plan_only:
        return

    if needed:
        # Submit longer shots first to avoid leaving all cores waiting for the last long take.
        needed.sort(key=lambda task:task[1],reverse=True)
        with ProcessPoolExecutor(max_workers=min(jobs,len(needed))) as pool:
            active=[pool.submit(encode,rows[j-1],key,path) for j,_,key,path in needed]
            for future in as_completed(active):
                j,result=future.result()
                print("rendered",j,flush=True)
                index[j]=result
                write(cache,{k:index[k] for k in sorted(index,key=int)})
    subprocess.run([sys.executable,"-B","studio/cover.py"],cwd=ep,check=True)


def arguments(p):
    p.add_argument("--jobs",type=int,choices=(1,2,3,4),default=1)
    p.add_argument("--force",type=int,nargs="+",help="强制重画指定镜头，仍重画所有校验不通过的镜头")
    p.add_argument("--plan",action="store_true",help="仅列出须重画的范围")
    return p.parse_args()


if __name__=="__main__":
    args=arguments(argparse.ArgumentParser(description=__doc__))
    ep=Path.cwd()
    if not (ep/"studio/production.json").exists():
        raise SystemExit("请从本集目录运行")
    render(ep,args.jobs,args.force,args.plan)

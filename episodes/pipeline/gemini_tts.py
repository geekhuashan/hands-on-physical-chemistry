"""Explicit opt-in, offline by default. Never logs credentials or service responses."""

import argparse
import base64
import io
import os
import sys
import wave

from settings import COUNT, PRIVATE, read_script


def resolve(client):
    voice = os.getenv("GEMINI_VOICE_ID", "").strip()
    if voice:
        return voice
    name = os.getenv("GEMINI_VOICE_NAME", "").strip()
    if not name:
        raise ValueError
    token = None
    while True:
        args = {"type_": ["replicated"]}
        if token:
            args["page_token"] = token
        page = client.voices.list(**args)
        for v in page.voices or []:
            if v.display_name == name and v.id:
                return v.id
        token = getattr(page, "next_page_token", None)
        if not token:
            raise LookupError


def synth(client, voice, s):
    response = client.interactions.create(
        model="gemini-3.8-flash-tts",
        input=s,
        store=False,
        generation_config={"speech_config": [{"voice": voice}]},
        response_format={"type": "audio", "mime_type": "audio/wav"},
    )
    item = response.output_audio
    data = base64.b64decode(item.data) if isinstance(item.data, str) else item.data
    if data[:4] != b"RIFF":
        if item.mime_type not in ("audio/l16", "audio/pcm") or not item.sample_rate:
            raise ValueError
        buf = io.BytesIO()
        with wave.open(buf, "wb") as w:
            w.setparams((item.channels or 1, 2, item.sample_rate, 0, "NONE", "NONE"))
            w.writeframes(data)
        data = buf.getvalue()
    with wave.open(io.BytesIO(data), "rb") as w:
        if w.getnframes() < w.getframerate() * 0.25:
            raise ValueError
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--generate",
        action="store_true",
        help="Send narration text for billed synthesis",
    )
    selection = parser.add_mutually_exclusive_group()
    selection.add_argument("--only", type=int, help="One beat, such as 08")
    selection.add_argument(
        "--all", action="store_true", help="Generate all missing takes"
    )
    args = parser.parse_args()
    if args.only is not None and not 1 <= args.only <= COUNT:
        parser.error(f"镜头编号必须在 1 至 {COUNT} 之间")
    if args.generate and args.only is None and not args.all:
        parser.error("请用 --only 指定一个镜头，或用 --all 选择全片")
    key = os.getenv("GEMINI_API_KEY", "").strip()
    has_voice = any(
        os.getenv(k, "").strip() for k in ("GEMINI_VOICE_ID", "GEMINI_VOICE_NAME")
    )
    if not key or not has_voice:
        print(
            "需要 GEMINI_API_KEY 及获授权的 GEMINI_VOICE_NAME 或 GEMINI_VOICE_ID。未联网。"
        )
        return 2
    if not args.generate:
        print("已检测到本地配置。未联网，未确认服务权限。")
        return 0
    dest = PRIVATE / "synthesized"
    selected = range(1, COUNT + 1) if args.all else [args.only]
    script = read_script()
    jobs = [
        (i, dest / f"{i:02}.wav")
        for i in selected
        if not (dest / f"{i:02}.wav").exists()
    ]
    if not jobs:
        print("所选录音已存在，未联网。")
        return 0
    from google import genai

    client = genai.Client(api_key=key, http_options={"api_version": "v1beta"})
    voice = resolve(client)
    dest.mkdir(parents=True, exist_ok=True)
    for i, target in jobs:
        # Send only column two. Direction and shot descriptions must never be read aloud.
        data = synth(client, voice, script[i - 1][1])
        part = target.with_suffix(".part")
        part.write_bytes(data)
        part.replace(target)
        print(f"beat-{i:02} OK", flush=True)
    return 0


def cli():
    try:
        sys.exit(main())
    except Exception as error:  # noqa: BLE001 - never print SDK exceptions with request data
        print(
            "合成中止，保留已完成的音频。错误类别",
            type(error).__name__,
            file=sys.stderr,
        )
        sys.exit(1)


if __name__ == "__main__":
    cli()

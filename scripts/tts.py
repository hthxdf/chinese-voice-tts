#!/usr/bin/env python3
"""中文语音合成：微软 Edge 在线语音，免费、无需 API key。

用法见 SKILL.md。默认普通话女声晓晓 zh-CN-XiaoxiaoNeural。
"""
import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"


async def list_voices() -> None:
    import edge_tts

    voices = await edge_tts.list_voices()
    for v in voices:
        if v["Locale"].startswith("zh-"):
            print(f'{v["ShortName"]}\t{v["Gender"]}\t{v["Locale"]}')


async def synthesize(text: str, voice: str, rate: str, volume: str,
                     pitch: str, out: Path, timestamps: bool) -> dict:
    import edge_tts

    proxy = (os.environ.get("https_proxy") or os.environ.get("HTTPS_PROXY")
             or os.environ.get("all_proxy") or os.environ.get("ALL_PROXY"))
    connector = None
    ca_file = os.environ.get("SSL_CERT_FILE")
    if ca_file and Path(ca_file).exists():
        # 走代理的环境里，证书链由系统 CA 包验证。
        # edge_tts 内部写死了 certifi 的 SSL 上下文，这里换成系统 CA 包。
        import ssl

        import edge_tts.communicate as _comm

        _comm.SSL_CTX = ssl.create_default_context(cafile=ca_file)
    communicate = edge_tts.Communicate(
        text, voice, rate=rate, volume=volume, pitch=pitch, proxy=proxy,
        connector=connector, boundary="WordBoundary")
    words = []
    with open(out, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append({
                    "text": chunk["text"],
                    "offset_ms": chunk["offset"] // 10_000,
                    "duration_ms": chunk["duration"] // 10_000,
                })
    result = {"audio_file": str(out), "voice": voice, "chars": len(text)}
    if timestamps:
        ts_path = out.with_suffix(out.suffix + ".words.json")
        ts_path.write_text(
            json.dumps(words, ensure_ascii=False, indent=2), encoding="utf-8")
        result["timestamps_file"] = str(ts_path)
        result["words"] = len(words)
    return result


def main() -> int:
    p = argparse.ArgumentParser(description="中文语音合成（Edge TTS，免费）")
    p.add_argument("text", nargs="?", help="要合成的文本")
    p.add_argument("--file", help="从文本文件读取要合成的内容")
    p.add_argument("-o", "--output", default="narration.mp3", help="输出 MP3 路径")
    p.add_argument("--voice", default=DEFAULT_VOICE, help="音色 ID")
    p.add_argument("--rate", default="+0%", help="语速，如 -8%%、+20%%")
    p.add_argument("--volume", default="+0%", help="音量，如 +10%%")
    p.add_argument("--pitch", default="+0Hz", help="音调，如 -2Hz")
    p.add_argument("--timestamps", action="store_true",
                   help="同时输出逐词时间戳 JSON（对字幕用）")
    p.add_argument("--list-voices", action="store_true", help="列出中文音色")
    args = p.parse_args()

    if args.list_voices:
        asyncio.run(list_voices())
        return 0

    if args.file:
        text = Path(args.file).read_text(encoding="utf-8").strip()
    elif args.text:
        text = args.text.strip()
    else:
        p.error("请提供文本，或用 --file 指定文本文件")

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    result = asyncio.run(synthesize(
        text, args.voice, args.rate, args.volume, args.pitch,
        out, args.timestamps))
    print(json.dumps(result, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())

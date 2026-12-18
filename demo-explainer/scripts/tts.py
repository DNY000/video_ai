"""Generate Vietnamese (or English) voiceover MP3 + VTT subtitles via edge-tts."""
import argparse
import asyncio
import json
import os
import subprocess
import edge_tts


async def synth(text: str, voice: str, rate: str, pitch: str, out_mp3: str, out_vtt: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    submaker = edge_tts.SubMaker()
    with open(out_mp3, "wb") as f:
        async for chunk in communicate.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] in ("WordBoundary", "SentenceBoundary"):
                submaker.feed(chunk)
    with open(out_vtt, "w", encoding="utf-8") as vf:
        vf.write(submaker.get_srt())


def probe_duration(path: str) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", path],
        text=True,
    ).strip()
    return round(float(out), 3)


def main() -> None:
    ap = argparse.ArgumentParser(description="Vietnamese Edge-TTS generator for HyperFrames")
    ap.add_argument("text", help="Spoken script text")
    ap.add_argument("--voice", default="vi-VN-NamMinhNeural", help="e.g. vi-VN-NamMinhNeural or vi-VN-HoaiMyNeural")
    ap.add_argument("--rate", default="+0%", help="Speed adjustment, e.g. +5%% or -5%%")
    ap.add_argument("--pitch", default="+0Hz", help="Pitch adjustment, e.g. +2Hz")
    ap.add_argument("--out", default="assets/voice.mp3", help="Output MP3 path")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    out_vtt = os.path.splitext(args.out)[0] + ".vtt"
    asyncio.run(synth(args.text, args.voice, args.rate, args.pitch, args.out, out_vtt))
    dur = probe_duration(args.out)
    print(json.dumps({"audio": args.out, "subtitles": out_vtt, "duration": dur}, ensure_ascii=False))


if __name__ == "__main__":
    main()

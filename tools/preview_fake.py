r"""Dựng bản xem trước từ scenes.json với giọng im lặng (độ dài ước tính 4.5 tiếng/giây): preview_fake.py <slug> <thư-mục-xem-trước>."""
import json, pathlib, shutil, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
slug, out = sys.argv[1], ROOT / sys.argv[2]
d = json.loads((ROOT / slug / "scenes.json").read_text(encoding="utf-8"))
shutil.rmtree(out, ignore_errors=True)
(out / "assets" / "voice").mkdir(parents=True)
shutil.copy2(ROOT / slug / "scenes.json", out / "scenes.json")
rows, t = [], 0.4
for s in d["scenes"]:
    dur = round(max(3.0, len(s["narration"].split()) / 4.5), 2)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(dur), str(out / "assets" / "voice" / f"{s['id']}.wav")], check=True)
    rows.append({"id": s["id"], "clock": s["clock"], "voice": f"assets/voice/{s['id']}.wav", "start": t, "voice_duration": dur})
    t += dur + 0.45
(out / "timeline.json").write_text(json.dumps({"total": t, "scenes": rows}), encoding="utf-8")
print("ok", len(rows), "cảnh", round(t), "s")

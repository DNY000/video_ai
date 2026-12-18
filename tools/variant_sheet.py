"""Contact sheet of image variants: one row per scene, a/b side by side, scene id burned in.

    python tools/variant_sheet.py <project> <out.jpg> [s01 s02 ...]   # tuỳ chọn: chỉ các cảnh này
"""
import json
import pathlib
import subprocess
import sys

proj = pathlib.Path(__file__).resolve().parent.parent / sys.argv[1]
out = sys.argv[2]
scenes = [s["id"] for s in json.loads((proj / "scenes.json").read_text(encoding="utf-8"))["scenes"]]
if sys.argv[3:]:
    scenes = [s for s in scenes if s in sys.argv[3:]]
inputs, chains, cells, layout = [], [], [], []
W, H = 480, 270
for r, sid in enumerate(scenes):
    for c, v in enumerate("ab"):
        k = len(inputs) // 2
        inputs += ["-i", str(proj / "assets" / "images" / f"{sid}_{v}.png")]
        chains.append(f"[{k}]scale={W}:{H},drawtext=text='{sid}_{v}':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6[v{k}]")
        cells.append(f"[v{k}]")
        layout.append(f"{c * W}_{r * H}")
flt = ";".join(chains) + ";" + "".join(cells) + f"xstack=inputs={len(cells)}:layout={'|'.join(layout)}"
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", flt, "-frames:v", "1", out], check=True)
print(out)

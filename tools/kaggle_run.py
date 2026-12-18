r"""Run a project's generation notebook on Kaggle's free T4 and pull the results back.

    .venv\Scripts\python.exe tools\kaggle_run.py it-day                # voice + images
    .venv\Scripts\python.exe tools\kaggle_run.py it-day --stages voice
    .venv\Scripts\python.exe tools\kaggle_run.py it-day --ref my_voice.wav   # cloned voice
    .venv\Scripts\python.exe tools\kaggle_run.py it-day --fetch-only

Needs a one-time `kaggle auth login`. Results land in <project>/assets/{voice,images}
and <project>/timeline.json (scene durations measured with ffprobe).
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent
KAGGLE = str(ROOT / ".venv" / "Scripts" / "kaggle.exe")
TEMPLATE = ROOT / "tools" / "kaggle" / "it_day_assets.py"
GAP = 0.35  # seconds of silence between scenes


def kaggle(*args, capture=False):
    cmd = [KAGGLE, *args]
    print("$ kaggle", " ".join(args), flush=True)
    if capture:
        return subprocess.run(cmd, check=True, capture_output=True, text=True, encoding="utf-8").stdout
    subprocess.run(cmd, check=True)


def username():
    from kaggle.api.kaggle_api_extended import KaggleApi

    api = KaggleApi()
    api.authenticate()
    name = api.config_values.get("username")
    if not name:
        sys.exit("Kaggle login has no username: run  .venv\\Scripts\\kaggle.exe auth login")
    return name


def push_voice_ref(user, ref, build):
    ds = build / "voice-ref"
    shutil.rmtree(ds, ignore_errors=True)
    ds.mkdir(parents=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ref), "-ac", "1", "-ar", "24000", str(ds / "ref.wav")], check=True)
    slug = f"{user}/video-ai-voice-ref"
    (ds / "dataset-metadata.json").write_text(json.dumps({"title": "video-ai-voice-ref", "id": slug, "licenses": [{"name": "other"}]}), encoding="utf-8")
    exists = subprocess.run([KAGGLE, "datasets", "status", slug], capture_output=True, text=True).returncode == 0
    if exists:
        kaggle("datasets", "version", "-p", str(ds), "-m", "update reference voice", "--dir-mode", "skip")
    else:
        kaggle("datasets", "create", "-p", str(ds))  # private by default
    time.sleep(20)  # let Kaggle finish processing before the kernel mounts it
    return slug


def build_kernel(user, project_dir, project, stages, ref_slug, build):
    kdir = build / "kernel"
    shutil.rmtree(kdir, ignore_errors=True)
    kdir.mkdir(parents=True)
    src = TEMPLATE.read_text(encoding="utf-8")
    src = src.replace("__PROJECT_JSON__", json.dumps(project, ensure_ascii=False)).replace("__STAGES__", repr(stages))
    (kdir / "assets.py").write_text(src, encoding="utf-8")
    slug = f"{user}/{project_dir.name}-assets"
    meta = {
        "id": slug,
        "title": f"{project_dir.name}-assets",
        "code_file": "assets.py",
        "language": "python",
        "kernel_type": "script",
        "is_private": True,
        "enable_gpu": True,
        "enable_internet": True,
        "dataset_sources": [ref_slug] if ref_slug else [],
        "competition_sources": [],
        "kernel_sources": [],
    }
    (kdir / "kernel-metadata.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return slug, kdir


def wait(slug):
    t0 = time.time()
    while True:
        out = kaggle("kernels", "status", slug, capture=True).strip()
        print(f"  [{int(time.time() - t0)}s] {out}", flush=True)
        low = out.lower()
        if "complete" in low:
            return True
        if "error" in low or "cancel" in low:
            return False
        time.sleep(45)


def duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)], text=True)
    return round(float(out.strip()), 3)


def fetch(slug, project_dir, project):
    dl = project_dir / ".kaggle_out"
    shutil.rmtree(dl, ignore_errors=True)
    dl.mkdir()
    kaggle("kernels", "output", slug, "-p", str(dl))
    ingest(dl, project_dir, project)


def ingest(dl, project_dir, project):
    """Copy a downloaded run's out/ folder into the project and write timeline.json."""
    out = next((p for p in pathlib.Path(dl).rglob("status.json")), None)
    if out is None:
        sys.exit(f"No status.json in the run output ({dl}); read the run log.")
    base = out.parent
    status = json.loads(out.read_text(encoding="utf-8"))
    print(json.dumps(status.get("stages"), ensure_ascii=False, indent=2))

    assets = project_dir / "assets"
    for sub in ("voice", "images", "music"):
        if (base / sub).exists():
            shutil.copytree(base / sub, assets / sub, dirs_exist_ok=True)

    # Timeline: scene i starts where scene i-1's voice ended, plus a short gap.
    t, rows = 0.4, []
    for s in project["scenes"]:
        wav = assets / "voice" / f"{s['id']}.wav"
        d = duration(wav) if wav.exists() else None
        rows.append({"id": s["id"], "clock": s["clock"], "voice": f"assets/voice/{s['id']}.wav" if d else None,
                     "start": round(t, 3), "voice_duration": d})
        t += (d or 6.0) + GAP
    timeline = {"total": round(t + 1.2, 3), "scenes": rows, "image_model": status.get("image_model")}
    (project_dir / "timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"timeline.json written: {timeline['total']} s, {len(rows)} scenes")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", help="project folder under C:\\video_ai, e.g. it-day")
    ap.add_argument("--stages", default="voice,images,music")
    ap.add_argument("--ref", help="a 3-8 s clean recording of the voice to clone (wav/mp3/m4a)")
    ap.add_argument("--fetch-only", action="store_true")
    a = ap.parse_args()

    project_dir = ROOT / a.project
    project = json.loads((project_dir / "scenes.json").read_text(encoding="utf-8"))
    user = username()
    build = project_dir / ".kaggle_build"
    slug = f"{user}/{project_dir.name}-assets"

    if not a.fetch_only:
        ref_slug = push_voice_ref(user, pathlib.Path(a.ref), build) if a.ref else None
        slug, kdir = build_kernel(user, project_dir, project, a.stages.split(","), ref_slug, build)
        kaggle("kernels", "push", "-p", str(kdir), "--accelerator", "NvidiaTeslaT4")
        time.sleep(30)
        if not wait(slug):
            print("Kaggle run failed; fetching whatever it produced (see status.json and the log).")
    fetch(slug, project_dir, project)


if __name__ == "__main__":
    main()

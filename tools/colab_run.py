r"""Run a project's generation script on a free Colab T4 via the Google Colab CLI, then pull results back.

    .venv\Scripts\python.exe tools\colab_run.py monorepo                 # voice + images + music
    .venv\Scripts\python.exe tools\colab_run.py monorepo --stages voice

Same generation code and output layout as tools/kaggle_run.py, so the HyperFrames
builders read the result the same way. Needs a one-time sign-in (tools/colab_login.py).
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import zipfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from kaggle_run import ROOT, TEMPLATE, ingest  # noqa: E402

ENV = {k: v for k, v in os.environ.items() if k not in ("__PYVENV_LAUNCHER__", "PYTHONHOME", "PYTHONPATH", "VIRTUAL_ENV")}
ENV["PYTHONIOENCODING"] = "utf-8"
ENV["PYTHONUTF8"] = "1"  # the CLI reads the script with the locale codec otherwise


HF_TOKEN_FILE = ROOT / ".secrets" / "hf_token"


def colab(*args, check=True):
    shown = ["HF_TOKEN=***" if a.startswith("HF_TOKEN=") else a for a in args]
    print("$ colab", " ".join(shown), flush=True)
    return subprocess.run(["colab", *args], env=ENV, check=check).returncode


def build_script(project, stages, dest):
    src = TEMPLATE.read_text(encoding="utf-8")
    src = src.replace("__PROJECT_JSON__", json.dumps(project, ensure_ascii=True)).replace("__STAGES__", repr(stages))
    src = src.replace("/kaggle/working/out", "/content/out").replace("/kaggle/input", "/content/input")
    src += '\nimport shutil as _sh\n_sh.make_archive("/content/out", "zip", "/content/out")\nlog("zipped /content/out.zip")\n'
    # Keep the script pure ASCII: non-ASCII left only inside string literals, escaped.
    src = "".join(c if ord(c) < 128 else f"\\u{ord(c):04x}" for c in src)
    dest.write_text(src, encoding="ascii")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--stages", default="voice,images,music")
    ap.add_argument("--keep", action="store_true", help="leave the Colab runtime running afterwards")
    ap.add_argument("--timeout", type=int, default=0, help="giây; mặc định 900 + 90 mỗi cảnh")
    a = ap.parse_args()

    project_dir = ROOT / a.project
    project = json.loads((project_dir / "scenes.json").read_text(encoding="utf-8"))
    build = project_dir / ".colab_build"
    shutil.rmtree(build, ignore_errors=True)
    build.mkdir(parents=True)
    script = build / "assets_colab.py"
    build_script(project, a.stages.split(","), script)

    session = f"{a.project}-gen"
    colab("new", "-s", session, "--gpu", "T4")
    try:
        extra = ["--env", f"HF_TOKEN={HF_TOKEN_FILE.read_text().strip()}"] if HF_TOKEN_FILE.exists() else []
        colab("exec", "-s", session, "-f", str(script), "--timeout", str(a.timeout or 900 + 90 * len(project["scenes"])), *extra, check=False)
        zpath = build / "out.zip"
        colab("download", "-s", session, "/content/out.zip", str(zpath))
        dl = project_dir / ".colab_out"
        shutil.rmtree(dl, ignore_errors=True)
        with zipfile.ZipFile(zpath) as z:
            z.extractall(dl)
    finally:
        if not a.keep:
            colab("stop", "-s", session, check=False)
    ingest(dl, project_dir, project)


if __name__ == "__main__":
    main()

r"""Dựng HyperFrames cho BẤT KỲ project nào có scenes.json + timeline.json (không cần build_<slug>.py riêng).

    .venv\Scripts\python.exe tools\build.py <project> [--pick s03=b,s07=b]
    .venv\Scripts\python.exe tools\build.py --list-kinds

Overlay lấy từ tools/overlays_lib.py; nếu có <project>/overlays.py (dict OVERLAYS) thì gộp thêm / ghi đè.
"""
import argparse
import importlib.util
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_it_day import ROOT, build  # noqa: E402
from overlays_lib import OVERLAYS, SCHEMAS  # noqa: E402


def load_overlays(proj):
    merged = dict(OVERLAYS)
    custom = proj / "overlays.py"
    if custom.exists():
        spec = importlib.util.spec_from_file_location("project_overlays", custom)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        merged.update(mod.OVERLAYS)
    return merged


def ensure_scaffold(proj):
    """Project mới chưa có file cấu hình HyperFrames: sinh từ monorepo (đã chạy tốt), đổi tên theo slug."""
    src = ROOT / "monorepo"
    for name in ("hyperframes.json", "meta.json", "package.json"):
        dst = proj / name
        if not dst.exists() and (src / name).exists():
            dst.write_text((src / name).read_text(encoding="utf-8").replace("monorepo", proj.name), encoding="utf-8")
            print(f"đã tạo {dst.name}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project", nargs="?")
    ap.add_argument("--pick", default="", help="phương án ảnh mỗi cảnh, vd s03=b,s07=b")
    ap.add_argument("--list-kinds", action="store_true")
    a = ap.parse_args()
    if a.list_kinds:
        for k, (req, doc) in SCHEMAS.items():
            print(f"{k:13} bắt buộc: {', '.join(req):16} {doc}")
        return
    if not a.project:
        ap.error("cần tên project (hoặc --list-kinds)")
    proj = ROOT / a.project
    ensure_scaffold(proj)
    overlays = load_overlays(proj)
    import json
    kinds = {s["overlay"]["kind"] for s in json.loads((proj / "scenes.json").read_text(encoding="utf-8"))["scenes"]}
    missing = kinds - set(overlays)
    if missing:
        sys.exit(f"overlay chưa có: {sorted(missing)}. Có sẵn: {sorted(overlays)}. Thêm vào {proj / 'overlays.py'} hoặc đổi kind.")
    build(proj, overlays, dict(kv.split("=") for kv in a.pick.split(",") if kv))


if __name__ == "__main__":
    main()

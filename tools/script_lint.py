r"""Kiểm tra kịch bản (scenes.json) trước khi tốn GPU Colab để sinh giọng/ảnh/nhạc.

    .venv\Scripts\python.exe tools\script_lint.py monorepo
    .venv\Scripts\python.exe tools\script_lint.py my-topic --target 60 --max 90

Luật rút ra từ các repo nổi tiếng (xem tools/script/PLAYBOOK.md):
  - MoneyPrinterTurbo: không markdown, không "chào mừng", không nhãn "Giọng đọc:", vào thẳng vấn đề.
  - ShortGPT: hook ở câu đầu, giới hạn số từ cứng, chỉ chữ được đọc.
  - ViMax: mô tả hình phải "quay được" (vật cụ thể, không khái niệm trừu tượng), mỗi cảnh độc lập.
  - video-explainer: hook trong 3 giây, đi theo MỘT ví dụ xuyên suốt, 5–9 cảnh.
Hiệu chỉnh theo dữ liệu thật của dự án: VieNeu đọc ~4.5 tiếng (âm tiết)/giây.

Thoát mã 1 nếu có lỗi (ERROR); cảnh báo (WARN) không chặn.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from overlays_lib import SCHEMAS  # noqa: E402
SYL_PER_SEC = 4.5  # đo từ timeline.json của it-day / monorepo
GAP = 0.45  # khoảng nghỉ giữa các cảnh (it-day: 0.4 s đầu, ~0.4–0.5 s giữa các cảnh)
TAIL = 4.5  # đoạn kết sau lời đọc cuối (đo: ước tính thiếu 4–5 s so với timeline.total)

REQUIRED_TOP = ["title", "aspect", "voice", "image_style", "image_negative", "scenes"]
REQUIRED_SCENE = ["id", "narration", "image", "overlay"]
BAD_OPENERS = re.compile(r"^\s*(xin chào|chào mừng|chào các bạn|hôm nay chúng ta|trong video này|các bạn thân mến)", re.I)
LABELS = re.compile(r"^[\s*_#>\-]*(giọng đọc|người dẫn|narrator|voice ?over|lời đọc)\s*[:\-]", re.I)
MARKDOWN = re.compile(r"[*#`_]{1,}|^\s*[-•]\s", re.M)
EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿]")
TEXT_IN_IMAGE = re.compile(r"\b(text|sign|signage|poster|label|caption|logo|banner|headline|screen showing|screen displaying|readable|letters|words)\b", re.I)
ABSTRACT = re.compile(r"\b(concept of|idea of|feeling of|sense of|symbolizing|representing|metaphor)\b", re.I)


def known_kinds(slug):
    """Kiểu overlay dựng được: thư viện chung + <project>/overlays.py + build_<slug>.py kiểu cũ."""
    kinds = set(SCHEMAS)
    custom = ROOT / slug / "overlays.py"
    if custom.exists():
        kinds |= set(re.findall(r'["\'](\w+)["\']\s*:\s*\w+', custom.read_text(encoding="utf-8")))
    legacy = ROOT / "tools" / f"build_{slug.replace('-', '_')}.py"
    if legacy.exists():
        kinds |= set(re.findall(r'"(\w+)":\s*ov_', legacy.read_text(encoding="utf-8")))
    return kinds


def syllables(text):
    return len(re.findall(r"\w+", text, flags=re.UNICODE))


def doodle_check(tag, s, narration, err, warn):
    """Kiểm tra cảnh doodle: nhân vật/tư thế/nét mặt/nền/đạo cụ hợp lệ, `at` có trong lời đọc, phần tử theo đúng thứ tự lời đọc."""
    import doodle_lib as D
    o = s.get("overlay") or {}
    if o.get("bg") not in D.BGS:
        err(f"{tag} doodle: bg '{o.get('bg')}' không có. Có: {', '.join(D.BGS)}")
    faces = {"happy", "sad", "cry", "worried", "angry", "shock", "smirk", "tired", "blank", "drunk", "grin", "wink", "sleep"}
    actors, last_pos = [], -1.0
    for it in o.get("items", []):
        t = it.get("t")
        if t == "actor":
            actors.append(it)
            if it.get("who") not in D.LOOK:
                err(f"{tag} doodle: who '{it.get('who')}' không có. Có: {', '.join(D.LOOK)}")
            if it.get("pose", "stand") not in D.POSES:
                err(f"{tag} doodle: pose '{it.get('pose')}' không có. Có: {', '.join(D.POSES)}")
            if it.get("face", "blank") not in faces:
                err(f"{tag} doodle: face '{it.get('face')}' không có. Có: {', '.join(sorted(faces))}")
            h = it.get("hold")
            if h and not D.item(h):
                err(f"{tag} doodle: hold '{h}' không có trong đạo cụ")
        elif t == "prop" and not D.item(it.get("kind", "")):
            err(f"{tag} doodle: prop kind '{it.get('kind')}' không có")
        elif t not in ("say", "fx", "big", "list", "chat", "paper", "prop"):
            err(f"{tag} doodle: phần tử t='{t}' không hợp lệ")
        if t == "say" and not (0 <= it.get("by", 0) < len(actors)):
            err(f"{tag} doodle: say.by={it.get('by')} nhưng mới có {len(actors)} nhân vật (nhân vật phải khai báo trước câu thoại)")
        for ph in [it.get("at")] + list(it.get("at_lines") or []) + [(it.get("then") or {}).get("at")]:
            if ph and ph not in narration:
                warn(f"{tag} doodle: at '{ph}' không có trong lời đọc — sẽ bị trải đều")
        if t in ("say", "prop", "fx", "big", "list", "chat", "paper") and it.get("at") in narration and it.get("at"):
            pos = narration.index(it["at"])
            if pos + 0.01 < last_pos:
                warn(f"{tag} doodle: '{it['at']}' đứng trước phần tử trước đó trong lời đọc — liệt kê phần tử theo thứ tự lời đọc")
            last_pos = max(last_pos, pos)
        if t == "say" and len(it.get("text", "").split()) > 9:
            warn(f"{tag} doodle: câu thoại '{it['text'][:24]}…' dài — nên ≤ 9 từ")
    xs = sorted(a["x"] for a in actors)
    for u, v in zip(xs, xs[1:]):
        if v - u < 330:
            warn(f"{tag} doodle: hai nhân vật cách nhau {v - u}px — dễ đè lên nhau (nên ≥ 420, hoặc dùng s ≤ 1.0)")
    if len(actors) > 3:
        warn(f"{tag} doodle: {len(actors)} nhân vật — quá đông")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project")
    ap.add_argument("--target", type=float, default=60, help="độ dài mong muốn (giây)")
    ap.add_argument("--max", type=float, default=90, help="trần độ dài (giây)")
    a = ap.parse_args()

    path = ROOT / a.project / "scenes.json"
    if not path.exists():
        sys.exit(f"Không thấy {path}")
    d = json.loads(path.read_text(encoding="utf-8"))
    errors, warns = [], []
    err = errors.append
    warn = warns.append

    all_doodle = bool(d.get("scenes")) and all((s.get("overlay") or {}).get("kind") in ("doodle", "econ") for s in d["scenes"])
    for k in REQUIRED_TOP:
        if all_doodle and k in ("image_style", "image_negative"):
            continue
        if k not in d:
            err(f"thiếu khoá '{k}' ở cấp trên cùng")
    scenes = d.get("scenes") or []
    if not scenes:
        err("scenes rỗng — chưa có cảnh nào")
    lo, hi = max(5, round(a.target / 12)), max(10, round(a.target / 6.5))
    if scenes and not (lo <= len(scenes) <= hi):
        warn(f"{len(scenes)} cảnh; với mục tiêu {a.target:.0f}s khuyến nghị {lo}–{hi} cảnh")
    if "music_prompt" not in d:
        warn("thiếu music_prompt (sẽ dùng nhạc mặc định)")
    if "image_negative" in d and "text" not in d["image_negative"]:
        warn("image_negative nên chặn 'text, letters, watermark' — SDXL hay vẽ chữ sai")

    kinds_ok = known_kinds(a.project)
    ids, total = set(), TAIL
    kinds, openers, images = [], [], []
    for i, s in enumerate(scenes):
        sid = s.get("id", f"#{i + 1}")
        tag = f"[{sid}]"
        is_doodle = (s.get("overlay") or {}).get("kind") in ("doodle", "econ")  # kiểu tự vẽ: không cần ảnh AI
        for k in REQUIRED_SCENE:
            if k == "image" and is_doodle:
                continue
            if k not in s:
                err(f"{tag} thiếu '{k}'")
        if not re.fullmatch(r"[a-z][a-z0-9_]*", str(sid)):
            err(f"{tag} id phải gồm a-z, 0-9, gạch dưới và bắt đầu bằng chữ (dùng làm id CSS/GSAP)")
        if sid in ids:
            err(f"{tag} trùng id")
        ids.add(sid)

        n = s.get("narration", "")
        syl = syllables(n)
        sec = syl / SYL_PER_SEC
        total += sec + GAP
        if syl > 36:
            warn(f"{tag} lời đọc {syl} tiếng (~{sec:.1f}s) — dài, tách cảnh hoặc cắt (đã làm được tối đa 32)")
        if syl < 10:
            warn(f"{tag} lời đọc chỉ {syl} tiếng — quá ngắn cho 1 cảnh")
        if MARKDOWN.search(n):
            err(f"{tag} lời đọc có ký tự markdown (* # ` _ gạch đầu dòng)")
        if LABELS.search(n):
            err(f"{tag} lời đọc có nhãn kiểu 'Giọng đọc:'")
        if EMOJI.search(n):
            warn(f"{tag} lời đọc có emoji — TTS sẽ đọc sai hoặc bỏ qua")
        if re.search(r"\d", n):
            warn(f"{tag} lời đọc có chữ số — viết bằng chữ ('bảy giờ bốn lăm') để TTS đọc đúng")
        if re.search(r"\b[A-Z]{2,}\b", n):
            warn(f"{tag} lời đọc có từ viết hoa/viết tắt ({re.search(r'\b[A-Z]{2,}\b', n).group(0)}) — kiểm tra TTS đọc đúng chưa")
        if n and n.strip()[-1] not in ".?!…":
            warn(f"{tag} lời đọc không kết thúc bằng dấu câu")
        if i == 0:
            if BAD_OPENERS.search(n):
                err(f"{tag} mở đầu kiểu chào hỏi — vào thẳng hook")
            if "?" not in n and not re.search(r"\d|bảy|tám|chín|mười|không", n.lower()):
                warn(f"{tag} hook chưa có câu hỏi/con số/khoảnh khắc cụ thể ở 3 giây đầu")
            if syl > 28:
                warn(f"{tag} cảnh mở đầu {syl} tiếng — hook nên dưới ~6 giây")
        openers.append(" ".join(n.lower().split()[:2]))

        img = s.get("image", "")
        iw = len(img.split())
        if not is_doodle:
            images.append(img)
        if is_doodle:
            if (s.get("overlay") or {}).get("kind") == "econ":
                import econ_lib
                econ_lib.check(tag, s, n, err, warn)
            else:
                doodle_check(tag, s, n, err, warn)
        elif iw < 8:
            warn(f"{tag} prompt ảnh quá ngắn ({iw} từ) — cần chủ thể + bối cảnh + ánh sáng")
        if not is_doodle and iw > 70:
            warn(f"{tag} prompt ảnh {iw} từ — SDXL cắt ở ~75 token, phần cuối bị bỏ")
        if not is_doodle and re.search(r"[À-ỹ]", img):
            err(f"{tag} prompt ảnh phải bằng tiếng Anh")
        if not is_doodle and TEXT_IN_IMAGE.search(img):
            warn(f"{tag} prompt ảnh nhắc tới chữ/biển/logo — chữ do HTML overlay vẽ, ảnh AI không được chứa chữ")
        if not is_doodle and ABSTRACT.search(img):
            warn(f"{tag} prompt ảnh dùng khái niệm trừu tượng — hãy tả vật/hành động quay được")

        o = s.get("overlay") or {}
        kinds.append(o.get("kind"))
        k = o.get("kind")
        if not k:
            err(f"{tag} overlay thiếu 'kind'")
        elif k not in kinds_ok:
            err(f"{tag} overlay kind '{k}' chưa có hàm dựng. Có sẵn: {', '.join(sorted(SCHEMAS))} (hoặc thêm vào {a.project}/overlays.py)")
        elif k in SCHEMAS:
            for f in SCHEMAS[k][0]:
                if f not in o:
                    err(f"{tag} overlay '{k}' thiếu trường '{f}'")
        for ph in o.get("at") or []:
            if ph and ph not in n:
                warn(f"{tag} overlay.at '{ph}' không có trong lời đọc — thời điểm sẽ bị trải đều thay vì khớp giọng")

    cap = max(2, round(len(scenes) / 5))
    for k in set(kinds):
        if k and kinds.count(k) > cap and k not in ("claim", "none", "doodle", "econ"):
            warn(f"overlay '{k}' dùng {kinds.count(k)} lần (>{cap}) — đa dạng hoá để khỏi giống slide")
    if kinds and kinds.count("none") > len(kinds) * 0.4:
        warn(f"{kinds.count('none')}/{len(kinds)} cảnh không có overlay — quá nhiều cảnh chỉ có ảnh")
    for k in set(openers):
        if k and openers.count(k) >= 3:
            warn(f"{openers.count(k)} cảnh cùng mở bằng '{k} …' — đổi nhịp câu")
    if len(set(images)) != len(images):
        err("có prompt ảnh trùng nhau giữa các cảnh")
    if scenes:
        last = scenes[-1].get("overlay", {})
        if last.get("kind") not in ("claim", "outro", "cta") and not (last.get("kind") in ("doodle", "econ") and any(i.get("t") == "big" for i in last.get("items", []))):
            warn("cảnh cuối không phải overlay câu kết (claim/outro/cta) — video nên khép bằng 1 câu trả lời cho hook")

    print(f"{a.project}: {len(scenes)} cảnh, ~{total:.0f}s (mục tiêu {a.target:.0f}s, trần {a.max:.0f}s)")
    if total > a.max:
        err(f"ước tính {total:.0f}s vượt trần {a.max:.0f}s — cắt bớt lời")
    elif abs(total - a.target) > 0.25 * a.target:
        warn(f"ước tính {total:.0f}s lệch hơn 25% so với mục tiêu {a.target:.0f}s")

    for w in warns:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"→ {len(errors)} lỗi, {len(warns)} cảnh báo")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()

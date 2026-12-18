r"""Tạo khung project video mới từ một chủ đề: thư mục, BRIEF.md (nghiên cứu + 3 hướng kịch bản) và scenes.json rỗng.

    .venv\Scripts\python.exe tools\new_script.py ai-agent "AI agent là gì và nó khác chatbot ở đâu"
    .venv\Scripts\python.exe tools\new_script.py ai-agent "..." --style clay      # clay | photo | flat

Sau đó dùng skill /viet-kich-ban (hoặc làm theo tools/script/PLAYBOOK.md) để điền BRIEF.md và scenes.json,
rồi chạy tools/script_lint.py <slug> trước khi sinh asset trên Colab.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

STYLES = {  # lấy từ hai video đã chạy tốt
    "clay": (
        "isometric 3D illustration, soft clay render, clean minimal composition, deep navy background, "
        "teal and warm amber accents, soft studio lighting, high detail",
        "text, letters, words, watermark, logo, caption, signature, people faces, photo, realistic photo, cluttered, lowres, blurry, oversaturated",
    ),
    "photo": (
        "cinematic still photo, natural light, 35mm lens, shallow depth of field, muted teal and warm amber color grade, realistic, high detail",
        "text, letters, words, watermark, logo, caption, readable screen text, deformed hands, extra fingers, distorted face, cartoon, lowres, blurry, oversaturated",
    ),
    "2d": (
        "masterpiece, high score, great score, absurdres, 2d illustration, flat color, clean lineart, cel shading, "
        "cozy interior, warm amber and deep teal color palette, soft lighting",
        "text, letters, words, watermark, signature, logo, photo, realistic, 3d, lowres, bad anatomy, bad hands, extra digits, "
        "worst quality, low quality, blurry, cropped",
    ),
    "flat": (
        "flat vector illustration, bold simple shapes, limited palette of teal navy and amber, clean background, high contrast",
        "text, letters, words, watermark, logo, caption, photo, realistic, gradients, cluttered, lowres, blurry",
    ),
}

BRIEF = """# Brief: {topic}

> Điền theo thứ tự. Không viết scenes.json trước khi xong mục 1–3.

## 1. Người xem & mục tiêu
- Người xem là ai, đã biết gì:
- Sau video họ nhớ/làm được gì (MỘT câu):
- Độ dài: ~60 giây · 16:9 · tiếng Việt

## 2. Nghiên cứu & kiểm chứng (mỗi ý có nguồn)
| # | Ý / con số / khẳng định | Nguồn (URL) | Đã kiểm chứng |
|---|---|---|---|
| 1 | | | ☐ |

Quy tắc: số liệu lấy từ nguồn gốc; ví dụ minh hoạ hư cấu phải ghi rõ "hư cấu" trong REVIEW.md.

## 3. Ba hướng kịch bản (chọn 1)
Mỗi hướng: **Device** (cơ chế kể) · **Người xem thấy** · **2 giây đầu (hook)** · **Beats** · **Look** · **Sound**.
Chuẩn: một ví dụ cụ thể đi xuyên suốt từ hook tới câu kết; hook trả lời được ở cảnh cuối.

### A.
### B.
### C.

**Chọn: ** — vì:

## 4. Câu hỏi hook & câu kết
- Hook (đọc được khi tắt tiếng):
- Câu kết (trả lời hook, ≤ 12 tiếng):
"""

SCRIPT = """# Kịch bản: {topic}

Dữ liệu máy đọc nằm ở `scenes.json`. Bảng dưới để người duyệt.

| # | Mốc | Lời đọc | Hình (prompt EN tóm tắt) | Chữ / UI dựng bằng HTML |
|---|---|---|---|---|
"""


# Tuỳ chọn engine ảnh theo style (đọc bởi template sinh asset). 2d = Animagine XL 4.0 (tranh 2D kiểu anime, OpenRAIL++).
STYLE_EXTRA = {
    "2d": {"image_model": "cagliostrolab/animagine-xl-4.0", "image_scheduler": "euler_a", "image_steps": 28, "image_guidance": 5.0},
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("slug")
    ap.add_argument("topic")
    ap.add_argument("--style", choices=list(STYLES), default="clay")
    ap.add_argument("--voice", default="Thiện Minh", help="preset VieNeu")
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", a.slug):
        sys.exit("slug chỉ gồm a-z, 0-9 và dấu gạch ngang")
    proj = ROOT / a.slug
    if proj.exists() and not a.force:
        sys.exit(f"{proj} đã tồn tại (dùng --force để ghi đè BRIEF/SCRIPT; scenes.json có nội dung sẽ KHÔNG bị ghi đè)")
    proj.mkdir(exist_ok=True)

    style, neg = STYLES[a.style]
    skeleton = {
        "title": a.topic,
        "aspect": "16:9",
        "badge_label": a.topic[:24],
        "voice": {"engine": "vieneu", "preset": a.voice, "ref_audio": None},
        "voice_samples": [],
        "image_style": style,
        "image_negative": neg,
        "image_seeds": [7, 19],
        "music_prompt": "minimal electronic explainer bed, soft plucks, light pulse, 100 bpm, calm and curious, no vocals",
        "scenes": [],
        **STYLE_EXTRA.get(a.style, {}),
    }
    sj = proj / "scenes.json"
    if sj.exists() and json.loads(sj.read_text(encoding="utf-8")).get("scenes"):
        print(f"giữ nguyên {sj} (đã có cảnh)")
    else:
        sj.write_text(json.dumps(skeleton, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (proj / "BRIEF.md").write_text(BRIEF.format(topic=a.topic), encoding="utf-8")
    (proj / "SCRIPT.md").write_text(SCRIPT.format(topic=a.topic), encoding="utf-8")
    print(f"Đã tạo {proj}\n  BRIEF.md  SCRIPT.md  scenes.json\nBước tiếp: /viet-kich-ban {a.slug}  rồi  tools\\script_lint.py {a.slug}")


if __name__ == "__main__":
    main()

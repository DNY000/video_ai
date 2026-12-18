---
name: viet-kich-ban
description: Viết kịch bản video giải thích tiếng Việt từ một chủ đề cho dự án C:\video_ai. Dùng khi người dùng đưa chủ đề/ý tưởng video mới, hoặc nói "viết kịch bản", "lên kịch bản", "làm video về …". Tạo BRIEF.md, 3 hướng kịch bản, SCRIPT.md và scenes.json rồi chạy script_lint.
---

Làm theo `C:\video_ai\tools\script\PLAYBOOK.md` (đọc nó trước, có mẫu prompt P1–P3). Trả lời người dùng bằng tiếng Việt.

Đầu vào: `/viet-kich-ban <slug> "<chủ đề>"` — nếu thiếu slug, tự đặt (a-z, 0-9, gạch ngang). Người dùng đã cho toàn quyền chạy video tới MP4 hoàn chỉnh nên đừng dừng hỏi ở các bước trung gian; chỉ dừng nếu chủ đề quá mơ hồ để chọn người xem.

## Các bước

1. **Khung**: `.venv\Scripts\python.exe tools\new_script.py <slug> "<chủ đề>" [--style clay|photo|flat]`. Chọn `clay` cho chủ đề kỹ thuật/khái niệm (không cần nhân vật nhất quán), `photo` cho chủ đề đời sống.
2. **Brief + nghiên cứu**: điền `<slug>\BRIEF.md` mục 1–2. Dùng WebSearch/WebFetch lấy nguồn gốc cho mọi số liệu. Không bịa; ví dụ hư cấu thì ghi "hư cấu".
3. **3 hướng kịch bản**: điền mục 3, tự chọn hướng tốt nhất (nêu lý do). Chuẩn: một ví dụ xuyên suốt, hook đọc được khi tắt tiếng, câu kết trả lời hook.
4. **Viết `scenes.json`** (P1 rồi P2): 8–9 cảnh, mỗi cảnh 15–32 tiếng, tổng ~190–230 tiếng cho ~60 s. Schema như `monorepo\scenes.json`: `id` (dạng `s01`), `clock`, `narration`, `image` (EN), `overlay{kind,…}`. **Chọn `overlay.kind` trong thư viện có sẵn** — chạy `.venv\Scripts\python.exe -X utf8 tools\build.py --list-kinds` để xem kiểu và trường (claim, bullets, stat, compare, steps, quote, terminal, chat, notification, bars). Thêm `"at": ["cụm trong lời đọc", ...]` để phần tử hiện đúng lúc giọng nói tới cụm đó. Đa dạng kind giữa các cảnh, cảnh cuối là `claim`. Điền thêm bảng `SCRIPT.md`.
5. **Lint**: `.venv\Scripts\python.exe -X utf8 tools\script_lint.py <slug>`. Sửa mọi ERROR và các WARN có lý, chạy lại tới khi 0 lỗi.
6. **Tự kiểm (P3)** rồi báo cáo: hướng đã chọn, thời lượng ước tính, các WARN còn lại và vì sao chấp nhận.

## Sau kịch bản

`tools\colab_run.py <slug>` → `tools\build.py <slug> [--pick s03=b]` (bộ dựng chung, không cần `build_<slug>.py`) → `hyperframes check` / `snapshot` → `render --low-memory-mode`. Cần kiểu overlay mà thư viện chưa có: viết hàm trong `<slug>\overlays.py` (dict `OVERLAYS`), mẫu ở `tools\overlays_lib.py`.

## Giới hạn hiện tại (nói thật với người dùng)

- Chưa có giọng nhân bản; dùng preset VieNeu. Nhạc MusicGen = phi thương mại.
- Sau kịch bản: `tools\colab_run.py <slug>` → build → `hyperframes check` → render (xem memory video-ai-pipeline).

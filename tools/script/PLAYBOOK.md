# Sổ tay viết kịch bản: từ chủ đề tới `scenes.json`

Tổng hợp từ các repo GitHub lớn, đã đọc prompt thật (không chỉ README) rồi đối chiếu với dữ liệu của 2 video đã render trong dự án.

## Các repo đã nghiên cứu & lấy gì

| Repo | Sao (GitHub API, 2026-12-11) | Giấy phép | Lấy gì |
|---|---|---|---|
| [FujiwaraChoki/MoneyPrinter](https://github.com/FujiwaraChoki/MoneyPrinter) | ~14,3k | MIT | Mô hình gốc: chủ đề → kịch bản → từ khoá → ghép |
| [harry0703/MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | rất cao (báo cáo 100k+; API không trả số khi tôi gọi) | MIT | **Ràng buộc đầu ra của kịch bản**: vào thẳng vấn đề, không markdown/tiêu đề, không nhãn "voiceover", cùng ngôn ngữ với chủ đề, trả về văn bản thuần. Bước 2 tách riêng: kịch bản → từ khoá cảnh dạng JSON, có retry + ép kiểu |
| [RayVentura/ShortGPT](https://github.com/RayVentura/ShortGPT) | ~8,3k | MIT | **Hook ở câu đầu + giới hạn cứng** (≤140–200 từ), mẫu few-shot, mỗi mốc hình = vật/người cụ thể, "không danh từ trừu tượng", chia đều theo thời gian. Lưu ý: repo ít cập nhật từ 2025-02 |
| [HKUDS/ViMax](https://github.com/HKUDS/ViMax) | ~13,4k | MIT | **Chuỗi tác nhân**: Screenwriter (ý tưởng → câu chuyện → kịch bản từng cảnh) → Storyboard artist (cảnh → shot) → tách *khung đầu / khung cuối / chuyển động*; luật "Show, don't tell", "mô tả phải quay được", mỗi shot mô tả độc lập |
| [petergyang/video-explainer](https://github.com/petergyang/video-explainer) (đã có trong `C:\video_ai\video-explainer`) | — | MIT | Kiểm chứng sự thật trước, 60–75 s, 5–8 cảnh, hook 3 giây, **một ví dụ đi xuyên suốt**, câu kết trả lời câu hỏi mở đầu |

Không dùng thẳng các repo trên vì: MoneyPrinterTurbo/ShortGPT ghép video stock bằng tiếng Anh/Trung, không có UI dựng bằng HTML như HyperFrames; ViMax cần API model video trả phí. Ta lấy **cách nghĩ và prompt**, giữ pipeline Colab + HyperFrames.

## Quy trình 6 bước (áp dụng trong skill `/viet-kich-ban`)

1. **Brief** (ViMax "Idea + Requirement"): người xem, một câu muốn họ nhớ, độ dài.
2. **Nghiên cứu & kiểm chứng** (video-explainer): ý/số liệu có nguồn gốc. Không bịa số.
3. **Ba hướng kịch bản → chọn một** (đã dùng ở `it-day/STORYLINES.md`): device, hook 2 giây, beats, look, sound.
4. **Viết lời đọc** (MoneyPrinterTurbo + ShortGPT): hook trước, rồi từng cảnh 15–30 tiếng.
5. **Storyboard từng cảnh** (ViMax): prompt ảnh tiếng Anh tả vật/hành động quay được; chữ/UI nằm ở `overlay`, không nằm trong ảnh.
6. **Lint** (`tools/script_lint.py`) → sửa → mới sinh asset.

## Số đo thật (hiệu chỉnh từ timeline.json)

- VieNeu đọc **~4,5 tiếng/giây** (mỗi từ cách nhau bằng dấu cách = 1 tiếng). Quy tắc tiếng Anh "2,5 từ/giây" KHÔNG dùng được.
- 1 cảnh = **15–32 tiếng** (3,5–7 s). Tổng ~60 s = 8–9 cảnh ≈ 190–230 tiếng.
- Thêm ~0,45 s nghỉ giữa các cảnh và ~4,5 s đoạn kết.
- Viết **số bằng chữ** ("bảy giờ bốn lăm"); chữ viết tắt (AI, API, CI) cần nghe thử.

## Mẫu prompt (dùng trực tiếp, đã Việt hoá từ các repo trên)

### P1. Lời đọc — chạy toàn bộ video một lần
```
Vai trò: biên kịch video giải thích tiếng Việt cho người xem Việt, giọng gần gũi, không sáo rỗng.
Chủ đề: {chủ đề}. Người xem: {…}. Họ cần nhớ: {một câu}.
Hướng đã chọn: {device + beats}.
Viết {N} cảnh, mỗi cảnh 15–32 tiếng, tổng ≤ {M} tiếng.
Ràng buộc:
1. Cảnh 1 là hook trong ~6 giây: một câu hỏi, một con số hoặc một khoảnh khắc cụ thể. Không chào hỏi, không "trong video này".
2. Đi theo MỘT ví dụ cụ thể xuyên suốt; cảnh cuối trả lời hook, ≤ 12 tiếng.
3. Chỉ văn bản được đọc: không markdown, không tiêu đề, không nhãn "Giọng đọc:", không nhắc tới prompt/số cảnh/hình ảnh.
4. Số viết bằng chữ; không emoji; câu ngắn, mỗi cảnh kết bằng dấu câu.
5. Mỗi cảnh một ý duy nhất; đổi nhịp câu (không ≥3 cảnh mở cùng một cụm).
6. Chỉ dùng sự kiện/số liệu có trong bảng nghiên cứu.
Trả về JSON: [{"id":"s01","narration":"..."}, ...]
```

### P2. Storyboard từng cảnh (sau khi lời đọc đã chốt)
```
Với mỗi cảnh, cho: lời đọc + hướng look.
Viết `image` (tiếng Anh, 15–50 từ): chủ thể cụ thể + bối cảnh + ánh sáng + góc máy.
- Chỉ tả thứ nhìn thấy được, quay được; không khái niệm trừu tượng ("success", "innovation").
- TUYỆT ĐỐI không có chữ/logo/biển/chữ trên màn hình trong ảnh (chữ do HTML vẽ).
- Mỗi cảnh mô tả độc lập, không tham chiếu cảnh khác; thống nhất nhân vật bằng đặc điểm cố định (hoặc không lộ mặt).
Viết `overlay`: một đối tượng {kind, ...} mô tả UI dựng bằng HTML. CHỌN kind từ thư viện `tools/overlays_lib.py` (xem `tools\build.py --list-kinds`): claim, bullets, stat, compare, steps, quote, terminal, chat, notification, bars. Thêm `at` = các cụm có trong lời đọc để phần tử hiện đúng lúc giọng nói tới. Đa dạng kind giữa các cảnh; cảnh cuối là `claim`.
```

### P3. Tự kiểm (fresh eyes, chạy bằng subagent hoặc lượt đọc lại)
```
Đọc scenes.json như người xem khi TẮT TIẾNG: hook có hiểu được không? Cảnh nào giống slide chữ trên nền phẳng? Có cảnh nào nói hai ý? Câu kết có trả lời hook không?
```

## Việc không tự động hoá được
- Kiểm chứng sự thật: phải có nguồn thật; script_lint không biết đúng/sai.
- Nghe thử giọng + nhạc: lint chỉ đo, không nghe.

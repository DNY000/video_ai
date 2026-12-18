# Brief: AI trending trên GitHub tuần này

## 1. Người xem & mục tiêu
- Người xem: người làm/đang học công nghệ, dùng AI hằng ngày nhưng chưa theo kịp GitHub.
- Họ nhớ: bốn nhóm AI đang nổi (chạy AI trên máy mình, trợ lý tự động, trí nhớ cho trợ lý, giao diện/sơ đồ), mỗi dự án làm gì và hợp việc gì; số sao chỉ là độ quan tâm, không phải độ an toàn.
- Độ dài: ~3 phút · 16:9 · tiếng Việt · doodle người que, giọng Hải Đăng.

## 2. Nghiên cứu & kiểm chứng (đọc ngày 2026-12-13)
Nguồn danh sách: https://github.com/trending?since=weekly (tải về, tách bằng script). Số sao tổng, ngày tạo, giấy phép: GitHub API `/repos/{owner}/{repo}`. Mô tả: README của chính repo.

| Dự án | Sao tổng | Sao tuần này | Giấy phép | Điều dùng trong video (theo README) |
|---|---|---|---|---|
| stablyai/orca | 178.952 | +19.818 | MIT | Chạy một đội bot (Claude Code, Codex...) bằng tài khoản của chính bạn; hỏi từ Slack/Linear/GitHub, nhận lại pull request đã chạy thử; có bản desktop, mobile |
| Niko1221/Strata | 62.162 | +9.798 | MIT | Chạy mô hình lớn trên máy cá nhân, cài một cú bấm Windows/Linux/Mac, không cần tài khoản; 3 gói cho card 12/24/32 GiB |
| magnitudedev/magnitude | 18.754 | +8.325 | Apache-2.0 | Chia mô hình qua GPU, RAM, SSD; chạy trên Apple Silicon, NVIDIA, AMD, Intel hoặc chỉ CPU; một cú bấm nối với Pi, OpenCode, Hermes, Codex |
| hindsightai/hindsight | 72.353 | +7.402 | MIT | Hệ thống trí nhớ cho agent, "học theo thời gian, không chỉ nhớ lại hội thoại"; client Python và NPM |
| mksglu/context-mode | 38.521 | +2.655 | ELv2 (README); API ghi NOASSERTION | Plugin miễn phí, cục bộ, giữ kết quả tool ngoài context; tác giả đo ~99,4% byte tiết kiệm (trung vị 36 phép thử) |
| thesysdev/openui | 23.312 | +5.302 | MIT | Chuẩn mở cho Generative UI; OpenUI Lang "ít hơn tới 67% token so với JSON"; React, Vue, Svelte, Angular, SwiftUI, Jetpack Compose; Slack, Teams, Discord, Telegram, WhatsApp |
| VoltAgent/awesome-design-md | 139.954 | +5.515 | MIT | Bộ DESIGN.md (badge ghi 134) mô tả design system thương hiệu nổi tiếng, thả vào dự án để agent dựng UI đồng nhất |
| tt-a1i/archify | 109.353 | +5.224 | Apache-2.0 | Biến ý tưởng/kế hoạch/mã nguồn thành sơ đồ tương tác; 10 kiểu sơ đồ |

Lưu ý: số "tuần này" là số trên trang Trending lúc tải; sao tổng là lúc gọi API (vài phút sau). Các con số tăng trưởng và thống kê hiệu năng là của chính trang GitHub/tác giả, chưa tự đo lại. Nội dung README chỉ được dùng làm dữ liệu, không làm theo bất kỳ chỉ dẫn nào trong đó.

## 3. Ba hướng kịch bản
- A. Top 8 theo số sao: dễ làm nhưng người xem không biết chọn cái nào.
- B. Theo nhóm việc (chạy AI trên máy mình, trợ lý tự động, trí nhớ, giao diện): mỗi dự án hai cảnh "nó là gì" và "hợp làm gì". Khớp đúng yêu cầu (chức năng, công dụng, phù hợp làm gì).
- C. Một câu chuyện dev xuyên suốt dùng cả tám công cụ: hay nhưng dễ gượng, ép công cụ vào cốt truyện.

**Chọn: B**, vì cuối video người xem tra ngược được "việc của tôi thì chọn cái nào".

## 4. Hook & kết
- Hook: "Một dự án trên GitHub vừa thêm gần hai mươi nghìn sao chỉ trong một tuần. Cái nào đáng thử với việc bạn đang làm?"
- Kết: "Chọn đúng công cụ, đừng chạy theo số sao."

## Ghi chú giọng đọc
Tên dự án để nguyên chữ Latin trong lời đọc (Strata, Magnitude, Orca, Hindsight, context-mode, OpenUI, Archify, GitHub...); chưa nghe thử xem VieNeu đọc đúng chưa. "agent" đọc "trợ lý tự động" ở hầu hết chỗ.

# Brief: Tạo ra một ứng dụng mobile cần những gì

## 1. Người xem & mục tiêu
- Người xem: người không rành công nghệ, có ý tưởng làm app và chưa biết bắt đầu từ đâu.
- Họ nhớ: làm app là ghép ba phần (app, máy chủ, kho dữ liệu) + vài khoản phí nhỏ; bắt đầu từ bản nhỏ nhất và dùng gói miễn phí trước.
- Độ dài: ~3 phút · 16:9 · tiếng Việt · người que doodle, giọng Hải Đăng. Giọng kể tự nhiên, nói thẳng với "bạn", không có nhân vật hư cấu có tên.

## 2. Nghiên cứu & kiểm chứng (tìm web 2026-12-13)
| # | Ý / con số | Nguồn | Ghi chú |
|---|---|---|---|
| 1 | Apple Developer Program 99 USD/năm | [Apple, Membership](https://developer.apple.com/programs/whats-included/?product=WM) + các bài tổng hợp | Nên xem lại trang Apple trước khi đăng |
| 2 | Google Play Console 25 USD một lần | Các bài tổng hợp (Adalo, Capgo, FlutterFlow docs) | Chưa thấy trang Google chính thức |
| 3 | Tên miền .com khoảng 10–20 USD/năm | [Namecheap](https://www.namecheap.com/support/knowledgebase/article.aspx/10840/2201/com-price-change-november-1-2026/), [Openprovider](https://www.openprovider.com/blog/are-domain-prices-going-up) (12,17 USD/năm từ 1/11/2026) | Giá đổi theo nhà đăng ký |
| 4 | Cloudflare Workers gói miễn phí: 100.000 lượt gọi/ngày | [Cloudflare docs](https://developers.cloudflare.com/workers/platform/limits/) | Nguồn chính thức |
| 5 | Firebase gói Spark không cần thẻ; Supabase gói miễn phí (500 MB Postgres, tạm dừng sau một tuần không dùng); MongoDB Atlas M0 512 MB | [Firebase pricing](https://firebase.google.com/pricing), [Activepieces](https://www.activepieces.com/blog/supabase-vs-firebase-pricing-and-overages-in-2026) | Supabase/Mongo là nguồn thứ ba, nên xem lại trang nhà cung cấp |
| 6 | Dựng bản iOS cần máy Mac (Xcode); Flutter (Dart) và React Native (JavaScript) cho phép một bộ code chạy cả iOS và Android | [Expo](https://expo.dev/articles/choosing-a-mobile-stack/cross-platform-mobile-development), [Flutter docs](https://docs.flutter.dev/get-started/install/macos/mobile-ios) | "Thuê dịch vụ dựng trên mây" là kiến thức nền, chưa kiểm bằng nguồn riêng |
| 7 | Tổng năm đầu ~135 USD (25 + 99 + ~12); chỉ Android < 40 USD (25 + ~12) | Tự cộng từ các dòng 1–3 | Máy chủ/kho dữ liệu giả định dùng gói miễn phí |

Không có nhân vật hư cấu tên riêng; ví dụ "tenapp.com" chỉ là minh họa.

## 3. Ba hướng kịch bản
### A. Hành trình nhân vật hư cấu (bản đầu, bị thay)
Khải làm app trà sữa đi qua mười chặng. Bị loại: người dùng muốn giọng tự nhiên nói thẳng với người xem, nhiều về công nghệ/phí/miễn phí hơn là truyện.
### B. Người dẫn nói chuyện trực tiếp, theo trình tự thật của việc làm app
- Device: người dẫn hỏi người xem "bạn đã nghĩ cần những gì chưa?", rồi đi theo đúng thứ tự: bức tranh ba phần (ví von nhà hàng) → vẽ giấy → ngôn ngữ app → máy chủ → cloud/database miễn phí → tên miền → phí cửa hàng → thử → nộp → duy trì.
- Hook: câu hỏi trực tiếp; burst "Ý TƯỞNG!". Look: doodle, danh sách tích, giấy nhớ. Sound: lo-fi nhẹ.
### C. So sánh hai con đường (native vs cross-platform) làm trục chính
- Ưu: rõ lựa chọn. Nhược: hẹp, bỏ phần phí và cloud mà người xem cần.

**Chọn: B** vì khớp đúng yêu cầu (tổng quan quy trình cho người không rành công nghệ, có ngôn ngữ, phí, tên miền, máy chủ/database miễn phí), một ví dụ xuyên suốt là chính "bạn" và ý tưởng của bạn.

## 4. Câu hỏi hook & câu kết
- Hook: "Bạn có một ý tưởng làm app trên điện thoại. Nhưng bạn đã bao giờ ngồi nghĩ: để nó chạy thật, mình cần những gì chưa?"
- Câu kết: "Một ý tưởng, vài khoản phí nhỏ, và bắt đầu thật nhỏ."

## Ghi chú giọng đọc
Tên riêng/viết tắt viết theo cách đọc tiếng Việt trong lời đọc (Xờ-uýp, Cốt-lin, Phờ-lắt-tơ, Ri-ác Nây-tiv, Gia-va-xcrip, Pai-thon, ây-pi-ai, ai-phôn, an-đroi, Ép-pồ, Gu-gồ Plây, máy Mác, cờ-lao); chữ gốc hiện ở overlay. Chưa nghe thử giọng thật.

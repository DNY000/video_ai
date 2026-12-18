# Kịch bản: Một ngày làm việc của dân IT (hướng A — "Một ticket, một ngày")

16:9 · 1920×1080 · khoảng 65–75 giây · giọng đọc tiếng Việt (nhân bản hoặc giọng VieNeu) · nhạc nền nhẹ + hiệu ứng.
Nhân vật Minh và ticket LOGIN-142 là hư cấu để minh hoạ. Dữ liệu máy đọc nằm ở `scenes.json`.

| # | Giờ | Lời đọc | Hình (ảnh AI trên Kaggle) | Chữ / UI dựng trên màn hình |
|---|---|---|---|---|
| 1 | 07:45 | Bảy giờ bốn lăm sáng. Chưa kịp đánh răng, Minh đã nhận tin nhắn: khách hàng không đăng nhập được vào ứng dụng. | Điện thoại sáng trên đầu giường lúc rạng sáng | Thông báo trượt xuống: **Lan (PM):** "App iOS không đăng nhập được 😭 Khách đang phàn nàn" |
| 2 | 08:30 | Tám rưỡi, họp đứng mười lăm phút. Lỗi đăng nhập được tạo thành ticket, và nó thuộc về Minh. | Team đứng quanh bảng trắng dán giấy note | Thẻ ticket **LOGIN-142 · Không đăng nhập được trên iOS · Ưu tiên: Cao**, avatar "Minh" gắn vào |
| 3 | 09:15 | Việc đầu tiên không phải là gõ code, mà là đọc. Minh nhờ trợ lý AI lục qua mã nguồn và khoanh vùng nguyên nhân. | Nhìn qua vai dev, 2 màn hình code + khung chat | Khung AI: "> Tìm nguyên nhân lỗi LOGIN-142" → trả lời gõ dần: "Token hết hạn nhưng app không tự làm mới phiên đăng nhập" |
| 4 | 10:30 | AI đề xuất bản sửa khá nhanh. Nhưng Minh vẫn phải hiểu từng dòng, viết test, và chịu trách nhiệm cho nó. | Cận tay gõ laptop, ly cà phê sữa đá | Diff: dòng đỏ `- logout()` → dòng xanh `+ await refreshSession()`, rồi "✓ 48 test đạt" |
| 5 | 12:00 | Mười hai giờ, cơm trưa văn phòng. Pull request đã gửi đi, đồng nghiệp bắt đầu review. | Hộp cơm tấm cạnh laptop gập, chụp từ trên | Thông báo: "Huy đã yêu cầu review · 2 góp ý mới" |
| 6 | 14:00 | Buổi chiều là những cuộc họp: lên kế hoạch sprint, giải thích kỹ thuật cho khách, và thống nhất với team thiết kế. | Phòng họp kính, bảng trắng đầy sơ đồ | Lịch chiều lấp đầy từng khối: 14:00 Sprint planning · 15:00 Họp với khách hàng · 16:00 Sync với team thiết kế |
| 7 | 17:15 | Năm giờ chiều, pipeline chuyển xanh. Bản sửa lên production, ticket chuyển sang trạng thái hoàn thành. | Bàn làm việc lúc hoàng hôn, skyline Sài Gòn | Pipeline Build ✓ → Test ✓ → Deploy ✓; thẻ LOGIN-142 quay lại, đóng dấu **ĐÃ XONG** |
| 8 | 21:00 | Buổi tối, Minh học thêm một công cụ mới, vì thứ dùng hôm nay có thể đã cũ vào năm sau. | Bàn đêm, đèn vàng, khoá học online, con mèo ngủ | "Bài 3/12 · Triển khai AI agent an toàn" |
| 9 | 23:00 | Dân IT bây giờ gõ code ít hơn, nhưng đọc, hỏi, kiểm chứng và giao tiếp nhiều hơn bao giờ hết. | Skyline Sài Gòn về đêm, vài ô cửa còn sáng | Câu kết, một dòng: **Code chỉ là một phần của ngày làm IT** |

Đồng hồ góc trên chạy liên tục 07:45 → 23:00 và là sợi chỉ nối các cảnh; thẻ LOGIN-142 là vật xuyên suốt (xuất hiện ở cảnh 2, 3, 4, 7).

## Phân việc
- **Kaggle T4 (miễn phí):** giọng đọc từng cảnh (VieNeu-TTS: nhân bản từ giọng mẫu, hoặc giọng có sẵn) + 2 phương án ảnh cho mỗi cảnh (SDXL RealVis).
- **Máy bạn:** HyperFrames ghép ảnh + chuyển động máy quay + UI + phụ đề + nhạc, render MP4 chế độ tiết kiệm RAM.

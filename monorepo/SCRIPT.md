# Kịch bản: Xu hướng monorepo năm 2026

16:9 · 1920×1080 · khoảng 70–80 giây · giọng VieNeu "Thiện Minh" (tạm) · ảnh isometric 3D tạo trên Colab T4 · nhạc nền MusicGen (chỉ dùng phi thương mại).
Hướng: **một thay đổi đi xuyên câu chuyện**: đổi `price` → `amount` trong API thanh toán, xem nó đi thế nào trong polyrepo và trong monorepo.

| # | Lời đọc | Hình / UI |
|---|---|---|
| 01 | Bạn đổi tên một trường trong API thanh toán. Câu hỏi là: còn bao nhiêu nơi khác đang dùng nó? | Code `price` bị gạch, gõ `amount`; 6 ô "?" bật ra quanh |
| 02 | Nếu mỗi dự án nằm ở một repo riêng, bạn phải mở ba pull request, nâng phiên bản thư viện, rồi chờ từng team cập nhật. | 3 repo xếp bậc thang, mỗi cái một PR "Chờ review"; nhãn `shared-lib 2.3 → 2.4` |
| 03 | Monorepo gom các dự án đó vào chung một repository. Nhưng nó không phải một khối lớn: mỗi dự án vẫn build và deploy riêng. | 3 repo bay vào cây `monorepo/` (apps/web, apps/mobile, services/payments, packages/shared); dấu "Không phải monolith"; mỗi dòng "build ✓ deploy ✓" |
| 04 | Giờ bạn sửa API và mọi ứng dụng dùng nó trong cùng một commit. Hoặc tất cả cùng đổi, hoặc không gì đổi cả. | Thẻ commit `a1f3c9e` · 4 file ở 4 dự án · chip "Tất cả cùng đổi, hoặc không gì đổi" |
| 05 | Nỗi lo lớn nhất: repo to như vậy, mỗi lần đẩy code, CI có phải chạy lại tất cả không? | Lưới 24 tác vụ CI sáng dần từng ô, chậm chạp |
| 06 | Không. Công cụ như Nx hay Turborepo đọc đồ thị phụ thuộc, chỉ chạy lại phần bị ảnh hưởng, và lấy kết quả cũ từ bộ nhớ đệm cho phần còn lại. | Đồ thị 8 dự án: payments "đã sửa" (đỏ), web/mobile "chạy lại" (vàng), còn lại "cache ✓" (xanh) |
| 07 | Năm nay có thêm một lý do: trong monorepo, trợ lý AI nhìn thấy cả hệ thống, nên có thể sửa một thay đổi lan qua nhiều dự án trong một lần. | Khung trợ lý AI: "Đổi price thành amount ở mọi nơi" → 4 dự án sáng cùng lúc → "Sửa 4 dự án · 1 pull request"; ghi nguồn "Theo Nx" |
| 08 | Đổi lại, bạn phải đầu tư vào công cụ. Thiết lập ban đầu không đơn giản, và với dự án nhỏ, cái giá này có thể chưa đáng. | Thẻ "Cái giá của monorepo": thiết lập phức tạp · cache cấu hình sai dễ ra kết quả cũ · dự án nhỏ có thể chưa đáng |
| 09 | Monorepo không phải để gom code cho gọn, mà để một thay đổi lớn đi qua cả hệ thống một cách an toàn. | Chữ lớn: **Một thay đổi. Một commit. Cả hệ thống.** |

## Nguồn
- Định nghĩa, "không phải monolith", thay đổi nguyên tử (atomic) trong một commit, CI chậm nếu thiếu công cụ hiểu đồ thị: [Nx — What is a monorepo](https://nx.dev/docs/kb/what-is-a-monorepo) (tài liệu của nhà làm công cụ).
- Turborepo `--affected`, remote cache, đồ thị phụ thuộc, "monorepo tax" cho dự án nhỏ, khó debug cache: [DEV — Turborepo, Nx and Lerna in 2026](https://dev.to/dataformathub/turborepo-nx-and-lerna-the-truth-about-monorepo-tooling-in-2026-71).
- AI agent trong monorepo nhìn thấy cả hệ thống, sửa nhiều dự án trong một PR: [Nx blog, 07/2026](https://nx.dev/blog/the-effect-of-monorepos-on-the-effectiveness-of-ai-agents): ý kiến của nhà làm công cụ, nên video ghi rõ "Theo Nx" và không dùng con số "4x" của họ.
- Mã PR, hash commit, số tác vụ CI, tên dự án trong đồ thị: minh hoạ.

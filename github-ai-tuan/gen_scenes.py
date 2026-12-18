import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from doodle_dsl import *

f = Film("AI trending trên GitHub tuần này", "GitHub · AI tuần này",
         "upbeat modern tech explainer bed, light synth plucks and soft electric piano, steady clean beat, bright and curious, 108 bpm, no vocals",
         brief="Điểm tin công nghệ: tám dự án AI trending trên GitHub (trang Trending tuần, đọc ngày 2026-12-13), chia bốn nhóm: chạy AI trên máy mình (Strata, Magnitude), "
               "trợ lý tự động (Orca), trí nhớ/ngữ cảnh (Hindsight, context-mode), giao diện và sơ đồ (OpenUI, Awesome DESIGN.md, Archify). "
               "Mỗi dự án hai cảnh: nó là gì, và hợp làm gì. Số sao lấy từ GitHub API và trang Trending cùng ngày; mô tả lấy từ README của chính dự án.")

f.add("Hook", "Một dự án trên GitHub vừa thêm gần hai mươi nghìn sao chỉ trong một tuần. Cái nào đáng thử với việc bạn đang làm?", "night",
      A("boy", 480, "stand", "happy"),
      FX("GITHUB", 1400, 600, 1.0, at="trên GitHub"),
      BIG("+19.818 SAO TRONG 1 TUẦN", 140, at="gần hai mươi nghìn sao"),
      S(0, "Cái nào đáng thử nhỉ?", at="đáng thử", think=True))

f.add("Tổng quan", "Các dự án AI tuần này xoay quanh bốn việc: chạy AI trên máy bạn, điều khiển nhiều trợ lý tự động, giúp chúng nhớ tốt hơn, và để AI dựng giao diện.", "office",
      A("vy", 480, "point", "happy"),
      L("Bốn việc", ["Chạy AI trên máy bạn", "Điều khiển nhiều agent", "Giúp agent nhớ tốt hơn", "AI tự dựng giao diện"], 920, 140, 820, "check", at="xoay quanh bốn việc",
        at_lines=["chạy AI trên máy bạn", "điều khiển nhiều trợ lý tự động", "giúp chúng nhớ tốt hơn", "để AI dựng giao diện"]))

f.add("Cách chọn", "Cách mình chọn: lấy trang Trending tuần của GitHub vào ngày mười ba tháng mười hai, giữ lại dự án về AI, rồi đọc phần giới thiệu từng dự án.", "office",
      A("boy", 480, "stand", "blank"),
      N("Cách chọn", [["Nguồn", "GitHub Trending tuần"], ["Ngày", "13/12/2026"], ["Giữ lại", "dự án về AI"]], 960, 140, 660, -3, at="Cách mình chọn",
        at_lines=["trang Trending tuần của GitHub", "ngày mười ba tháng mười hai", "giữ lại dự án về AI"]))

f.add("Nhóm 1", "Nhóm đầu tiên là công cụ chạy mô hình: phần mềm cho một mô hình AI đã huấn luyện xong trả lời bạn ngay trên máy của bạn, không cần thuê máy chủ.", "office",
      A("hung", 480, "stand", "happy"),
      BIG("NHÓM 1: CHẠY AI TRÊN MÁY MÌNH", 140, at="Nhóm đầu tiên"),
      FX("KHÔNG THUÊ MÁY CHỦ", 1300, 700, 0.9, at="không cần thuê máy chủ"))

f.add("Strata", "Strata, hơn sáu mươi hai nghìn sao, tuần này thêm gần mười nghìn. Cài bằng một cú bấm trên Windows, Linux hay Mac, miễn phí, không cần tài khoản.", "office",
      A("friend", 480, "point", "happy"),
      N("Strata", [["Sao tổng", "62.162"], ["Tuần này", "+9.798"], ["Giá", "miễn phí"]], 960, 140, 620, -3, at="hơn sáu mươi hai nghìn sao",
        at_lines=["hơn sáu mươi hai nghìn sao", "tuần này thêm gần mười nghìn", "miễn phí"]),
      FX("KHÔNG TÀI KHOẢN", 1500, 860, 0.9, at="không cần tài khoản"))

f.add("Strata", "Hợp khi bạn muốn chat, viết code, xử lý ảnh mà dữ liệu không rời khỏi máy. Ba gói cho card đồ họa mười hai, hai mươi bốn, ba mươi hai ghi-ga-bai.", "office",
      A("friend", 480, "stand", "happy"),
      S(0, "Dữ liệu ở lại máy mình!", at="không rời khỏi máy"),
      L("Ba gói mô hình", ["Compact: card 12 GB", "Balanced: card 24 GB", "Ultra: card 32 GB"], 920, 140, 780, "dot", at="Ba gói cho card đồ họa",
        at_lines=["mười hai", "hai mươi bốn", "ba mươi hai"]))

f.add("Magnitude", "Magnitude chia mô hình ra cho cả card đồ họa, bộ nhớ và ổ cứng, nên máy Mac hay máy tính thường, thậm chí không có card rời, vẫn chạy được.", "office",
      A("hung", 480, "point", "happy"),
      L("Chia mô hình ra", ["Card đồ họa", "Bộ nhớ (RAM)", "Ổ cứng (SSD)"], 920, 140, 740, "check", at="chia mô hình ra",
        at_lines=["card đồ họa", "bộ nhớ", "ổ cứng"]),
      FX("KHÔNG CARD RỜI", 1500, 820, 0.9, at="không có card rời"))

f.add("Magnitude", "Hợp với người có máy vừa phải mà vẫn muốn thử mô hình lớn. Một cú bấm là nối được với các trợ lý lập trình như Codex hay OpenCode.", "office",
      A("hung", 480, "stand", "happy"),
      N("Magnitude", [["Sao tổng", "18.754"], ["Tuần này", "+8.325"], ["Giấy phép", "Apache-2.0"]], 960, 140, 640, 3, at="Hợp với người có máy vừa phải"),
      FX("1 CÚ BẤM", 1500, 860, 0.8, at="Một cú bấm"))

f.add("Nhóm 2", "Nhóm thứ hai là trợ lý tự động, hay agent: AI không chỉ trả lời mà tự làm nhiều bước như đọc tệp, chạy lệnh, sửa code.", "office",
      A("vy", 480, "point", "smirk"),
      BIG("NHÓM 2: TRỢ LÝ TỰ ĐỘNG (AGENT)", 140, at="Nhóm thứ hai"),
      L("Agent tự làm nhiều bước", ["Đọc tệp", "Chạy lệnh", "Sửa code"], 900, 380, 780, "check", at="tự làm nhiều bước",
        at_lines=["đọc tệp", "chạy lệnh", "sửa code"]))

f.add("Orca", "Orca, gần một trăm tám mươi nghìn sao. Nó cho bạn điều khiển cả đội trợ lý lập trình cùng lúc, dùng chính tài khoản Claude Code hay Codex của bạn.", "office",
      A("boy", 480, "point", "happy"),
      N("Orca", [["Sao tổng", "178.952"], ["Tuần này", "+19.818"], ["Giấy phép", "MIT"]], 960, 140, 620, -3, at="gần một trăm tám mươi nghìn sao"),
      FX("CẢ ĐỘI TRỢ LÝ", 1500, 860, 0.8, at="cả đội trợ lý lập trình"))

f.add("Orca", "Bạn nhắn trong Slack, Linear hay GitHub: sửa giúp lỗi này. Bot làm xong và trả về bản đề xuất sửa code đã chạy thử, bạn chỉ việc xem.", "office",
      A("vy", 340, "phone", "happy", s=0.9), A("friend", 1560, "carry", "happy", s=0.9, flip=True),
      C("Slack", [["out", "Sửa giúp lỗi này nhé!"], ["in", "Xong, đây là bản đã chạy thử."]], 760, 160, at="Bạn nhắn trong Slack",
        at_lines=["sửa giúp lỗi này", "trả về bản đề xuất sửa code đã chạy thử"]))

f.add("Hindsight", "Hindsight là hệ thống trí nhớ cho trợ lý tự động. Nó không chỉ nhớ lại cuộc trò chuyện, mà để trợ lý học dần theo thời gian.", "office",
      A("friend", 480, "stand", "blank"),
      N("Hindsight", [["Sao tổng", "72.353"], ["Tuần này", "+7.402"], ["Giá", "MIT, mã nguồn mở"]], 960, 140, 660, 3, at="hệ thống trí nhớ"),
      FX("HỌC DẦN", 1500, 860, 0.85, at="học dần theo thời gian"))

f.add("Hindsight", "Hợp khi bạn làm trợ lý chăm sóc khách hay trợ lý cá nhân cần nhớ sở thích người dùng. Mã nguồn mở, có thư viện cho Python và Node.", "office",
      A("friend", 480, "point", "happy"),
      L("Hợp với", ["Trợ lý chăm sóc khách", "Trợ lý cá nhân"], 920, 140, 760, "check", at="Hợp khi bạn làm",
        at_lines=["trợ lý chăm sóc khách", "trợ lý cá nhân"]),
      FX("Python · Node", 1500, 820, 0.8, at="Python và Node"))

f.add("Context", "context-mode là plugin miễn phí, chạy cục bộ, cho các trợ lý lập trình. Nó giữ kết quả lệnh và tệp dài ra ngoài bộ nhớ làm việc của AI.", "office",
      A("hung", 480, "stand", "blank"),
      L("context-mode", ["Miễn phí", "Chạy cục bộ", "Giữ kết quả dài ngoài bộ nhớ AI"], 920, 140, 860, "check", at="plugin miễn phí",
        at_lines=["miễn phí", "chạy cục bộ", "giữ kết quả lệnh và tệp dài"]))

f.add("Context", "Bộ nhớ làm việc này có hạn, đầy là AI bắt đầu quên. Tác giả đo được tiết kiệm chín mươi chín phần trăm dữ liệu, nên hợp với những phiên làm việc dài.", "office",
      A("hung", 480, "stand", "tired"),
      P("warning", 1000, 640, 1.3, at="đầy là AI bắt đầu quên"),
      N("Theo tác giả", [["Tiết kiệm", "99%"], ["Phép đo", "bài đo của tác giả"]], 1300, 160, 560, 3, at="chín mươi chín phần trăm dữ liệu"))

f.add("Nhóm 3", "Nhóm cuối là giao diện. OpenUI là chuẩn mở để AI tự sinh giao diện: mô hình viết bằng một ngôn ngữ gọn riêng, rồi hiện thành giao diện thật.", "office",
      A("vy", 480, "point", "happy"),
      BIG("NHÓM 3: GIAO DIỆN VÀ SƠ ĐỒ", 140, at="Nhóm cuối là giao diện"),
      N("OpenUI", [["Sao tổng", "23.312"], ["Tuần này", "+5.302"], ["Giấy phép", "MIT"]], 960, 380, 620, -3, at="OpenUI là chuẩn mở"))

f.add("OpenUI", "Giao diện chạy được trên React, Vue, SwiftUI, thậm chí ngay trong Slack hay Telegram. Tác giả nói gọn hơn JSON tới sáu mươi bảy phần trăm. Hợp làm khung chat có nút bấm.", "office",
      A("vy", 480, "stand", "happy"),
      L("Chạy được trên", ["React · Vue · SwiftUI", "Slack · Telegram", "Gọn hơn JSON tới 67%"], 920, 140, 780, "check", at="Giao diện chạy được trên",
        at_lines=["React, Vue, SwiftUI", "Slack hay Telegram", "gọn hơn JSON tới sáu mươi bảy phần trăm"]),
      FX("CHAT CÓ NÚT", 1500, 860, 0.9, at="khung chat có nút bấm"))

f.add("DESIGN.md", "Awesome DESIGN.md là bộ sưu tập hơn một trăm ba mươi tệp mô tả phong cách thiết kế của các thương hiệu nổi tiếng. Mỗi tệp chỉ là văn bản thường.", "office",
      A("girl", 480, "point", "happy"),
      N("Awesome DESIGN.md", [["Sao tổng", "139.954"], ["Tuần này", "+5.515"], ["Số tệp", "134"]], 960, 140, 640, 3, at="bộ sưu tập hơn một trăm ba mươi tệp"),
      FX("CHỈ LÀ VĂN BẢN", 1500, 860, 0.9, at="văn bản thường"))

f.add("DESIGN.md", "Bạn bỏ một tệp vào dự án rồi bảo trợ lý: làm cho tôi trang giống thế này. Giao diện ra đồng nhất, hợp với người làm web không rành thiết kế.", "office",
      A("girl", 480, "stand", "happy"),
      C("Bảo trợ lý", [["out", "Làm trang giống thế này!"], ["in", "Xong, đúng phong cách rồi."]], 900, 150, at="Bạn bỏ một tệp vào dự án",
        at_lines=["làm cho tôi trang giống thế này", "Giao diện ra đồng nhất"]))

f.add("Archify", "Archify biến ý tưởng, kế hoạch hay cả mã nguồn thành sơ đồ tương tác, với mười kiểu sơ đồ. Hợp khi bạn cần giải thích hệ thống cho người khác.", "office",
      A("hung", 480, "point", "happy"),
      L("Archify", ["Ý tưởng → sơ đồ", "Kế hoạch → sơ đồ", "Mã nguồn → sơ đồ"], 920, 140, 780, "check", at="Archify biến",
        at_lines=["ý tưởng", "kế hoạch", "mã nguồn"]),
      FX("10 KIỂU SƠ ĐỒ", 1500, 860, 0.8, at="mười kiểu sơ đồ"))

f.add("Tóm lại", "Tóm lại: muốn chạy AI trên máy mình thì xem Strata hoặc Magnitude. Muốn giao việc cho nhiều trợ lý thì Orca. Trợ lý hay quên thì Hindsight và context-mode.", "plain",
      A("boy", 340, "wave", "happy", s=0.9),
      L("Chọn theo việc", ["Chạy AI trên máy: Strata, Magnitude", "Giao việc cho nhiều trợ lý: Orca", "Trợ lý hay quên: Hindsight, context-mode"], 700, 140, 1050, "check", at="Tóm lại",
        at_lines=["chạy AI trên máy mình thì xem Strata hoặc Magnitude", "giao việc cho nhiều trợ lý thì Orca", "Trợ lý hay quên thì Hindsight và context-mode"]))

f.add("Tóm lại", "Làm giao diện thì OpenUI và DESIGN.md, vẽ sơ đồ thì Archify. Nhưng nhớ: sao trên GitHub chỉ cho biết dự án được quan tâm, không đảm bảo an toàn.", "plain",
      A("boy", 340, "shrug", "worried", s=0.9),
      L("Giao diện và sơ đồ", ["Giao diện: OpenUI, DESIGN.md", "Sơ đồ: Archify"], 700, 140, 900, "check", at="Làm giao diện",
        at_lines=["Làm giao diện thì OpenUI và DESIGN.md", "vẽ sơ đồ thì Archify"]),
      FX("SAO ≠ AN TOÀN", 1500, 860, 0.85, at="không đảm bảo an toàn", color="#fca5a5"))

f.add("Lưu ý", "Trước khi dùng, hãy đọc giấy phép và thử trong môi trường riêng, đừng đưa khóa bí mật hay dữ liệu thật vào ngay. Ví dụ context-mode dùng giấy phép Elastic.", "office",
      A("hung", 480, "point", "worried"),
      L("Trước khi dùng", ["Đọc giấy phép (context-mode dùng Elastic)", "Thử trong môi trường riêng", "Không đưa khóa bí mật, dữ liệu thật"], 920, 140, 880, "x", at="Trước khi dùng",
        at_lines=["đọc giấy phép", "thử trong môi trường riêng", "đừng đưa khóa bí mật hay dữ liệu thật vào ngay"]))

f.add("Hết", "Chọn đúng công cụ, đừng chạy theo số sao.", "night",
      A("boy", 960, "wave", "happy", s=1.2),
      BIG("CHỌN ĐÚNG CÔNG CỤ", 140, at="Chọn đúng công cụ"),
      BIG("ĐỪNG CHẠY THEO SỐ SAO", 310, at="đừng chạy theo số sao", bg="#7dd3fc"))

f.save("github-ai-tuan")

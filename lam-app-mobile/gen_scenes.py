import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from doodle_dsl import *

f = Film("Làm một ứng dụng mobile cần những gì?", "Công nghệ · làm app",
         "calm friendly lo-fi explainer bed, warm acoustic guitar and soft piano, gentle shaker, light and curious, 96 bpm, no vocals",
         brief="Giọng kể tự nhiên, nói thẳng với người xem không rành công nghệ: bạn có ý tưởng làm app thì cần những gì. Đi qua ba phần của app, ngôn ngữ lập trình, "
               "máy chủ và cơ sở dữ liệu dùng gói miễn phí trước, tên miền, phí tài khoản Google Play (25 đô một lần) và Apple (99 đô mỗi năm), kiểm thử, nộp lên cửa hàng, vận hành. "
               "Tên riêng viết theo cách đọc tiếng Việt (Xờ-uýp, Cốt-lin, Phờ-lắt-tơ...), chữ gốc hiện ở overlay.")

f.add("Hook", "Bạn có một ý tưởng làm app trên điện thoại. Nhưng bạn đã bao giờ ngồi nghĩ: để nó chạy thật, mình cần những gì chưa?", "bedroom",
      A("boy", 480, "stand", "blank"),
      FX("Ý TƯỞNG!", 1250, 280, 1.0, at="ý tưởng"),
      S(0, "Cần những gì nhỉ?", at="mình cần những gì", think=True))

f.add("Mở đầu", "Yên tâm, bạn không cần biết code mới hiểu được. Trong ba phút, mình đi qua toàn bộ quy trình, từ ý tưởng tới lúc app nằm trên điện thoại người dùng.", "bedroom",
      A("boy", 480, "wave", "happy"),
      BIG("KHÔNG CẦN BIẾT CODE", 140, at="không cần biết code"),
      P("phone", 1300, 680, 1.6, at="nằm trên điện thoại người dùng"))

f.add("Bức tranh lớn", "Một app thật ra gồm ba phần. Phần bạn nhìn thấy trên điện thoại. Phần chạy ở phía sau, gọi là máy chủ. Và một cái kho để cất dữ liệu.", "office",
      A("boy", 480, "point", "happy"),
      L("Ba phần của app", ["App trên điện thoại", "Máy chủ (server)", "Kho dữ liệu (database)"], 920, 140, 780, "dot", at="ba phần",
        at_lines=["Phần bạn nhìn thấy", "Phần chạy ở phía sau", "một cái kho để cất dữ liệu"]))

f.add("Bức tranh lớn", "Giống một nhà hàng: app là bàn ăn nơi khách gọi món, máy chủ là nhà bếp xử lý đơn, còn kho dữ liệu là kho nguyên liệu.", "office",
      A("friend", 480, "carry", "happy", hold="tray"),
      N("Giống một nhà hàng", [["App", "Bàn ăn"], ["Máy chủ", "Nhà bếp"], ["Kho dữ liệu", "Kho nguyên liệu"]], 960, 140, 640, -3, at="Giống một nhà hàng",
        at_lines=["app là bàn ăn", "máy chủ là nhà bếp", "kho dữ liệu là kho nguyên liệu"]))

f.add("Bức tranh lớn", "App và máy chủ nói chuyện với nhau qua một cổng gọi là ây-pi-ai. App gửi yêu cầu, máy chủ lấy dữ liệu từ kho rồi trả kết quả về.", "office",
      A("boy", 340, "phone", "happy", s=0.9), A("friend", 1560, "carry", "happy", s=0.9, hold="tray", flip=True),
      C("API", [["out", "Cho mình xem menu!"], ["in", "Đây ạ, mời bạn!"]], 760, 160, at="qua một cổng gọi là ây-pi-ai", at_lines=["App gửi yêu cầu", "trả kết quả về"]))

f.add("Bước 1", "Bước đầu tiên chưa cần code: vẽ ra giấy app có mấy màn hình, và chỉ giữ ba việc quan trọng nhất. Càng nhỏ càng nhanh ra mắt.", "office",
      A("vy", 480, "point", "happy"),
      N("Vẽ ra giấy", [["Màn 1", "Đăng nhập"], ["Màn 2", "Danh sách"], ["Màn 3", "Thanh toán"]], 960, 140, 620, -3, at="vẽ ra giấy app có mấy màn hình"),
      FX("CHỈ 3 VIỆC!", 1560, 800, 0.9, at="ba việc quan trọng nhất"))

f.add("Làm app", "Giờ tới phần app trên điện thoại. Ai-phôn có ngôn ngữ riêng là Xờ-uýp, an-đroi có ngôn ngữ riêng là Cốt-lin. Viết riêng thì mượt, nhưng phải làm hai lần.", "office",
      A("boy", 340, "stand", "blank", s=0.9),
      N("iPhone", [["Ngôn ngữ", "Swift"], ["Hệ điều hành", "iOS"]], 700, 140, 500, -3, at="có ngôn ngữ riêng là Xờ-uýp"),
      N("Android", [["Ngôn ngữ", "Kotlin"], ["Hệ điều hành", "Android"]], 1300, 140, 500, 3, at="có ngôn ngữ riêng là Cốt-lin"),
      FX("LÀM HAI LẦN!", 1500, 820, 0.85, at="phải làm hai lần"))

f.add("Làm app", "Cách tiết kiệm hơn là viết một lần chạy cả hai. Hai công cụ phổ biến là Phờ-lắt-tơ, dùng ngôn ngữ Đác, và Ri-ác Nây-tiv, dùng Gia-va-xcrip.", "office",
      A("boy", 340, "point", "happy", s=0.9),
      L("Viết một lần, chạy cả hai", ["Flutter · ngôn ngữ Dart", "React Native · JavaScript"], 760, 140, 960, "check", at="viết một lần chạy cả hai",
        at_lines=["Phờ-lắt-tơ", "Ri-ác Nây-tiv"]))

f.add("Làm app", "Nếu mới bắt đầu, hãy chọn đường này: một người, một bộ code, ra được cả hai loại điện thoại, vừa nhanh vừa rẻ.", "office",
      A("boy", 480, "stand", "happy"),
      L("Người mới nên chọn", ["Một người", "Một bộ code", "Chạy cả hai điện thoại"], 920, 140, 760, "check", at="hãy chọn đường này",
        at_lines=["một người", "một bộ code", "ra được cả hai loại điện thoại"]))

f.add("Làm app", "Riêng ai-phôn có một điều hơi phiền: muốn dựng bản cho ai-phôn, Ép-pồ yêu cầu dùng máy Mác. Không có Mác thì thuê dịch vụ dựng app trên mây.", "office",
      A("boy", 480, "shrug", "worried"),
      P("warning", 1000, 620, 1.4, at="một điều hơi phiền"),
      FX("CẦN MÁY MAC", 1450, 300, 0.9, at="Ép-pồ yêu cầu dùng máy Mác"),
      S(0, "Không có Mac thì sao?", at="Không có Mác", think=True),
      FX("DỰNG TRÊN MÂY", 1450, 840, 0.8, at="dựng app trên mây", color="#7dd3fc"))

f.add("Máy chủ", "Tiếp theo là máy chủ phía sau. Ngôn ngữ phổ biến gồm Gia-va-xcrip, Pai-thon, Gô và Gia-va. Chọn thứ nào dễ học và có nhiều người hướng dẫn nhất.", "office",
      A("friend", 480, "point", "happy"),
      L("Ngôn ngữ cho máy chủ", ["JavaScript", "Python", "Go", "Java"], 920, 140, 720, "dot", at="Ngôn ngữ phổ biến",
        at_lines=["Gia-va-xcrip", "Pai-thon", "Gô", "và Gia-va"]))

f.add("Máy chủ", "Máy chủ không cần mua máy thật. Bạn thuê trên mây, gọi là cờ-lao, và nhiều nhà cung cấp cho dùng miễn phí để bắt đầu.", "office",
      A("boy", 480, "stand", "happy"),
      L("Ví dụ gói miễn phí", ["Cloudflare Workers: 100.000 lượt gọi/ngày", "Firebase: gói Spark, không cần thẻ", "Supabase: có gói miễn phí"], 860, 140, 920, "check",
        at="nhiều nhà cung cấp cho dùng miễn phí"))

f.add("Kho dữ liệu", "Kho dữ liệu cũng vậy. Nhiều dịch vụ cho gói miễn phí khoảng năm trăm mê-ga-bai, đủ để chạy thử và đón những người dùng đầu tiên.", "office",
      A("hung", 480, "stand", "blank"),
      N("Gói miễn phí", [["Supabase", "500 MB"], ["MongoDB Atlas", "512 MB"], ["Firebase", "có hạn mức"]], 960, 140, 640, 3, at="gói miễn phí"),
      FX("ĐỦ CHẠY THỬ", 1500, 860, 0.8, at="đủ để chạy thử"))

f.add("Làm nhanh", "Những việc khó như đăng nhập bằng Gu-gồ hay thanh toán, đừng tự viết. Dùng dịch vụ có sẵn, vừa an toàn hơn, vừa đỡ mất hàng tuần.", "office",
      A("boy", 480, "stand", "happy"),
      L("Dùng đồ có sẵn", ["Đăng nhập bằng Google", "Thanh toán"], 920, 140, 760, "check", at="Những việc khó",
        at_lines=["đăng nhập bằng Gu-gồ", "thanh toán"]),
      S(0, "Khỏi tự viết!", at="vừa đỡ mất hàng tuần"))

f.add("Nguyên tắc", "Nguyên tắc của mình: cái gì có bản miễn phí thì chọn trước. Khi app có người dùng thật, đông lên rồi mới nâng cấp và trả tiền.", "plain",
      A("boy", 480, "point", "smirk"),
      BIG("MIỄN PHÍ TRƯỚC", 140, at="bản miễn phí"),
      BIG("ĐÔNG RỒI MỚI TRẢ TIỀN", 310, at="đông lên", bg="#7dd3fc"))

f.add("Nguyên tắc", "Nhưng gói miễn phí có giới hạn. Có nơi tạm dừng khi lâu không dùng, có nơi dừng khi hết hạn mức trong ngày. Hãy đọc kỹ giới hạn trước khi chọn.", "office",
      A("boy", 480, "stand", "worried"),
      L("Đọc kỹ giới hạn", ["Tạm dừng khi lâu không dùng", "Dừng khi hết hạn mức ngày"], 920, 140, 860, "x", at="gói miễn phí có giới hạn",
        at_lines=["tạm dừng khi lâu không dùng", "dừng khi hết hạn mức trong ngày"]))

f.add("Tên miền", "Tiếp theo là tên miền, địa chỉ trên mạng, ví dụ tên app chấm com. Không bắt buộc, nhưng rất tiện cho trang giới thiệu và chính sách quyền riêng tư.", "street",
      A("boy", 480, "point", "happy"),
      FX("tenapp.com", 1300, 300, 1.2, at="tên app chấm com"),
      L("Dùng cho", ["Trang giới thiệu", "Chính sách quyền riêng tư"], 820, 580, 800, "dot", at="rất tiện cho",
        at_lines=["trang giới thiệu", "chính sách quyền riêng tư"]))

f.add("Tên miền", "Một tên miền chấm com giá khoảng mười đến hai mươi đô mỗi năm. Nhớ gia hạn đúng hạn, kẻo mất luôn địa chỉ.", "street",
      A("boy", 480, "stand", "happy"),
      P("money", 1050, 640, 1.6, "10–20$/năm", at="mười đến hai mươi đô"),
      S(0, "Nhớ gia hạn nhé!", at="Nhớ gia hạn"))

f.add("Phí cửa hàng", "Giờ tới phí tài khoản nhà phát triển. Gu-gồ Plây thu hai mươi lăm đô, đóng một lần duy nhất. Ép-pồ thu chín mươi chín đô, và đóng mỗi năm.", "corner",
      A("boy", 480, "stand", "worried"),
      BIG("PHÍ TÀI KHOẢN", 140, at="phí tài khoản"),
      P("money", 1050, 650, 1.5, "Google Play 25$ một lần", at="hai mươi lăm đô"),
      P("money", 1500, 650, 1.5, "Apple 99$/năm", at="chín mươi chín đô"))

f.add("Phí cửa hàng", "Cộng lại năm đầu chừng một trăm ba mươi lăm đô, nếu máy chủ và kho dữ liệu vẫn dùng gói miễn phí. Chỉ làm Android thì còn chưa tới bốn mươi đô.", "office",
      A("boy", 480, "stand", "happy"),
      N("Chi phí năm đầu", [["Google Play", "25$"], ["Apple", "99$"], ["Tên miền", "~12$"], ["Tổng", "~135$"]], 960, 130, 640, -3, at="Cộng lại năm đầu"),
      FX("ANDROID: <40$", 1560, 860, 0.8, at="chưa tới bốn mươi đô", color="#86efac"))

f.add("Kiểm thử", "Trước khi nộp, hãy thử app trên điện thoại thật, càng nhiều dòng máy càng tốt. Máy bạn chạy ổn chưa chắc máy người khác chạy ổn.", "office",
      A("girl", 480, "stand", "worried"),
      P("phone", 950, 650, 1.3, at="trên điện thoại thật"),
      P("phone", 1150, 650, 1.3, at="càng nhiều dòng máy"),
      FX("LỖI!", 1560, 330, 0.9, at="chưa chắc máy người khác"))

f.add("Nộp app", "Có tài khoản rồi, bạn nộp app lên kèm ảnh chụp màn hình, mô tả và chính sách quyền riêng tư. Cửa hàng sẽ duyệt, nếu bị từ chối thì sửa rồi nộp lại.", "office",
      A("boy", 480, "stand", "worried"),
      L("Hồ sơ nộp lên", ["Ảnh chụp màn hình", "Mô tả", "Chính sách quyền riêng tư"], 920, 140, 820, "check", at="bạn nộp app lên",
        at_lines=["ảnh chụp màn hình", "mô tả", "chính sách quyền riêng tư"]),
      FX("BỊ TỪ CHỐI!", 1500, 860, 0.85, at="bị từ chối", color="#fca5a5"))

f.add("Sau ra mắt", "Ra mắt không phải đích cuối. Bạn sẽ phải sửa lỗi, cập nhật khi điện thoại ra phiên bản mới, và nghe người dùng góp ý để app tốt hơn mỗi tuần.", "office",
      A("hung", 480, "stand", "tired"),
      L("Sau khi ra mắt", ["Sửa lỗi", "Cập nhật theo điện thoại mới", "Nghe người dùng góp ý"], 920, 140, 820, "check", at="Ra mắt không phải đích cuối",
        at_lines=["sửa lỗi", "cập nhật khi điện thoại ra phiên bản mới", "nghe người dùng góp ý"]))

f.add("Tóm lại", "Tóm lại quy trình: ý tưởng, vẽ giấy, làm app, làm máy chủ và kho dữ liệu, thử nghiệm, rồi nộp lên cửa hàng.", "plain",
      A("boy", 340, "wave", "happy", s=0.9),
      L("Quy trình", ["1. Ý tưởng", "2. Vẽ giấy", "3. Làm app", "4. Máy chủ + kho dữ liệu", "5. Thử nghiệm", "6. Nộp lên cửa hàng"], 760, 110, 900, "check", at="Tóm lại quy trình",
        at_lines=["ý tưởng", "vẽ giấy", "làm app", "làm máy chủ và kho dữ liệu", "thử nghiệm", "nộp lên cửa hàng"]))

f.add("Cuối", "Nghe thì dài, nhưng bạn không cần làm hết cùng lúc. Bắt đầu từ bản nhỏ nhất, dùng gói miễn phí, rồi lớn dần cùng người dùng.", "bedroom",
      A("boy", 480, "wave", "happy"),
      S(0, "Bắt đầu từ bản nhỏ!", at="Bắt đầu từ bản nhỏ nhất"),
      P("heart", 1300, 440, 1.4, at="lớn dần cùng người dùng"))

f.add("Hết", "Một ý tưởng, vài khoản phí nhỏ, và bắt đầu thật nhỏ.", "night",
      A("boy", 960, "wave", "happy", s=1.2),
      BIG("Ý TƯỞNG + VÀI KHOẢN PHÍ NHỎ", 140, at="vài khoản phí nhỏ"),
      BIG("BẮT ĐẦU THẬT NHỎ", 310, at="bắt đầu thật nhỏ", bg="#7dd3fc"))

f.save("lam-app-mobile")

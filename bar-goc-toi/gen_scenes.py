import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from doodle_dsl import *

f = Film("Góc khuất sau quầy bar: một tháng của Mai", "Góc tối · quán bar",
         "quirky playful pizzicato and marimba with a mischievous dark twist, light bass, 105 bpm, cartoon suspense, no vocals",
         brief="Truyện hư cấu, giọng hài đen, nhân vật người que. Mai (20 tuổi) thiếu tiền trọ, được anh Hưng (người quen của bạn Vy) giới thiệu làm phục vụ bar. "
               "Mai bấm bụng làm một tháng, gặp khách gạ gẫm, bị phạt vô lý, bị rủ đi riêng 'vài triệu'; cuối cùng cô từ chối, nghỉ việc và gửi lời cảnh báo. Không cảnh nhạy cảm.")

f.add("Ngày 0", "Hai mươi tuổi, ví còn bốn chục nghìn. Có người bảo: làm ở bar đi, lương cao lắm. Nghe có đáng tin không?", "bedroom",
      A("girl", 480, "stand", "worried"),
      S(0, "Ví còn đúng 40 nghìn!", at="ví còn"),
      P("money", 1300, 700, 1.2, "40k", at="bốn chục nghìn"),
      L("Hạn cuối tháng", ["Tiền trọ", "Tiền điện", "Mì gói"], 1000, 130, 620, "x", at="lương cao lắm"))

f.add("Ngày 1", "Mai vừa nghỉ học một kỳ để đi làm. Quán trà sữa trả lương vừa đủ ăn mì, còn tiền trọ thì cứ trễ hạn từng ngày.", "drinkshop",
      A("girl", 480, "carry", "tired", hold="cup"),
      S(0, "Mì gói ngon thật... lần thứ ba mươi", at="ăn mì"),
      N("Tiền trọ", [["Hạn đóng", "ngày 5"], ["Còn thiếu", "2tr8"]], 1000, 160, 540, 3, at="tiền trọ"))

f.add("Ngày 2", "Cô bạn Vy kể: anh Hưng, người quen của Vy, đang tìm phục vụ cho một quán bar. Chỉ bưng bê thôi, lương mười triệu một tháng, gấp đôi chỗ cũ.", "drinkshop",
      A("vy", 480, "wave", "grin"), A("girl", 1440, "stand", "worried", flip=True, then={"face": "happy", "pose": "hands_up", "at": "gấp đôi chỗ cũ"}),
      S(0, "Chỉ bưng bê thôi mà!", at="Chỉ bưng bê thôi"),
      S(1, "Thật hả?", at="mười triệu một tháng"),
      P("money", 960, 560, 1.3, "10tr", at="gấp đôi chỗ cũ"))

f.add("Ngày 3", "Anh Hưng gặp Mai ở quán cà phê, cười rất hiền: em xinh thế này làm bar là hợp rồi. Mai cười gượng, chưa hiểu câu đó nghĩa là gì.", "drinkshop",
      A("hung", 480, "wave", "smirk"), A("girl", 1440, "stand", "worried", flip=True),
      S(0, "Em xinh thế này, hợp làm bar!", at="em xinh thế này"),
      S(1, "Câu đó nghĩa là sao nhỉ?", at="chưa hiểu", think=True))

f.add("Ngày 4", "Mai tự nhủ: bấm bụng làm đúng một tháng, lấy tiền trọ rồi nghỉ. Một tháng thôi mà, ai chẳng chịu được.", "bedroom",
      A("girl", 480, "phone", "blank"),
      L("Kế hoạch của Mai", ["Làm đúng một tháng", "Lấy tiền trọ", "Nghỉ ngay"], 920, 140, 780, "check", at="đúng một tháng"),
      S(0, "Một tháng thôi mà…", at="ai chẳng chịu được", think=True))

f.add("Ngày 5", "Quán bar nằm trong một con hẻm nhỏ, đèn tím nhấp nháy, nhạc to đến mức Mai phải đọc khẩu hình để hiểu người ta nói gì.", "street",
      A("girl", 560, "walk", "worried"),
      FX("BUM BUM", 1380, 300, 1.0, at="nhạc to"),
      S(0, "Gì cơ? Em không nghe!", at="đọc khẩu hình"))

f.add("Ngày 5", "Ngày đầu đi làm, Mai được phát bộ đồng phục hơi ngắn, hơi chật. Nhân viên cũ bảo: quen dần thôi em.", "bar",
      A("girl", 480, "shrug", "worried"), A("friend", 1440, "wave", "smirk", flip=True),
      S(0, "Hơi ngắn... hơi chật...", at="hơi ngắn"),
      S(1, "Quen dần thôi em.", at="quen dần thôi"))

f.add("Ngày 5", "Quản lý dặn ba điều: cười thật tươi, đừng cãi khách, và ai mời uống thì cứ uống một chút cho vui.", "bar",
      L("Luật của quán", ["Cười thật tươi", "Đừng cãi khách", "Khách mời thì uống"], 640, 130, 640, "dot", at="ba điều"),
      A("bossf", 1560, "point", "smirk", s=1.25, flip=True))

f.add("Tuần 1", "Tuần đầu, Mai bưng khay đến sưng cả chân. Lương mỗi đêm bốn trăm nghìn, cô nhẩm tính mà thấy mình giàu to.", "bar",
      A("girl", 480, "carry", "happy", hold="tray"),
      P("money", 1300, 650, 1.3, "400k", at="bốn trăm nghìn"),
      S(0, "Mình giàu to rồi!", at="giàu to"))

f.add("Tuần 2", "Nhưng bàn góc cứ réo riêng: em Mai ơi, đặt khay xuống ngồi chơi với anh một lát. Mai viện cớ bận, và cười.", "bar",
      A("girl", 480, "carry", "worried", hold="tray"), A("customer", 1440, "wave", "smirk", flip=True),
      S(1, "Em Mai ơi, ngồi chơi với anh!", at="em Mai ơi"),
      S(0, "Dạ em đang bận ạ!", at="viện cớ bận"))

f.add("Tuần 2", "Có anh khách bảo: ngồi với anh một tiếng, anh boa hai trăm. Mai lắc đầu. Anh ta gật đầu rất lịch sự, rồi gọi quản lý.", "bar",
      A("girl", 480, "shrug", "worried"), A("customer", 1440, "reach", "grin", flip=True),
      S(1, "Ngồi với anh, boa hai trăm!", at="ngồi với anh một tiếng"),
      P("money", 960, 600, 1.2, "200k", at="boa hai trăm"),
      S(0, "Dạ không ạ.", at="Mai lắc đầu"))

f.add("Tuần 2", "Quản lý kéo Mai ra hành lang: em ơi, khách là thượng đế, ngồi uống nước thôi mà, có mất gì đâu.", "corridor",
      A("girl", 480, "shrug", "sad"), A("bossf", 1440, "point", "smirk", flip=True),
      S(1, "Khách là thượng đế, có mất gì đâu em!", at="khách là thượng đế"))

f.add("Tuần 2", "Tối đó Mai nhắn kể cho Vy nghe. Vy sốc lắm: tao đâu có biết, anh Hưng chỉ bảo là bưng bê thôi mà.", "bedroom",
      A("girl", 480, "phone", "sad"),
      C("Vy", [["out", "Vy ơi, quán này lạ lắm"], ["in", "Hả? Tao đâu có biết"], ["in", "Anh Hưng bảo bưng bê thôi mà"]], 1000, 120, at="Mai nhắn kể", at_lines=["Mai nhắn kể", "tao đâu có biết", "chỉ bảo là bưng bê"]))

f.add("Tuần 3", "Sau này Mai mới biết: mỗi cô gái anh Hưng đưa vào làm, anh nhận năm trăm nghìn tiền giới thiệu.", "office",
      A("hung", 480, "stand", "smirk", hold="envelope"),
      S(0, "Giới thiệu là có quà!", at="anh Hưng"),
      N("Tiền giới thiệu", [["Mỗi người", "500k"], ["Đưa 4 người", "2tr"], ["Mai nhận", "0đ"]], 940, 150, 580, -3, at="năm trăm nghìn"))

f.add("Tuần 3", "Tuần thứ ba, một khách sộp đưa phong bì: đi ăn khuya với anh, ba triệu. Chỉ ăn khuya thôi, anh nói, rồi nháy mắt.", "bar",
      A("girl", 480, "stand", "shock"), A("customer", 1440, "reach", "wink", flip=True),
      P("envelope", 960, 560, 1.4, "3tr", at="phong bì"),
      S(1, "Chỉ ăn khuya thôi mà!", at="Chỉ ăn khuya thôi"))

f.add("Tuần 3", "Ba triệu bằng gần mười ngày lương của Mai. Cô nhìn phong bì lâu đến mức ly bia trên khay tan hết đá.", "bar",
      A("girl", 560, "carry", "worried", hold="beer"),
      P("money", 1300, 560, 1.4, "3tr", at="Ba triệu"),
      S(0, "Gần mười ngày lương...", at="gần mười ngày", think=True))

f.add("Tuần 3", "Trong đầu Mai có hai giọng nói. Giọng thứ nhất bảo: một lần thôi, xong tiền trọ ngay. Giọng thứ hai hỏi: một lần thôi á? Chắc chưa?", "corner",
      A("girl", 960, "shrug", "worried"),
      P("check", 420, 640, 1.2, at="Giọng thứ nhất"),
      S(0, "Một lần thôi, xong tiền trọ!", at="Giọng thứ nhất", think=True),
      P("x", 1500, 640, 1.2, at="Giọng thứ hai"),
      S(0, "Một lần thôi á? Chắc chưa?", at="Giọng thứ hai", think=True))

f.add("Tuần 3", "Cô đẩy phong bì lại. Khách cười nhạt: em chưa hiểu chuyện rồi. Hôm sau, Mai bị xếp trực ca khuya ba ngày liền.", "bar",
      A("girl", 480, "point", "sad"), A("customer", 1440, "stand", "smirk", flip=True),
      S(1, "Em chưa hiểu chuyện rồi.", at="Khách cười nhạt"),
      N("Lịch trực", [["Thứ 2", "ca khuya"], ["Thứ 3", "ca khuya"], ["Thứ 4", "ca khuya"]], 640, 150, 460, 3, at="ba ngày liền"))

f.add("Tuần 3", "Mấy đồng nghiệp cũ nhìn Mai như nhìn người sắp trượt chân. Ai cũng từng được mời, và ai cũng có một lý do để gật đầu.", "corridor",
      A("friend", 400, "shrug", "sad"), A("girl", 1500, "stand", "worried", flip=True),
      S(0, "Ai cũng từng như em.", at="từng được mời"),
      L("Lý do để gật đầu", ["Tiền trọ", "Tiền thuốc cho mẹ", "Học phí"], 760, 150, 520, "dot", at="một lý do"))

f.add("Tuần 4", "Góc tối ở đây không ồn ào. Nó chỉ là những câu nhỏ nhẹ, và những khoản phạt trừ lương rất vô lý.", "corner",
      A("girl", 480, "slump", "tired"),
      L("Các khoản phạt", ["Đi trễ: -200k", "Làm vỡ ly: -300k", "Khách không vui: -500k"], 900, 130, 820, "x", at="khoản phạt"))

f.add("Cuối tháng", "Cuối tháng, bảng lương hiện ra: bảy triệu. Đủ tiền trọ, còn dư tiền ăn. Mai đếm đi đếm lại mà lòng nhẹ hẳn.", "bedroom",
      A("girl", 480, "hands_up", "happy"),
      N("Bảng lương", [["Lương", "10.000k"], ["Phạt", "-2.400k"], ["Ăn ca", "-600k"], ["Còn lại", "7.000k"]], 1000, 130, 560, -3, at="bảng lương hiện ra"),
      S(0, "Đủ tiền trọ rồi!", at="Đủ tiền trọ"))

f.add("Tháng 2", "Anh Hưng nhắn: sang tháng lương lên, tip dày hơn nữa. Cứ ở lại đi em, mấy anh khách quý rất mến em.", "bedroom",
      A("girl", 480, "phone", "worried"),
      C("Anh Hưng", [["in", "Sang tháng lương lên nha em"], ["in", "Mấy anh khách quý mến em lắm"], ["out", "Dạ... để em nghĩ ạ"]], 1000, 120, at="Anh Hưng nhắn", at_lines=["sang tháng lương lên", "mấy anh khách quý", None]))

f.add("Tháng 2", "Mai thử hỏi về hợp đồng lao động. Quản lý phẩy tay: hợp đồng làm gì, em cứ tin anh Hưng là xong.", "office",
      A("girl", 480, "point", "worried"), A("bossf", 1440, "wave", "smirk", flip=True),
      P("x", 960, 560, 1.3, at="hợp đồng lao động"),
      S(1, "Hợp đồng làm gì, tin anh Hưng!", at="hợp đồng làm gì"))

f.add("Tháng 2", "Mai chợt nhận ra: cái bẫy này không cần ai ép. Chỉ cần mỗi tháng, cô lại thiếu thêm một chút tiền.", "night",
      A("girl", 960, "stand", "blank", s=1.1),
      BIG("THIẾU TIỀN LÀ CÁI BẪY", 150, at="cái bẫy", bg="#ff9ecd"),
      S(0, "Mình thiếu tiền nên mới ở lại.", at="Chỉ cần mỗi tháng", think=True))

f.add("Ngày 31", "Cô viết đơn nghỉ bằng cây bút bi, tay hơi run. Quản lý đọc xong chỉ hỏi: em chắc chứ? Ngoài kia kiếm tiền đâu dễ.", "office",
      A("girl", 480, "reach", "worried", hold="envelope"), A("bossf", 1440, "stand", "smirk", flip=True),
      N("Đơn xin nghỉ", [["Em xin nghỉ việc"]], 700, 170, 440, 2, at="viết đơn nghỉ"),
      S(1, "Em chắc chứ? Ngoài kia đâu dễ!", at="em chắc chứ"))

f.add("Ngày 31", "Mai chắc. Cô chụp lại bảng lương, lưu tin nhắn, rồi nhắn cho Vy một câu: đừng giới thiệu ai vào đó nữa.", "bedroom",
      A("girl", 480, "phone", "happy"),
      C("Vy", [["out", "Đừng giới thiệu ai vào đó nữa nha"], ["in", "Ơ có chuyện gì vậy?"], ["out", "Gặp rồi tao kể hết!"]], 1000, 120, at="chụp lại bảng lương", at_lines=["đừng giới thiệu ai", None, None]))

f.add("03:00", "Ra khỏi quán lúc ba giờ sáng, gió lạnh mà dễ thở lạ. Trong ví còn bảy triệu, và còn nguyên cái tên của mình.", "street",
      A("girl", 760, "walk", "happy"),
      S(0, "Dễ thở thật!", at="dễ thở lạ"),
      P("money", 1450, 700, 1.4, "7tr", at="bảy triệu"))

f.add("Bài học", "Nếu có người quen mời bạn vào chỗ lương cao đến khó tin, hãy hỏi ba câu: việc là gì, ai trả lương, và có được từ chối không.", "office",
      A("girl", 480, "wave", "happy"),
      L("Ba câu hỏi cần hỏi", ["Việc chính là gì?", "Ai trả lương, bằng gì?", "Mình có được từ chối không?"], 860, 130, 900, "check", at="ba câu"))

f.add("Hết", "Việc nào cũng có giá. Chỉ cần đừng để cái giá phải trả, là chính bạn.", "night",
      A("girl", 960, "wave", "happy", s=1.2),
      BIG("VIỆC NÀO CŨNG CÓ GIÁ", 140, at="Việc nào cũng có giá"),
      BIG("ĐỪNG ĐỂ GIÁ LÀ CHÍNH BẠN", 310, at="đừng để cái giá", bg="#ff9ecd"))

f.save("bar-goc-toi")

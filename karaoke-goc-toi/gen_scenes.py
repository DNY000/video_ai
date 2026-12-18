import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from doodle_dsl import *

f = Film("Góc khuất phòng hát: ba tháng của Nam", "Góc tối · quán hát",
         "quirky playful ukulele and pizzicato with a mischievous dark twist, light percussion, 110 bpm, cartoon suspense, no vocals",
         brief="Truyện hư cấu, giọng hài đen, nhân vật người que. Nam (21 tuổi, sinh viên năm hai) đi làm phục vụ quán karaoke: bị dạy ghi bill thổi phồng, ép rượu, "
               "bị khách ép uống, bị đổ lỗi, bị trừ lương, không có hợp đồng; công an kiểm tra thì ông chủ biến mất. Nam ghi lại bằng chứng, nghỉ đúng thủ tục và sang chỗ có hợp đồng. Không cảnh nhạy cảm.")

f.add("01:00", "Một giờ sáng, phòng hạng sang gọi thêm mười thùng bia. Mà cả phòng, chỉ có ba người. Chuyện gì đang xảy ra vậy?", "karaoke",
      A("boy", 480, "carry", "shock", hold="tray"), A("customer", 1440, "wave", "drunk", flip=True),
      S(1, "Mười thùng! Nhanh lên em!", at="gọi thêm mười thùng"),
      FX("3 NGƯỜI?!", 960, 280, 0.9, at="chỉ có ba người"))

f.add("Ngày 1", "Nam hai mươi mốt tuổi, sinh viên năm hai, đi làm phục vụ phòng hát. Lương cứng bảy triệu, cộng thêm tip, nghe cũng ra dáng người lớn.", "karaoke",
      A("boy", 480, "stand", "happy"),
      P("money", 1300, 650, 1.3, "7tr+tip", at="Lương cứng bảy triệu"),
      S(0, "Người lớn rồi nhé!", at="ra dáng người lớn"))

f.add("Ngày 1", "Ngày đầu, quản lý dạy ba bài học nghề. Bài một: ghi bill cho thật dày. Khách say thì ghi thêm hai chục khăn lạnh, ai mà kiểm.", "office",
      A("boy", 480, "stand", "blank"),
      S(0, "Hai chục khăn lạnh á?", at="Bài một"),
      N("Bill phòng chín", [["Bia", "10 thùng"], ["Khăn lạnh", "20 cái"], ["Khách thật", "3 người"]], 1000, 150, 600, -3, at="ghi bill cho thật dày"))

f.add("Ngày 3", "Bài hai: đẩy rượu. Khách gọi một chai thì khuyên thêm ba chai, vì mỗi chai bán được, nhân viên ăn hoa hồng mười phần trăm.", "karaoke",
      A("boy", 480, "point", "smirk"),
      S(0, "Anh lấy thêm chai nữa nhé?", at="khuyên thêm ba chai"),
      P("bottle", 1300, 640, 1.5, at="mỗi chai bán được"),
      FX("+10%", 1400, 300, 0.8, at="hoa hồng", color="#86efac"))

f.add("Ngày 5", "Bài ba, quan trọng nhất: phòng nào có chuyện gì, nhân viên cũng không thấy gì. Có phòng khách gói thứ gì đó trong khăn giấy, Nam chỉ biết bưng nước vào.", "corridor",
      A("boy", 480, "shrug", "blank"),
      S(0, "Mình không thấy gì cả...", at="không thấy gì", think=True),
      P("warning", 1300, 560, 1.4, at="gói thứ gì đó"))

f.add("Ngày 6", "Bữa ăn ca là một tô mì và một lời xin lỗi vì hết trứng. Nam ăn nhanh hơn cả lúc chạy khay, vì mười phút sau là hết giờ nghỉ.", "office",
      A("boy", 480, "stand", "tired"),
      S(0, "Hết trứng... lần nữa", at="hết trứng"),
      P("clock", 1300, 600, 1.5, at="mười phút sau"))

f.add("Ngày 7", "Đêm thứ bảy, ba mươi phòng cùng sáng đèn. Nam chạy như con thoi, bưng chục khay, nghe mười bài hát cùng lúc.", "corridor",
      A("boy", 960, "run", "tired"),
      FX("30 PHÒNG!", 1480, 300, 0.9, at="ba mươi phòng"),
      S(0, "Mười bài hát một lúc...", at="nghe mười bài", think=True))

f.add("Ngày 9", "Khách bàn lớn say rồi, ôm vai Nam bắt hát chung. Nam cười gượng, vì khách hát hay hay dở thì khách luôn đúng.", "karaoke",
      A("boy", 480, "stand", "worried"), A("customer", 1440, "wave", "drunk", flip=True),
      P("mic", 960, 600, 1.5, at="ôm vai"),
      S(1, "Hát với anh đi em!", at="bắt hát chung"))

f.add("Ngày 10", "Khách làm vỡ ly thì khách cười xin lỗi. Nam làm vỡ ly thì Nam trả tiền, ba chục nghìn một cái, kèm một bài giảng về tinh thần trách nhiệm.", "karaoke",
      A("boy", 480, "hands_up", "shock", then={"face": "sad", "pose": "slump", "at": "Nam trả tiền"}), A("customer", 1440, "wave", "grin", flip=True),
      FX("XOẢNG!", 960, 300, 0.9, at="vỡ ly"),
      S(1, "Hihi, xin lỗi nha!", at="cười xin lỗi"),
      S(0, "Em xin lỗi ạ...", at="Nam trả tiền"))

f.add("Ngày 12", "Có khách bảo: uống với anh một ly, anh boa một trăm. Nam uống một ly, rồi hai, rồi ba, cho đến khi nhà vệ sinh thành bạn thân.", "karaoke",
      A("boy", 480, "stand", "worried", then={"face": "drunk", "pose": "hands_up", "at": "rồi ba"}), A("customer", 1440, "reach", "smirk", flip=True),
      S(1, "Uống đi, anh boa!", at="uống với anh"),
      P("money", 960, 560, 1.3, "100k", at="boa một trăm"))

f.add("Ngày 14", "Ca đêm ngủ ba tiếng, sáng ra Nam ngủ gục trong giảng đường, tỉnh dậy thì lớp đã tan, mà bài thi thì sắp đến.", "office",
      A("boy", 480, "slump", "sleep"),
      P("zzz", 800, 420, 1.5, at="ngủ gục"),
      P("clock", 1400, 600, 1.4, at="bài thi"),
      S(0, "Thi môn gì nhỉ...", at="sắp đến", think=True))

f.add("Ngày 16", "Rồi một đêm, khách phát hiện bill bị ghi thừa, quát ầm lên. Quản lý lập tức quay sang Nam: em ghi nhầm rồi, trừ lương em.", "karaoke",
      A("boy", 400, "stand", "shock", s=1.1), A("boss", 960, "stand", "angry", s=1.1), A("customer", 1520, "point", "angry", s=1.1, flip=True),
      S(2, "Sao bill dày thế này!", at="quát ầm"),
      S(1, "Em ghi nhầm, trừ lương!", at="em ghi nhầm"))

f.add("Ngày 16", "Bill do chính quản lý dặn ghi thêm, mà người bị trừ lại là Nam. Ba trăm nghìn, tức là mất trắng một đêm đi làm.", "office",
      A("boy", 480, "slump", "sad"),
      N("Bảng phạt", [["Ghi nhầm bill", "-300k"], ["Người chịu", "Nam"]], 940, 150, 580, 3, at="Ba trăm nghìn"),
      S(0, "Cả đêm công cốc...", at="một đêm đi làm", think=True))

f.add("Ngày 18", "Tiền boa của khách phải chia theo luật riêng: mười phần của nhân viên, chín mươi phần của quán, gọi là phí giữ hòa khí.", "office",
      A("boy", 480, "shrug", "shock"),
      N("Chia tiền boa", [["Nhân viên", "10%"], ["Quán", "90%"], ["Tên gọi", "phí hòa khí"]], 940, 150, 600, -3, at="chia theo luật riêng"),
      S(0, "Hòa khí đắt thật...", at="giữ hòa khí", think=True))

f.add("Ngày 20", "Anh Tú, nhân viên lâu năm, mách nhỏ: em chia tip cho quản lý, quản lý vui thì xếp phòng sộp cho em.", "corridor",
      A("boy", 480, "stand", "worried"), A("hung", 1440, "wave", "smirk", flip=True),
      S(1, "Chia tip là yên thân!", at="chia tip"),
      P("envelope", 960, 600, 1.3, at="quản lý vui"))

f.add("Ngày 22", "Nam hiểu ra: ở đây ai cũng sống bằng chút mánh nhỏ. Người thật thà thì được trả công bằng những cái phạt.", "karaoke",
      A("boy", 480, "shrug", "blank"),
      L("Luật ngầm", [{"text": "Ghi dày bill: có tip", "icon": "check"}, {"text": "Giữ thật thà: bị phạt", "icon": "x"}], 900, 150, 820, "dot", at="chút mánh", at_lines=["chút mánh", "những cái phạt"]))

f.add("Ngày 24", "Hạnh, người cùng ca với Nam, bỏ việc giữa đêm. Cô chỉ để lại một mảnh giấy với ba chữ: chạy đi Nam.", "corridor",
      A("boy", 480, "reach", "shock", hold="envelope"),
      S(0, "Chạy... đi đâu?", at="bỏ việc giữa đêm"),
      N("Mảnh giấy", [["Chạy đi Nam!"]], 900, 170, 540, -4, at="mảnh giấy"))

f.add("Ngày 25", "Mẹ gọi điện hỏi: con làm ở đâu mà khuya thế? Nam nói dối: dạ, quán cà phê ạ. Mẹ tin ngay, vì con trai mẹ luôn ngoan.", "bedroom",
      A("boy", 480, "phone", "worried"),
      C("Mẹ", [["in", "Con làm ở đâu mà khuya thế?"], ["out", "Dạ quán cà phê ạ"], ["in", "Ngoan quá, nhớ ăn cơm nhé"]], 1000, 120, at="Mẹ gọi điện", at_lines=["con làm ở đâu", "quán cà phê ạ", "Mẹ tin ngay"]))

f.add("Ngày 28", "Rồi một đêm, công an kiểm tra đột xuất. Ông chủ biến mất, quản lý cũng biến mất. Chỉ còn nhân viên đứng xếp hàng.", "corridor",
      A("boy", 480, "hands_up", "shock"), A("guard", 1440, "point", "angry", flip=True),
      FX("KIỂM TRA!", 960, 280, 0.9, at="kiểm tra đột xuất"),
      S(0, "Ủa... sếp đâu rồi?", at="biến mất"))

f.add("Ngày 28", "Người ta hỏi hợp đồng lao động, Nam không có. Hỏi bảo hiểm, cũng không. Hỏi lương ghi ở đâu, Nam chỉ vào miệng ông quản lý.", "office",
      A("boy", 480, "shrug", "worried"), A("guard", 1500, "stand", "blank", s=1.2, flip=True),
      L("Giấy tờ của Nam", ["Hợp đồng lao động", "Bảo hiểm", "Bảng lương"], 760, 140, 560, "x", at="hợp đồng lao động"))

f.add("Ngày 29", "Đêm đó Nam không ngủ được. Anh nhìn lại ba tháng: gầy đi sáu ký, nợ hai tín chỉ, và ví thì vẫn mỏng như trước.", "bedroom",
      A("boy", 480, "slump", "sad"),
      L("Ba tháng sau", ["Gầy đi 6 ký", "Nợ 2 tín chỉ", "Ví vẫn mỏng"], 920, 140, 760, "x", at="ba tháng"))

f.add("Ngày 30", "Nam làm một việc đơn giản: chụp lại bảng chấm công, lưu tin nhắn, rồi đi tìm chỗ làm có hợp đồng thật.", "bedroom",
      A("boy", 480, "phone", "happy"),
      L("Việc cần làm", ["Chụp bảng chấm công", "Lưu tin nhắn", "Tìm chỗ có hợp đồng"], 920, 140, 800, "check", at="chụp lại"))

f.add("Ngày 31", "Hôm nộp đơn nghỉ, quản lý giữ lại nửa tháng lương. Nam chỉ nói: em ghi lại hết rồi, em sẽ làm đúng thủ tục.", "office",
      A("boy", 480, "stand", "blank"), A("boss", 1440, "point", "angry", flip=True),
      S(1, "Nghỉ là mất nửa tháng lương!", at="giữ lại nửa tháng lương"),
      S(0, "Em ghi lại hết rồi ạ.", at="em ghi lại hết rồi"))

f.add("Tháng sau", "Một tháng sau, Nam làm ở một quán cà phê thật sự. Lương ít hơn một chút, nhưng có hợp đồng, có bảo hiểm, và ngủ ngon.", "drinkshop",
      A("boy", 480, "carry", "happy", hold="cup"),
      L("Quán mới", ["Có hợp đồng", "Có bảo hiểm", "Ngủ ngon"], 920, 140, 700, "check", at="nhưng có hợp đồng"))

f.add("Tháng sau", "Mẹ gọi: con ơi, nay làm ở đâu? Lần này Nam nói thật, và nghe tiếng mẹ cười ở đầu dây.", "bedroom",
      A("boy", 480, "phone", "happy"),
      C("Mẹ", [["in", "Nay con làm ở đâu đó?"], ["out", "Quán cà phê thật mẹ ạ"], ["in", "Ừ, mẹ tự hào về con!"]], 1000, 120, at="Mẹ gọi", at_lines=["nay làm ở đâu", "Nam nói thật", "tiếng mẹ cười"]))

f.add("Bài học", "Ba dấu hiệu quán làm thêm không ổn: không hợp đồng, lương chỉ nói miệng, và phạt vô lý mà không ai giải thích.", "office",
      A("boy", 480, "point", "smirk"),
      L("Ba dấu hiệu đỏ", ["Không có hợp đồng", "Lương chỉ nói miệng", "Phạt vô lý"], 920, 140, 780, "x", at="Ba dấu hiệu"))

f.add("Bài học", "Còn nếu chủ quán bảo ghi thêm cho dày, nghĩa là sớm muộn, người đứng mũi chịu sào sẽ là chính bạn.", "karaoke",
      A("boy", 480, "shrug", "worried"), A("boss", 1440, "stand", "smirk", flip=True),
      S(1, "Ghi thêm cho dày nhé!", at="ghi thêm cho dày"),
      FX("BẠN CHỊU!", 960, 280, 0.9, at="đứng mũi chịu sào"))

f.add("Hết", "Kiếm tiền là chuyện lớn. Nhưng tương lai của bạn còn lớn hơn nhiều.", "night",
      A("boy", 960, "wave", "happy", s=1.2),
      BIG("KIẾM TIỀN LÀ CHUYỆN LỚN", 140, at="Kiếm tiền là chuyện lớn"),
      BIG("TƯƠNG LAI CÒN LỚN HƠN", 310, at="tương lai của bạn", bg="#7dd3fc"))

f.save("karaoke-goc-toi")

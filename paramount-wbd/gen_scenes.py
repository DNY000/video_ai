import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from econ_dsl import *

RED, GREEN, GOLD, TEAL, CREAM, INK = "#b8432f", "#4f7f36", "#e3a82b", "#3f7f7a", "#f7ecc8", "#3a2814"

f = Film("Paramount mua Warner Bros. Discovery: 110 tỷ đô qua từng chặng", "Kinh tế · M&A",
         "tense yet elegant documentary bed, soft pulsing strings and piano, subtle low synth, business thriller feeling, 92 bpm, restrained, no vocals",
         brief="Thương vụ Paramount Skydance mua Warner Bros. Discovery (ký 27/2/2026, hoàn tất 6/10/2026). Kể toàn bộ quá trình: bối cảnh, đấu giá, Netflix rút, cổ đông bỏ phiếu, "
               "các cơ quan duyệt, vụ kiện của các bang, dàn xếp, hoàn tất. Nguồn: Wikipedia (bài tổng hợp có dẫn nguồn), CNBC/NBC/Fox Business (phiên bỏ phiếu 23/4), Bloomberg/TheWrap/Engadget (phí hủy 2,8 tỷ đô), CBS/Inquirer (hoàn tất 6/10).")

# 1
f.add("Mở đầu", "Ngày sáu tháng mười, Paramount mua xong Warner Bros. Discovery, thương vụ khoảng một trăm mười tỷ đô la. Con đường tới đó dài và đầy kịch tính.",
      ICON("calendar", 420, 570, 1.7, at="Ngày sáu tháng mười", label="6/10/2026", ly=135, lsize=36),
      STAT("~110 tỷ đô", "giá trị thương vụ", 1120, 480, 1.1, at="một trăm mười tỷ đô la", w=900),
      BADGE("ĐẤU GIÁ · KIỆN TỤNG · DUYỆT", 1120, 740, 1.05, at="đầy kịch tính", color=RED, fg=CREAM))

# 2
f.add("Hai bên", "Warner Bros. Discovery sở hữu hãng phim Warner, kênh HBO và CNN. Paramount sở hữu hãng phim Paramount và mạng truyền hình CBS. Đều là tên tuổi lớn của Hollywood.",
      ICON("clapper", 520, 540, 1.5, at="hãng phim Warner", label="Warner · HBO · CNN", ly=135, lsize=36),
      ICON("tv", 1400, 540, 1.5, at="mạng truyền hình CBS", label="Paramount · CBS", ly=135, lsize=36),
      T("HOLLYWOOD", 960, 780, 700, 54, at="Hollywood", color=RED))

# 3
f.add("Bối cảnh", "Hãng ra đời từ vụ sáp nhập năm hai nghìn không trăm hai mươi hai, gánh nợ hơn bốn mươi ba tỷ đô la, cổ phiếu mất hơn sáu mươi phần trăm.",
      ICON("building", 360, 560, 1.6, at="ra đời", label="Lập năm 2022", ly=140, lsize=36),
      STAT("43 tỷ đô", "nợ", 960, 470, 1.0, at="hơn bốn mươi ba tỷ đô la", color=RED, w=620),
      ARROW(1480, 520, "down", 1.5, at="cổ phiếu mất", color=RED),
      STAT("−60%", "giá cổ phiếu", 1480, 800, 0.8, at="hơn sáu mươi phần trăm", color=RED, w=480))

# 4
f.add("Tách đôi", "Hãng tuyên bố tách đôi: phim và streaming một bên, truyền hình cáp một bên. Kế hoạch ấy biến phần phim thành món hời ai cũng muốn mua.",
      BADGE("TÁCH ĐÔI", 960, 200, 1.3, at="tách đôi", color=GOLD),
      ICON("clapper", 520, 520, 1.4, at="phim và streaming", label="Phim + Streaming", ly=135, lsize=36),
      ICON("tv", 1400, 520, 1.4, at="truyền hình cáp", label="Kênh truyền hình cáp", ly=135, lsize=36),
      T("MÓN HỜI AI CŨNG MUỐN MUA", 960, 800, 1000, 50, at="món hời", color=RED))

# 5
f.add("Chào giá", "Paramount ra tay trước với ba mức giá liên tiếp: mười chín, hai mươi hai, rồi hai mươi ba rưỡi đô la một cổ phiếu. Cả ba đều bị từ chối.",
      BARS(300, 290, 860, 430, [["Lần 1", 19, GOLD, "$19"], ["Lần 2", 22, GOLD, "$22"], ["Lần 3", 23.5, GOLD, "$23,5"]], max=26, title="Paramount chào giá",
           at="ba mức giá liên tiếp", at_bars=["mười chín", "hai mươi hai", "hai mươi ba rưỡi"]),
      STAMP("BỊ TỪ CHỐI", 1500, 500, 1.0, at="Cả ba đều bị từ chối", rot=-8))

# 6
f.add("Đấu giá", "Warner mở đấu giá. Netflix, Comcast và Paramount đều tham gia. Paramount muốn mua cả công ty bằng tiền mặt, Netflix chỉ muốn mảng phim và streaming.",
      ICON("play", 480, 500, 1.2, at="Netflix", label="Netflix", ly=120, lsize=38),
      ICON("tv", 960, 500, 1.2, at="Comcast", label="Comcast", ly=120, lsize=38),
      ICON("building", 1440, 500, 1.2, at="Paramount đều tham gia", label="Paramount", ly=120, lsize=38),
      T("CẢ CÔNG TY|BẰNG TIỀN MẶT", 1440, 770, 520, 38, at="mua cả công ty bằng tiền mặt", color=RED),
      T("CHỈ PHIM|+ STREAMING", 480, 770, 520, 38, at="chỉ muốn mảng phim và streaming", color=RED))

# 7
f.add("Netflix thắng", "Đầu tháng mười hai, Netflix thắng: mua mảng phim và streaming với tám mươi hai phẩy bảy tỷ đô la, hai mươi bảy phẩy bảy lăm đô la một cổ phiếu.",
      ICON("handshake", 480, 540, 1.7, at="Netflix thắng"),
      STAT("82,7 tỷ đô", "giá trị thương vụ, gồm cả nợ", 1340, 440, 1.0, at="tám mươi hai phẩy bảy tỷ đô la", w=800),
      BADGE("$27,75 / cổ phiếu", 1340, 760, 1.1, at="hai mươi bảy phẩy bảy lăm đô la", color=TEAL, fg=CREAM))

# 8
f.add("Thù địch", "Paramount không bỏ cuộc. Ba ngày sau, họ chào mua thù địch: ba mươi đô la tiền mặt cho cả công ty, gửi thẳng cổ đông, bỏ qua hội đồng quản trị.",
      BADGE("CHÀO MUA THÙ ĐỊCH", 960, 200, 1.2, at="chào mua thù địch", color=RED, fg=CREAM),
      STAT("$30", "tiền mặt / cổ phiếu", 480, 480, 1.1, at="ba mươi đô la tiền mặt", w=640),
      ICON("building", 960, 560, 1.3, at="cho cả công ty", label="Cả Warner", ly=130, lsize=36),
      ICON("doc", 1440, 560, 1.3, at="gửi thẳng cổ đông", label="Gửi thẳng cổ đông", ly=140, lsize=34),
      T("BỎ QUA HỘI ĐỒNG QUẢN TRỊ", 960, 830, 1000, 46, at="bỏ qua hội đồng quản trị", color=RED))

# 9
f.add("Phản ứng", "Hội đồng quản trị Warner từ chối. Paramount kiện ra tòa ở Delaware, đòi công khai thêm thông tin, và dọa đưa người của mình vào hội đồng quản trị.",
      STAMP("TỪ CHỐI", 520, 520, 1.0, at="từ chối", rot=-8),
      ICON("gavel", 960, 540, 1.3, at="kiện ra tòa", label="Tòa Delaware", ly=140, lsize=36),
      ICON("ballot", 1440, 540, 1.3, at="dọa đưa người của mình", label="Đấu phiếu thay HĐQT", ly=140, lsize=34))

# 10
f.add("Đầu năm", "Đầu năm, Netflix đổi sang trả toàn bằng tiền mặt. Nhưng Bộ Tư pháp Mỹ mở điều tra chống độc quyền, khiến thương vụ của Netflix bị chậm lại.",
      BADGE("ĐẦU NĂM 2026", 960, 200, 1.2, at="Đầu năm", color=GOLD),
      BILL(480, 540, 1.1, "27,75", at="toàn bằng tiền mặt", rot=-5, label="Netflix: toàn tiền mặt", ly=150),
      ICON("court", 1000, 540, 1.3, at="Bộ Tư pháp Mỹ", label="Bộ Tư pháp Mỹ", ly=140, lsize=36),
      ICON("hourglass", 1500, 540, 1.3, at="bị chậm lại", label="Chờ thẩm định", ly=140, lsize=36))

# 11
f.add("Độc quyền", "Lý do là quy mô. Netflix cộng HBO Max có thể nắm khoảng ba mươi phần trăm thị trường streaming Mỹ, còn Paramount lập luận thương vụ của mình ít rào cản hơn.",
      ICON("play", 480, 540, 1.4, at="Netflix cộng HBO Max", label="Netflix + HBO Max", ly=140, lsize=34),
      STAT("~30%", "thị trường streaming Mỹ", 1260, 460, 1.2, at="ba mươi phần trăm thị trường streaming Mỹ", w=760),
      BADGE("PARAMOUNT: ÍT RÀO CẢN HƠN", 1260, 760, 0.95, at="ít rào cản hơn", color=GREEN, fg=CREAM))

# 12
f.add("Nâng cược", "Tháng hai, Paramount nâng cược: trả hộ Warner phí hủy hợp đồng hai phẩy tám tỷ đô la cho Netflix, và hứa phí chờ khoảng bảy triệu đô la mỗi ngày nếu chậm.",
      BADGE("THÁNG 2/2026", 960, 200, 1.2, at="Tháng hai", color=GOLD),
      ICON("bag", 560, 540, 1.5, at="phí hủy hợp đồng", label="Phí hủy: 2,8 tỷ đô", ly=140, lsize=34),
      ICON("hourglass", 1360, 540, 1.5, at="phí chờ", label="~7 triệu đô / ngày", ly=140, lsize=34))

# 13
f.add("Cổ đông", "Cổ đông lớn như Pentwater và Ancora công khai ủng hộ Paramount, và dọa đấu phiếu thay hội đồng quản trị nếu Warner không chịu đàm phán.",
      BADGE("PENTWATER · ANCORA", 960, 330, 1.1, at="Pentwater và Ancora", color=GOLD),
      ICON("ballot", 520, 600, 1.5, at="ủng hộ Paramount", label="Cổ đông ủng hộ", ly=140, lsize=36),
      T("DỌA ĐẤU PHIẾU THAY|HỘI ĐỒNG QUẢN TRỊ", 1400, 600, 760, 44, at="dọa đấu phiếu", color=RED))

# 14
f.add("Giờ G", "Ngày mười bảy tháng hai, Netflix cho Warner bảy ngày để nói chuyện với Paramount. Warner cho biết Paramount sẵn sàng trả ít nhất ba mươi mốt đô la.",
      BADGE("17/2/2026", 960, 200, 1.2, at="Ngày mười bảy tháng hai", color=GOLD),
      ICON("hourglass", 540, 540, 1.5, at="bảy ngày", label="7 ngày", ly=140, lsize=38),
      STAT("≥ $31", "mức giá Paramount sẵn sàng trả", 1340, 480, 1.1, at="ba mươi mốt đô la", color=RED, w=760))

# 15
f.add("Netflix rút", "Ngày hai mươi sáu tháng hai, Warner coi đề nghị của Paramount là vượt trội. Netflix có bốn ngày làm việc để nâng giá nhưng từ chối, vì thương vụ không còn hấp dẫn.",
      STAMP("VƯỢT TRỘI", 520, 480, 1.0, at="vượt trội", rot=-6, color=GREEN),
      ICON("calendar", 960, 640, 1.2, at="bốn ngày làm việc", label="4 ngày làm việc", ly=135, lsize=34),
      STAMP("NETFLIX RÚT LUI", 1380, 440, 0.85, at="từ chối", rot=-6, color=INK))

# 16
f.add("Công bố", "Ngày hai mươi bảy tháng hai, Paramount công bố thương vụ: ba mươi mốt đô la tiền mặt mỗi cổ phiếu, cả công ty định giá khoảng một trăm mười tỷ đô la, gồm nợ.",
      BADGE("27/2/2026", 960, 200, 1.2, at="Ngày hai mươi bảy tháng hai", color=GOLD),
      ICON("handshake", 420, 560, 1.4, at="công bố thương vụ"),
      STAT("$31", "tiền mặt / cổ phiếu", 920, 480, 1.1, at="ba mươi mốt đô la tiền mặt", color=GREEN, w=520),
      STAT("~110 tỷ đô", "cả công ty, gồm nợ", 1520, 480, 0.85, at="một trăm mười tỷ đô la", w=800))

# 17
f.add("Đường đi của giá", "Nhìn lại, giá Paramount trả đã tăng hơn sáu mươi phần trăm, từ mười chín lên ba mươi mốt đô la, trong khi Netflix đứng yên ở hai mươi bảy phẩy bảy lăm.",
      BARS(200, 270, 1260, 440, [["Lần 1", 19, GOLD, "$19"], ["Lần 2", 22, GOLD, "$22"], ["Lần 3", 23.5, GOLD, "$23,5"], ["Vòng 1", 25.5, GOLD, "$25,5"],
                                  ["Vòng 2", 26.5, GOLD, "$26,5"], ["Thù địch", 30, RED, "$30"], ["Chốt", 31, RED, "$31"], ["Netflix", 27.75, TEAL, "$27,75"]],
           max=34, title="Giá mỗi cổ phiếu Warner", at="Nhìn lại"),
      T("+63% SO VỚI|LẦN ĐẦU", 1720, 420, 320, 44, at="hơn sáu mươi phần trăm", color=RED))

# 18
f.add("Phí chia tay", "Netflix rút lui nhưng không tay trắng: Paramount trả thay Warner khoản phí hủy hợp đồng hai phẩy tám tỷ đô la.",
      ICON("play", 480, 540, 1.4, at="Netflix rút lui", label="Netflix rút lui", ly=135, lsize=36),
      ICON("bag", 1060, 540, 1.5, at="khoản phí hủy hợp đồng", label="Phí hủy: 2,8 tỷ đô", ly=140, lsize=34),
      STAMP("ĐÃ TRẢ", 1560, 440, 0.95, at="hai phẩy tám tỷ đô la", rot=-8, color=GREEN))

# 19
f.add("Tiền đâu", "Tiền đến từ đâu? Nhà Ellison và quỹ RedBird bỏ vốn chính, còn ngân hàng cho vay khoảng bốn mươi tư rưỡi tỷ đô la.",
      ICON("bag", 520, 540, 1.5, at="Nhà Ellison", label="Ellison + RedBird", ly=140, lsize=36),
      ICON("bank", 1360, 540, 1.5, at="ngân hàng cho vay", label="Nợ vay ~44,5 tỷ đô", ly=140, lsize=36))

# 20
f.add("Vốn vùng Vịnh", "Thêm khoảng hai mươi bốn tỷ đô la đến từ các quỹ quốc gia vùng Vịnh, nhưng họ không có quyền biểu quyết.",
      STAT("~24 tỷ đô", "vốn từ quỹ quốc gia", 480, 460, 1.0, at="hai mươi bốn tỷ đô la", w=760),
      ICON("globe", 1300, 500, 1.4, at="các quỹ quốc gia vùng Vịnh", label="Ả Rập Xê Út · Qatar · UAE", ly=140, lsize=32),
      T("KHÔNG CÓ QUYỀN BIỂU QUYẾT", 960, 800, 1000, 46, at="không có quyền biểu quyết", color=RED))

# 21
f.add("Lời hứa", "Ellison, người đứng đầu Paramount, hứa gộp hai dịch vụ streaming, giữ HBO độc lập và chiếu rạp ít nhất ba mươi phim mỗi năm.",
      ICON("play", 440, 540, 1.3, at="gộp hai dịch vụ streaming", label="Gộp 2 dịch vụ streaming", ly=135, lsize=32),
      ICON("tv", 960, 540, 1.3, at="giữ HBO độc lập", label="HBO độc lập", ly=135, lsize=36),
      STAT("30 phim", "chiếu rạp mỗi năm", 1480, 480, 1.0, at="ba mươi phim mỗi năm", w=560))

# 22
f.add("Phản đối", "Không phải ai cũng yên tâm. Công đoàn biên kịch và các rạp chiếu phim lo phim sẽ ít đi, người làm nghề mất việc. Hơn năm nghìn người đã ký thư ngỏ phản đối.",
      ICON("doc", 440, 540, 1.3, at="Công đoàn biên kịch", label="Công đoàn biên kịch", ly=135, lsize=32),
      ICON("popcorn", 940, 540, 1.3, at="các rạp chiếu phim", label="Rạp chiếu phim", ly=135, lsize=36),
      STAT("5.000+", "chữ ký thư ngỏ phản đối", 1470, 480, 0.95, at="Hơn năm nghìn người", color=RED, w=600))

# 23
f.add("Cổ đông duyệt", "Ngày hai mươi ba tháng tư, cổ đông Warner thông qua việc bán công ty, nhưng bỏ phiếu phản đối gói đãi ngộ của ông Zaslav. Phiếu này chỉ mang tính tư vấn.",
      BADGE("23/4/2026", 960, 200, 1.2, at="Ngày hai mươi ba tháng tư", color=GOLD),
      ICON("ballot", 440, 560, 1.4, at="cổ đông Warner"),
      STAMP("THÔNG QUA", 960, 470, 0.95, at="thông qua việc bán công ty", rot=-6, color=GREEN),
      ICON("bag", 1480, 560, 1.3, at="gói đãi ngộ", label="Phiếu phản đối, không ràng buộc", ly=140, lsize=30))

# 24
f.add("Xin phép", "Rồi đến chặng xin giấy phép. Gần bảy mươi cơ quan trên thế giới xem xét, và ngày mười hai tháng sáu, Bộ Tư pháp Mỹ cũng gật đầu mà không đòi nhượng bộ lớn.",
      ICON("globe", 380, 560, 1.4, at="Gần bảy mươi cơ quan", label="Gần 70 cơ quan duyệt", ly=140, lsize=32),
      BADGE("12/6/2026", 1000, 330, 1.1, at="ngày mười hai tháng sáu", color=GOLD),
      ICON("court", 1000, 580, 1.3, at="Bộ Tư pháp Mỹ", label="Bộ Tư pháp Mỹ", ly=140, lsize=34),
      STAMP("ĐƯỢC DUYỆT", 1550, 540, 0.9, at="gật đầu", rot=-6, color=GREEN))

# 25
f.add("Châu Âu · Anh", "Châu Âu duyệt vào tháng bảy với điều kiện Paramount bán phần của mình trong liên doanh phát hành phim với Universal. Anh duyệt sau đó, buộc giữ độc lập biên tập cho tin tức.",
      ICON("building", 400, 540, 1.3, at="Châu Âu duyệt", label="Châu Âu · tháng 7", ly=135, lsize=34),
      ICON("doc", 960, 540, 1.3, at="bán phần của mình", label="Bán phần liên doanh với Universal", ly=140, lsize=30),
      ICON("news", 1520, 540, 1.3, at="Anh duyệt sau đó", label="Anh: độc lập biên tập", ly=135, lsize=32))

# 26
f.add("Các bang kiện", "Rồi bất ngờ xảy ra. Ngày mười ba tháng bảy, California cùng mười một bang khác kiện chống độc quyền, muốn chặn thương vụ lại.",
      BADGE("13/7/2026", 960, 200, 1.2, at="Ngày mười ba tháng bảy", color=RED, fg=CREAM),
      STAT("12 bang", "cùng đứng đơn kiện", 1340, 470, 1.2, at="mười một bang khác", color=RED, w=700),
      ICON("court", 520, 560, 1.5, at="kiện chống độc quyền"))

# 27
f.add("Lập luận", "Họ cho rằng công ty mới sẽ nắm hơn một phần tư doanh thu phòng vé và truyền hình cáp Mỹ. Công đoàn biên kịch cũng kiện theo.",
      STAT("> 25%", "doanh thu phòng vé và truyền hình cáp Mỹ", 760, 470, 1.2, at="hơn một phần tư", color=RED, w=1000),
      ICON("doc", 1560, 560, 1.4, at="Công đoàn biên kịch", label="Công đoàn kiện theo", ly=135, lsize=32))

# 28
f.add("Lệnh cấm", "Ngày hai mươi tháng bảy, thẩm phán ra lệnh cấm tạm thời, không cho Paramount hoàn tất thương vụ vì có khả năng vi phạm luật chống độc quyền.",
      BADGE("20/7/2026", 960, 200, 1.2, at="Ngày hai mươi tháng bảy", color=GOLD),
      ICON("gavel", 480, 560, 1.5, at="thẩm phán"),
      STAMP("LỆNH CẤM TẠM THỜI", 1300, 520, 0.95, at="lệnh cấm tạm thời", rot=-6, color=RED))

# 29
f.add("Chờ phiên xử", "Paramount hứa chưa hoàn tất khi chưa có phán quyết. Phiên xử xếp vào tháng ba năm sau, và từ tháng mười, mỗi ngày chờ tốn khoảng bảy triệu đô la.",
      ICON("calendar", 460, 540, 1.5, at="Phiên xử", label="Phiên xử: 3/2027", ly=140, lsize=34),
      ICON("hourglass", 960, 540, 1.4, at="từ tháng mười", label="Phí chờ", ly=140, lsize=38),
      STAT("~7 triệu đô", "mỗi ngày chờ", 1500, 470, 0.85, at="bảy triệu đô la", color=RED, w=800))

# 30
f.add("Ngoài tòa", "Cuộc chiến lan ra ngoài tòa. Theo báo chí, Ellison cân nhắc dời trụ sở khỏi California, còn Paramount đòi bên kiện đặt cọc gần hai tỷ đô la. Phía bang gọi đó là tống tiền.",
      ICON("building", 420, 540, 1.4, at="dời trụ sở", label="Dọa rời California", ly=140, lsize=34),
      STAT("1,88 tỷ đô", "Paramount đòi đặt cọc", 1000, 470, 0.95, at="gần hai tỷ đô la", w=700),
      BADGE("PHÍA BANG: “TỐNG TIỀN”", 1480, 760, 0.9, at="tống tiền", color=RED, fg=CREAM))

# 31
f.add("Truyền thông", "Ngày mười bảy tháng chín, Ủy ban Truyền thông Liên bang cấp miễn trừ: nhà đầu tư nước ngoài được nắm gần một nửa vốn nhưng không có quyền biểu quyết.",
      BADGE("17/9/2026", 960, 200, 1.2, at="Ngày mười bảy tháng chín", color=GOLD),
      STAMP("MIỄN TRỪ", 520, 520, 1.0, at="cấp miễn trừ", rot=-6, color=GREEN),
      ICON("globe", 1380, 560, 1.4, at="nhà đầu tư nước ngoài", label="Vốn nước ngoài ~49,5%", ly=140, lsize=34))

# 32
f.add("Dàn xếp", "Đến giữa tháng chín, báo chí đưa tin hai bên đang đàm phán, và ngày hai mươi mốt tháng chín, Paramount đạt thỏa thuận dàn xếp với California và công đoàn biên kịch.",
      TIMELINE(480, 480, [["18/9", "Báo chí: hai bên|đang đàm phán"], ["21/9", "Dàn xếp với California|+ công đoàn", GREEN]], w=960,
               at="giữa tháng chín", at_items=["đang đàm phán", "ngày hai mươi mốt tháng chín"]),
      ICON("handshake", 960, 790, 0.9, at="thỏa thuận dàn xếp"))

# 33
f.add("Thỏa thuận 1", "Thỏa thuận kéo dài năm năm: ít nhất ba mươi phim mỗi năm, chiếu rạp độc quyền bốn mươi lăm ngày, và một phẩy năm tỷ đô la đầu tư vào sản xuất ở Mỹ.",
      ICON("clapper", 380, 560, 1.4, at="Thỏa thuận kéo dài năm năm"),
      CARD("Thỏa thuận 5 năm", [["Số phim phát hành", "≥ 30 / năm"], ["Chiếu rạp độc quyền", "45 ngày"], ["Đầu tư sản xuất ở Mỹ", "1,5 tỷ đô"]], 700, 280, 1000,
           at="ít nhất ba mươi phim mỗi năm", at_lines=["ít nhất ba mươi phim mỗi năm", "bốn mươi lăm ngày", "một phẩy năm tỷ đô la"], rot=-1.5))

# 34
f.add("Thỏa thuận 2", "Công ty phải lập hội đồng độc lập giám sát tin tức của CBS và CNN. Nếu vi phạm, Paramount có thể bị buộc bán một số kênh cáp lớn.",
      ICON("news", 440, 540, 1.4, at="giám sát tin tức", label="CBS + CNN", ly=135, lsize=36),
      ICON("gavel", 960, 540, 1.3, at="Nếu vi phạm", label="Nếu vi phạm", ly=140, lsize=36),
      T("BÁN KÊNH CÁP:|COMEDY CENTRAL, VH1…", 1470, 560, 640, 42, at="bán một số kênh cáp lớn", color=RED))

# 35
f.add("Phê chuẩn", "Ngày ba mươi tháng chín, tòa phê chuẩn thỏa thuận dù nhiều tổ chức phản đối. Sáu ngày sau, ngày sáu tháng mười, thương vụ chính thức hoàn tất.",
      ICON("court", 400, 520, 1.3, at="Ngày ba mươi tháng chín"),
      STAMP("PHÊ CHUẨN", 400, 760, 0.85, at="phê chuẩn thỏa thuận", rot=-6, color=GREEN),
      ICON("calendar", 1300, 520, 1.3, at="ngày sáu tháng mười", label="6/10/2026", ly=135, lsize=36),
      STAMP("HOÀN TẤT", 1300, 780, 0.95, at="chính thức hoàn tất", rot=-6, color=GREEN))

# 36
f.add("Công ty mới", "Công ty mới mang tên Skydance, do Ellison và Ynon Kreiz cùng điều hành. Trong tay họ có hai trong năm hãng phim lớn của Hollywood, cùng HBO, CBS và CNN.",
      ICON("building", 440, 540, 1.5, at="mang tên Skydance", label="Skydance", ly=140, lsize=40),
      ICON("clapper", 960, 540, 1.4, at="hai trong năm hãng phim lớn", label="2 / 5 hãng phim lớn", ly=135, lsize=34),
      ICON("tv", 1480, 540, 1.4, at="HBO, CBS và CNN", label="HBO · CBS · CNN", ly=135, lsize=34))

# 37
f.add("Tóm tắt", "Tóm lại, hơn bảy tháng từ ngày ký đến ngày hoàn tất: cổ đông thông qua, Mỹ duyệt, bị kiện, dàn xếp, rồi về đích.",
      TIMELINE(210, 480, [["27/2", "Ký thỏa|thuận"], ["23/4", "Cổ đông|thông qua"], ["12/6", "Mỹ|duyệt"], ["13/7", "Bị kiện", RED], ["21/9", "Dàn xếp"], ["6/10", "Hoàn tất", GREEN]], w=1500,
               at="hơn bảy tháng", at_items=["ngày ký", "cổ đông thông qua", "Mỹ duyệt", "bị kiện", "dàn xếp", "về đích"]))

# 38
f.add("Bài học 1", "Bài học một: thắng thầu không chỉ nhờ giá cao. Paramount trả hơn, trả hộ phí hủy cho Netflix, hứa phí chờ, và thuyết phục cổ đông rằng ít rủi ro pháp lý hơn.",
      BADGE("BÀI HỌC 1", 960, 200, 1.2, at="Bài học một", color=GOLD),
      ICON("bag", 380, 580, 1.3, at="thắng thầu"),
      CARD("Paramount thắng nhờ", [["Giá cao hơn", "$31"], ["Trả hộ phí hủy cho Netflix", "2,8 tỷ"], ["Cam kết phí chờ", "~7 triệu/ngày"], ["Ít rủi ro pháp lý hơn", "✓"]], 700, 280, 1050,
           at="Paramount trả hơn", at_lines=["Paramount trả hơn", "phí hủy cho Netflix", "hứa phí chờ", "ít rủi ro pháp lý hơn"], rot=-1.5))

# 39
f.add("Bài học 2", "Bài học hai: một thương vụ lớn phải qua nhiều tầng cửa. Liên bang gật đầu chưa đủ, các bang vẫn kiện được, và còn Châu Âu, Anh cùng hàng chục nước khác.",
      BADGE("BÀI HỌC 2", 960, 200, 1.2, at="Bài học hai", color=GOLD),
      ICON("court", 440, 560, 1.4, at="Liên bang gật đầu", label="Liên bang", ly=135, lsize=38),
      ICON("gavel", 960, 560, 1.3, at="các bang vẫn kiện được", label="Các bang", ly=140, lsize=38),
      ICON("globe", 1480, 560, 1.4, at="Châu Âu, Anh", label="EU · Anh · nước khác", ly=135, lsize=34))

# 40
f.add("Bài học 3", "Bài học ba: cái giá không chỉ là tiền. Để được duyệt, Paramount phải hứa số phim, hứa đầu tư, hứa độc lập cho tin tức, và bị ràng buộc suốt năm năm.",
      BADGE("BÀI HỌC 3", 960, 200, 1.2, at="Bài học ba", color=GOLD),
      CARD("Cái giá ngoài tiền", [["Số phim", "≥ 30 / năm"], ["Vốn đầu tư", "1,5 tỷ đô"], ["Tin tức", "hội đồng độc lập"], ["Thời hạn", "5 năm"]], 560, 280, 900,
           at="cái giá không chỉ là tiền", at_lines=["số phim", "hứa đầu tư", "độc lập cho tin tức", "năm năm"], rot=-1.5),
      ICON("doc", 1560, 580, 1.3, at="bị ràng buộc"))

# 41
f.add("Còn bỏ ngỏ", "Nhiều điều còn bỏ ngỏ. Công ty mới sẽ phải cắt giảm chi phí, và người trong ngành lo điều đó nghĩa là mất việc. Tác động thật sự vài năm nữa mới rõ.",
      ICON("hourglass", 480, 560, 1.5, at="Nhiều điều còn bỏ ngỏ"),
      ICON("building", 1000, 560, 1.3, at="cắt giảm chi phí", label="Cắt giảm chi phí", ly=140, lsize=34),
      T("MẤT VIỆC LÀM?", 1500, 560, 520, 50, at="mất việc", color=RED))

# 42
f.add("Kết", "Một thương vụ trăm tỷ đô: giá chỉ là bước đầu tiên.",
      ICON("handshake", 560, 640, 1.6, at="Một thương vụ"),
      STAT("~110 tỷ đô", "Paramount × Warner Bros. Discovery", 1380, 600, 0.9, at="trăm tỷ đô", w=800),
      BIG("GIÁ CHỈ LÀ BƯỚC ĐẦU TIÊN", 175, at="giá chỉ là bước đầu tiên"))

f.save("paramount-wbd")

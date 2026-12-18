import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "tools"))
from econ_dsl import *

RED, GREEN, GOLD, TEAL, CREAM = "#b8432f", "#4f7f36", "#e3a82b", "#3f7f7a", "#f7ecc8"

f = Film("Lạm phát là gì? Vì sao giá cứ tăng", "Kinh tế · lạm phát",
         "warm documentary explainer bed, soft plucked guitar and light upright piano, gentle brushed percussion, thoughtful and curious, 88 bpm, vintage feel, no vocals",
         brief="Kiến thức nền cho người không chuyên: lạm phát là gì, đo thế nào (CPI), số liệu Việt Nam 10 tháng đầu 2026 (Tổng cục Thống kê), ba nguyên nhân, siêu lạm phát (Zimbabwe, Đức 1923), "
               "ai thiệt ai lợi, lãi suất thực, vai trò ngân hàng trung ương, và nên làm gì. Ví dụ tô phở và các phép tính lãi kép (5%, 3%, 4%/năm) là minh họa tự tính, không phải số liệu thống kê.")

f.add("Hook", "Giả sử năm ngoái một tô phở giá năm mươi nghìn, năm nay năm mươi hai nghìn rưỡi. Tô phở không đổi. Vậy cái gì đã đổi?",
      T("NĂM NGOÁI", 1220, 250, 600, 46, at="năm ngoái"),
      ICON("pho", 600, 540, 2.0, at="một tô phở"),
      TAG("50.000₫", 1220, 345, 1.3, at="năm mươi nghìn"),
      T("NĂM NAY", 1220, 540, 600, 46, at="năm nay"),
      TAG("52.500₫", 1220, 635, 1.3, at="năm mươi hai nghìn rưỡi"),
      BADGE("CÁI GÌ ĐÃ ĐỔI?", 960, 830, 1.3, at="cái gì đã đổi", color=RED, fg=CREAM))

f.add("Câu trả lời", "Thứ đã đổi là sức mua của đồng tiền: cùng một số tiền, bạn mua được ít hàng hơn. Hiện tượng giá cả chung tăng liên tục như vậy gọi là lạm phát.",
      COIN(520, 570, 2.1, at="sức mua của đồng tiền", shrink=0.62, shrink_at="ít hàng hơn"),
      ICON("bread", 1260, 580, 1.6, at="ít hàng hơn"),
      BIG("LẠM PHÁT", 140, at="gọi là lạm phát", sub="giá chung tăng liên tục"))

f.add("Định nghĩa", "Lạm phát không phải một món hàng tăng giá, mà là mặt bằng giá chung tăng kéo dài. Người ta đo nó bằng chỉ số giá tiêu dùng.",
      BADGE("KHÔNG PHẢI", 370, 300, 1.0, at="không phải", color=RED, fg=CREAM),
      ICON("bread", 370, 560, 1.5, at="một món hàng tăng giá"),
      LINE(780, 300, 860, 400, [[0, 100], [1, 105], [2, 110.3], [3, 115.8], [4, 121.6], [5, 127.6]], color=RED, at="mặt bằng giá chung",
           xl=["Nay", "", "", "", "", "5 năm"], yl=[[100, "100"], [127.6, "128"]], end="giá chung ↑", endy=-30, endanchor="end"),
      T("Chỉ số giá tiêu dùng (CPI)", 1210, 200, 1000, 46, at="chỉ số giá tiêu dùng"))

f.add("Cách đo", "Cách đo khá đơn giản: lấy một giỏ hàng gồm gạo, thịt, xăng, tiền nhà, thuốc men, rồi so giá cả giỏ đó giữa hai thời điểm.",
      BASKET(660, 600, ["rice", "meat", "fuel", "house", "pill"], 1.5, at="giỏ hàng", at_items=["gạo", "thịt", "xăng", "tiền nhà", "thuốc men"]),
      T("SO GIÁ GIỎ HÀNG|GIỮA HAI THỜI ĐIỂM", 1530, 360, 560, 46, at="giữa hai thời điểm"),
      SCALE(1530, 640, 10, "coins", "coins", 3, 6, 1.2, at="giữa hai thời điểm"))

f.add("Ví dụ", "Nếu giỏ hàng từ một triệu đồng lên một triệu không trăm năm mươi nghìn, lạm phát là năm phần trăm. Nghe nhỏ, nhưng nó cộng dồn mỗi năm.",
      BARS(420, 290, 700, 400, [["Năm ngoái", 1000000, GOLD, "1.000.000₫"], ["Năm nay", 1050000, RED, "1.050.000₫"]], max=1100000, title="Giá cả giỏ hàng",
           at="giỏ hàng", at_bars=["một triệu đồng", "một triệu không trăm năm mươi nghìn"]),
      BADGE("+5%", 1480, 420, 1.9, at="năm phần trăm", color=RED, fg=CREAM),
      ARROW(1480, 640, "up", 1.1, at="cộng dồn", color=RED))

f.add("Cộng dồn", "Nếu giá tăng năm phần trăm mỗi năm, tô phở năm mươi nghìn sau ba năm thành gần năm mươi tám nghìn. Tiền thì vẫn thế, hàng thì đắt dần.",
      ICON("pho", 360, 520, 1.3, at="tô phở năm mươi nghìn"),
      BARS(660, 280, 940, 420, [["Nay", 50000, GOLD, "50.000"], ["Sau 1 năm", 52500, GOLD, "52.500"], ["Sau 2 năm", 55125, TEAL, "55.125"], ["Sau 3 năm", 57881, RED, "57.881"]],
           max=62000, at="sau ba năm"),
      T("TIỀN VẪN THẾ, HÀNG ĐẮT DẦN", 1130, 845, 1000, 46, at="hàng thì đắt dần"))

f.add("Việt Nam", "Ở Việt Nam, Tổng cục Thống kê công bố: mười tháng đầu năm nay, giá tiêu dùng bình quân tăng bốn phẩy năm bảy phần trăm so với cùng kỳ.",
      T("TỔNG CỤC THỐNG KÊ · THÁNG 10/2026", 960, 230, 1300, 44, at="Tổng cục Thống kê"),
      STACK(300, 620, 6, 1.4, at="mười tháng đầu năm"),
      STAT("4,57%", "CPI bình quân 10 tháng đầu năm 2026", 960, 520, 1.4, at="bốn phẩy năm bảy phần trăm", w=900),
      ARROW(1560, 600, "up", 1.4, at="so với cùng kỳ", color=RED))

f.add("Việt Nam", "Tháng mười, giá gas tăng hơn mười phần trăm, giá xăng tăng gần bảy phần trăm so với tháng trước, kéo nhóm giao thông tăng hơn hai phần trăm rưỡi.",
      BARS(660, 300, 920, 400, [["Gas", 10.35, RED, "+10,35%"], ["Xăng", 6.86, GOLD, "+6,86%"], ["Nhóm|giao thông", 2.66, TEAL, "+2,66%"]], max=12, title="Tháng 10/2026 so với tháng 9",
           at="Tháng mười", at_bars=["giá gas tăng hơn mười phần trăm", "giá xăng tăng gần bảy phần trăm", "hơn hai phần trăm rưỡi"]),
      ICON("gas", 330, 400, 1.1, at="giá gas tăng"),
      ICON("fuel", 330, 700, 0.95, at="giá xăng tăng"))

f.add("Nguyên nhân", "Nguyên nhân thứ nhất: cầu kéo. Khi ai cũng muốn mua nhiều hơn lượng hàng có sẵn, người bán nâng giá. Giống chợ Tết: người mua đông, hàng thì ít.",
      BADGE("1 · CẦU KÉO", 960, 215, 1.3, at="cầu kéo"),
      SCALE(640, 580, 14, "bread", "coins", 2, 7, 1.5, at="nhiều hơn lượng hàng có sẵn"),
      ARROW(1480, 560, "up", 1.5, at="nâng giá", color=RED),
      T("NGƯỜI MUA ĐÔNG|HÀNG THÌ ÍT", 1480, 820, 560, 44, at="người mua đông"))

f.add("Nguyên nhân", "Nguyên nhân thứ hai: chi phí đẩy. Xăng, nguyên liệu, tiền lương tăng thì chi phí sản xuất tăng, và nhà sản xuất đẩy nó vào giá bán.",
      BADGE("2 · CHI PHÍ ĐẨY", 960, 215, 1.3, at="chi phí đẩy"),
      ICON("fuel", 430, 580, 1.4, at="Xăng", label="Xăng, nguyên liệu, lương", ly=125, lsize=34),
      ICON("truck", 960, 590, 1.4, at="chi phí sản xuất", label="Chi phí sản xuất tăng", ly=118, lsize=34),
      TAG("GIÁ BÁN ↑", 1490, 580, 1.5, at="đẩy nó vào giá bán"))

f.add("Nguyên nhân", "Nguyên nhân thứ ba: lượng tiền in ra tăng nhanh hơn lượng hàng hóa làm ra. Tiền nhiều lên, mỗi đồng đổi được ít hàng hơn.",
      BADGE("3 · TIỀN NHIỀU HƠN HÀNG", 960, 215, 1.05, at="Nguyên nhân thứ ba"),
      ICON("press", 430, 580, 1.6, at="lượng tiền in ra"),
      ICON("bread", 960, 600, 1.2, at="lượng hàng hóa"),
      STACK(1470, 640, 8, 1.3, at="Tiền nhiều lên"))

f.add("Siêu lạm phát", "Khi lạm phát mất kiểm soát, giá tăng hơn năm mươi phần trăm mỗi tháng, người ta gọi là siêu lạm phát. Zimbabwe từng in tờ tiền mệnh giá một trăm nghìn tỷ đô.",
      STAT("> 50%", "giá tăng mỗi tháng", 500, 450, 1.25, at="hơn năm mươi phần trăm", w=640),
      BADGE("SIÊU LẠM PHÁT", 500, 740, 1.2, at="siêu lạm phát", color=RED, fg=CREAM),
      BILL(1380, 520, 1.55, "100 NGHÌN TỶ", at="tờ tiền", rot=-6, w=430, h=190, label="Zimbabwe: 100.000.000.000.000 đô", ly=180))

f.add("Siêu lạm phát", "Nước Đức năm một nghìn chín trăm hai mươi ba cũng từng như vậy: theo ước tính, có tháng giá cả tăng khoảng hai mươi chín nghìn năm trăm phần trăm.",
      BADGE("ĐỨC · NĂM 1923", 960, 215, 1.3, at="Nước Đức"),
      ICON("bread", 400, 590, 1.6, at="giá cả"),
      STAT("29.500%", "giá tăng trong 1 tháng (ước tính)", 960, 520, 1.3, at="hai mươi chín nghìn năm trăm phần trăm", w=1000),
      ARROW(1560, 590, "up", 1.6, at="phần trăm", color=RED))

f.add("Ai thiệt", "Ai thiệt nhất? Người cất tiền mặt dưới gối, và người có thu nhập cố định, vì cùng một số tiền, họ mua được ngày càng ít.",
      ICON("piggy", 520, 580, 1.7, at="Người cất tiền mặt", shrink=0.72, shrink_at="mua được ngày càng ít"),
      ICON("wallet", 1020, 590, 1.5, at="thu nhập cố định"),
      ARROW(1540, 570, "down", 1.5, at="ngày càng ít", color=RED))

f.add("Ai thiệt", "Nếu lương tăng ba phần trăm mà giá tăng năm phần trăm, bạn nghèo đi khoảng hai phần trăm mỗi năm, dù con số trên phiếu lương vẫn tăng.",
      LINE(560, 300, 900, 420, [[0, 100], [1, 103], [2, 106.1], [3, 109.3], [4, 112.6], [5, 115.9]], color=GREEN, at="lương tăng ba phần trăm", xmin=0, xmax=5, ymin=95, ymax=130,
           xl=["Nay", "", "", "", "", "5 năm"], end="Lương +3%", endy=52, endanchor="end", dur=1.2),
      LINE(560, 300, 900, 420, [[0, 100], [1, 105], [2, 110.3], [3, 115.8], [4, 121.6], [5, 127.6]], color=RED, at="giá tăng năm phần trăm", xmin=0, xmax=5, ymin=95, ymax=130,
           end="Giá +5%", endy=-34, endanchor="end", dur=1.2),
      BADGE("SỨC MUA GIẢM ~2%/NĂM", 1500, 460, 1.0, at="nghèo đi", color=RED, fg=CREAM))

f.add("Ai lợi", "Ngược lại, người đang vay tiền với lãi suất cố định lại được lợi, vì khoản nợ ghi bằng đồng tiền ngày càng mất giá.",
      ICON("house", 520, 580, 1.7, at="vay tiền"),
      TAG("NỢ: 1 TỶ", 1260, 400, 1.4, at="khoản nợ"),
      COIN(1260, 650, 1.5, at="đồng tiền", shrink=0.6, shrink_at="mất giá"))

f.add("Lãi suất thực", "Gửi tiết kiệm lãi năm phần trăm mà lạm phát cũng năm phần trăm thì sức mua của bạn đứng yên. Lãi suất thực là lãi suất trừ đi lạm phát.",
      ICON("piggy", 430, 580, 1.4, at="Gửi tiết kiệm"),
      CARD("Lãi suất thực", [["Lãi suất gửi", "5%"], ["Lạm phát", "− 5%"], ["Lãi suất thực", "≈ 0%"]], 780, 290, 760, at="lãi năm phần trăm", rot=-1.5,
           at_lines=["lãi năm phần trăm", "lạm phát cũng năm phần trăm", "sức mua của bạn đứng yên"]))

f.add("Tiền mất giá", "Với lạm phát bốn phần trăm mỗi năm, một trăm nghìn đồng cất trong két, mười năm sau chỉ mua được bằng khoảng sáu mươi bảy nghìn rưỡi hôm nay.",
      BADGE("LẠM PHÁT 4%/NĂM", 960, 215, 1.2, at="bốn phần trăm", color=RED, fg=CREAM),
      BILL(390, 560, 0.95, "100.000", at="một trăm nghìn đồng", rot=-5),
      LINE(720, 320, 900, 400, [[0, 100], [1, 96.2], [2, 92.5], [3, 88.9], [4, 85.5], [5, 82.2], [6, 79.0], [7, 76.0], [8, 73.1], [9, 70.3], [10, 67.6]], color=RED,
           at="mười năm sau", xmin=0, xmax=10, ymin=60, ymax=100, xl=["Nay", "", "", "", "", "5", "", "", "", "", "10 năm"], yl=[[100, "100"], [80, "80"], [60, "60"]],
           end="≈ 67,5 nghìn", endy=50, endanchor="end"))

f.add("Ngược lại", "Ngược lại với lạm phát là giảm phát: giá giảm kéo dài. Nghe thì vui, nhưng người ta hoãn mua sắm, doanh nghiệp giảm sản xuất, nên các nước cũng không muốn.",
      BADGE("GIẢM PHÁT", 960, 215, 1.3, at="giảm phát"),
      ARROW(470, 580, "down", 1.8, at="giá giảm kéo dài", color=GREEN),
      ICON("cart", 960, 590, 1.5, at="hoãn mua sắm", label="Hoãn mua sắm", ly=120, lsize=36),
      ICON("truck", 1450, 590, 1.4, at="giảm sản xuất", label="Giảm sản xuất", ly=120, lsize=36))

f.add("Chính sách", "Ngân hàng trung ương muốn giữ lạm phát thấp và ổn định: nhiều nước nhắm mức hai phần trăm, còn Quốc hội Việt Nam đặt mục tiêu khoảng bốn phẩy năm phần trăm.",
      ICON("bank", 400, 570, 1.7, at="Ngân hàng trung ương"),
      STAT("2%", "mục tiêu của nhiều nước", 1000, 520, 1.2, at="hai phần trăm", color=TEAL, w=520),
      STAT("~4,5%", "mục tiêu của Việt Nam", 1560, 520, 1.2, at="bốn phẩy năm phần trăm", color=RED, w=560))

f.add("Chính sách", "Công cụ chính là lãi suất. Lạm phát nóng thì tăng lãi suất cho người ta bớt vay và bớt tiêu, lạm phát quá thấp thì giảm lãi suất để kích thích.",
      BADGE("LÃI SUẤT", 960, 215, 1.3, at="Công cụ chính là lãi suất"),
      T("LẠM PHÁT NÓNG", 560, 330, 640, 46, at="Lạm phát nóng"),
      ARROW(560, 560, "up", 1.4, at="tăng lãi suất", color=RED),
      T("BỚT VAY, BỚT TIÊU", 560, 800, 640, 44, at="bớt vay và bớt tiêu"),
      T("LẠM PHÁT QUÁ THẤP", 1360, 330, 640, 46, at="lạm phát quá thấp"),
      ARROW(1360, 560, "down", 1.4, at="giảm lãi suất", color=GREEN),
      T("KÍCH THÍCH", 1360, 800, 640, 44, at="kích thích"))

f.add("Bạn làm gì", "Vậy bạn làm gì? Đừng chỉ cất tiền mặt: giữ quỹ khẩn cấp ở nơi có lãi, và luôn so lãi suất với mức lạm phát.",
      CARD("Việc nên làm", [["Quỹ khẩn cấp", "ở nơi có lãi"], ["Lãi suất", "so với lạm phát"]], 700, 300, 860, at="Vậy bạn làm gì", rot=-1.5,
           at_lines=["giữ quỹ khẩn cấp ở nơi có lãi", "so lãi suất với mức lạm phát"]),
      ICON("piggy", 400, 600, 1.5, at="cất tiền mặt"))

f.add("Bạn làm gì", "Hãy tăng thu nhập nhanh hơn giá cả, và dè chừng lời hứa lãi cao bất thường, vì lãi cao thường đi kèm rủi ro lớn. Đây không phải lời khuyên đầu tư.",
      ARROW(470, 580, "up", 1.7, at="tăng thu nhập", color=GREEN),
      BADGE("LÃI CAO = RỦI RO CAO", 1280, 400, 1.15, at="lãi cao bất thường", color=RED, fg=CREAM),
      T("Không phải lời khuyên đầu tư", 1280, 640, 760, 42, at="không phải lời khuyên đầu tư"))

f.add("Tóm lại", "Tóm lại: lạm phát là giá cả chung tăng kéo dài, làm đồng tiền mất sức mua. Hiểu nó, bạn sẽ biết cách giữ tiền của mình.",
      COIN(450, 580, 1.9, at="Tóm lại", shrink=0.68, shrink_at="mất sức mua"),
      CARD("Lạm phát", [["Là gì", "giá chung tăng kéo dài"], ["Hậu quả", "tiền mất sức mua"], ["Bạn cần", "hiểu để chủ động"]], 780, 300, 840, at="lạm phát là giá cả chung tăng kéo dài", rot=1.5,
           at_lines=["lạm phát là giá cả chung tăng kéo dài", "làm đồng tiền mất sức mua", "giữ tiền của mình"]))

f.add("Hết", "Phở vẫn vậy, chỉ có đồng tiền nhỏ đi.",
      BIG("PHỞ VẪN VẬY", 175, at="Phở vẫn vậy"),
      ICON("pho", 560, 700, 1.7, at="Phở vẫn vậy"),
      BIG("CHỈ ĐỒNG TIỀN NHỎ ĐI", 365, at="đồng tiền nhỏ đi"),
      COIN(1360, 710, 1.9, at="đồng tiền", shrink=0.6, shrink_at="nhỏ đi"))

f.save("lam-phat")

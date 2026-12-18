r"""Bộ vẽ tranh người que / doodle (SVG + HTML) cho overlay `doodle` — không cần AI sinh ảnh.

Nhân vật cố định theo tên (`who`), nên video nào cũng nhất quán. Mỗi cảnh trong scenes.json mô tả bằng dữ liệu:

    "overlay": {"kind": "doodle", "bg": "bar", "items": [
        {"t": "actor", "who": "girl", "x": 520, "pose": "stand", "face": "worried", "hold": "tray"},
        {"t": "say", "by": 0, "text": "Chỉ bưng bê thôi mà…", "at": "bưng bê"},
        {"t": "prop", "kind": "money", "x": 1300, "y": 700, "s": 1.2, "text": "5tr", "at": "mấy triệu"},
        {"t": "fx", "kind": "burst", "text": "RẦM!", "x": 900, "y": 420, "at": "..."},
        {"t": "big", "text": "MỘT THÁNG SAU"},
        {"t": "list", "title": "Dấu hiệu", "items": ["a", "b"], "x": 1000, "y": 220},
        {"t": "chat", "title": "Trang", "lines": [["in", "Về đi"], ["out", "Ừ"]], "x": 1100, "y": 150},
        {"t": "paper", "title": "Bảng lương", "lines": ["Lương  9.000k", "Phạt  -800k"], "x": 1000, "y": 200}]}

Xem `tools\build.py --list-kinds`; danh sách `who`/`pose`/`face`/`bg`/`kind` ở các hằng số bên dưới.
"""
import html

e = html.escape
INK = "#1f1b2e"
SKIN = "#fff0d4"

# ------------------------------------------------------------------ nhân vật
POSES = {  # (khuỷu, bàn tay) / (gối, bàn chân), toạ độ trong khung 300x430; vai (150,170), hông (150,265)
    "stand": dict(aL=((120, 218), (114, 268)), aR=((180, 218), (186, 268)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "walk": dict(aL=((128, 215), (146, 262)), aR=((172, 212), (158, 250)), lL=((120, 335), (96, 405)), lR=((176, 330), (204, 398))),
    "run": dict(aL=((120, 200), (96, 238)), aR=((180, 200), (210, 170)), lL=((112, 330), (80, 392)), lR=((186, 322), (222, 372))),
    "sit": dict(aL=((122, 222), (160, 262)), aR=((178, 222), (214, 262)), lL=((215, 268), (212, 352)), lR=((240, 272), (238, 356))),
    "hands_up": dict(aL=((112, 150), (98, 96)), aR=((188, 150), (202, 96)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "cry": dict(aL=((118, 188), (130, 120)), aR=((182, 188), (170, 120)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "phone": dict(aL=((120, 218), (114, 268)), aR=((192, 210), (184, 124)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "point": dict(aL=((120, 218), (114, 268)), aR=((208, 186), (266, 170)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "shrug": dict(aL=((100, 196), (76, 172)), aR=((200, 196), (224, 172)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "carry": dict(aL=((120, 218), (114, 268)), aR=((196, 206), (240, 190)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "wave": dict(aL=((120, 218), (114, 268)), aR=((196, 170), (226, 108)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "slump": dict(head=(152, 116), aL=((124, 228), (122, 280)), aR=((176, 228), (178, 280)), lL=((138, 335), (132, 405)), lR=((162, 335), (168, 405))),
    "hug": dict(aL=((136, 214), (176, 204)), aR=((164, 214), (124, 204)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
    "reach": dict(aL=((120, 218), (114, 268)), aR=((214, 196), (278, 214)), lL=((136, 335), (128, 405)), lR=((164, 335), (172, 405))),
}

# who: (tóc, trang phục, màu áo mặc định, màu tóc, phụ kiện)
LOOK = {
    "girl": ("long", "dress", "#ff6b9d", "#2b1b3d", ()),
    "friend": ("bun", "dress", "#4cc9f0", "#5a3825", ()),
    "vy": ("ponytail", "dress", "#b983ff", "#1f1b2e", ()),
    "boy": ("spiky", "shirt", "#4ade80", "#1f1b2e", ()),
    "hung": ("slick", "shirt", "#ffd166", "#1f1b2e", ("chain",)),
    "boss": ("slick", "suit", "#2d3a8c", "#1f1b2e", ("shades",)),
    "bossf": ("bunbig", "suit", "#c1121f", "#1f1b2e", ("shades",)),
    "customer": ("bald", "shirt", "#fb923c", "#1f1b2e", ("hat",)),
    "guard": ("cap", "uniform", "#4b5563", "#1f1b2e", ()),
}


def _poly(pts):
    return "M" + " L".join(f"{x:g} {y:g}" for x, y in pts)


def _face(face, shades=False):
    dots = f'<circle cx="134" cy="98" r="5" fill="{INK}"/><circle cx="166" cy="98" r="5" fill="{INK}"/>'
    st = f'stroke="{INK}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    cheeks = '<circle cx="121" cy="112" r="9" fill="#ff8fab" opacity=".55"/><circle cx="179" cy="112" r="9" fill="#ff8fab" opacity=".55"/>'
    drop = '<path d="M196 66 Q205 84 196 90 Q187 84 196 66 Z" fill="#6ec6ff" stroke="#1f1b2e" stroke-width="3"/>'
    tears = ('<path d="M128 106 Q118 128 128 134 Q138 128 128 106 Z" fill="#6ec6ff"/><path d="M172 106 Q162 128 172 134 Q182 128 172 106 Z" fill="#6ec6ff"/>'
             '<path d="M126 134 L124 168" stroke="#6ec6ff" stroke-width="6" stroke-linecap="round"/><path d="M174 134 L176 168" stroke="#6ec6ff" stroke-width="6" stroke-linecap="round"/>')
    F = {
        "happy": dots + f'<path d="M134 116 Q150 138 166 116" {st}/>' + cheeks,
        "sad": dots + f'<path d="M124 90 L142 82 M176 90 L158 82" {st}/><path d="M136 128 Q150 112 164 128" {st}/>',
        "cry": f'<path d="M126 100 Q134 91 142 100 M158 100 Q166 91 174 100" {st}/>' + tears
               + f'<ellipse cx="150" cy="124" rx="13" ry="10" fill="#c0392b" stroke="{INK}" stroke-width="5"/>',
        "worried": dots + f'<path d="M124 88 L142 80 M176 88 L158 80" {st}/><path d="M138 126 Q144 118 150 126 Q156 134 162 126" {st}/>' + drop,
        "angry": dots + f'<path d="M122 80 L144 91 M178 80 L156 91" {st}/><path d="M136 127 Q150 114 164 127" {st}/>'
                 + '<circle cx="121" cy="112" r="9" fill="#ff4d4d" opacity=".5"/><circle cx="179" cy="112" r="9" fill="#ff4d4d" opacity=".5"/>',
        "shock": f'<circle cx="134" cy="98" r="10" fill="#fff" stroke="{INK}" stroke-width="5"/><circle cx="166" cy="98" r="10" fill="#fff" stroke="{INK}" stroke-width="5"/>'
                 f'<circle cx="134" cy="98" r="4" fill="{INK}"/><circle cx="166" cy="98" r="4" fill="{INK}"/>'
                 f'<path d="M124 78 L142 74 M176 78 L158 74" {st}/><ellipse cx="150" cy="128" rx="9" ry="12" fill="#fff" stroke="{INK}" stroke-width="5"/>',
        "smirk": dots + f'<path d="M170 78 L156 85" {st}/><path d="M136 120 Q156 128 168 110" {st}/>',
        "tired": f'<path d="M126 100 L142 100 M158 100 L174 100" {st}/><path d="M128 110 Q134 115 140 110 M160 110 Q166 115 172 110" stroke="#9aa0c8" stroke-width="4" fill="none"/>'
                 f'<path d="M138 126 L162 126" {st}/>',
        "blank": dots + f'<path d="M140 123 L160 123" {st}/>',
        "drunk": f'<path d="M128 92 L141 105 M141 92 L128 105 M159 92 L172 105 M172 92 L159 105" {st}/>'
                 f'<path d="M134 124 Q142 116 150 124 Q158 132 166 124" {st}/>'
                 '<circle cx="121" cy="114" r="11" fill="#ff4d4d" opacity=".6"/><circle cx="179" cy="114" r="11" fill="#ff4d4d" opacity=".6"/>',
        "grin": dots + f'<path d="M128 114 L172 114 Q150 142 128 114 Z" fill="#fff" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>' + drop,
        "wink": f'<path d="M126 100 Q134 92 142 100" {st}/><circle cx="166" cy="98" r="5" fill="{INK}"/><path d="M134 116 Q150 138 166 116" {st}/>' + cheeks,
        "sleep": f'<path d="M126 100 Q134 108 142 100 M158 100 Q166 108 174 100" {st}/><path d="M142 124 Q150 130 158 124" {st}/>',
    }
    out = F.get(face, F["blank"])
    if shades:
        out += f'<rect x="120" y="88" width="60" height="20" rx="8" fill="#111" stroke="#fff" stroke-width="2"/><path d="M148 96 L152 96" stroke="#fff" stroke-width="3"/>'
    return out


def _hair(kind, color):
    s = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"'
    H = {
        "long": f'<path d="M104 96 Q106 48 150 48 Q194 48 196 96 Q170 64 150 68 Q130 64 104 96 Z" fill="{color}" {s}/>'
                f'<path d="M104 96 Q90 132 100 172 Q118 162 120 118 Z" fill="{color}" {s}/><path d="M196 96 Q210 132 200 172 Q182 162 180 118 Z" fill="{color}" {s}/>'
                '<circle cx="176" cy="62" r="9" fill="#ff4d8d" stroke="#1f1b2e" stroke-width="4"/>',
        "bun": f'<circle cx="150" cy="40" r="20" fill="{color}" {s}/><path d="M104 96 Q106 50 150 50 Q194 50 196 96 Q170 66 150 70 Q130 66 104 96 Z" fill="{color}" {s}/>',
        "bunbig": f'<circle cx="150" cy="36" r="26" fill="{color}" {s}/><path d="M104 96 Q106 50 150 50 Q194 50 196 96 Q170 66 150 70 Q130 66 104 96 Z" fill="{color}" {s}/>',
        "ponytail": f'<path d="M104 96 Q106 50 150 50 Q194 50 196 96 Q170 66 150 70 Q130 66 104 96 Z" fill="{color}" {s}/>'
                    f'<path d="M190 70 Q232 80 220 140 Q206 104 186 90 Z" fill="{color}" {s}/>',
        "spiky": f'<path d="M104 90 L110 50 L128 72 L142 40 L156 70 L172 44 L180 72 L196 52 L196 90 Q150 64 104 90 Z" fill="{color}" {s}/>',
        "slick": f'<path d="M104 92 Q108 48 152 48 Q196 52 196 92 Q176 70 142 76 Q118 80 104 92 Z" fill="{color}" {s}/>',
        "bald": f'<path d="M104 96 Q100 80 108 72 L116 88 Z M196 96 Q200 80 192 72 L184 88 Z" fill="{color}" {s}/>',
        "cap": f'<path d="M102 82 Q104 40 150 40 Q196 40 198 82 Z" fill="#374151" {s}/><rect x="96" y="76" width="108" height="12" rx="6" fill="#374151" {s}/>'
               '<circle cx="150" cy="62" r="7" fill="#ffd166" stroke="#1f1b2e" stroke-width="3"/>',
    }
    return H.get(kind, "")


def _outfit(kind, color):
    s = f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"'
    halo = 'stroke="#fff" stroke-width="18" stroke-linejoin="round"'
    shapes = {
        "dress": [(120, 170), (180, 170), (206, 308), (94, 308)],
        "shirt": [(120, 172), (180, 172), (176, 270), (124, 270)],
        "suit": [(112, 170), (188, 170), (184, 276), (116, 276)],
        "uniform": [(116, 170), (184, 170), (180, 274), (120, 274)],
    }[kind]
    d = _poly(shapes) + " Z"
    out = f'<path d="{d}" fill="{color}" {halo}/><path d="{d}" fill="{color}" {s}/>'
    if kind == "suit":
        out += f'<path d="M150 176 L141 216 L150 258 L159 216 Z" fill="#ef233c" stroke="{INK}" stroke-width="4"/>'
        out += f'<path d="M150 170 L126 196 M150 170 L174 196" stroke="#fff" stroke-width="5" fill="none"/>'
    return out


# ------------------------------------------------------------------ vật cầm / đạo cụ (toạ độ quanh gốc, ~±50)
def item(kind, text=""):
    s = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    T = {
        "phone": f'<rect x="-15" y="-30" width="30" height="54" rx="7" fill="#111" {s}/><rect x="-11" y="-25" width="22" height="42" rx="3" fill="#7dd3fc"/>',
        "tray": f'<ellipse cx="0" cy="0" rx="52" ry="8" fill="#cbd5e1" {s}/><rect x="-30" y="-34" width="18" height="34" rx="3" fill="#fde68a" {s}/><rect x="6" y="-30" width="18" height="30" rx="3" fill="#fda4af" {s}/>',
        "glass": f'<path d="M-24 -34 L24 -34 L0 0 Z" fill="#fb7185" {s}/><path d="M0 0 L0 30 M-14 30 L14 30" {s} fill="none"/><circle cx="20" cy="-38" r="9" fill="#fde047" {s}/>',
        "beer": f'<rect x="-20" y="-34" width="38" height="52" rx="6" fill="#fbbf24" {s}/><path d="M18 -22 Q36 -20 36 -4 Q36 10 18 10" fill="none" {s}/><path d="M-22 -34 Q-12 -50 0 -38 Q12 -52 20 -34 Z" fill="#fff" {s}/>',
        "bottle": f'<rect x="-14" y="-26" width="28" height="54" rx="8" fill="#34d399" {s}/><rect x="-6" y="-52" width="12" height="28" rx="4" fill="#34d399" {s}/>',
        "mic": f'<circle cx="0" cy="-26" r="16" fill="#9ca3af" {s}/><rect x="-7" y="-12" width="14" height="46" rx="6" fill="#374151" {s}/>',
        "money": ('<g transform="rotate(-14)"><rect x="-36" y="-14" width="72" height="34" rx="4" fill="#86efac" ' + s + '/></g>'
                  '<g transform="rotate(6)"><rect x="-36" y="-14" width="72" height="34" rx="4" fill="#4ade80" ' + s + '/></g>'
                  f'<rect x="-36" y="-16" width="72" height="34" rx="4" fill="#22c55e" {s}/><circle cx="0" cy="1" r="9" fill="#bbf7d0" {s}/>'
                  + (f'<text x="0" y="40" text-anchor="middle" font-size="22" font-weight="900" fill="{INK}" stroke="#fff" stroke-width="5" paint-order="stroke">{e(text)}</text>' if text else "")),
        "envelope": f'<rect x="-34" y="-22" width="68" height="46" rx="4" fill="#fef3c7" {s}/><path d="M-34 -22 L0 6 L34 -22" fill="none" {s}/>'
                    + (f'<text x="0" y="44" text-anchor="middle" font-size="22" font-weight="900" fill="{INK}" stroke="#fff" stroke-width="5" paint-order="stroke">{e(text)}</text>' if text else ""),
        "bag": f'<path d="M-26 -14 L26 -14 L32 34 L-32 34 Z" fill="#f472b6" {s}/><path d="M-12 -14 Q-12 -38 0 -38 Q12 -38 12 -14" fill="none" {s}/>',
        "cup": f'<path d="M-22 -30 L22 -30 L16 30 L-16 30 Z" fill="#e9d5ff" {s}/><path d="M6 -30 L14 -58" {s} fill="none"/><circle cx="-6" cy="14" r="4" fill="#4b2e83"/><circle cx="6" cy="20" r="4" fill="#4b2e83"/>',
        "bell": f'<path d="M-26 20 Q-26 -26 0 -28 Q26 -26 26 20 Z" fill="#fde047" {s}/><circle cx="0" cy="26" r="7" fill="#fde047" {s}/>',
        "warning": f'<path d="M0 -40 L42 30 L-42 30 Z" fill="#facc15" {s}/><path d="M0 -14 L0 10" {s} fill="none"/><circle cx="0" cy="21" r="3" fill="{INK}"/>',
        "cctv": f'<rect x="-34" y="-18" width="58" height="30" rx="8" fill="#9ca3af" {s}/><circle cx="14" cy="-3" r="8" fill="#111" {s}/><path d="M-34 -6 L-48 -6 L-48 34" fill="none" {s}/>',
        "heart": f'<path d="M0 30 C-50 -4 -28 -40 0 -16 C28 -40 50 -4 0 30 Z" fill="#fb7185" {s}/>',
        "x": f'<path d="M-30 -30 L30 30 M30 -30 L-30 30" stroke="#ef4444" stroke-width="14" stroke-linecap="round"/>',
        "check": f'<path d="M-32 0 L-10 24 L34 -26" stroke="#22c55e" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
        "clock": f'<circle cx="0" cy="0" r="36" fill="#fff" {s}/><path d="M0 -24 L0 0 L16 10" fill="none" {s}/>',
        "zzz": f'<text x="-30" y="0" font-size="46" font-weight="900" fill="#60a5fa" stroke="#fff" stroke-width="5" paint-order="stroke">Z</text>'
               f'<text x="0" y="-26" font-size="36" font-weight="900" fill="#60a5fa" stroke="#fff" stroke-width="5" paint-order="stroke">z</text>',
    }
    return T.get(kind, "")


def figure_svg(who="girl", pose="stand", face="blank", color=None, hold=None, flip=False):
    hair, outfit, ocol, hcol, acc = LOOK[who]
    P = POSES[pose]
    hx, hy = P.get("head", (150, 100))
    S, H = (150, 172), (150, 266)
    lines = [([(hx, hy + 46), H], 10), ([S, *P["aL"]], 9), ([S, *P["aR"]], 9), ([H, *P["lL"]], 10), ([H, *P["lR"]], 10)]
    halo = "".join(f'<path d="{_poly(p)}" stroke="#fff" stroke-width="{w + 10}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for p, w in lines)
    ink = "".join(f'<path d="{_poly(p)}" stroke="{INK}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for p, w in lines)
    body = _outfit(outfit, color or ocol)
    head = (f'<g transform="translate({hx - 150} {hy - 100})"><circle cx="150" cy="100" r="50" fill="#fff"/>'
            f'<circle cx="150" cy="100" r="46" fill="{SKIN}" stroke="{INK}" stroke-width="7"/>'
            + _hair(hair, hcol) + _face(face, "shades" in acc)
            + ('<path d="M122 158 Q150 176 178 158" fill="none" stroke="#facc15" stroke-width="7" stroke-linecap="round"/>' if "chain" in acc else "")
            + ('<path d="M100 70 Q150 20 200 70 L206 78 L94 78 Z" fill="#7c3aed" stroke="#1f1b2e" stroke-width="5" stroke-linejoin="round"/>' if "hat" in acc else "")
            + "</g>")
    held = ""
    if hold:
        hxp, hyp = P["aR"][1]
        held = f'<g transform="translate({hxp} {hyp - 6})">{item(hold)}</g>'
    inner = halo + ink + body + head + held
    if flip:
        inner = f'<g transform="translate(300 0) scale(-1 1)">{inner}</g>'
    return f'<svg viewBox="0 0 300 430" xmlns="http://www.w3.org/2000/svg" style="overflow:visible">{inner}</svg>'


def prop_svg(kind, text=""):
    return f'<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg" style="overflow:visible"><g transform="translate(100 110) scale(1.9)">{item(kind, text)}</g></svg>'


def burst_svg(text="", color="#ffe66d"):
    import math
    pts = []
    for k in range(24):
        r = 150 if k % 2 == 0 else 108
        a = math.pi * 2 * k / 24
        pts.append((200 + r * math.cos(a) * 1.28, 160 + r * math.sin(a) * 0.8))
    size = max(34, min(64, int(300 / (0.62 * max(len(text), 1)))))
    t = (f'<text x="200" y="{160 + size * 0.35:.0f}" text-anchor="middle" font-size="{size}" font-weight="900" fill="{INK}">{e(text)}</text>' if text else "")
    return (f'<svg viewBox="0 0 400 320" xmlns="http://www.w3.org/2000/svg" style="overflow:visible"><path d="{_poly(pts)} Z" fill="{color}" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>{t}</svg>')


# ------------------------------------------------------------------ nền (1920x1080)
def _r(x, y, w, h, fill, rx=0, stroke=None):
    st = f' stroke="{stroke}" stroke-width="6"' if stroke else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}"{st}/>'


def _c(x, y, r, fill, stroke=None):
    st = f' stroke="{stroke}" stroke-width="5"' if stroke else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"{st}/>'


def _bottles(x0, x1, y, cols):
    out, x, k = "", x0, 0
    while x < x1:
        c = cols[k % len(cols)]
        h = 70 + (k * 17) % 40
        out += _r(x, y - h, 34, h, c, 8, INK) + _r(x + 10, y - h - 28, 14, 30, c, 4, INK)
        x += 52
        k += 1
    return out


def _windows(x0, y0, cols, rows, w, h, gap, on="#ffe66d", off="#59639e"):
    out = ""
    for r in range(rows):
        for c in range(cols):
            out += _r(x0 + c * (w + gap), y0 + r * (h + gap), w, h, on if (r * 3 + c * 5) % 4 else off, 4)
    return out


def background(name, color=None):
    return _bg(name, color).replace("<text ", "<text data-layout-ignore ").replace("data-layout-ignore data-layout-ignore", "data-layout-ignore")


def _bg(name, color=None):
    bc = ["#ff4d8d", "#4cc9f0", "#ffd166", "#9b5de5", "#06d6a0"]
    if name == "bar":
        s = _r(0, 0, 1920, 1080, "#7b5cff") + _r(0, 700, 1920, 380, "#3d2f8f")
        s += f'<path d="M0 90 Q480 190 960 90 T1920 90" stroke="{INK}" stroke-width="6" fill="none"/>'
        s += "".join(_c(120 + k * 160, 110 + (36 if k % 2 else 4) + int(24 * ((k % 3) - 1)), 16, bc[k % 5], INK) for k in range(12))
        for y in (340, 500):
            s += _r(240, y, 1440, 14, "#c08457", 4, INK) + _bottles(270, 1640, y, ["#34d399", "#f472b6", "#fbbf24", "#60a5fa", "#fb7185"])
        s += _r(140, 610, 1640, 70, "#ffb347", 20, INK) + _r(140, 680, 1640, 250, "#e07a1f", 10, INK)
        s += _r(1450, 130, 280, 110, "#2a0f4e", 24, "#ff4d8d") + '<text x="1590" y="210" text-anchor="middle" font-size="76" font-weight="900" fill="#ff7ab8">BAR</text>'
        return s
    if name == "drinkshop":
        s = _r(0, 0, 1920, 1080, "#5eead4") + _r(0, 720, 1920, 360, "#fbd38d")
        s += _r(150, 540, 1620, 90, "#ffffff", 18, INK) + _r(150, 630, 1620, 260, "#f8fafc", 10, INK)
        s += _r(240, 110, 520, 300, "#134e4a", 20, INK)
        s += "".join(f'<path d="M{290} {170 + k * 56} L{290 + 260 - (k % 3) * 40} {170 + k * 56}" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".8"/>' for k in range(4))
        s += _c(1400, 280, 120, "#fde68a", INK) + f'<path d="M1330 250 L1470 250 L1450 340 L1350 340 Z" fill="#e9d5ff" stroke="{INK}" stroke-width="6"/>'
        s += "".join(f'<path d="M{x} 0 L{x} 80" stroke="{INK}" stroke-width="5"/>{_c(x, 110, 34, "#fbbf24", INK)}' for x in (900, 1100, 1700))
        return s
    if name == "street":
        s = _r(0, 0, 1920, 1080, "#232a7c") + _r(0, 860, 1920, 220, "#2b2d42")
        s += _c(1560, 200, 90, "#ffe66d", INK) + _c(1590, 180, 14, "#f5d94a") + _c(1530, 230, 10, "#f5d94a")
        s += "".join(_c(80 + (k * 211) % 1700, 60 + (k * 97) % 260, 5, "#fff") for k in range(24))
        for x, h, w in ((60, 420, 300), (420, 540, 260), (740, 360, 320), (1120, 600, 280), (1440, 460, 260), (1730, 520, 200)):
            s += _r(x, 860 - h, w, h, "#3a3f9e", 6, INK) + _windows(x + 24, 860 - h + 30, max(2, w // 80), h // 90, 38, 46, 26)
        s += _r(1050, 520, 14, 340, INK) + _c(1057, 500, 36, "#ffe66d", INK)
        return s
    if name == "bedroom":
        s = _r(0, 0, 1920, 1080, "#ffd6a5") + _r(0, 760, 1920, 320, "#c08457")
        s += _r(1060, 560, 700, 230, "#ff8fab", 24, INK) + _r(1080, 500, 220, 90, "#fff", 28, INK)
        s += _r(220, 140, 360, 380, "#a5d8ff", 16, INK) + _c(420, 290, 52, "#ffe66d", INK) + f'<path d="M400 140 L400 520 M220 330 L580 330" stroke="{INK}" stroke-width="6"/>'
        for k, (x, y) in enumerate(((700, 800), (860, 850), (520, 880), (1000, 900))):
            s += f'<g transform="translate({x} {y}) rotate({k * 17 - 20})">{_r(0, 0, 130, 160, "#fff", 6, INK)}{_r(16, 30, 98, 8, "#ef4444")}{_r(16, 60, 78, 8, "#ef4444")}{_r(16, 90, 90, 8, "#ef4444")}</g>'
        s += _r(720, 150, 220, 280, "#fff", 8, INK) + '<text x="830" y="230" text-anchor="middle" font-size="40" font-weight="900" fill="#ef4444">HÓA ĐƠN</text>' + _r(750, 260, 160, 8, "#ef4444") + _r(750, 290, 120, 8, "#ef4444")
        return s
    if name == "karaoke":
        s = _r(0, 0, 1920, 1080, "#ff5ec4") + _r(0, 760, 1920, 320, "#3a0ca3")
        s += f'<path d="M960 0 L560 760 L760 760 Z" fill="#fff" opacity=".12"/><path d="M960 0 L1360 760 L1160 760 Z" fill="#ffe66d" opacity=".16"/>'
        s += _r(1180, 190, 560, 330, "#111827", 20, INK) + '<text data-layout-ignore x="1460" y="400" text-anchor="middle" font-size="130" font-weight="900" fill="#7dd3fc">♪ ♫ ♪</text>'
        s += _c(560, 130, 70, "#e5e7eb", INK) + f'<path d="M490 130 L630 130 M560 60 L560 200" stroke="{INK}" stroke-width="4"/><path d="M560 0 L560 60" stroke="{INK}" stroke-width="6"/>'
        s += _r(120, 560, 820, 200, "#7b2cbf", 40, INK) + "".join(_r(150 + k * 260, 520, 220, 120, "#9d4edd", 30, INK) for k in range(3))
        return s
    if name == "corridor":
        s = _r(0, 0, 1920, 1080, "#4361ee") + _r(0, 800, 1920, 280, "#1d2a62")
        for k in range(5):
            x = 120 + k * 350
            s += _r(x, 230, 240, 560, "#f72585", 14, INK) + _r(x + 70, 300, 100, 70, "#ffd166", 8, INK) + _c(x + 200, 540, 14, "#ffd166", INK)
            s += f'<text x="{x + 120}" y="352" text-anchor="middle" font-size="52" font-weight="900" fill="{INK}">{[5, 7, 9, 11, 12][k]}</text>'
            s += _c(x + 120, 130, 30, "#fff3b0", INK)
        return s
    if name == "office":
        s = _r(0, 0, 1920, 1080, "#a7c7e7") + _r(0, 780, 1920, 300, "#8d6e63")
        s += _r(120, 120, 760, 460, "#fff", 12, INK) + f'<path d="M120 220 L880 220 M120 320 L880 320 M120 420 L880 420 M120 520 L880 520 M420 120 L420 580" stroke="{INK}" stroke-width="4"/>'
        s += _r(1100, 560, 640, 60, "#c68b59", 14, INK) + _r(1130, 620, 40, 190, "#a16207", 6, INK) + _r(1670, 620, 40, 190, "#a16207", 6, INK)
        s += _r(1300, 160, 380, 260, "#cbd5e1", 12, INK) + "".join(_r(1330 + k * 110, 190, 90, 200, c, 6, INK) for k, c in enumerate(["#f87171", "#60a5fa", "#fbbf24"]))
        return s
    if name == "corner":
        s = _r(0, 0, 1920, 1080, "#2b1055") + _r(0, 780, 1920, 300, "#14081f")
        s += f'<path d="M960 0 L960 120" stroke="{INK}" stroke-width="6"/><path d="M880 120 L1040 120 L1240 780 L680 780 Z" fill="#ffe66d" opacity=".16"/>' + _c(960, 130, 46, "#ffe66d", INK)
        s += _r(1140, 560, 600, 220, "#6a0572", 36, INK) + _r(1140, 500, 600, 90, "#8e2a98", 36, INK) + _r(160, 620, 420, 40, "#c08457", 10, INK) + _r(220, 660, 30, 120, "#a16207", 6, INK) + _r(500, 660, 30, 120, "#a16207", 6, INK)
        return s
    if name == "night":
        s = _r(0, 0, 1920, 1080, "#14213d") + "".join(_c(60 + (k * 257) % 1860, 50 + (k * 139) % 700, 4 + k % 3, "#fff") for k in range(40))
        s += _c(1640, 180, 80, "#ffe66d", INK) + _r(0, 860, 1920, 220, "#0b132b")
        return s
    return _r(0, 0, 1920, 1080, color or "#ffe66d") + _r(0, 820, 1920, 260, "#00000022")


BGS = ("bar", "drinkshop", "street", "bedroom", "karaoke", "corridor", "office", "corner", "night", "plain")

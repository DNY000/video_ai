r"""Phong cách "kinh tế · giấy da vàng": nền màu đất ngả vàng + minh họa đồng tiền, tờ tiền, biểu đồ, vật dụng (không người que, không ảnh AI).

Dùng trong scenes.json: overlay {"kind": "econ", "bg": "parchment", "items": [...]} — viết bằng tools/econ_dsl.py.
Mỗi phần tử có `at` = cụm trong lời đọc; phần tử hiện ra khi giọng đọc tới cụm đó (cùng cơ chế với doodle).
Phần tử: text, coin, stack, bill, tag, icon, basket, scale, bars, line, arrow, badge, big, card, stat.
Đặt trong <project>/overlays.py:  from econ_lib import ov_econ;  OVERLAYS = {"econ": ov_econ}
"""
import json
import math
import pathlib
import random
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_it_day import anchor, e  # noqa: E402
from overlays_lib import css, hold_of, times, tw  # noqa: E402

INK, GOLD, GOLD_D, RED, GREEN, TEAL = "#3a2814", "#e3a82b", "#a8741a", "#b8432f", "#4f7f36", "#3f7f7a"
CREAM, BROWN, PINK, BILL, PAPER = "#f7ecc8", "#8a5a2b", "#e8a39a", "#cfe0a8", "#fbf1cf"
SERIF = "Georgia, 'Times New Roman', serif"
S = f'stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
ICON_KINDS = ("pho", "rice", "meat", "fuel", "gas", "house", "pill", "bread", "wallet", "piggy", "bank", "truck", "cart", "press", "scissors", "handshake", "doc", "gavel", "court", "clapper", "tv", "play", "building", "bag", "globe", "ballot", "calendar", "hourglass", "popcorn", "news")
BGS = ("parchment", "parchment_dark")
ITEM_TYPES = ("text", "coin", "stack", "bill", "tag", "icon", "basket", "scale", "bars", "line", "arrow", "badge", "big", "card", "stat", "stamp", "timeline")


# ------------------------------------------------------------------ nền giấy da
def parchment(name="parchment"):
    rnd = random.Random(7)
    dark = name == "parchment_dark"
    c0, c1 = ("#d9c186", "#b99a56") if dark else ("#f0e0b0", "#d8bf84")
    fib = ""
    for _ in range(300):
        x, y = rnd.uniform(0, 1920), rnd.uniform(0, 1080)
        fib += (f'<path d="M{x:.0f} {y:.0f} q{rnd.uniform(-14, 14):.0f} {rnd.uniform(-9, 9):.0f} {rnd.uniform(14, 46):.0f} {rnd.uniform(-7, 7):.0f}" '
                f'stroke="#9c7a3c" stroke-opacity="{rnd.uniform(.07, .2):.2f}" stroke-width="{rnd.uniform(1, 2.5):.1f}" fill="none"/>')
    stains = "".join(f'<circle cx="{rnd.uniform(100, 1820):.0f}" cy="{rnd.uniform(80, 1000):.0f}" r="{rnd.uniform(60, 220):.0f}" fill="#b98f3e" fill-opacity="{rnd.uniform(.02, .045):.3f}"/>' for _ in range(9))
    corner = lambda x, y, sx, sy: (f'<path d="M{x} {y + sy * 90} V{y} H{x + sx * 90}" fill="none" stroke="#8a6a30" stroke-width="6" stroke-linecap="round"/>'
                                   f'<circle cx="{x + sx * 22}" cy="{y + sy * 22}" r="7" fill="#8a6a30"/>')
    return (f'<defs><radialGradient id="pg" cx="50%" cy="46%" r="75%"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></radialGradient>'
            f'<radialGradient id="pv" cx="50%" cy="50%" r="72%"><stop offset=".62" stop-color="#5a3a10" stop-opacity="0"/><stop offset="1" stop-color="#5a3a10" stop-opacity=".38"/></radialGradient></defs>'
            f'<rect width="1920" height="1080" fill="url(#pg)"/>{stains}{fib}'
            f'<rect x="34" y="34" width="1852" height="1012" rx="14" fill="none" stroke="#8a6a30" stroke-width="3" stroke-opacity=".8"/>'
            f'<rect x="48" y="48" width="1824" height="984" rx="8" fill="none" stroke="#8a6a30" stroke-width="1.5" stroke-opacity=".6"/>'
            f'{corner(70, 70, 1, 1)}{corner(1850, 70, -1, 1)}{corner(70, 1010, 1, -1)}{corner(1850, 1010, -1, -1)}'
            f'<rect width="1920" height="1080" fill="url(#pv)"/>')


# ------------------------------------------------------------------ đồng tiền, tờ tiền
def coin_svg(sym="₫", r=62):
    return (f'<circle r="{r}" fill="{GOLD}" {S}/><circle r="{r - 14}" fill="none" stroke="{GOLD_D}" stroke-width="4"/>'
            f'<path d="M{-r + 12} -10 A{r - 12} {r - 12} 0 0 1 8 {-r + 12}" fill="none" stroke="#fff3c4" stroke-width="6" stroke-linecap="round" opacity=".7"/>'
            f'<text x="0" y="{r * 0.34:.0f}" text-anchor="middle" font-family="Arial, Segoe UI, sans-serif" font-size="{r * 0.95:.0f}" font-weight="900" fill="{INK}">{e(sym)}</text>')


def stack_svg(n=5):
    out = ""
    for i in range(n):
        y = 60 - i * 22
        out += (f'<ellipse cx="0" cy="{y + 14}" rx="74" ry="24" fill="{GOLD_D}" {S}/><rect x="-74" y="{y - 8}" width="148" height="22" fill="{GOLD_D}"/>'
                f'<path d="M-74 {y - 8} V{y + 14} M74 {y - 8} V{y + 14}" {S}/><ellipse cx="0" cy="{y - 8}" rx="74" ry="24" fill="{GOLD}" {S}/>')
    return out


def bill_svg(text="100.000", color=BILL, w=330, h=170):
    return (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="14" fill="{color}" {S}/>'
            f'<rect x="{-w / 2 + 14}" y="{-h / 2 + 14}" width="{w - 28}" height="{h - 28}" rx="8" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="9 6"/>'
            f'<ellipse cx="0" cy="4" rx="36" ry="36" fill="#f2f7df" {S}/><circle cx="0" cy="-5" r="11" fill="{color}" stroke="{INK}" stroke-width="3.5"/>'
            f'<path d="M-20 30 Q0 8 20 30" fill="{color}" stroke="{INK}" stroke-width="3.5"/>'
            f'<text x="{-w / 2 + 30}" y="{-h / 2 + 50}" font-family="{SERIF}" font-size="34" font-weight="900" fill="{INK}">{e(text)}</text>'
            f'<text x="{w / 2 - 30}" y="{h / 2 - 26}" text-anchor="end" font-family="{SERIF}" font-size="34" font-weight="900" fill="{INK}">{e(text)}</text>')


def tag_svg(text, strike=False, color=PAPER, w=250):
    w = max(w, 26 * len(text) + 120)
    t = (f'<path d="M{-w / 2} 0 L{-w / 2 + 44} -46 H{w / 2} V46 H{-w / 2 + 44} Z" fill="{color}" {S}/><circle cx="{-w / 2 + 44}" cy="0" r="9" fill="#e9d8a6" {S}/>'
         f'<path d="M{-w / 2 + 44} 0 Q{-w / 2 - 30} -50 {-w / 2 - 60} -70" fill="none" stroke="{INK}" stroke-width="4"/>'
         f'<text x="{(-w / 2 + 44 + w / 2) / 2}" y="14" text-anchor="middle" font-family="{SERIF}" font-size="40" font-weight="900" fill="{INK}">{e(text)}</text>')
    if strike:
        t += f'<path d="M{-w / 2 + 62} 28 L{w / 2 - 14} -28" stroke="{RED}" stroke-width="8" stroke-linecap="round"/>'
    return t


# ------------------------------------------------------------------ vật dụng (toạ độ quanh gốc, ~±100)
def icon_svg(kind, **kw):
    if kind == "pho":
        return (f'<path d="M-24 -78 q-12 -16 0 -32 t0 -32" fill="none" stroke="{INK}" stroke-opacity=".4" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M14 -78 q-12 -16 0 -32 t0 -32" fill="none" stroke="{INK}" stroke-opacity=".4" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M-92 -12 H92 Q92 72 0 84 Q-92 72 -92 -12 Z" fill="#f6efd8" {S}/><ellipse cx="0" cy="-12" rx="92" ry="22" fill="#e9c98a" {S}/>'
                f'<path d="M-56 -14 q14 -12 28 0 t28 0 t28 0 t28 0" fill="none" stroke="{INK}" stroke-width="4"/>'
                f'<rect x="-34" y="-32" width="34" height="14" rx="5" fill="#b5533a" {S}/><rect x="2" y="-34" width="30" height="14" rx="5" fill="#c4694a" {S}/>'
                f'<circle cx="52" cy="-22" r="7" fill="{GREEN}"/><circle cx="-56" cy="-24" r="7" fill="{GREEN}"/>'
                f'<path d="M-54 44 H54" stroke="{GOLD_D}" stroke-width="6" stroke-linecap="round"/>'
                f'<path d="M52 -30 L122 -96 M66 -22 L134 -84" stroke="{BROWN}" stroke-width="8" stroke-linecap="round"/>')
    if kind == "rice":
        return (f'<path d="M-62 -66 Q-74 0 -72 58 Q-70 92 -38 92 H38 Q70 92 72 58 Q74 0 62 -66 Z" fill="#dcc080" {S}/>'
                f'<path d="M-62 -66 Q0 -92 62 -66 L48 -92 Q0 -108 -48 -92 Z" fill="#c9a45c" {S}/>'
                f'<path d="M-40 -74 Q0 -62 40 -74" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
                f'<text x="0" y="40" text-anchor="middle" font-family="{SERIF}" font-size="42" font-weight="900" fill="{INK}">GẠO</text>')
    if kind == "meat":
        return (f'<path d="M-30 -54 Q44 -92 76 -22 Q86 42 14 56 Q-34 56 -24 8 Z" fill="#c0603a" {S}/><path d="M-6 -30 Q30 -50 52 -14" fill="none" stroke="#f1c9a8" stroke-width="9" stroke-linecap="round"/>'
                f'<path d="M-24 14 L-76 66" stroke="{CREAM}" stroke-width="18" stroke-linecap="round"/><path d="M-24 14 L-76 66" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-dasharray="1 40"/>'
                f'<circle cx="-82" cy="60" r="14" fill="{CREAM}" {S}/><circle cx="-66" cy="76" r="14" fill="{CREAM}" {S}/>')
    if kind == "fuel":
        return (f'<rect x="-56" y="-92" width="112" height="172" rx="14" fill="{RED}" {S}/><rect x="-38" y="-72" width="76" height="46" rx="6" fill="{CREAM}" {S}/>'
                f'<path d="M0 -62 C-14 -46 -14 -34 0 -34 C14 -34 14 -46 0 -62 Z" fill="{GOLD}" stroke="{INK}" stroke-width="3"/>'
                f'<rect x="-72" y="76" width="144" height="18" rx="6" fill="#5b4a3a" {S}/><path d="M56 -30 H84 Q100 -30 100 -14 V40 Q100 52 112 52" fill="none" {S}/>'
                f'<rect x="104" y="38" width="22" height="40" rx="5" fill="#5b4a3a" {S}/><rect x="-30" y="0" width="60" height="14" rx="4" fill="#e6a899" {S}/>')
    if kind == "gas":
        return (f'<rect x="-48" y="-62" width="96" height="140" rx="32" fill="#d9533d" {S}/><rect x="-18" y="-98" width="36" height="38" rx="8" fill="#8e8e8e" {S}/>'
                f'<path d="M-30 -100 H30" stroke="{INK}" stroke-width="9" stroke-linecap="round"/><path d="M-48 -18 H48 M-48 42 H48" stroke="{INK}" stroke-width="4"/>'
                f'<text x="0" y="24" text-anchor="middle" font-family="{SERIF}" font-size="34" font-weight="900" fill="{CREAM}">GAS</text>'
                f'<path d="M-52 78 H52" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')
    if kind == "house":
        return (f'<path d="M-100 -6 L0 -88 L100 -6 Z" fill="{RED}" {S}/><rect x="-76" y="-8" width="152" height="94" fill="#f3dca0" {S}/>'
                f'<rect x="-20" y="22" width="40" height="64" rx="4" fill="{BROWN}" {S}/><rect x="34" y="6" width="30" height="30" fill="#bfe0e8" {S}/><rect x="-64" y="6" width="30" height="30" fill="#bfe0e8" {S}/>'
                f'<rect x="38" y="-82" width="22" height="42" fill="#c0603a" {S}/>')
    if kind == "pill":
        return (f'<rect x="-44" y="-52" width="88" height="128" rx="14" fill="#f2f7df" {S}/><rect x="-34" y="-86" width="68" height="36" rx="8" fill="{TEAL}" {S}/>'
                f'<rect x="-8" y="-26" width="16" height="58" rx="3" fill="{RED}"/><rect x="-29" y="-5" width="58" height="16" rx="3" fill="{RED}"/>'
                f'<g transform="translate(96 40) rotate(-35)"><rect x="-34" y="-16" width="68" height="32" rx="16" fill="#f2f7df" {S}/><path d="M0 -16 V16" {S}/><rect x="-34" y="-16" width="34" height="32" rx="16" fill="{GOLD}" {S}/></g>')
    if kind == "bread":
        return (f'<g transform="rotate(-22)"><rect x="-110" y="-34" width="220" height="68" rx="34" fill="#e0a24f" {S}/>'
                f'<path d="M-70 -30 L-52 30 M-26 -32 L-8 32 M18 -32 L36 32 M62 -30 L78 28" stroke="#f7e0a8" stroke-width="9" stroke-linecap="round"/></g>')
    if kind == "wallet":
        return (f'<circle cx="34" cy="-52" r="26" fill="{GOLD}" {S}/><rect x="-86" y="-46" width="172" height="118" rx="18" fill="{BROWN}" {S}/>'
                f'<path d="M-86 -14 H86" stroke="{INK}" stroke-width="5"/><rect x="26" y="4" width="70" height="42" rx="12" fill="#a97a43" {S}/><circle cx="52" cy="25" r="9" fill="{GOLD}" {S}/>')
    if kind == "piggy":
        return (f'<path d="M-40 -52 L-24 -88 L-4 -56 Z" fill="{PINK}" {S}/><ellipse cx="0" cy="0" rx="96" ry="68" fill="{PINK}" {S}/><ellipse cx="98" cy="8" rx="24" ry="19" fill="#f0b9b0" {S}/>'
                f'<circle cx="92" cy="8" r="4.5" fill="{INK}"/><circle cx="108" cy="8" r="4.5" fill="{INK}"/><circle cx="56" cy="-22" r="7" fill="{INK}"/>'
                f'<rect x="-58" y="52" width="26" height="36" rx="8" fill="{PINK}" {S}/><rect x="30" y="52" width="26" height="36" rx="8" fill="{PINK}" {S}/>'
                f'<path d="M-96 -6 q-26 -6 -16 -28 q8 14 22 6" fill="none" {S}/><path d="M-24 -66 H20" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>'
                f'<circle cx="-2" cy="-112" r="26" fill="{GOLD}" {S}/><text x="-2" y="-102" text-anchor="middle" font-family="Arial,sans-serif" font-size="30" font-weight="900" fill="{INK}">₫</text>')
    if kind == "bank":
        cols = "".join(f'<rect x="{x}" y="-24" width="24" height="92" fill="{CREAM}" {S}/>' for x in (-72, -28, 16, 52))
        return (f'<path d="M-104 -28 L0 -94 L104 -28 Z" fill="{CREAM}" {S}/><circle cx="0" cy="-54" r="16" fill="{GOLD}" {S}/>{cols}'
                f'<rect x="-100" y="68" width="200" height="16" fill="#d8c08a" {S}/><rect x="-112" y="84" width="224" height="16" fill="#c4a96c" {S}/>')
    if kind == "truck":
        return (f'<rect x="-112" y="-60" width="140" height="102" rx="8" fill="#d8c08a" {S}/><path d="M28 -34 H78 L108 0 V42 H28 Z" fill="{TEAL}" {S}/><path d="M42 -22 H72 L90 -2 H42 Z" fill="#bfe0e8" {S}/>'
                f'<circle cx="-62" cy="48" r="24" fill="#4a4a4a" {S}/><circle cx="-62" cy="48" r="9" fill="#cfcfcf"/><circle cx="68" cy="48" r="24" fill="#4a4a4a" {S}/><circle cx="68" cy="48" r="9" fill="#cfcfcf"/>')
    if kind == "cart":
        return (f'<path d="M-112 -70 H-80 L-52 30 H70 L96 -40 H-72" fill="#ede0b8" {S}/><path d="M-60 -40 L-46 20 M-18 -40 L-10 22 M26 -40 L30 22 M64 -38 L58 22" stroke="{INK}" stroke-width="3.5"/>'
                f'<circle cx="-34" cy="62" r="15" fill="#4a4a4a" {S}/><circle cx="52" cy="62" r="15" fill="#4a4a4a" {S}/>')
    if kind == "press":
        return (f'<rect x="-96" y="-26" width="150" height="104" rx="12" fill="#7d8f9c" {S}/><rect x="-78" y="-8" width="114" height="22" rx="8" fill="{INK}"/>'
                f'<circle cx="-60" cy="50" r="12" fill="{GOLD}" {S}/><circle cx="-24" cy="50" r="12" fill="{RED}" {S}/>'
                f'<g transform="translate(70 -4) rotate(18)"><rect x="-8" y="-30" width="96" height="48" rx="6" fill="{BILL}" {S}/></g>'
                f'<g transform="translate(78 34) rotate(-6)"><rect x="-8" y="-24" width="96" height="48" rx="6" fill="#bcd68e" {S}/></g>')
    if kind == "handshake":
        return (f'<g transform="rotate(-8)"><rect x="-128" y="-30" width="80" height="62" rx="10" fill="{TEAL}" {S}/><rect x="48" y="-30" width="80" height="62" rx="10" fill="{BROWN}" {S}/>'
                f'<path d="M-50 -24 L-8 -44 Q20 -52 44 -30 L50 28 L12 52 Q-16 60 -42 36 Z" fill="#f0c9a0" {S}/>'
                f'<path d="M-30 -2 L6 22 M-20 -18 L18 6 M-8 -32 L28 -8" stroke="{INK}" stroke-width="4.5" stroke-linecap="round"/>'
                f'<path d="M-70 -62 V-92 M0 -78 V-108 M70 -62 V-92" stroke="{GOLD_D}" stroke-width="7" stroke-linecap="round"/></g>')
    if kind == "doc":
        return (f'<path d="M-70 -96 H34 L74 -56 V96 H-70 Z" fill="{PAPER}" {S}/><path d="M34 -96 V-56 H74" fill="#e9d8a6" {S}/>'
                f'<path d="M-46 -52 H12 M-46 -22 H48 M-46 8 H48 M-46 38 H18" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-opacity=".75"/>'
                f'<path d="M-46 76 q14 -24 24 -2 t26 -4 t22 0" fill="none" stroke="{TEAL}" stroke-width="5" stroke-linecap="round"/>'
                f'<circle cx="46" cy="70" r="20" fill="{RED}" {S}/><path d="M36 70 l7 7 l12 -14" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "gavel":
        return (f'<g transform="rotate(-32)"><rect x="-76" y="-64" width="152" height="64" rx="14" fill="{BROWN}" {S}/><rect x="-96" y="-72" width="30" height="80" rx="8" fill="{GOLD_D}" {S}/>'
                f'<rect x="66" y="-72" width="30" height="80" rx="8" fill="{GOLD_D}" {S}/><rect x="-10" y="0" width="20" height="130" rx="8" fill="#a97a43" {S}/></g>'
                f'<rect x="-90" y="82" width="180" height="26" rx="8" fill="#a97a43" {S}/><rect x="-70" y="60" width="140" height="22" rx="8" fill="{BROWN}" {S}/>')
    if kind == "court":
        cols = "".join(f'<rect x="{x}" y="-22" width="22" height="92" fill="{CREAM}" {S}/>' for x in (-80, -42, -4, 34, 72))
        return (f'<path d="M-112 -26 L0 -98 L112 -26 Z" fill="{CREAM}" {S}/><text x="0" y="-38" text-anchor="middle" font-family="{SERIF}" font-size="44" font-weight="900" fill="{INK}">§</text>{cols}'
                f'<rect x="-108" y="70" width="216" height="16" fill="#d8c08a" {S}/><rect x="-122" y="86" width="244" height="16" fill="#c4a96c" {S}/>')
    if kind == "clapper":
        stripes = "".join(f'<path d="M{x} -74 l22 -34 h24 l-22 34 Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>' for x in (-82, -34, 14, 62))
        return (f'<rect x="-100" y="-62" width="200" height="150" rx="10" fill="#33291d" {S}/><path d="M-100 -62 L100 -62 L100 -90 L-100 -90 Z" fill="#33291d" {S}/>{stripes}'
                f'<path d="M-76 -20 H76 M-76 20 H76 M-76 58 H20" stroke="{CREAM}" stroke-width="5" stroke-linecap="round" stroke-opacity=".8"/>')
    if kind == "tv":
        return (f'<path d="M-26 -100 L0 -66 L26 -100" fill="none" {S}/><rect x="-110" y="-66" width="220" height="150" rx="22" fill="#6a5a45" {S}/><rect x="-90" y="-46" width="180" height="110" rx="12" fill="#bfe0e8" {S}/>'
                f'<path d="M-14 -22 L30 10 L-14 42 Z" fill="{RED}" {S}/><rect x="-50" y="84" width="100" height="14" rx="6" fill="#6a5a45" {S}/>')
    if kind == "play":
        return (f'<rect x="-112" y="-70" width="224" height="140" rx="30" fill="{RED}" {S}/><path d="M-26 -38 L46 0 L-26 38 Z" fill="{CREAM}" {S}/>')
    if kind == "building":
        wins = "".join(f'<rect x="{x}" y="{y}" width="18" height="22" fill="#bfe0e8" stroke="{INK}" stroke-width="3"/>' for x in (-60, -28, 4, 36) for y in (-84, -48, -12, 24))
        return (f'<rect x="-76" y="-104" width="152" height="196" fill="#c9b27a" {S}/>{wins}<rect x="-20" y="50" width="40" height="42" fill="{BROWN}" {S}/>'
                f'<rect x="76" y="-34" width="52" height="126" fill="#b39b62" {S}/><rect x="92" y="-14" width="18" height="22" fill="#bfe0e8" stroke="{INK}" stroke-width="3"/><rect x="92" y="26" width="18" height="22" fill="#bfe0e8" stroke="{INK}" stroke-width="3"/>')
    if kind == "bag":
        return (f'<path d="M-36 -78 Q0 -110 36 -78 L24 -58 H-24 Z" fill="#c9a45c" {S}/><path d="M-26 -56 C-110 0 -110 92 -50 96 H50 C110 92 110 0 26 -56 Z" fill="#d4b062" {S}/>'
                f'<path d="M-30 -60 H30" stroke="{RED}" stroke-width="9" stroke-linecap="round"/><text x="0" y="58" text-anchor="middle" font-family="Arial,sans-serif" font-size="84" font-weight="900" fill="{INK}">$</text>')
    if kind == "globe":
        return (f'<circle r="96" fill="#9ccbd6" {S}/><path d="M-60 -34 q18 -30 46 -22 q-6 24 18 30 q-26 16 -20 44 q-30 -4 -44 -52 Z" fill="{GREEN}" stroke="{INK}" stroke-width="3.5"/>'
                f'<path d="M24 -64 q40 14 44 52 q-28 -2 -34 22 q-22 -26 -10 -74 Z" fill="{GREEN}" stroke="{INK}" stroke-width="3.5"/><path d="M0 -96 Q-52 0 0 96 M0 -96 Q52 0 0 96 M-96 0 H96" fill="none" stroke="{INK}" stroke-width="3" stroke-opacity=".6"/>')
    if kind == "ballot":
        return (f'<rect x="-100" y="-10" width="200" height="104" rx="10" fill="{TEAL}" {S}/><rect x="-56" y="14" width="112" height="14" rx="7" fill="{INK}"/>'
                f'<g transform="rotate(-6) translate(0 -58)"><rect x="-44" y="-52" width="88" height="96" rx="6" fill="{PAPER}" {S}/><path d="M-22 -4 l14 14 l30 -34" fill="none" stroke="{GREEN}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></g>')
    if kind == "calendar":
        dots = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{INK}" fill-opacity=".6"/>' for x in (-60, -30, 0, 30, 60) for y in (10, 38, 66))
        return (f'<rect x="-92" y="-84" width="184" height="178" rx="14" fill="{PAPER}" {S}/><path d="M-92 -84 H92 V-30 H-92 Z" fill="{RED}" {S}/>{dots}'
                f'<path d="M-52 -104 V-64 M52 -104 V-64" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><circle cx="30" cy="38" r="22" fill="none" stroke="{RED}" stroke-width="6"/>')
    if kind == "hourglass":
        return (f'<rect x="-70" y="-100" width="140" height="18" rx="6" fill="{BROWN}" {S}/><rect x="-70" y="82" width="140" height="18" rx="6" fill="{BROWN}" {S}/>'
                f'<path d="M-56 -82 H56 Q56 -20 8 0 Q56 20 56 82 H-56 Q-56 20 -8 0 Q-56 -20 -56 -82 Z" fill="#f3e6bd" {S}/><path d="M-40 -74 H40 Q34 -34 0 -10 Q-34 -34 -40 -74 Z" fill="{GOLD}"/>'
                f'<path d="M-44 76 Q0 40 44 76 Z" fill="{GOLD}"/><path d="M0 -6 V44" stroke="{GOLD_D}" stroke-width="5"/>')
    if kind == "popcorn":
        corn = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#fff1c2" stroke="{INK}" stroke-width="4"/>' for x, y in ((-48, -58), (-8, -76), (34, -62), (60, -34), (-66, -26), (-20, -38), (22, -32)))
        stripes = "".join(f'<path d="M{x} -6 L{x * 0.82:.0f} 94" stroke="{RED}" stroke-width="22"/>' for x in (-60, -20, 20, 60))
        return (f'{corn}<path d="M-78 -8 H78 L60 96 H-60 Z" fill="{CREAM}" {S}/>{stripes}<path d="M-78 -8 H78 L60 96 H-60 Z" fill="none" {S}/>')
    if kind == "news":
        return (f'<rect x="-104" y="-80" width="208" height="164" rx="8" fill="{PAPER}" {S}/><rect x="-84" y="-62" width="168" height="34" fill="{INK}"/>'
                f'<rect x="-84" y="-14" width="76" height="62" fill="#bfe0e8" {S}/><path d="M6 -8 H84 M6 14 H84 M6 36 H84 M-84 66 H84" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-opacity=".7"/>')
    if kind == "scissors":
        return ""
    return ""


def scale_svg(tilt=0, left="coins", right="bread", nl=6, nr=2):
    """Cân: tilt>0 bên phải thấp xuống. left/right: 'coins' | 'bread'."""
    t = math.radians(tilt)
    arm = 150
    lx, ly = -arm * math.cos(t), -90 - arm * math.sin(t)
    rx, ry = arm * math.cos(t), -90 + arm * math.sin(t)
    hang = 96

    def pan(cx, cy, kind, n):
        top = cy + hang
        out = (f'<path d="M{cx} {cy} L{cx - 56} {top} M{cx} {cy} L{cx + 56} {top}" stroke="{INK}" stroke-width="4"/>'
               f'<path d="M{cx - 66} {top} H{cx + 66} Q{cx + 50} {top + 24} {cx} {top + 24} Q{cx - 50} {top + 24} {cx - 66} {top} Z" fill="#c4a96c" {S}/>')
        if kind == "coins":
            for k in range(n):
                row, col = divmod(k, 3)
                out += f'<g transform="translate({cx - 38 + col * 38 + (row % 2) * 10} {top - 14 - row * 22})"><circle r="19" fill="{GOLD}" {S}/><circle r="10" fill="none" stroke="{GOLD_D}" stroke-width="3"/></g>'
        else:
            for k in range(n):
                out += f'<g transform="translate({cx - 20 + k * 44} {top - 20}) rotate(-14)"><rect x="-32" y="-14" width="64" height="28" rx="14" fill="#e0a24f" {S}/></g>'
        return out
    return (f'<path d="M0 -92 V84" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M-60 90 H60 L40 70 H-40 Z" fill="#8a6a30" {S}/>'
            f'<path d="M{lx:.0f} {ly:.0f} L{rx:.0f} {ry:.0f}" stroke="{INK}" stroke-width="12" stroke-linecap="round"/><circle cx="0" cy="-90" r="14" fill="{GOLD}" {S}/>'
            f'{pan(round(lx), round(ly), left, nl)}{pan(round(rx), round(ry), right, nr)}')


def basket_svg():
    weave = "".join(f'<path d="M{-92 + k * 4} {-6 + k * 22} H{92 - k * 4}" stroke="{INK}" stroke-width="3" stroke-opacity=".5"/>' for k in range(4))
    return (f'<path d="M-100 -10 H100 L78 84 Q0 98 -78 84 Z" fill="#c99a52" {S}/>{weave}'
            f'<path d="M-90 -10 Q-92 -92 0 -94 Q92 -92 90 -10" fill="none" stroke="{BROWN}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M-100 -10 H100" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>')


# ------------------------------------------------------------------ biểu đồ
def _lines(label, x, y, size, anchor="middle", color=INK, weight=700):
    parts = str(label).split("|")
    return "".join(f'<text x="{x:.0f}" y="{y + i * (size + 6):.0f}" text-anchor="{anchor}" font-family="{SERIF}" font-size="{size}" font-weight="{weight}" fill="{color}">{e(t)}</text>' for i, t in enumerate(parts))


def _poly_len(pts):
    return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))


# ------------------------------------------------------------------ kiểm tra cho script_lint
def check(tag, s, narration, err, warn):
    o = s.get("overlay") or {}
    if o.get("bg", "parchment") not in BGS:
        err(f"{tag} econ: bg '{o.get('bg')}' không có. Có: {', '.join(BGS)}")
    last = -1.0
    for it in o.get("items", []):
        t = it.get("t")
        if t not in ITEM_TYPES:
            err(f"{tag} econ: phần tử t='{t}' không hợp lệ. Có: {', '.join(ITEM_TYPES)}")
            continue
        if t == "icon" and it.get("kind") not in ICON_KINDS:
            err(f"{tag} econ: icon '{it.get('kind')}' không có. Có: {', '.join(k for k in ICON_KINDS if k != 'scissors')}")
        for key in ("at", "shrink_at"):
            ph = it.get(key)
            if ph and ph not in narration:
                warn(f"{tag} econ: {key} '{ph}' không có trong lời đọc — sẽ bị trải đều")
        for key in ("at_lines", "at_bars", "at_items"):
            for ph in it.get(key) or []:
                if ph and ph not in narration:
                    warn(f"{tag} econ: {key} '{ph}' không có trong lời đọc — sẽ bị trải đều")
        ph = it.get("at")
        if ph and ph in narration:
            pos = narration.index(ph)
            if pos + 0.01 < last:
                warn(f"{tag} econ: '{ph}' đứng trước phần tử trước đó trong lời đọc — liệt kê phần tử theo thứ tự lời đọc")
            last = max(last, pos)
    if len(o.get("items", [])) > 9:
        warn(f"{tag} econ: {len(o['items'])} phần tử — quá rối cho 1 cảnh")


# ------------------------------------------------------------------ overlay
def ov_econ(s, o):
    p = s["id"]
    items = o["items"]
    lead, vd = s["_lead"], s["_vd"]
    end = lead + vd
    rules = {
        f".{p}-h": f"position:absolute; display:flex; align-items:center; justify-content:center; text-align:center; font-family:{SERIF}; color:{INK}; font-weight:800; line-height:1.18",
        f".{p}-badge": f"display:inline-block; padding:10px 30px; border-radius:999px; border:5px solid {INK}; font-family:{SERIF}; font-weight:900; font-size:52px; box-shadow:6px 6px 0 {INK}",
        f".{p}-big": f"position:absolute; left:0; right:0; text-align:center; padding:22px 80px 26px; background:{INK}; border-top:7px solid {GOLD}; border-bottom:7px solid {GOLD}; color:#f6e7b8; font-family:{SERIF}; font-weight:900; font-size:96px; line-height:1.12; letter-spacing:-0.01em",
        f".{p}-bigsub": "display:block; font-size:44px; font-weight:700; color:#e3c97a; margin-top:6px; letter-spacing:0",
        f".{p}-card": f"position:absolute; background:{PAPER}; border:6px solid {INK}; border-radius:10px; padding:24px 34px 22px; box-shadow:10px 10px 0 rgba(58,40,20,0.85); color:{INK}; font-family:{SERIF}",
        f".{p}-ct": f"font-size:44px; font-weight:900; padding-bottom:8px; margin-bottom:8px; border-bottom:4px double {INK}",
        f".{p}-row": "display:flex; justify-content:space-between; gap:36px; font-size:36px; font-weight:700; padding:9px 0; border-bottom:2px dashed rgba(58,40,20,0.35)",
        f".{p}-stat": f"position:absolute; text-align:center; font-family:{SERIF}; color:{INK}",
        f".{p}-sv": "font-size:150px; font-weight:900; line-height:1; letter-spacing:-0.02em",
        f".{p}-sl": "font-size:40px; font-weight:700; margin-top:8px",
    }
    js = tw(f"#{p}-bgi", {"scale": 1.0}, {"scale": 1.045, "duration": vd + lead + 0.8, "ease": "none"}, 0)
    sfx = []
    bg = (f'<div id="{p}-bg" style="position:absolute;inset:0;overflow:hidden" data-layout-allow-overflow><div id="{p}-bgi" style="position:absolute;inset:0" data-layout-allow-overflow>'
          f'<svg viewBox="0 0 1920 1080" width="1920" height="1080" xmlns="http://www.w3.org/2000/svg" style="position:absolute;inset:0">{parchment(o.get("bg", "parchment"))}</svg></div></div>')

    heavy = any(i["t"] in ("bars", "line", "card", "basket") for i in items)
    texts = [i.get("text", "") for i in items if i["t"] in ("text", "big", "badge", "stat")] + [i.get("label", "") for i in items if i["t"] == "stat"] + [i.get("sub", "") for i in items if i["t"] == "big"]
    hold = max(2.4 if heavy else 1.6, min(3.4, hold_of(*texts)) if texts else 1.6)
    if o.get("final"):
        hold = 0.8
    ts = times(s, {"at": [i.get("at") for i in items]}, len(items), lo=0.45, hi=0.85, hold=hold)

    svg, html = "", ""
    for n, (it, t) in enumerate(zip(items, ts)):
        k = it["t"]
        x, y = it.get("x", 960), it.get("y", 480)
        sc = it.get("s", 1.0)
        gid = f"{p}-e{n}"
        pop = ({"scale": 0.35, "opacity": 0, "rotation": -10, "svgOrigin": f"{x} {y}"}, {"scale": 1, "opacity": 1, "rotation": 0, "duration": 0.45, "ease": "back.out(1.8)"})
        if k in ("coin", "stack", "bill", "tag", "icon", "scale", "basket"):
            if k == "coin":
                body = coin_svg(it.get("sym", "₫"))
            elif k == "stack":
                body = stack_svg(it.get("n", 5))
            elif k == "bill":
                body = bill_svg(it.get("text", "100.000"), it.get("color", BILL), it.get("w", 330), it.get("h", 170))
            elif k == "tag":
                body = tag_svg(it.get("text", ""), it.get("strike", False), it.get("color", PAPER))
            elif k == "scale":
                body = scale_svg(it.get("tilt", 0), it.get("left", "coins"), it.get("right", "bread"), it.get("nl", 6), it.get("nr", 2))
            elif k == "basket":
                body = ""
            else:
                body = icon_svg(it.get("kind"))
            rot = it.get("rot", 0)
            inner = f'<g transform="translate({x} {y}) rotate({rot}) scale({sc})">{body}</g>'
            if k == "basket":
                inner = f'<g transform="translate({x} {y}) scale({sc})">'
                its = it.get("items", [])
                m = len(its)
                for q, kd in enumerate(its):
                    dx = (q - (m - 1) / 2) * 92
                    inner += f'<g id="{gid}i{q}" transform="translate({dx:.0f} -62) scale(.62)">{icon_svg(kd)}</g>'
                inner += f'{basket_svg()}</g>'
            lab = ""
            if it.get("label"):
                lab = _lines(it["label"], x, y + (it.get("ly", 130)) * sc, it.get("lsize", 38), color=it.get("lcolor", INK))
            svg += f'<g id="{gid}" data-layout-allow-overlap>{inner}</g>'
            if lab:
                svg += f'<g id="{gid}-lab" data-layout-allow-overlap>{lab}</g>'
                js += tw(f"#{gid}-lab", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.35, "ease": "power2.out"}, t + 0.15)
            js += tw(f"#{gid}", pop[0], pop[1], t)
            sfx.append(("pop" if k != "coin" else "click-soft", t, 0.3))
            if it.get("shrink_at") or it.get("shrink"):
                tt = anchor(s, it["shrink_at"]) if it.get("shrink_at") in s["narration"] else t + 1.5
                js += tw(f"#{gid}", {"scale": 1, "svgOrigin": f"{x} {y}"}, {"scale": it.get("shrink", 0.6), "duration": 0.9, "ease": "power2.inOut", "immediateRender": False}, max(tt, t + 0.5))
            if k == "basket" and it.get("items"):
                at_items = it.get("at_items")
                bt = times(s, {"at": at_items}, len(its), lo=t - lead + 0.3, hi=0.85, hold=1.6)
                for q, tq in enumerate(bt):
                    js += tw(f"#{gid}i{q}", {"y": -90, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.35, "ease": "bounce.out"}, max(tq, t + 0.25))
        elif k == "stamp":
            col = it.get("color", RED)
            sw = 42 * len(it["text"]) + 80
            rot = it.get("rot", -8)
            svg += (f'<g id="{gid}" data-layout-allow-overlap><g transform="translate({x} {y}) rotate({rot}) scale({sc})">'
                    f'<rect x="{-sw / 2}" y="-52" width="{sw}" height="104" rx="12" fill="{PAPER}" fill-opacity=".55" stroke="{col}" stroke-width="9"/>'
                    f'<rect x="{-sw / 2 + 10}" y="-42" width="{sw - 20}" height="84" rx="7" fill="none" stroke="{col}" stroke-width="3"/>'
                    f'<text x="0" y="22" text-anchor="middle" font-family="{SERIF}" font-size="64" font-weight="900" fill="{col}">{e(it["text"])}</text></g></g>')
            js += tw(f"#{gid}", {"scale": 2.4, "opacity": 0, "svgOrigin": f"{x} {y}"}, {"scale": 1, "opacity": 1, "duration": 0.3, "ease": "power4.in"}, t)
            sfx.append(("impact-bass-1", t + 0.2, 0.4))
        elif k == "timeline":
            w, n = it.get("w", 1500), len(it["items"])
            gap = w / max(n - 1, 1)
            tt = times(s, {"at": it.get("at_items")}, n, lo=t - lead + 0.3, hi=0.9, hold=1.8)
            svg += (f'<path id="{gid}-ax" d="M{x - 40} {y} H{x + w + 50}" stroke="{INK}" stroke-width="8" stroke-linecap="round" data-layout-allow-overlap/>'
                    f'<path id="{gid}-ah" d="M{x + w + 34} {y - 16} L{x + w + 56} {y} L{x + w + 34} {y + 16}" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" data-layout-allow-overlap/>')
            js += tw(f"#{gid}-ax", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, t)
            js += tw(f"#{gid}-ah", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, t)
            for q, row in enumerate(it["items"]):
                px = x + gap * q
                col = row[2] if len(row) > 2 and row[2] else [GOLD, RED, TEAL, GREEN][q % 4]
                svg += (f'<g id="{gid}n{q}" data-layout-allow-overlap><circle cx="{px:.0f}" cy="{y}" r="17" fill="{col}" {S}/></g>'
                        f'<g id="{gid}t{q}" data-layout-allow-overlap>{_lines(row[0], px, y - 46, 38, color=col if col != GOLD else GOLD_D, weight=900)}{_lines(row[1], px, y + 64, 32)}</g>')
                js += tw(f"#{gid}n{q}", {"scale": 0.4, "opacity": 0, "svgOrigin": f"{px:.0f} {y}"}, {"scale": 1, "opacity": 1, "duration": 0.4, "ease": "back.out(1.8)"}, max(tt[q], t + 0.2))
                js += tw(f"#{gid}t{q}", {"opacity": 0, "y": 12}, {"opacity": 1, "y": 0, "duration": 0.35, "ease": "power2.out"}, max(tt[q], t + 0.2) + 0.1)
                sfx.append(("pop", max(tt[q], t + 0.2), 0.3))
        elif k == "arrow":
            up = it.get("dir", "up") == "up"
            col = it.get("color", GREEN if up else RED)
            body = (f'<path d="M0 -90 L70 -10 H28 V90 H-28 V-10 H-70 Z" fill="{col}" {S}/>' if up else f'<path d="M0 90 L70 10 H28 V-90 H-28 V10 H-70 Z" fill="{col}" {S}/>')
            svg += f'<g id="{gid}" data-layout-allow-overlap><g transform="translate({x} {y}) scale({sc})">{body}</g></g>'
            js += tw(f"#{gid}", {"y": 40 if up else -40, "opacity": 0, "scaleY": 0.4, "svgOrigin": f"{x} {y}"}, {"y": 0, "opacity": 1, "scaleY": 1, "duration": 0.5, "ease": "back.out(1.6)"}, t)
            sfx.append(("whoosh-short", t, 0.3))
        elif k == "bars":
            w, h = it.get("w", 700), it.get("h", 420)
            data = it["data"]
            nb = len(data)
            vmax = it.get("max") or max(d[1] for d in data)
            slot = w / nb
            bw = min(slot * 0.62, 190)
            g = f'<g id="{gid}-ax" data-layout-allow-overlap><path d="M{x - 20} {y + h} H{x + w + 20}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
            if it.get("title"):
                g += _lines(it["title"], x + w / 2, y - 92, 40)
            bt = times(s, {"at": it.get("at_bars")}, nb, lo=t - lead + 0.35, hi=0.9, hold=1.6)
            g += "</g>"
            bars = ""
            for q, d in enumerate(data):
                label, v = d[0], d[1]
                col = d[2] if len(d) > 2 and d[2] else [GOLD, RED, TEAL, GREEN][q % 4]
                vt = d[3] if len(d) > 3 and d[3] else str(v)
                bh = max(v / vmax * h, 6)
                bx = x + slot * q + (slot - bw) / 2
                by = y + h - bh
                bars += f'<rect id="{gid}b{q}" x="{bx:.0f}" y="{by:.0f}" width="{bw:.0f}" height="{bh:.0f}" rx="6" fill="{col}" {S} data-layout-allow-overlap/>'
                bars += f'<g id="{gid}v{q}" data-layout-allow-overlap>{_lines(vt, bx + bw / 2, by - 16, 40, weight=900)}</g>'
                bars += f'<g id="{gid}l{q}" data-layout-allow-overlap>{_lines(label, bx + bw / 2, y + h + 46, 32)}</g>'
                tq = max(bt[q], t + 0.2)
                js += tw(f"#{gid}b{q}", {"scaleY": 0, "svgOrigin": f"{bx + bw / 2:.0f} {y + h}"}, {"scaleY": 1, "duration": 0.7, "ease": "power2.out"}, tq)
                js += tw(f"#{gid}v{q}", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0, "duration": 0.3, "ease": "power2.out"}, tq + 0.55)
                js += tw(f"#{gid}l{q}", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, tq)
            svg += g + bars
            js += tw(f"#{gid}-ax", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, t)
            sfx.append(("pop", t, 0.3))
        elif k == "line":
            w, h = it.get("w", 800), it.get("h", 420)
            pts = it["pts"]
            xs, ys = [q[0] for q in pts], [q[1] for q in pts]
            x0, x1 = it.get("xmin", min(xs)), it.get("xmax", max(xs))
            y0, y1 = it.get("ymin", min(ys)), it.get("ymax", max(ys))
            P = [(x + (a - x0) / (x1 - x0) * w, y + h - (b - y0) / (y1 - y0) * h) for a, b in pts]
            col = it.get("color", RED)
            grid = "".join(f'<path d="M{x} {y + h * q / 4:.0f} H{x + w}" stroke="{INK}" stroke-opacity=".18" stroke-width="2.5" stroke-dasharray="4 8"/>' for q in range(5))
            axes = f'<path d="M{x} {y - 10} V{y + h} H{x + w + 10}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
            xl = "".join(_lines(lb, px, y + h + 46, 32) for lb, (px, _) in zip(it.get("xl", []), P))
            yl = "".join(_lines(lb, x - 14, y + h - (v - y0) / (y1 - y0) * h + 11, 32, anchor="end") for v, lb in it.get("yl", []))
            title = _lines(it["title"], x + w / 2, y - 36, 40) if it.get("title") else ""
            L = _poly_len(P)
            path = "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in P)
            svg += (f'<g id="{gid}-ax" data-layout-allow-overlap>{grid}{axes}{xl}{yl}{title}</g>'
                    f'<path id="{gid}-p" d="{path}" fill="none" stroke="{col}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{L:.0f}" stroke-dashoffset="{L:.0f}" data-layout-allow-overlap/>')
            dur = it.get("dur", 1.5)
            js += tw(f"#{gid}-ax", {"opacity": 0}, {"opacity": 1, "duration": 0.3}, t)
            js += f'\n    tl.fromTo("#{gid}-p", {{ strokeDashoffset: {L:.0f} }}, {{ strokeDashoffset: 0, duration: {dur}, ease: "power1.inOut" }}, {t + 0.25:.2f});'
            for q, (px, py) in enumerate(P):
                if it.get("dots", True):
                    svg += f'<circle id="{gid}-d{q}" cx="{px:.0f}" cy="{py:.0f}" r="12" fill="{col}" stroke="{INK}" stroke-width="4" data-layout-allow-overlap/>'
                    js += tw(f"#{gid}-d{q}", {"scale": 0, "opacity": 0, "svgOrigin": f"{px:.0f} {py:.0f}"}, {"scale": 1, "opacity": 1, "duration": 0.25, "ease": "back.out(2)"}, t + 0.25 + dur * (q / max(len(P) - 1, 1)))
            if it.get("end"):
                ex, ey = P[-1]
                svg += f'<g id="{gid}-end" data-layout-allow-overlap>{_lines(it["end"], ex + it.get("endx", 0), ey + it.get("endy", -34), 42, anchor=it.get("endanchor", "middle"), color=col, weight=900)}</g>'
                js += tw(f"#{gid}-end", {"opacity": 0, "y": 14}, {"opacity": 1, "y": 0, "duration": 0.35}, t + 0.25 + dur)
            sfx.append(("whoosh-short", t + 0.25, 0.3))
        elif k in ("text", "badge", "stat", "big", "card"):
            if k == "text":
                w, size = it.get("w", 700), it.get("size", 48)
                hgt = it.get("h", int(size * 1.35 * (1 + it["text"].count("|"))))
                col = it.get("color", INK)
                body = "<br>".join(e(q) for q in it["text"].split("|"))
                st = f'left:{x - w / 2:.0f}px;top:{y - hgt / 2:.0f}px;width:{w}px;height:{hgt}px;font-size:{size}px;color:{col}'
                if it.get("rot"):
                    st += f';transform:rotate({it["rot"]}deg)'
                html += f'<div id="{gid}" class="{p}-h" style="{st}" data-layout-allow-overlap>{body}</div>'
                js += tw(f"#{gid}", {"y": 22, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.4, "ease": "power2.out"}, t)
            elif k == "badge":
                col, fg = it.get("color", GOLD), it.get("fg", INK)
                html += (f'<div id="{gid}" class="{p}-h" style="left:{x - 300:.0f}px;top:{y - 44:.0f}px;width:600px;height:88px" data-layout-allow-overlap>'
                         f'<span class="{p}-badge" style="background:{col};color:{fg};transform:scale({sc})">{e(it["text"])}</span></div>')
                js += tw(f"#{gid}", {"scale": 0.4, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.4, "ease": "back.out(2)"}, t)
                sfx.append(("pop", t, 0.3))
            elif k == "stat":
                col = it.get("color", RED)
                sw = it.get("w", 900)
                html += (f'<div id="{gid}" class="{p}-stat" style="left:{x - sw / 2:.0f}px;top:{y - 110:.0f}px;width:{sw}px;transform:scale({sc})" data-layout-allow-overlap>'
                         f'<div class="{p}-sv" style="color:{col}">{e(it["text"])}</div><div class="{p}-sl">{e(it.get("label", ""))}</div></div>')
                js += tw(f"#{gid}", {"scale": sc * 0.5, "opacity": 0}, {"scale": sc, "opacity": 1, "duration": 0.5, "ease": "back.out(1.7)"}, t)
                sfx.append(("impact-bass-1", t, 0.35))
            elif k == "big":
                sub = f'<span class="{p}-bigsub">{e(it["sub"])}</span>' if it.get("sub") else ""
                html += f'<div id="{gid}" class="{p}-big" style="top:{it.get("y", 140)}px">{e(it["text"])}{sub}</div>'
                js += tw(f"#{gid}", {"scale": 1.2, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.4, "ease": "power3.out"}, t)
                sfx.append(("whoosh-short", t, 0.3))
            else:  # card
                rows = it["rows"]
                w, rot = it.get("w", 700), it.get("rot", -2)
                rs = "".join(f'<div id="{gid}r{q}" class="{p}-row"><span>{e(r[0])}</span><span>{e(r[1]) if len(r) > 1 else ""}</span></div>' for q, r in enumerate(rows))
                ttl = f'<div class="{p}-ct">{e(it["title"])}</div>' if it.get("title") else ""
                html += f'<div id="{gid}" class="{p}-card" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)">{ttl}{rs}</div>'
                js += tw(f"#{gid}", {"y": -70, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.45, "ease": "bounce.out"}, t)
                rt = times(s, {"at": it.get("at_lines")}, len(rows), lo=t - lead + 0.35, hi=0.9, hold=hold_of(*[r[0] for r in rows]))
                for q, tq in enumerate(rt):
                    js += tw(f"#{gid}r{q}", {"x": -30, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.28, "ease": "power2.out"}, max(tq, t + 0.3))
                sfx.append(("click-soft", t, 0.3))

    if not o.get("final"):
        js += tw(f"#{p}-fg", {"opacity": 1}, {"opacity": 0, "duration": 0.2, "ease": "power1.in", "immediateRender": False}, end - 0.05)
    markup = (f'{bg}<div id="{p}-fg" style="position:absolute;inset:0"><svg viewBox="0 0 1920 1080" width="1920" height="1080" xmlns="http://www.w3.org/2000/svg" '
              f'style="position:absolute;inset:0;overflow:visible">{svg}</svg>{html}</div>')
    seen, out = set(), []
    for nm, tt, v in sfx:
        if (nm, round(tt, 1)) not in seen:
            seen.add((nm, round(tt, 1)))
            out.append((nm, tt, v))
    return css(rules), markup, js, out[:14]

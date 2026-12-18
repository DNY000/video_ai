r"""Thư viện overlay dùng chung cho mọi video (điều khiển hoàn toàn bằng dữ liệu trong scenes.json).

Mỗi overlay là hàm (scene, overlay) -> (css, markup, js, sfx), cùng giao diện với build_it_day.py/build_monorepo.py.
Khác bản viết riêng: KHÔNG gắn cứng cụm từ của lời đọc. Thời điểm xuất hiện lấy từ khoá tuỳ chọn `at`:

    "overlay": {"kind": "bullets", "title": "...", "items": ["a", "b", "c"], "at": ["cụm 1", "cụm 2", "cụm 3"]}

- `at[k]` là một cụm có trong `narration` (đúng từng chữ); phần tử k hiện ra khi giọng đọc tới cụm đó.
- Bỏ `at` (hoặc cụm không tìm thấy) → các phần tử được trải đều theo độ dài giọng đọc.
- `side`: "left" | "right" | "center" (mặc định luân phiên theo số thứ tự cảnh để khỏi đè lên chủ thể ảnh).

Xem danh sách kiểu và trường: `.venv\Scripts\python.exe tools\build.py --list-kinds`
Cần kiểu riêng? Đặt `<project>/overlays.py` có dict `OVERLAYS = {"kind": hàm}`; build.py sẽ gộp vào.
"""
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_it_day import anchor, chars, e  # noqa: E402

TEAL, AMBER, RED, GREEN = "#2dd4bf", "#f5b041", "#f87171", "#34d399"
LINE = "rgba(255,255,255,0.08)"
IDLE = "rgba(255,255,255,0.18)"

# kind: (trường bắt buộc, mô tả ngắn) — script_lint đọc bảng này.
SCHEMAS = {
    "none": ([], 'Không overlay: chỉ ảnh + chuyển động máy quay + phụ đề. Dùng xen kẽ ở video dài cho khỏi rối. {"kind": "none"}'),
    "claim": (["text"], 'Câu chốt cỡ lớn, tách theo dấu chấm, dòng cuối nổi màu. {"text": "Code chỉ là một phần. Của ngày làm IT."}'),
    "bullets": (["items"], 'Thẻ danh sách. {"title": "Cái giá", "items": ["a", "b"], "at": ["cụm1", "cụm2"]}'),
    "stat": (["value", "label"], 'Một con số lớn. {"value": "3x", "label": "nhanh hơn", "sub": "đo trên 40 dự án"}'),
    "compare": (["left", "right"], 'Hai thẻ so sánh. {"left": {"title": "Trước", "items": [..]}, "right": {"title": "Sau", "items": [..]}, "at": ["cụm trái", "cụm phải"]}'),
    "steps": (["steps"], 'Chuỗi bước ngang (2–5). {"steps": ["Viết", "Test", "Deploy"], "at": [..]}'),
    "quote": (["text"], 'Trích dẫn. {"text": "...", "source": "Tên · nguồn"}'),
    "terminal": (["lines"], 'Cửa sổ lệnh; dòng bắt đầu "$ " được gõ dần. {"lines": ["$ npm test", "48 passed"], "at": [..]}'),
    "chat": (["prompt", "answer"], 'Khung chat với AI: gõ prompt rồi hiện trả lời. {"prompt": "...", "answer": "...", "title": "Trợ lý AI"}'),
    "notification": (["from", "text"], 'Thông báo trượt xuống. {"from": "Lan (PM)", "text": "...", "highlight": "cụm cần gạch chân"}'),
    "bars": (["items"], 'Biểu đồ cột ngang. {"title": "Thời gian build", "items": [{"label": "Trước", "value": 42}, {"label": "Sau", "value": 6}], "unit": " phút"}'),
    "doodle": (["bg", "items"], 'Cảnh tranh vẽ người que (không cần ảnh AI). {"bg": "bar", "items": [{"t":"actor","who":"girl","x":520,"pose":"stand","face":"worried","hold":"tray"}, {"t":"say","by":0,"text":"...","at":"cụm"}, {"t":"prop","kind":"money","x":1300,"y":700,"text":"3tr"}, {"t":"fx","text":"RẦM!","x":900,"y":420}, {"t":"big","text":"MỘT THÁNG SAU"}, {"t":"list","title":"..","items":[..],"icon":"x","x":1000,"y":200}, {"t":"chat","lines":[["in","..."],["out","..."]],"x":1100,"y":150}, {"t":"paper","title":"..","lines":[["Lương","9tr"]],"x":1000,"y":200}]} — xem doodle_lib.py'),
}


# ------------------------------------------------------------------ helpers
def css(rules):
    return "\n    " + "\n    ".join(f"{sel} {{ {body} }}" for sel, body in rules.items()) + "\n"


def tw(sel, frm, to, t):
    return f"\n    tl.fromTo({json.dumps(sel)}, {json.dumps(frm)}, {json.dumps(to)}, {max(t, 0):.2f});"


def scene_no(s):
    return int(re.sub(r"\D", "", s["id"]) or 0)


def side_x(s, o, w):
    side = o.get("side") or ("left" if scene_no(s) % 2 else "right")
    return {"left": 120, "right": 1920 - 120 - w, "center": (1920 - w) // 2}[side]


def hold_of(*texts):
    """Giây tối thiểu một dòng chữ cần nằm trên màn hình để đọc được (0,5 s + 0,3 s/từ, như hyperframes check)."""
    words = max((len(str(t).split()) for t in texts if t), default=1)
    return max(1.4, 0.7 + 0.3 * words)


def times(s, o, n, lo=0.5, hi=0.8, hold=1.5):
    """n thời điểm (giây trong cảnh), tăng dần: theo `at` nếu cụm tìm thấy, còn lại trải đều.
    Phần tử thứ k bị chặn để còn >= `hold` giây trước khi overlay mờ đi (lúc giọng đọc kết thúc)."""
    ph = o.get("at") or []
    a, b = s["_lead"] + lo, s["_lead"] + s["_vd"] * hi
    end = s["_lead"] + s["_vd"]
    out = []
    for k in range(n):
        if k < len(ph) and ph[k] and ph[k] in s["narration"]:
            t = anchor(s, ph[k])
        else:
            t = a + (b - a) * (k / (n - 1) if n > 1 else 0)
        t = min(t, end - hold - 0.3 * (n - 1 - k))
        t = max(t, s["_lead"] + 0.2)
        if out:
            t = max(t, out[-1] + 0.25)
        out.append(round(t, 2))
    return out


def card_in(p, t, frm_x):
    return tw(f"#{p}-card", {"x": frm_x, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.5, "ease": "power3.out"}, t)


# ------------------------------------------------------------------ overlays
def ov_claim(s, o):
    p = s["id"]
    c = css({
        f"#{p}-claim": "position:absolute; left:160px; right:160px; top:270px; text-align:center; font-size:100px; font-weight:900; line-height:1.15; letter-spacing:-0.03em; text-shadow:0 8px 40px rgba(0,0,0,0.6)",
        f".{p}-l": "display:block",
        f".{p}-acc": f"color:{AMBER}",
    })
    parts = [x.strip() + "." for x in o["text"].split(".") if x.strip()] or [o["text"]]
    lines = "".join(f'<span class="{p}-l{" " + p + "-acc" if k == len(parts) - 1 else ""}">{e(x)}</span>' for k, x in enumerate(parts))
    markup = f'<div id="{p}-dim" style="position:absolute;inset:0;background:rgba(6,9,15,0.55)"></div><div id="{p}-claim" data-layout-allow-overflow>{lines}</div>'
    t0 = round(s["_lead"] + s["_vd"] + 0.15, 2)
    js = tw(f"#{p}-dim", {"opacity": 0}, {"opacity": 1, "duration": 0.6, "ease": "power2.out"}, t0 - 0.2)
    js += tw(f".{p}-l", {"y": 70, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "power4.out", "stagger": 0.35}, t0)
    return c, markup, js, [("impact-bass-1", t0 + 0.8, 0.5)]


def ov_bullets(s, o):
    p, items, w = s["id"], o["items"], 840
    x = side_x(s, o, w)
    c = css({
        f"#{p}-card": f"left:{x}px; top:200px; width:{w}px; padding:36px 40px",
        f"#{p}-title": f"font-size:40px; font-weight:800; margin-bottom:14px; color:{AMBER}",
        f".{p}-i": f"display:flex; gap:18px; align-items:center; font-size:32px; padding:16px 0; border-top:1px solid {LINE}",
        f".{p}-b": f"width:16px; height:16px; border-radius:4px; background:{TEAL}; flex:none",
    })
    rows = "".join(f'<div id="{p}-i{k}" class="{p}-i"><span class="{p}-b"></span><span>{e(t)}</span></div>' for k, t in enumerate(items))
    title = f'<div id="{p}-title">{e(o["title"])}</div>' if o.get("title") else ""
    markup = f'<div id="{p}-card" class="card">{title}{rows}</div>'
    ts = times(s, o, len(items), hold=hold_of(*items))
    js = card_in(p, min(ts[0] - 0.3, s["_lead"] + 0.4), 120 if x > 960 else -120)
    sfx = []
    for k, t in enumerate(ts):
        js += tw(f"#{p}-i{k}", {"x": 40, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.3, "ease": "power2.out"}, t)
        sfx.append(("pop", t + 0.03, 0.3))
    return c, markup, js, sfx


def ov_stat(s, o):
    p, w = s["id"], 900
    x = side_x(s, o, w)
    c = css({
        f"#{p}-card": f"left:{x}px; top:230px; width:{w}px; padding:44px 54px; text-align:center",
        f"#{p}-value": f"font-size:190px; font-weight:900; line-height:1.05; letter-spacing:-0.04em; color:{AMBER}",
        f"#{p}-label": "font-size:44px; font-weight:700; margin-top:6px",
        f"#{p}-sub": "font-size:30px; margin-top:18px",
    })
    sub = f'<div id="{p}-sub" class="muted">{e(o["sub"])}</div>' if o.get("sub") else ""
    markup = f'<div id="{p}-card" class="card"><div id="{p}-value">{e(str(o["value"]))}</div><div id="{p}-label">{e(o["label"])}</div>{sub}</div>'
    t0, t1 = times(s, o, 2, lo=0.4, hi=0.6, hold=hold_of(o["label"], o.get("sub")))
    js = tw(f"#{p}-card", {"scale": 0.85, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.5, "ease": "back.out(1.6)"}, t0)
    js += tw(f"#{p}-label, #{p}-sub", {"opacity": 0, "y": 20}, {"opacity": 1, "y": 0, "duration": 0.35, "stagger": 0.15}, t1)
    return c, markup, js, [("impact-bass-1", t0 + 0.25, 0.4)]


def ov_compare(s, o):
    p, w = s["id"], 780

    def card(side, d, color, x):
        rows = "".join(f'<div class="{p}-r">{e(t)}</div>' for t in d.get("items", []))
        return f'<div id="{p}-{side}" class="card {p}-c" style="left:{x}px;top:210px"><div class="{p}-h" style="color:{color}">{e(d["title"])}</div>{rows}</div>'

    c = css({
        f".{p}-c": f"width:{w}px; padding:34px 40px",
        f".{p}-h": "font-size:40px; font-weight:800; margin-bottom:14px",
        f".{p}-r": f"font-size:32px; padding:15px 0; border-top:1px solid {LINE}",
    })
    markup = card("left", o["left"], RED, 120) + card("right", o["right"], GREEN, 1920 - 120 - w)
    allt = [t for d in (o["left"], o["right"]) for t in [d["title"], *d.get("items", [])]]
    t0, t1 = times(s, o, 2, lo=0.3, hi=0.55, hold=hold_of(*allt))
    js = tw(f"#{p}-left", {"x": -90, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.45, "ease": "power3.out"}, t0)
    js += tw(f"#{p}-right", {"x": 90, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.45, "ease": "power3.out"}, t1)
    return c, markup, js, [("pop", t0 + 0.05, 0.3), ("pop", t1 + 0.05, 0.35)]


def ov_steps(s, o):
    p, steps = s["id"], o["steps"]
    n = len(steps)
    gap = 56
    w = (1680 - gap * (n - 1)) // n
    c = css({
        f"#{p}-row": f"position:absolute; left:120px; top:300px; width:1680px; display:flex; align-items:center; gap:{gap}px",
        f".{p}-s": f"width:{w}px; min-height:200px; padding:28px 24px; display:flex; flex-direction:column; justify-content:center; text-align:center; font-size:34px; font-weight:700; line-height:1.25",
        f".{p}-n": f"font-size:28px; color:{TEAL}; margin-bottom:12px",
        f".{p}-a": f"position:absolute; right:{-gap + 6}px; top:50%; margin-top:-24px; font-size:44px; color:{AMBER}",
    })
    cards = ""
    for k, t in enumerate(steps):
        arrow = f'<span class="{p}-a">→</span>' if k < n - 1 else ""
        cards += f'<div id="{p}-s{k}" class="card {p}-s" style="position:relative"><div class="{p}-n mono">{k + 1:02d}</div>{e(t)}{arrow}</div>'
    markup = f'<div id="{p}-row" data-layout-allow-overflow>{cards}</div>'
    ts = times(s, o, n, hold=hold_of(*steps))
    js, sfx = "", []
    for k, t in enumerate(ts):
        js += tw(f"#{p}-s{k}", {"y": 50, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.4, "ease": "power3.out"}, t)
        sfx.append(("pop", t + 0.03, 0.3))
    return c, markup, js, sfx


def ov_quote(s, o):
    p, w = s["id"], 1300
    c = css({
        f"#{p}-card": f"left:{(1920 - w) // 2}px; top:260px; width:{w}px; padding:50px 70px",
        f"#{p}-mark": f"font-size:160px; line-height:0.6; color:{AMBER}; font-weight:900",
        f"#{p}-text": "font-size:54px; font-weight:700; line-height:1.3; letter-spacing:-0.01em",
        f"#{p}-src": "font-size:30px; margin-top:26px",
    })
    src = f'<div id="{p}-src" class="muted">{e(o["source"])}</div>' if o.get("source") else ""
    markup = f'<div id="{p}-card" class="card"><div id="{p}-mark">“</div><div id="{p}-text">{e(o["text"])}</div>{src}</div>'
    t0, t1 = times(s, o, 2, lo=0.3, hi=0.7, hold=hold_of(o.get("source")))
    js = tw(f"#{p}-card", {"y": 40, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.55, "ease": "power3.out"}, t0)
    js += tw(f"#{p}-src", {"opacity": 0}, {"opacity": 1, "duration": 0.35}, t1)
    return c, markup, js, []


def ov_terminal(s, o):
    p, lines, w = s["id"], o["lines"], 1100
    x = side_x(s, o, w)
    c = css({
        f"#{p}-card": f"left:{x}px; top:220px; width:{w}px; padding:0; overflow:hidden",
        f"#{p}-bar": f"padding:18px 26px; border-bottom:1px solid {LINE}; display:flex; gap:10px",
        f".{p}-d": "width:14px; height:14px; border-radius:50%",
        f"#{p}-body": "padding:28px 34px 34px; font-size:32px; line-height:1.6",
        f".{p}-ok": f"color:{GREEN}",
    })
    dots = "".join(f'<span class="{p}-d" style="background:{col}"></span>' for col in (RED, AMBER, GREEN))
    body = ""
    for k, ln in enumerate(lines):
        typed = ln.startswith("$ ")
        inner = chars(ln, f"{p}-c{k}") if typed else e(ln)
        body += f'<div id="{p}-l{k}" class="mono{"" if typed else " " + p + "-ok"}">{inner}</div>'
    markup = f'<div id="{p}-card" class="card" data-layout-allow-overflow><div id="{p}-bar">{dots}</div><div id="{p}-body">{body}</div></div>'
    ts = times(s, o, len(lines), lo=0.7, hi=0.75, hold=hold_of(*lines))
    js = card_in(p, min(ts[0] - 0.4, s["_lead"] + 0.3), -100 if x < 960 else 100)
    sfx = []
    for k, (ln, t) in enumerate(zip(lines, ts)):
        if ln.startswith("$ "):
            js += tw(f"#{p}-l{k} .ch", {"opacity": 0}, {"opacity": 1, "duration": 0.01, "stagger": 0.03}, t)
            sfx.append(("typing", t, 0.3))
        else:
            js += tw(f"#{p}-l{k}", {"opacity": 0, "y": 10}, {"opacity": 1, "y": 0, "duration": 0.25}, t)
    return c, markup, js, sfx


def ov_chat(s, o):
    p, w = s["id"], 900
    x = side_x(s, o, w)
    c = css({
        f"#{p}-card": f"left:{x}px; top:190px; width:{w}px; padding:0; overflow:hidden",
        f"#{p}-bar": f"padding:22px 32px; font-size:28px; border-bottom:1px solid {LINE}; display:flex; gap:12px; align-items:center",
        f".{p}-dot": f"width:14px; height:14px; border-radius:50%; background:{TEAL}; display:inline-block",
        f"#{p}-body": "padding:30px 34px 38px",
        f"#{p}-prompt": "font-size:32px; margin-bottom:26px",
        f"#{p}-scan": "height:6px; border-radius:3px; background:linear-gradient(90deg,#2dd4bf,#0ea5e9); transform-origin:left center; margin-bottom:26px",
        f"#{p}-answer": "font-size:36px; font-weight:600; line-height:1.35",
    })
    title = o.get("title", "Trợ lý AI")
    markup = (f'<div id="{p}-card" class="card" data-layout-allow-overflow><div id="{p}-bar" class="muted"><span class="{p}-dot"></span>{e(title)}</div>'
              f'<div id="{p}-body"><div id="{p}-prompt" class="mono">{chars("› " + o["prompt"], p + "-c")}</div><div id="{p}-scan"></div>'
              f'<div id="{p}-answer">{e(o["answer"])}</div></div></div>')
    t_type, t_ans = times(s, o, 2, lo=0.5, hi=0.45, hold=hold_of(o["answer"]))
    step = 0.03
    t_ans = max(t_ans, t_type + len(o["prompt"]) * step + 0.3)
    js = card_in(p, t_type - 0.45, -100 if x < 960 else 100)
    js += tw(f"#{p}-prompt .ch", {"opacity": 0}, {"opacity": 1, "duration": 0.01, "stagger": step}, t_type)
    js += tw(f"#{p}-scan", {"scaleX": 0}, {"scaleX": 1, "duration": max(t_ans - t_type - len(o["prompt"]) * step, 0.4), "ease": "power1.inOut"}, t_type + len(o["prompt"]) * step)
    js += tw(f"#{p}-answer", {"opacity": 0, "y": 16}, {"opacity": 1, "y": 0, "duration": 0.4}, t_ans)
    return c, markup, js, [("typing", t_type, 0.3), ("pop", t_ans + 0.05, 0.35)]


def ov_notification(s, o):
    p, w = s["id"], 880
    x = side_x(s, o, w)
    c = css({
        f"#{p}-card": f"left:{x}px; top:210px; width:{w}px; padding:28px 34px; display:flex; gap:26px; align-items:center; border-radius:34px; background:rgba(30,34,44,0.92)",
        f"#{p}-icon": "width:84px; height:84px; border-radius:22px; background:linear-gradient(135deg,#2dd4bf,#0ea5e9); display:flex; align-items:center; justify-content:center; font-size:46px; font-weight:900; color:#04111a; flex:none",
        f"#{p}-head": "display:flex; justify-content:space-between; font-size:28px; margin-bottom:8px",
        f"#{p}-text": "font-size:34px; font-weight:600; line-height:1.3",
        f"#{p}-hl": "position:relative",
        f"#{p}-ul": f"position:absolute; left:0; right:0; bottom:-6px; height:5px; background:{RED}; border-radius:3px; transform-origin:left center",
    })
    text, hl = o["text"], o.get("highlight")
    if hl and hl in text:
        a, b = text.split(hl, 1)
        body = f'{e(a)}<span id="{p}-hl">{e(hl)}<span id="{p}-ul"></span></span>{e(b)}'
    else:
        body, hl = e(text), None
    icon = e(o.get("app", o["from"][:1].upper()))
    markup = (f'<div id="{p}-card" class="card"><div id="{p}-icon">{icon}</div><div style="flex:1"><div id="{p}-head"><b>{e(o["from"])}</b>'
              f'<span class="muted">bây giờ</span></div><div id="{p}-text">{body}</div></div></div>')
    t0 = s["_lead"] + 0.15
    js = tw(f"#{p}-card", {"y": -220, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.5, "ease": "back.out(1.5)"}, t0)
    if hl:
        js += tw(f"#{p}-ul", {"scaleX": 0}, {"scaleX": 1, "duration": 0.45, "ease": "power2.out"}, times(s, {"at": o.get("at") or [hl]}, 1, lo=1.0)[0])
    return c, markup, js, [("notification", t0 + 0.05, 0.6)]


def ov_bars(s, o):
    p, items, w = s["id"], o["items"], 1000
    x = side_x(s, o, w)
    mx = max(float(i["value"]) for i in items) or 1
    unit = o.get("unit", "")
    c = css({
        f"#{p}-card": f"left:{x}px; top:210px; width:{w}px; padding:36px 44px",
        f"#{p}-title": f"font-size:38px; font-weight:800; margin-bottom:22px; color:{AMBER}",
        f".{p}-r": "display:flex; align-items:center; gap:22px; padding:14px 0; font-size:30px",
        f".{p}-lb": "width:230px; flex:none",
        f".{p}-tk": "flex:1; height:38px; border-radius:10px; background:rgba(255,255,255,0.08); position:relative; overflow:hidden",
        f".{p}-f": f"position:absolute; inset:0; transform-origin:left center; border-radius:10px; background:{TEAL}",
        f".{p}-v": "width:150px; flex:none; text-align:right; font-weight:800",
    })
    rows = ""
    for k, i in enumerate(items):
        frac = float(i["value"]) / mx
        col = AMBER if k == len(items) - 1 and len(items) > 1 else TEAL
        rows += (f'<div class="{p}-r"><span class="{p}-lb">{e(i["label"])}</span><div class="{p}-tk"><div id="{p}-f{k}" class="{p}-f" '
                 f'style="width:{frac * 100:.1f}%;background:{col}"></div></div><span id="{p}-v{k}" class="{p}-v mono">{e(str(i["value"]))}{e(unit)}</span></div>')
    title = f'<div id="{p}-title">{e(o["title"])}</div>' if o.get("title") else ""
    markup = f'<div id="{p}-card" class="card">{title}{rows}</div>'
    ts = times(s, o, len(items), hold=1.6)
    js = card_in(p, min(ts[0] - 0.3, s["_lead"] + 0.4), 120 if x > 960 else -120)
    sfx = []
    for k, t in enumerate(ts):
        js += tw(f"#{p}-f{k}", {"scaleX": 0}, {"scaleX": 1, "duration": 0.7, "ease": "power2.out"}, t)
        js += tw(f"#{p}-v{k}", {"opacity": 0}, {"opacity": 1, "duration": 0.25}, t + 0.45)
        sfx.append(("pop", t + 0.45, 0.3))
    return c, markup, js, sfx


def ov_none(s, o):
    return "", "", "", []


# ------------------------------------------------------------------ doodle (người que, tự vẽ bằng SVG, không cần ảnh AI)
def _svg_icon(kind):
    if kind == "x":
        return '<svg viewBox="0 0 40 40" width="40" height="40"><circle cx="20" cy="20" r="18" fill="#ef4444"/><path d="M12 12 L28 28 M28 12 L12 28" stroke="#fff" stroke-width="5" stroke-linecap="round"/></svg>'
    if kind == "check":
        return '<svg viewBox="0 0 40 40" width="40" height="40"><circle cx="20" cy="20" r="18" fill="#22c55e"/><path d="M11 21 L18 28 L30 13" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    return '<svg viewBox="0 0 40 40" width="40" height="40"><circle cx="20" cy="20" r="11" fill="#7b5cff" stroke="#1f1b2e" stroke-width="4"/></svg>'


def ov_doodle(s, o):
    import doodle_lib as D
    p, items = s["id"], o["items"]
    lead, vd = s["_lead"], s["_vd"]
    end = lead + vd
    ground = o.get("ground", 960)
    INK = D.INK
    rules = {
        f".{p}-fig svg": "width:100%; height:100%; display:block",
        f".{p}-sb": "position:absolute; display:flex; justify-content:center",
        f".{p}-bub": f"position:relative; max-width:560px; background:#fff; border:6px solid {INK}; border-radius:30px; padding:16px 28px; font-size:38px; font-weight:800; line-height:1.25; color:{INK}; text-align:center; box-shadow:8px 8px 0 {INK}",
        f".{p}-bub:after": f"content:''; position:absolute; left:50%; bottom:-28px; margin-left:-16px; border:16px solid transparent; border-top:22px solid {INK}; border-bottom:0",
        f".{p}-think": "border-style:dashed; font-style:italic; background:#f5f3ff",
        f".{p}-big": f"position:absolute; left:0; right:0; text-align:center; padding:26px 60px; background:#ffe66d; border-top:8px solid {INK}; border-bottom:8px solid {INK}; color:{INK}; font-size:112px; font-weight:900; letter-spacing:-0.02em; line-height:1.1",
        f".{p}-card": f"position:absolute; background:#fff; border:6px solid {INK}; border-radius:28px; padding:26px 32px; box-shadow:10px 10px 0 {INK}; color:{INK}",
        f".{p}-ct": "font-size:42px; font-weight:900; margin-bottom:12px; color:#7b2cbf",
        f".{p}-row": f"display:flex; gap:16px; align-items:center; font-size:34px; font-weight:700; padding:12px 0; border-top:3px dashed #d4d0ea",
        f".{p}-ic": "flex:none; width:40px; height:40px",
        f".{p}-paper": f"position:absolute; background:#fff8c9; border:6px solid {INK}; padding:26px 34px; box-shadow:10px 10px 0 {INK}; color:{INK}",
        f".{p}-pl": "font-size:34px; font-weight:700; padding:6px 0; display:flex; justify-content:space-between; gap:40px",
        f".{p}-ph": f"font-size:42px; font-weight:900; margin-bottom:10px; border-bottom:4px solid {INK}; padding-bottom:8px",
        f".{p}-ch": f"position:absolute; width:520px; background:#fff; border:6px solid {INK}; border-radius:36px; padding:22px 22px 26px; box-shadow:10px 10px 0 {INK}",
        f".{p}-cn": f"font-size:32px; font-weight:900; color:{INK}; padding:0 8px 12px; border-bottom:3px solid #e5e7eb; margin-bottom:14px",
        f".{p}-m": f"max-width:380px; padding:12px 20px; border-radius:24px; font-size:32px; font-weight:700; line-height:1.25; margin:10px 0; color:{INK}",
        f".{p}-in": "background:#e5e7eb; border-bottom-left-radius:6px; margin-right:auto",
        f".{p}-out": "background:#86efac; border-bottom-right-radius:6px; margin-left:auto",
    }
    # ---- nền
    bgm = (f'<div id="{p}-bg" style="position:absolute;inset:0;overflow:hidden" data-layout-allow-overflow><div id="{p}-bgi" style="position:absolute;inset:0" data-layout-allow-overflow>'
           f'<svg viewBox="0 0 1920 1080" width="1920" height="1080" xmlns="http://www.w3.org/2000/svg" style="position:absolute;inset:0">{D.background(o.get("bg", "plain"), o.get("color"))}</svg></div></div>')
    js = tw(f"#{p}-bgi", {"scale": 1.0}, {"scale": 1.05, "duration": vd + lead + 0.8, "ease": "none"}, 0)
    sfx = []
    # ---- nhân vật
    a_html, apos, k = "", [], 0
    for it in items:
        if it["t"] != "actor":
            continue
        sc = it.get("s", 1.3)
        w, h = 300 * sc, 430 * sc
        top = ground - h + (55 * sc if it.get("pose") == "sit" else 0)
        left = it["x"] - w / 2
        apos.append((it["x"], top + 40 * sc, sc))
        kw = dict(color=it.get("color"), flip=it.get("flip", False))
        inner = f'<div id="{p}-a{k}f0" class="{p}-fig" style="position:absolute;inset:0">{D.figure_svg(it["who"], it.get("pose", "stand"), it.get("face", "blank"), hold=it.get("hold"), **kw)}</div>'
        th = it.get("then")
        if th:
            inner += (f'<div id="{p}-a{k}f1" class="{p}-fig" style="position:absolute;inset:0;opacity:0">'
                      f'{D.figure_svg(it["who"], th.get("pose", it.get("pose", "stand")), th.get("face", it.get("face", "blank")), hold=th.get("hold", it.get("hold")), **kw)}</div>')
        a_html += f'<div id="{p}-a{k}" style="position:absolute;left:{left:.0f}px;top:{top:.0f}px;width:{w:.0f}px;height:{h:.0f}px" data-layout-allow-overlap>{inner}</div>'
        t0 = round(0.05 + 0.12 * k, 2)
        js += tw(f"#{p}-a{k}", {"y": 70, "opacity": 0, "scale": 0.88}, {"y": 0, "opacity": 1, "scale": 1, "duration": 0.45, "ease": "back.out(1.5)"}, t0)
        anim = it.get("anim", "bob")
        if anim == "bob":
            n = max(1, int((end + 0.6 - t0 - 0.7) / 0.6))
            js += tw(f"#{p}-a{k}", {"y": 0}, {"y": -10, "duration": 0.6, "ease": "sine.inOut", "yoyo": True, "repeat": n, "immediateRender": False}, t0 + 0.5)
        if th:
            ta = anchor(s, th["at"]) if th.get("at") and th["at"] in s["narration"] else lead + vd * 0.5
            js += tw(f"#{p}-a{k}f0", {"opacity": 1}, {"opacity": 0, "duration": 0.15, "immediateRender": False}, ta)
            js += tw(f"#{p}-a{k}f1", {"opacity": 0}, {"opacity": 1, "duration": 0.15, "immediateRender": False}, ta)
            if th.get("shake", True):
                js += tw(f"#{p}-a{k}", {"x": 0}, {"x": 12, "duration": 0.07, "yoyo": True, "repeat": 5, "ease": "none", "immediateRender": False}, ta + 0.02)
        k += 1
    # ---- phần tử có thời điểm
    timed = [it for it in items if it["t"] in ("say", "prop", "fx", "big", "list", "chat", "paper")]
    texts = [it.get("text", "") for it in timed if it["t"] in ("say", "big")]
    hold = min(3.4, hold_of(*texts)) if texts else 1.6
    if o.get("final"):
        hold = 0.8
    if any(i["t"] in ("list", "chat", "paper") for i in timed):
        hold = max(hold, 2.8)  # thẻ nhiều dòng cần thời gian hiện hết các dòng
    ts = times(s, {"at": [it.get("at") for it in timed]}, len(timed), lo=0.5, hi=0.85, hold=hold) if timed else []
    fg, last_say = "", {}
    for n, (it, t) in enumerate(zip(timed, ts)):
        kind = it["t"]
        if kind == "say":
            by = it.get("by", 0)
            ax, ay, sc = apos[by]
            bw = 560
            left = min(max(ax - bw / 2, 60), 1920 - 60 - bw)
            fg += (f'<div id="{p}-s{n}" class="{p}-sb" style="left:{left:.0f}px;bottom:{1080 - ay + 30:.0f}px;width:{bw}px">'
                   f'<div class="{p}-bub{" " + p + "-think" if it.get("think") else ""}">{e(it["text"])}</div></div>')
            if by in last_say:
                js += tw(f"#{p}-s{last_say[by]}", {"opacity": 1}, {"opacity": 0, "duration": 0.15, "immediateRender": False}, t - 0.05)
            last_say[by] = n
            js += tw(f"#{p}-s{n}", {"scale": 0.6, "opacity": 0, "transformOrigin": "50% 100%"}, {"scale": 1, "opacity": 1, "duration": 0.3, "ease": "back.out(2)"}, t)
            sfx.append(("pop", t, 0.25))
        elif kind == "prop":
            sz = 200 * it.get("s", 1.0)
            fg += f'<div id="{p}-p{n}" style="position:absolute;left:{it["x"] - sz / 2:.0f}px;top:{it["y"] - sz * 0.55:.0f}px;width:{sz:.0f}px;height:{sz:.0f}px" data-layout-allow-overlap>{D.prop_svg(it["kind"], it.get("text", ""))}</div>'
            js += tw(f"#{p}-p{n}", {"scale": 0, "opacity": 0, "rotation": -12}, {"scale": 1, "opacity": 1, "rotation": 0, "duration": 0.4, "ease": "back.out(2.2)"}, t)
            sfx.append(("pop", t, 0.3))
        elif kind == "fx":
            sc = it.get("s", 1.0)
            w, h = 400 * sc, 320 * sc
            fg += f'<div id="{p}-f{n}" style="position:absolute;left:{it["x"] - w / 2:.0f}px;top:{it["y"] - h / 2:.0f}px;width:{w:.0f}px;height:{h:.0f}px" data-layout-allow-overlap>{D.burst_svg(it.get("text", ""), it.get("color", "#ffe66d"))}</div>'
            js += tw(f"#{p}-f{n}", {"scale": 0.2, "opacity": 0, "rotation": -15}, {"scale": 1, "opacity": 1, "rotation": 0, "duration": 0.35, "ease": "back.out(2.4)"}, t)
            sfx.append(("impact-bass-1", t, 0.4))
        elif kind == "big":
            y = it.get("y", 400)
            fg += f'<div id="{p}-b{n}" class="{p}-big" style="top:{y}px;background:{it.get("bg", "#ffe66d")}">{e(it["text"])}</div>'
            js += tw(f"#{p}-b{n}", {"scale": 1.25, "opacity": 0}, {"scale": 1, "opacity": 1, "duration": 0.4, "ease": "power3.out"}, t)
            sfx.append(("whoosh-short", t, 0.3))
        elif kind == "list":
            rows = it["items"]
            x, y, w = it["x"], it["y"], it.get("w", 640)
            icon = it.get("icon", "dot")
            rs = ""
            for r, row in enumerate(rows):
                txt, ic = (row, icon) if isinstance(row, str) else (row["text"], row.get("icon", icon))
                rs += f'<div id="{p}-l{n}r{r}" class="{p}-row"><span class="{p}-ic">{_svg_icon(ic)}</span><span>{e(txt)}</span></div>'
            ttl = f'<div class="{p}-ct">{e(it["title"])}</div>' if it.get("title") else ""
            fg += f'<div id="{p}-l{n}" class="{p}-card" style="left:{x}px;top:{y}px;width:{w}px">{ttl}{rs}</div>'
            js += tw(f"#{p}-l{n}", {"y": 60, "opacity": 0, "rotation": -2}, {"y": 0, "opacity": 1, "rotation": 0, "duration": 0.45, "ease": "back.out(1.6)"}, t)
            lt = times(s, {"at": it.get("at_lines")}, len(rows), lo=t - lead + 0.35, hi=0.9, hold=hold_of(*[r if isinstance(r, str) else r["text"] for r in rows]))
            for r, tr in enumerate(lt):
                js += tw(f"#{p}-l{n}r{r}", {"x": 40, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.3, "ease": "power2.out"}, max(tr, t + 0.3))
            sfx.append(("click-soft", t, 0.3))
        elif kind == "chat":
            x, y = it["x"], it["y"]
            ms = "".join(f'<div id="{p}-c{n}m{r}" class="{p}-m {p}-{m[0]}">{e(m[1])}</div>' for r, m in enumerate(it["lines"]))
            fg += f'<div id="{p}-c{n}" class="{p}-ch" style="left:{x}px;top:{y}px"><div class="{p}-cn">{e(it.get("title", "Tin nhắn"))}</div>{ms}</div>'
            js += tw(f"#{p}-c{n}", {"y": 60, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.45, "ease": "back.out(1.6)"}, t)
            ct = times(s, {"at": it.get("at_lines")}, len(it["lines"]), lo=t - lead + 0.4, hi=0.9, hold=hold_of(*[m[1] for m in it["lines"]]))
            for r, tr in enumerate(ct):
                js += tw(f"#{p}-c{n}m{r}", {"y": 24, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.3, "ease": "power2.out"}, max(tr, t + 0.35))
                sfx.append(("notification", max(tr, t + 0.35), 0.25))
        elif kind == "paper":
            x, y, w, rot = it["x"], it["y"], it.get("w", 560), it.get("rot", -3)
            ls = "".join(f'<div id="{p}-n{n}r{r}" class="{p}-pl"><span>{e(l[0])}</span><span>{e(l[1]) if len(l) > 1 else ""}</span></div>' for r, l in enumerate(it["lines"]))
            fg += f'<div id="{p}-n{n}" class="{p}-paper" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({rot}deg)"><div class="{p}-ph">{e(it.get("title", ""))}</div>{ls}</div>'
            js += tw(f"#{p}-n{n}", {"y": -80, "opacity": 0}, {"y": 0, "opacity": 1, "duration": 0.45, "ease": "bounce.out"}, t)
            pt = times(s, {"at": it.get("at_lines")}, len(it["lines"]), lo=t - lead + 0.4, hi=0.9, hold=2.0)
            for r, tr in enumerate(pt):
                js += tw(f"#{p}-n{n}r{r}", {"x": -30, "opacity": 0}, {"x": 0, "opacity": 1, "duration": 0.25, "ease": "power2.out"}, max(tr, t + 0.3))
            sfx.append(("click-soft", t, 0.3))
    if not o.get("final"):  # cảnh cuối không có cảnh sau chồng lên: giữ nguyên đến hết phim
        js += tw(f"#{p}-fg", {"opacity": 1}, {"opacity": 0, "duration": 0.2, "ease": "power1.in", "immediateRender": False}, end - 0.05)
    markup = f'{bgm}<div id="{p}-act" style="position:absolute;inset:0">{a_html}</div><div id="{p}-fg" style="position:absolute;inset:0">{fg}</div>'
    seen, out = set(), []
    for nm, tt, v in sfx:
        if (nm, round(tt, 1)) not in seen:
            seen.add((nm, round(tt, 1)))
            out.append((nm, tt, v))
    return css(rules), markup, js, out[:14]


def with_exit(fn):
    """Bọc overlay trong một lớp và cho nó mờ đi ngay khi giọng đọc kết thúc, trước lúc cảnh kế tiếp chồng lên."""
    def wrapped(s, o):
        c, markup, js, sfx = fn(s, o)
        p = s["id"]
        markup = f'<div id="{p}-ov" style="position:absolute;inset:0">{markup}</div>'
        js += tw(f"#{p}-ov", {"opacity": 1}, {"opacity": 0, "duration": 0.2, "ease": "power1.in", "immediateRender": False},
                 s["_lead"] + s["_vd"] - 0.05)
        return c, markup, js, sfx
    return wrapped


OVERLAYS = {"none": ov_none, "claim": ov_claim, "bullets": ov_bullets, "stat": ov_stat, "compare": ov_compare, "steps": ov_steps,
            "quote": ov_quote, "terminal": ov_terminal, "chat": ov_chat, "notification": ov_notification, "bars": ov_bars, "doodle": ov_doodle}
OVERLAYS = {k: (f if k in ("none", "claim", "doodle") else with_exit(f)) for k, f in OVERLAYS.items()}
assert set(OVERLAYS) == set(SCHEMAS)

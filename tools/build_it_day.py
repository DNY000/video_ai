r"""Build the it-day HyperFrames project from scenes.json + timeline.json.

    .venv\Scripts\python.exe tools\build_it_day.py            # uses image variant a
    .venv\Scripts\python.exe tools\build_it_day.py --pick s03=b,s07=b

Writes it-day/index.html and it-day/compositions/sNN.html. The voice is the clock:
each scene's slot starts a little before its voice clip, and UI parts land on the
words that name them (position estimated from the text, proportional to characters).
"""
import argparse
import html
import json
import pathlib
import re
import shutil
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
PROJ = ROOT / "it-day"
SFX_SRC = ROOT / "hyperframes" / "skills" / "media-use" / "audio" / "assets" / "sfx"
LEAD = 0.45  # scene appears this long before its voice starts
XF = 0.45  # crossfade overlap between scenes
TAIL = 3.4  # hold after the last line
W, H = 1920, 1080
e = html.escape

CSS_BASE = """
    #root { position: absolute; inset: 0; overflow: hidden; font-family: "Inter", sans-serif; color: #f4f6fa; background: #0b0f17; }
    .wrap { position: absolute; inset: 0; }
    .cam { position: absolute; left: -60px; top: -34px; width: 2040px; height: 1148px; }
    .cam img { position: absolute; left: 0; top: 0; width: 2040px; height: 1148px; object-fit: cover; }
    .scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(6,9,15,0.55) 0%, rgba(6,9,15,0.05) 32%, rgba(6,9,15,0.10) 62%, rgba(6,9,15,0.72) 100%); }
    .card { position: absolute; background: rgba(12,16,24,0.86); border: 1px solid rgba(255,255,255,0.12); border-radius: 28px; box-shadow: 0 30px 80px rgba(0,0,0,0.45); }
    .mono { font-family: "JetBrains Mono", monospace; }
    .muted { color: #9aa4b2; }
    .chip { display: inline-block; padding: 8px 18px; border-radius: 999px; font-size: 28px; font-weight: 700; }
"""


def anchor(scene, phrase, frac_default=0.5, end=False):
    """Seconds into the scene where `phrase` is spoken (estimated)."""
    text, d = scene["narration"], scene["_vd"]
    i = text.find(phrase)
    pos = (i + (len(phrase) if end else 0)) / len(text) if i >= 0 else frac_default
    return round(scene["_lead"] + d * pos, 2)


def chars(text, ident):
    return "".join(f'<span class="ch" id="{ident}-{k}">{e(c) if c != " " else "&nbsp;"}</span>' for k, c in enumerate(text))


# ------------------------------------------------------------------ overlays, one idea each
def ov_notification(s, o):
    css = """
    #s01-note { left: 520px; top: 210px; width: 880px; padding: 28px 34px; display: flex; gap: 26px; align-items: center; border-radius: 34px; background: rgba(30,34,44,0.9); }
    #s01-icon { width: 84px; height: 84px; border-radius: 22px; background: linear-gradient(135deg,#2dd4bf,#0ea5e9); display:flex; align-items:center; justify-content:center; font-size: 46px; font-weight: 900; color:#04111a; flex: none; }
    #s01-head { display:flex; justify-content: space-between; font-size: 28px; margin-bottom: 8px; }
    #s01-text { font-size: 34px; font-weight: 600; line-height: 1.3; }
    #s01-hl { position: relative; }
    #s01-ul { position: absolute; left: 0; right: 0; bottom: -6px; height: 5px; background: #f87171; border-radius: 3px; transform-origin: left center; }
    """
    a, b = o["text"].split("không đăng nhập được")
    markup = f"""
      <div id="s01-note" class="card">
        <div id="s01-icon">#</div>
        <div style="flex:1">
          <div id="s01-head"><b>{e(o['from'])}</b><span class="muted">bây giờ</span></div>
          <div id="s01-text">{e(a)}<span id="s01-hl">không đăng nhập được<span id="s01-ul"></span></span>{e(b)}</div>
        </div>
      </div>"""
    t_land = s["_lead"] + 0.15
    js = f"""
    tl.fromTo("#s01-note", {{ y: -220, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "back.out(1.5)" }}, {t_land});
    tl.fromTo("#s01-ul", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.45, ease: "power2.out" }}, {anchor(s, 'không đăng nhập')});"""
    return css, markup, js, [("notification", t_land + 0.05, 0.6)]


def ov_ticket(s, o):
    css = """
    #s02-card { left: 1080px; top: 190px; width: 700px; padding: 40px 44px; }
    #s02-top { display:flex; gap: 16px; align-items:center; margin-bottom: 22px; }
    #s02-key { font-size: 28px; color: #9aa4b2; }
    #s02-title { font-size: 46px; font-weight: 800; line-height: 1.18; margin-bottom: 30px; letter-spacing: -0.01em; }
    .s02-row { display:flex; justify-content: space-between; align-items:center; font-size: 28px; padding: 16px 0; border-top: 1px solid rgba(255,255,255,0.08); }
    #s02-slot { width: 64px; height: 64px; border-radius: 50%; border: 3px dashed rgba(255,255,255,0.25); position: relative; }
    #s02-avatar { position:absolute; left:-3px; top:-3px; width: 64px; height: 64px; border-radius: 50%; background: #f5b041; color:#1a1204; font-weight: 900; font-size: 32px; display:flex; align-items:center; justify-content:center; }
    #s02-name { font-weight: 700; margin-right: 18px; }
    """
    markup = f"""
      <div id="s02-card" class="card">
        <div id="s02-top"><span class="chip" style="background:rgba(248,113,113,0.18);color:#fca5a5">Bug</span><span id="s02-key" class="mono">{e(o['key'])}</span></div>
        <div id="s02-title">{e(o['title'])}</div>
        <div class="s02-row"><span class="muted">Ưu tiên</span><span class="chip" style="background:rgba(245,176,65,0.18);color:#f5b041">{e(o['priority'])}</span></div>
        <div class="s02-row"><span class="muted">Người nhận</span><span style="display:flex;align-items:center"><span id="s02-name">{e(o['assignee'])}</span><span id="s02-slot"><span id="s02-avatar">{e(o['assignee'][0])}</span></span></span></div>
      </div>"""
    t_card, t_me = anchor(s, "thành ticket"), anchor(s, "thuộc về Minh", end=True) - 0.25
    js = f"""
    tl.fromTo("#s02-card", {{ x: 160, rotation: 4, opacity: 0 }}, {{ x: 0, rotation: 0, opacity: 1, duration: 0.55, ease: "power3.out" }}, {t_card});
    tl.fromTo("#s02-name", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {t_me});
    tl.fromTo("#s02-avatar", {{ scale: 2.2, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(2)" }}, {t_me});"""
    return css, markup, js, [("pop", t_card + 0.35, 0.5), ("pop", t_me + 0.25, 0.45)]


def ov_agent(s, o):
    css = """
    #s03-panel { left: 120px; top: 170px; width: 900px; padding: 0; overflow: hidden; }
    #s03-bar { padding: 22px 32px; font-size: 28px; border-bottom: 1px solid rgba(255,255,255,0.08); display:flex; gap: 12px; align-items:center; }
    .s03-dot { width: 14px; height: 14px; border-radius: 50%; background: #2dd4bf; display:inline-block; }
    #s03-body { padding: 30px 34px 38px; font-size: 32px; line-height: 1.5; }
    #s03-prompt { color: #f4f6fa; margin-bottom: 26px; }
    #s03-scan { height: 6px; border-radius: 3px; background: linear-gradient(90deg,#2dd4bf,#0ea5e9); transform-origin: left center; margin-bottom: 28px; }
    #s03-answer { font-family: "Inter", sans-serif; font-size: 36px; font-weight: 600; line-height: 1.35; }
    #s03-file { font-size: 28px; margin-top: 16px; }
    .hl { color: #f5b041; }
    """
    prompt = "› " + o["prompt"]
    ans = o["answer"]
    k = ans.find("nhưng")
    answer_html = f'<span class="hl">{e(ans[:k].strip())}</span> {e(ans[k:])}' if k > 0 else e(ans)
    markup = f"""
      <div id="s03-panel" class="card" data-layout-allow-overflow>
        <div id="s03-bar" class="muted"><span class="s03-dot"></span>Trợ lý AI · mobile-app</div>
        <div id="s03-body">
          <div id="s03-prompt" class="mono">{chars(prompt, 's03-c')}</div>
          <div id="s03-scan"></div>
          <div id="s03-answer">{answer_html}</div>
          <div id="s03-file" class="mono muted">auth/session.ts · dòng 42</div>
        </div>
      </div>"""
    t_open = s["_lead"] + 0.2
    t_type = t_open + 0.35
    step = 0.035
    t_scan = t_type + len(prompt) * step + 0.15
    t_ans = max(anchor(s, "nhờ trợ lý AI"), t_scan + 0.9)
    js = [f'tl.fromTo("#s03-panel", {{ clipPath: "inset(0 100% 0 0 round 28px)" }}, {{ clipPath: "inset(0 0% 0 0 round 28px)", duration: 0.5, ease: "power3.inOut" }}, {t_open});']
    js.append(f'tl.fromTo("#s03-prompt .ch", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: {step} }}, {t_type});')
    js.append(f'tl.fromTo("#s03-scan", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.85, ease: "power1.inOut" }}, {t_scan:.2f});')
    js.append(f'tl.fromTo("#s03-answer", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, {t_ans:.2f});')
    js.append(f'tl.fromTo("#s03-file", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {t_ans + 0.3:.2f});')
    return css, markup, "\n    " + "\n    ".join(js), [("typing", t_type, 0.35)]


def ov_diff(s, o):
    css = """
    #s04-card { left: 880px; top: 200px; width: 920px; padding: 34px 38px; }
    #s04-file { font-size: 28px; margin-bottom: 22px; }
    .s04-line { position: relative; font-size: 30px; padding: 14px 18px; border-radius: 12px; margin-bottom: 12px; white-space: nowrap; }
    #s04-minus { background: rgba(248,113,113,0.14); color: #fca5a5; }
    #s04-strike { position:absolute; left: 18px; right: 18px; top: 50%; height: 3px; background: #f87171; transform-origin: left center; }
    #s04-plus { background: rgba(52,211,153,0.14); color: #86efac; }
    #s04-tests { margin-top: 22px; background: rgba(52,211,153,0.18); color: #34d399; font-size: 30px; }
    """
    markup = f"""
      <div id="s04-card" class="card">
        <div id="s04-file" class="mono muted">auth/session.ts</div>
        <div id="s04-minus" class="s04-line mono">- {e(o['minus'])}<span id="s04-strike"></span></div>
        <div id="s04-plus" class="s04-line mono">+ {e(o['plus'])}</div>
        <span id="s04-tests" class="chip">✓ {e(o['tests'])}</span>
      </div>"""
    t_card = s["_lead"] + 0.1
    t_fix = anchor(s, "bản sửa")
    t_test = anchor(s, "viết test")
    js = f"""
    tl.fromTo("#s04-card", {{ x: 120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {t_card});
    tl.fromTo("#s04-strike", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.35, ease: "power2.out" }}, {t_fix});
    tl.fromTo("#s04-plus", {{ clipPath: "inset(0 100% 0 0)" }}, {{ clipPath: "inset(0 0% 0 0)", duration: 0.55, ease: "power2.inOut" }}, {t_fix + 0.25:.2f});
    tl.fromTo("#s04-tests", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {t_test});"""
    return css, markup, js, [("pop", t_test + 0.05, 0.45)]


def ov_review(s, o):
    css = """
    #s05-card { left: 1060px; top: 150px; width: 740px; padding: 34px 38px; }
    #s05-num { font-size: 28px; margin-bottom: 10px; }
    #s05-title { font-size: 38px; font-weight: 800; line-height: 1.2; margin-bottom: 22px; }
    .s05-c { display:flex; gap: 18px; align-items:flex-start; margin-top: 18px; padding: 18px 20px; border-radius: 18px; background: rgba(255,255,255,0.05); font-size: 28px; line-height: 1.35; }
    .s05-av { width: 52px; height: 52px; border-radius: 50%; background: #2dd4bf; color:#04111a; font-weight: 900; display:flex; align-items:center; justify-content:center; flex:none; font-size: 28px; }
    """
    markup = """
      <div id="s05-card" class="card">
        <div id="s05-num" class="mono muted">Pull request #318</div>
        <div id="s05-title">Tự làm mới phiên đăng nhập khi token hết hạn</div>
        <span id="s05-status" class="chip" style="background:rgba(245,176,65,0.18);color:#f5b041">Đang chờ review</span>
        <div id="s05-c1" class="s05-c"><span class="s05-av">H</span><span>Thêm test khi mất mạng nhé?</span></div>
        <div id="s05-c2" class="s05-c"><span class="s05-av">H</span><span>Đặt tên hàm rõ hơn nhé.</span></div>
      </div>"""
    t_card = s["_lead"] + 0.1
    t_rev = anchor(s, "Pull request")
    js = f"""
    tl.fromTo("#s05-card", {{ y: 80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {t_card});
    tl.fromTo("#s05-c1", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }}, {t_rev});
    tl.fromTo("#s05-c2", {{ x: 60, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power2.out" }}, {t_rev + 0.4:.2f});"""
    return css, markup, js, [("pop", t_rev + 0.05, 0.35)]


def ov_calendar(s, o):
    css = """
    #s06-cal { left: 120px; top: 150px; width: 700px; padding: 32px 34px 38px; }
    #s06-head { font-size: 28px; font-weight: 700; margin-bottom: 18px; }
    #s06-grid { position: relative; height: 560px; }
    .s06-hour { position:absolute; left: 0; right: 0; height: 1px; background: rgba(255,255,255,0.1); }
    .s06-hl { position:absolute; left: 0; font-size: 28px; transform: translateY(-50%); background: rgba(12,16,24,0.86); padding-right: 10px; }
    .s06-ev { position:absolute; left: 96px; right: 0; height: 160px; border-radius: 16px; padding: 18px 22px; font-size: 30px; font-weight: 700; line-height: 1.25; }
    .s06-ev small { display:block; font-size: 28px; font-weight: 500; opacity: 0.8; margin-bottom: 6px; }
    """
    colors = [("rgba(45,212,191,0.22)", "#5eead4"), ("rgba(245,176,65,0.22)", "#fcd34d"), ("rgba(129,140,248,0.24)", "#c7d2fe")]
    hours = "".join(f'<div class="s06-hour" style="top:{i * 180 + 10}px"></div><div class="s06-hl muted" style="top:{i * 180 + 10}px">{14 + i}:00</div>' for i in range(4))
    evs = ""
    for i, item in enumerate(o["items"]):
        hhmm, name = item.split(" ", 1)
        bg, fg = colors[i]
        evs += f'<div id="s06-e{i}" class="s06-ev" style="top:{i * 180 + 18}px;background:{bg};color:{fg}"><small>{e(hhmm)}</small>{e(name)}</div>'
    markup = f"""
      <div id="s06-cal" class="card" data-layout-allow-overlap>
        <div id="s06-head">Lịch chiều nay</div>
        <div id="s06-grid">{hours}{evs}</div>
      </div>"""
    t_cal = s["_lead"] + 0.05
    ts = [anchor(s, "kế hoạch sprint"), anchor(s, "giải thích kỹ thuật"), anchor(s, "thống nhất")]
    js = f'\n    tl.fromTo("#s06-cal", {{ x: -120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {t_cal});'
    for i, t in enumerate(ts):
        js += f'\n    tl.fromTo("#s06-e{i}", {{ y: -50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }}, {t});'
    return css, markup, js, [("pop", t + 0.1, 0.3) for t in ts]


def ov_pipeline(s, o):
    css = """
    #s07-pipe { left: 360px; top: 200px; width: 1200px; height: 210px; padding: 0 70px; display:flex; align-items:center; justify-content: space-between; }
    #s07-track { position:absolute; left: 150px; right: 150px; top: 104px; height: 6px; background: rgba(255,255,255,0.12); border-radius: 3px; }
    #s07-fill { position:absolute; inset: 0; background: #34d399; border-radius: 3px; transform-origin: left center; }
    .s07-node { position: relative; width: 170px; text-align:center; font-size: 28px; font-weight: 700; }
    .s07-dot { width: 76px; height: 76px; margin: 0 auto 12px; border-radius: 50%; border: 4px solid rgba(255,255,255,0.25); background: #0c1018; position: relative; }
    .s07-on { position:absolute; inset: -4px; border-radius: 50%; background: #34d399; color:#03140c; font-size: 40px; font-weight: 900; display:flex; align-items:center; justify-content:center; }
    #s07-ticket { left: 660px; top: 500px; width: 600px; padding: 32px 38px; }
    #s07-ticket .t1 { font-size: 28px; margin-bottom: 8px; }
    #s07-ticket .t2 { font-size: 36px; font-weight: 800; }
    #s07-stamp { position:absolute; right: -40px; top: -44px; padding: 12px 26px; border: 6px solid #f5b041; color: #f5b041; font-size: 44px; font-weight: 900; border-radius: 14px; background: rgba(12,16,24,0.92); letter-spacing: 0.04em; }
    """
    nodes = "".join(f'<div class="s07-node"><div class="s07-dot"><div id="s07-on{i}" class="s07-on">✓</div></div>{e(n)}</div>' for i, n in enumerate(o["stages"]))
    markup = f"""
      <div id="s07-pipe" class="card" data-layout-allow-overlap>
        <div id="s07-track"><div id="s07-fill"></div></div>
        {nodes}
      </div>
      <div id="s07-ticket" class="card" data-layout-allow-overflow>
        <div class="t1 mono muted">{e(o['ticket'])}</div>
        <div class="t2">Không đăng nhập được trên iOS</div>
        <div id="s07-stamp">{e(o['status'].upper())}</div>
      </div>"""
    t_pipe = anchor(s, "pipeline") - 0.1
    t_ticket = anchor(s, "ticket chuyển")
    t_stamp = max(anchor(s, "hoàn thành"), t_ticket + 0.6)
    js = f"""
    tl.fromTo("#s07-pipe", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {t_pipe:.2f});
    tl.fromTo("#s07-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.1, ease: "none" }}, {t_pipe + 0.4:.2f});"""
    for i in range(3):
        js += f'\n    tl.fromTo("#s07-on{i}", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "back.out(2)" }}, {t_pipe + 0.4 + i * 0.55:.2f});'
    js += f"""
    tl.fromTo("#s07-ticket", {{ y: 70, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "power3.out" }}, {t_ticket});
    tl.fromTo("#s07-stamp", {{ scale: 1.9, rotation: -14, opacity: 0 }}, {{ scale: 1, rotation: -8, opacity: 1, duration: 0.3, ease: "power4.in" }}, {t_stamp});"""
    return css, markup, js, [("pop", t_pipe + 0.4 + 1.1, 0.35), ("impact-bass-2", t_stamp + 0.28, 0.45)]


def ov_learn(s, o):
    css = """
    #s08-card { left: 120px; top: 170px; width: 720px; padding: 34px 38px; }
    #s08-play { width: 100%; height: 250px; border-radius: 18px; background: linear-gradient(135deg, rgba(45,212,191,0.35), rgba(14,165,233,0.25)); display:flex; align-items:center; justify-content:center; margin-bottom: 26px; }
    #s08-tri { width: 0; height: 0; border-left: 60px solid rgba(255,255,255,0.92); border-top: 36px solid transparent; border-bottom: 36px solid transparent; margin-left: 14px; }
    #s08-t { font-size: 34px; font-weight: 800; line-height: 1.25; margin-bottom: 18px; }
    #s08-track { height: 12px; border-radius: 6px; background: rgba(255,255,255,0.12); overflow: hidden; }
    #s08-fill { width: 25%; height: 100%; background: #2dd4bf; transform-origin: left center; }
    #s08-meta { display:flex; justify-content: space-between; font-size: 28px; margin-top: 12px; }
    """
    lesson, title = o["text"].split(" · ", 1)
    markup = f"""
      <div id="s08-card" class="card">
        <div id="s08-play"><div id="s08-tri"></div></div>
        <div id="s08-t">{e(title)}</div>
        <div id="s08-track"><div id="s08-fill"></div></div>
        <div id="s08-meta" class="muted"><span>{e(lesson)}</span><span>Đang học</span></div>
      </div>"""
    t_card = anchor(s, "học thêm") - 0.2
    js = f"""
    tl.fromTo("#s08-card", {{ opacity: 0, scale: 0.92 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "power3.out" }}, {t_card});
    tl.fromTo("#s08-fill", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 1.2, ease: "power2.out" }}, {t_card + 0.5:.2f});"""
    return css, markup, js, []


def ov_claim(s, o):
    css = """
    #s09-claim { position:absolute; left: 160px; right: 160px; top: 330px; text-align: center; font-size: 104px; font-weight: 900; line-height: 1.08; letter-spacing: -0.03em; text-shadow: 0 8px 40px rgba(0,0,0,0.6); }
    .w { display: inline-block; margin: 0 0.12em; }
    .acc { color: #f5b041; }
    """
    words = o["text"].split()
    split = 5  # "Code chỉ là một phần" / "của ngày làm IT"
    def line(ws, start):
        return " ".join(f'<span id="s09-w{start + k}" class="w{" acc" if w == "Code" else ""}">{e(w)}</span>' for k, w in enumerate(ws))
    markup = f"""
      <div id="s09-claim" data-layout-allow-overflow>{line(words[:split], 0)}<br>{line(words[split:], split)}</div>"""
    t0 = round(s["_lead"] + s["_vd"] + 0.15, 2)
    js = f'\n    tl.fromTo("#s09-claim .w", {{ y: 70, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power4.out", stagger: 0.07 }}, {t0});'
    js += f'\n    tl.fromTo("#s09-dim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, {t0 - 0.2:.2f});'
    markup = '<div id="s09-dim" style="position:absolute;inset:0;background:rgba(6,9,15,0.55)"></div>' + markup
    return css, markup, js, [("impact-bass-1", t0 + 0.12, 0.5)]


OVERLAYS = {"notification": ov_notification, "ticket": ov_ticket, "agent": ov_agent, "diff": ov_diff, "review": ov_review,
            "calendar": ov_calendar, "pipeline": ov_pipeline, "learn": ov_learn, "claim": ov_claim}
# Camera moves: (scale from, scale to, x from, x to, y from, y to); never the same move twice in a row.
CAMS = [(1.0, 1.08, 0, -30, 0, 10), (1.06, 1.0, -30, 30, 0, 0), (1.0, 1.1, 30, 0, 0, -20), (1.08, 1.02, 0, 0, -20, 20),
        (1.0, 1.07, -20, 20, 10, -10), (1.07, 1.0, 30, -30, 0, 0), (1.0, 1.09, 0, 20, 20, 0), (1.06, 1.0, -20, 0, -10, 10), (1.0, 1.12, 0, 0, 0, -16)]


def scene_file(s, idx, dur, img, overlays=None):
    o = s["overlay"]
    css, markup, js, sfx = (overlays or OVERLAYS)[o["kind"]](s, o)
    c = CAMS[idx % len(CAMS)]
    sid = s["id"]
    flat = o["kind"] in ("doodle", "econ")  # tranh vẽ tự dựng: không có ảnh nền, không scrim
    imgtag = "" if flat else f'<img id="{sid}-img" src="{img}" alt="" />'
    scrim = "" if flat else f'<div id="{sid}-scrim" class="scrim"></div>'
    doc = f"""<template>
  <style>{CSS_BASE}{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
    <div id="{sid}-wrap" class="clip wrap" data-start="0" data-duration="{dur}">
      <div id="{sid}-cam" class="cam">{imgtag}</div>
      {scrim}{markup}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#{sid}-wrap", {{ opacity: {0 if idx else 1} }}, {{ opacity: 1, duration: {XF}, ease: "none" }}, 0);
    tl.fromTo("#{sid}-cam", {{ scale: {c[0]}, x: {c[2]}, y: {c[4]} }}, {{ scale: {c[1]}, x: {c[3]}, y: {c[5]}, duration: {dur}, ease: "none" }}, 0);{js}
    window.__timelines["{sid}"] = tl;
  </script>
</template>
"""
    return doc, sfx


def caption_chunks(text):
    parts = [p.strip() for p in re.split(r"(?<=[,.:;])\s+", text) if p.strip()]
    out = []
    for p in parts:
        if out and len(out[-1]) < 14:
            out[-1] = out[-1] + " " + p
        elif len(p) > 64:
            mid = p.rfind(" ", 0, len(p) // 2 + 8)
            out += [p[:mid], p[mid + 1:]]
        else:
            out.append(p)
    return out


def ffdur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], text=True).strip())


def build(PROJ, overlays, pick):
    """Write PROJ/index.html and PROJ/compositions/*.html from scenes.json + timeline.json."""
    project = json.loads((PROJ / "scenes.json").read_text(encoding="utf-8"))
    tlj = json.loads((PROJ / "timeline.json").read_text(encoding="utf-8"))
    scenes = project["scenes"]
    rows = {r["id"]: r for r in tlj["scenes"]}

    # Voice starts: back to back with a breath between scenes.
    t = LEAD
    for s in scenes:
        r = rows[s["id"]]
        s["_vd"] = r["voice_duration"] or 6.0
        s["_v"] = round(t, 3)
        t += s["_vd"] + 0.65
    total = round(scenes[-1]["_v"] + scenes[-1]["_vd"] + project.get("tail", TAIL), 2)
    starts = [0.0] + [round(s["_v"] - LEAD, 3) for s in scenes[1:]]
    ends = [round(starts[i + 1] + XF, 3) for i in range(len(scenes) - 1)] + [total]

    (PROJ / "compositions").mkdir(exist_ok=True)
    sfx_dir = PROJ / "assets" / "sfx"
    sfx_dir.mkdir(parents=True, exist_ok=True)
    sfx_events, hosts, audios, caps = [], [], [], []
    for i, s in enumerate(scenes):
        dur = round(ends[i] - starts[i], 3)
        s["_lead"] = round(s["_v"] - starts[i], 3)
        img = f"assets/images/{s['id']}_{pick.get(s['id'], 'a')}.png"
        doc, sfx = scene_file(s, i, dur, img, overlays)
        (PROJ / "compositions" / f"{s['id']}.html").write_text(doc, encoding="utf-8")
        hosts.append(f'''      <div id="{s['id']}" data-composition-id="{s['id']}" data-composition-src="compositions/{s['id']}.html" data-start="{starts[i]}" data-duration="{dur}" data-track-index="{i % 2}" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{i + 1}"></div>''')
        audios.append(f'''      <audio id="vo-{s['id']}" class="clip" src="assets/voice/{s['id']}.wav" data-start="{s['_v']}" data-duration="{s['_vd']}" data-track-index="2" data-volume="1"></audio>''')
        for name, t_local, vol in sfx:
            sfx_events.append((name, round(starts[i] + t_local, 2), vol))
        if i:
            sfx_events.append((["whoosh", "whoosh-short"][i % 2], round(starts[i] + 0.05, 2), 0.32))
        # captions: proportional to characters inside this voice clip
        chunks = caption_chunks(s["narration"])
        total_chars = sum(len(c) for c in chunks)
        acc = 0
        for k, c in enumerate(chunks):
            c0 = s["_v"] + s["_vd"] * acc / total_chars
            acc += len(c)
            c1 = s["_v"] + s["_vd"] * acc / total_chars
            caps.append(f'''        <div id="cap-{s['id']}-{k}" class="clip cap" data-start="{c0:.2f}" data-duration="{max(c1 - c0, 0.6):.2f}" data-track-index="4"><span class="cap-pill">{e(c)}</span></div>''')

    sfx_tags = []
    lanes_end = []
    for n, (name, t0, vol) in enumerate(sorted(sfx_events, key=lambda x: x[1])):
        shutil.copy2(SFX_SRC / f"{name}.mp3", sfx_dir / f"{name}.mp3")
        d = round(min(ffdur(SFX_SRC / f"{name}.mp3"), 2.5), 2)
        lane = next((k for k, end in enumerate(lanes_end) if end <= t0), None)
        if lane is None:
            lanes_end.append(0)
            lane = len(lanes_end) - 1
        lanes_end[lane] = t0 + d
        sfx_tags.append(f'''      <audio id="sfx-{n:02d}" class="clip" src="assets/sfx/{name}.mp3" data-start="{t0}" data-duration="{d}" data-track-index="{6 + lane}" data-volume="{vol}"></audio>''')

    music = ""
    bed = PROJ / "assets" / "music" / "bed.wav"
    if bed.exists():
        # Loop the ~30 s MusicGen bed with 2 s crossfades to cover the film, fade out at the end.
        n = int(total // (ffdur(bed) - 2)) + 2
        chain = "".join(f"[a{k}][{k + 1}]acrossfade=d=2[a{k + 1}];" for k in range(n - 1)).replace("[a0]", "[0]")
        flt = f"{chain}[a{n - 1}]atrim=0:{total},afade=t=out:st={total - 2.5}:d=2.5,alimiter=limit=0.89[out]"
        cmd = ["ffmpeg", "-v", "error", "-y"] + sum([["-i", str(bed)] for _ in range(n)], []) + ["-filter_complex", flt, "-map", "[out]", str(bed.with_name("bed_full.wav"))]
        subprocess.run(cmd, check=True)
    if (PROJ / "assets" / "music" / "bed_full.wav").exists():
        music = f'''      <audio id="music" class="clip" src="assets/music/bed_full.wav" data-start="0" data-duration="{total}" data-track-index="3" data-volume="0.14" data-fade-out="2"></audio>'''

    clocks = "".join(f'<span id="clk-{k}" class="clk-t">{e(s["clock"])}</span>' for k, s in enumerate(scenes))
    clock_js = []
    no_clock = bool(project.get("no_clock"))  # ẩn huy hiệu góc trên-trái (nhãn cảnh + tên chủ đề)
    for k in range(0 if no_clock else len(scenes)):
        t0 = starts[k] + (0.0 if k == 0 else XF * 0.5)
        if k:
            clock_js.append(f'tl.fromTo("#clk-{k - 1}", {{ y: 0, opacity: 1 }}, {{ y: -46, opacity: 0, duration: 0.3, ease: "power2.in", immediateRender: false }}, {t0:.2f});')
        clock_js.append(f'tl.fromTo("#clk-{k}", {{ y: {46 if k else 0}, opacity: {0 if k else 1} }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "power2.out" }}, {t0 + (0.15 if k else 0):.2f});')

    index = f"""<!doctype html>
<html lang="vi">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #0b0f17; font-family: "Inter", sans-serif; }}
      #root {{ position: relative; width: {W}px; height: {H}px; background: #0b0f17; }}
      #clock {{ position: absolute; left: 110px; top: 66px; z-index: 50; display: flex; align-items: center; gap: 18px; padding: 14px 26px 14px 22px; border-radius: 999px; background: rgba(12,16,24,0.82); border: 1px solid rgba(255,255,255,0.14); color: #f4f6fa; }}
      #clock-dot {{ width: 14px; height: 14px; border-radius: 50%; background: #f5b041; }}
      #clock-win {{ position: relative; width: {project.get("clock_w", 132)}px; height: 52px; overflow: hidden; }}
      .clk-t {{ position: absolute; left: 0; top: 0; font-family: "JetBrains Mono", monospace; font-size: 42px; font-weight: 700; line-height: 52px; opacity: 0; }}
      #clock-label {{ font-size: 28px; color: #9aa4b2; }}
      .cap {{ position: absolute; left: 200px; right: 200px; bottom: 70px; z-index: 60; display: flex; justify-content: center; }}
      .cap-pill {{ background: rgba(6,9,15,0.82); padding: 14px 30px; border-radius: 16px; color: #f4f6fa; font-size: 38px; font-weight: 600; line-height: 1.35; text-align: center; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
{"" if no_clock else f'<div id="clock" class="clip" data-start="0" data-duration="{total}" data-track-index="5" data-layout-allow-overlap><span id="clock-dot"></span><span id="clock-win" data-layout-allow-overflow>{clocks}</span><span id="clock-label">{e(project.get("badge_label", ""))}</span></div>'}
      <div id="captions" data-track-kind="captions">
{chr(10).join(caps)}
      </div>
{chr(10).join(audios)}
{music}
{chr(10).join(sfx_tags)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      {chr(10) + '      '.join([''] + clock_js)}
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    (PROJ / "index.html").write_text(index, encoding="utf-8")
    print(json.dumps({"total": total, "scenes": [(s["id"], starts[i], ends[i]) for i, s in enumerate(scenes)], "sfx": len(sfx_tags), "music": bool(music)}, ensure_ascii=False))


def cli(proj, overlays):
    ap = argparse.ArgumentParser()
    ap.add_argument("--pick", default="", help="image variant per scene, e.g. s03=b,s07=b")
    a = ap.parse_args()
    build(proj, overlays, dict(kv.split("=") for kv in a.pick.split(",") if kv))


if __name__ == "__main__":
    cli(PROJ, OVERLAYS)

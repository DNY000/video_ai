r"""Build the monorepo explainer (C:\video_ai\monorepo) with the shared HyperFrames builder.

    .venv\Scripts\python.exe tools\build_monorepo.py [--pick m03=b]
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from build_it_day import ROOT, anchor, chars, cli, e  # noqa: E402

PROJ = ROOT / "monorepo"
TEAL, AMBER, RED, GREEN = "#2dd4bf", "#f5b041", "#f87171", "#34d399"


def ov_rename(s, o):
    css = f"""
    #m01-card {{ left: 160px; top: 260px; width: 860px; padding: 36px 40px; }}
    #m01-file {{ font-size: 28px; margin-bottom: 22px; }}
    #m01-code {{ font-size: 40px; line-height: 1.5; }}
    #m01-old {{ position: relative; color: {RED}; }}
    #m01-strike {{ position: absolute; left: 0; right: 0; top: 52%; height: 4px; background: {RED}; transform-origin: left center; }}
    #m01-new {{ color: {GREEN}; }}
    .m01-q {{ position: absolute; width: 96px; height: 96px; border-radius: 24px; background: rgba(12,16,24,0.86); border: 2px dashed rgba(245,176,65,0.7); color: {AMBER}; font-size: 52px; font-weight: 900; display: flex; align-items: center; justify-content: center; }}
    """
    spots = [(1130, 230), (1330, 330), (1530, 220), (1200, 500), (1450, 560), (1640, 420)]
    qs = "".join(f'<div id="m01-q{k}" class="m01-q" style="left:{x}px;top:{y}px">?</div>' for k, (x, y) in enumerate(spots))
    markup = f"""
      <div id="m01-card" class="card">
        <div id="m01-file" class="mono muted">{e(o['file'])}</div>
        <div id="m01-code" class="mono">type Payment = {{<br>&nbsp;&nbsp;<span id="m01-old">{e(o['from'])}<span id="m01-strike"></span></span> <span id="m01-new">{chars(o['to'], 'm01-c')}</span>: number<br>}}</div>
      </div>{qs}"""
    t_card = s["_lead"] + 0.1
    t_ren = anchor(s, "đổi tên")
    t_q = anchor(s, "bao nhiêu nơi")
    js = f"""
    tl.fromTo("#m01-card", {{ x: -120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {t_card});
    tl.fromTo("#m01-strike", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.3, ease: "power2.out" }}, {t_ren});
    tl.fromTo("#m01-new .ch", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: 0.06 }}, {t_ren + 0.35:.2f});
    tl.fromTo(".m01-q", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)", stagger: 0.12 }}, {t_q});"""
    return css, markup, js, [("key-press", t_ren + 0.35, 0.4), ("pop", t_q + 0.05, 0.35)]


REPO_POS = [(120, 230), (700, 370), (1260, 510)]


def ov_repos(s, o):
    css = f"""
    .m02-repo {{ width: 560px; padding: 28px 32px; }}
    .m02-name {{ font-size: 36px; font-weight: 800; margin-bottom: 14px; }}
    .m02-pr {{ display: flex; justify-content: space-between; align-items: center; font-size: 28px; }}
    .m02-wait {{ background: rgba(245,176,65,0.18); color: {AMBER}; }}
    #m02-bump {{ left: 1100px; top: 220px; padding: 18px 28px; font-size: 32px; font-weight: 700; color: {TEAL}; }}
    """
    cards = ""
    for k, (name, (x, y)) in enumerate(zip(o["repos"], REPO_POS)):
        cards += f"""
      <div id="m02-r{k}" class="card m02-repo" style="left:{x}px;top:{y}px">
        <div class="m02-name mono">{e(name)}</div>
        <div class="m02-pr"><span class="muted">Pull request #{214 + k * 37}</span><span id="m02-w{k}" class="chip m02-wait">Chờ review</span></div>
      </div>"""
    markup = cards + f'\n      <div id="m02-bump" class="card mono">{e(o["bump"])}</div>'
    t_repos, t_pr = s["_lead"] + 0.1, anchor(s, "ba pull request")
    t_bump, t_wait = anchor(s, "nâng phiên bản"), anchor(s, "chờ từng team")
    js = f"""
    tl.fromTo(".m02-repo", {{ y: 60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "power3.out", stagger: 0.18 }}, {t_repos});
    tl.fromTo(".m02-pr", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, stagger: 0.2 }}, {t_pr});
    tl.fromTo("#m02-bump", {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {t_bump});
    tl.fromTo(".m02-wait", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.3, stagger: 0.35 }}, {t_wait});"""
    return css, markup, js, [("pop", t_pr + 0.05, 0.3), ("pop", t_bump + 0.05, 0.35)]


def ov_merge(s, o):
    css = f"""
    .m03-mini {{ position: absolute; width: 560px; padding: 28px 32px; font-size: 36px; font-weight: 800; }}
    #m03-box {{ left: 560px; top: 200px; width: 800px; padding: 36px 44px; }}
    #m03-root {{ font-size: 40px; font-weight: 800; margin-bottom: 18px; color: {TEAL}; }}
    .m03-row {{ display: flex; justify-content: space-between; align-items: center; font-size: 32px; padding: 14px 0 14px 28px; border-left: 3px solid rgba(255,255,255,0.18); }}
    .m03-tag {{ font-size: 28px; color: {GREEN}; }}
    #m03-note {{ left: 1400px; top: 640px; padding: 18px 28px; font-size: 32px; font-weight: 800; color: {AMBER}; }}
    """
    minis = "".join(f'<div id="m03-mini{k}" class="card m03-mini mono" style="left:{x}px;top:{y}px">{e(n)}</div>'
                    for k, (n, (x, y)) in enumerate(zip(["web-app", "mobile-app", "payments-api"], REPO_POS)))
    rows = "".join(f'<div class="m03-row mono"><span>{e(t)}</span><span class="m03-tag">build ✓ deploy ✓</span></div>' for t in o["tree"])
    markup = f"""
      {minis}
      <div id="m03-box" class="card"><div id="m03-root" class="mono">monorepo/</div>{rows}</div>
      <div id="m03-note" class="card">{e(o['note'])}</div>"""
    t_merge = anchor(s, "gom các dự án")
    t_note = anchor(s, "không phải một khối")
    t_tags = anchor(s, "build và deploy")
    js = f"""
    tl.fromTo(".m03-mini", {{ opacity: 1, x: 0, y: 0, scale: 1 }}, {{ opacity: 0, x: (i) => [560, 160, -340][i], y: (i) => [80, -40, -170][i], scale: 0.6, duration: 0.55, ease: "power3.in", stagger: 0.08 }}, {t_merge});
    tl.fromTo("#m03-box", {{ scale: 0.85, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }}, {t_merge + 0.55:.2f});
    tl.fromTo(".m03-row", {{ x: -30, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power2.out", stagger: 0.1 }}, {t_merge + 0.8:.2f});
    tl.fromTo(".m03-tag", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, stagger: 0.12 }}, {max(t_tags, t_merge + 1.4):.2f});
    tl.fromTo("#m03-note", {{ rotation: -6, scale: 1.4, opacity: 0 }}, {{ rotation: -3, scale: 1, opacity: 1, duration: 0.3, ease: "power4.in" }}, {max(t_note, t_merge + 1.3):.2f});"""
    return css, markup, js, [("whoosh-short", t_merge + 0.1, 0.35), ("pop", max(t_note, t_merge + 1.3) + 0.28, 0.4)]


def ov_commit(s, o):
    css = f"""
    #m04-card {{ left: 1000px; top: 190px; width: 800px; padding: 36px 40px; }}
    #m04-head {{ display: flex; gap: 18px; align-items: center; font-size: 30px; margin-bottom: 10px; }}
    #m04-msg {{ font-size: 40px; font-weight: 800; margin-bottom: 24px; }}
    .m04-f {{ display: flex; justify-content: space-between; font-size: 28px; padding: 12px 0; border-top: 1px solid rgba(255,255,255,0.08); }}
    .m04-n {{ color: {GREEN}; }}
    #m04-atomic {{ margin-top: 22px; background: rgba(45,212,191,0.18); color: {TEAL}; font-size: 30px; }}
    """
    files = "".join(f'<div class="m04-f mono"><span>{e(f)}</span><span class="m04-n">+{2 + k} −{1 + k % 2}</span></div>' for k, f in enumerate(o["files"]))
    markup = f"""
      <div id="m04-card" class="card">
        <div id="m04-head"><span class="mono" style="color:{AMBER}">a1f3c9e</span><span class="muted">1 commit · {len(o['files'])} dự án</span></div>
        <div id="m04-msg">{e(o['msg'])}</div>{files}
        <span id="m04-atomic" class="chip">Tất cả cùng đổi, hoặc không gì đổi</span>
      </div>"""
    t_card, t_files, t_atomic = anchor(s, "sửa API") - 0.2, anchor(s, "mọi ứng dụng"), anchor(s, "Hoặc tất cả")
    js = f"""
    tl.fromTo("#m04-card", {{ x: 140, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.5, ease: "power3.out" }}, {t_card:.2f});
    tl.fromTo(".m04-f", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power2.out", stagger: 0.14 }}, {t_files});
    tl.fromTo("#m04-atomic", {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {t_atomic});"""
    return css, markup, js, [("pop", t_atomic + 0.05, 0.4)]


def ov_ci(s, o):
    n = o["tasks"]
    css = f"""
    #m05-card {{ left: 360px; top: 230px; width: 1200px; padding: 36px 44px; }}
    #m05-head {{ display: flex; justify-content: space-between; font-size: 32px; font-weight: 700; margin-bottom: 26px; }}
    #m05-grid {{ display: grid; grid-template-columns: repeat(12, 1fr); gap: 14px; }}
    .m05-t {{ height: 64px; border-radius: 12px; background: rgba(255,255,255,0.08); position: relative; overflow: hidden; }}
    .m05-f {{ position: absolute; inset: 0; background: rgba(245,176,65,0.75); transform-origin: left center; }}
    """
    grid = "".join(f'<div class="m05-t"><div class="m05-f"></div></div>' for _ in range(n))
    markup = f"""
      <div id="m05-card" class="card">
        <div id="m05-head"><span>CI · chạy lại toàn bộ</span><span class="muted">{n} tác vụ</span></div>
        <div id="m05-grid">{grid}</div>
      </div>"""
    t0 = s["_lead"] + 0.1
    js = f"""
    tl.fromTo("#m05-card", {{ y: 50, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "power3.out" }}, {t0});
    tl.fromTo(".m05-f", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.9, ease: "none", stagger: {round(max(s['_vd'] - 1.5, 2) / n, 3)} }}, {t0 + 0.5:.2f});"""
    return css, markup, js, []


GRAPH = {  # node: (x, y, state)  state: changed | affected | cached
    "shared": (330, 420, "cached"), "payments": (720, 250, "changed"), "web": (1120, 170, "affected"), "mobile": (1120, 400, "affected"),
    "auth": (720, 560, "cached"), "admin": (1500, 290, "cached"), "docs": (330, 690, "cached"), "analytics": (1120, 650, "cached"),
}
EDGES = [("shared", "payments"), ("payments", "web"), ("payments", "mobile"), ("shared", "auth"), ("auth", "web"), ("auth", "admin"),
         ("shared", "docs"), ("auth", "analytics"), ("mobile", "admin")]


def ov_graph(s, o):
    lab = {"changed": ("đã sửa", RED), "affected": ("chạy lại", AMBER), "cached": ("cache ✓", GREEN)}
    css = """
    #m06-stage { position: absolute; left: 120px; top: 120px; width: 1700px; height: 760px; }
    #m06-svg { position: absolute; inset: 0; }
    .m06-n { position: absolute; width: 230px; margin-left: -115px; margin-top: -48px; padding: 16px 0; text-align: center; border-radius: 20px; background: rgba(12,16,24,0.9); border: 3px solid rgba(255,255,255,0.18); font-size: 32px; font-weight: 800; }
    .m06-tag { position: absolute; left: 50%; top: 100%; margin-top: 10px; transform: translateX(-50%); white-space: nowrap; font-size: 28px; font-weight: 700; opacity: 0; }
    """
    lines = "".join(f'<line class="m06-e" x1="{GRAPH[a][0]}" y1="{GRAPH[a][1]}" x2="{GRAPH[b][0]}" y2="{GRAPH[b][1]}" stroke="rgba(226,232,240,0.7)" stroke-width="6" stroke-dasharray="1000" stroke-dashoffset="1000"/>' for a, b in EDGES)
    nodes = ""
    for name, (x, y, st) in GRAPH.items():
        txt, col = lab[st]
        nodes += f'<div id="m06-{name}" class="m06-n mono m06-{st}" style="left:{x}px;top:{y}px">{e(name)}<span id="m06-t-{name}" class="m06-tag" style="color:{col}">{e(txt)}</span></div>'
    markup = f"""
      <div id="m06-dim" style="position:absolute;inset:0;background:rgba(6,9,15,0.8)"></div>
      <div id="m06-stage" data-layout-allow-overlap data-layout-allow-overflow>
        <svg id="m06-svg" width="1700" height="760" viewBox="0 0 1700 760">{lines}</svg>{nodes}
      </div>"""
    t_graph, t_aff, t_cache = anchor(s, "đồ thị phụ thuộc"), anchor(s, "phần bị ảnh hưởng"), anchor(s, "bộ nhớ đệm")
    js = f"""
    tl.fromTo(".m06-n", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)", stagger: 0.06 }}, {s['_lead'] + 0.1:.2f});
    tl.fromTo(".m06-e", {{ attr: {{ "stroke-dashoffset": 1000 }} }}, {{ attr: {{ "stroke-dashoffset": 0 }}, duration: 0.7, ease: "power2.inOut", stagger: 0.05 }}, {t_graph});
    tl.fromTo("#m06-payments", {{ borderColor: "rgba(255,255,255,0.18)" }}, {{ borderColor: "{RED}", duration: 0.25 }}, {t_aff - 0.3:.2f});
    tl.fromTo("#m06-t-payments", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {t_aff - 0.3:.2f});
    tl.fromTo(".m06-affected", {{ borderColor: "rgba(255,255,255,0.18)" }}, {{ borderColor: "{AMBER}", duration: 0.25, stagger: 0.15 }}, {t_aff});
    tl.fromTo("#m06-t-web, #m06-t-mobile", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, stagger: 0.15 }}, {t_aff});
    tl.fromTo(".m06-cached", {{ opacity: 1 }}, {{ opacity: 0.6, duration: 0.3, immediateRender: false }}, {t_cache});
    tl.fromTo("#m06-t-shared, #m06-t-auth, #m06-t-admin, #m06-t-docs, #m06-t-analytics", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, stagger: 0.08 }}, {t_cache});"""
    return css, markup, js, [("pop", t_aff + 0.05, 0.35), ("pop", t_cache + 0.05, 0.3)]


def ov_agent(s, o):
    css = f"""
    #m07-panel {{ left: 120px; top: 190px; width: 920px; padding: 0; overflow: hidden; }}
    #m07-bar {{ padding: 22px 32px; font-size: 28px; border-bottom: 1px solid rgba(255,255,255,0.08); }}
    #m07-body {{ padding: 30px 34px 36px; }}
    #m07-prompt {{ font-size: 32px; margin-bottom: 28px; }}
    #m07-nodes {{ display: flex; gap: 16px; margin-bottom: 28px; }}
    .m07-n {{ flex: 1; padding: 16px 0; text-align: center; border-radius: 16px; border: 3px solid rgba(255,255,255,0.18); font-size: 28px; font-weight: 700; }}
    #m07-result {{ background: rgba(52,211,153,0.18); color: {GREEN}; font-size: 32px; }}
    #m07-src {{ font-size: 28px; margin-top: 22px; }}
    """
    names = ["payments", "web", "mobile", "shared"]
    nodes = "".join(f'<div class="m07-n mono">{n}</div>' for n in names)
    markup = f"""
      <div id="m07-panel" class="card" data-layout-allow-overflow>
        <div id="m07-bar" class="muted">Trợ lý AI · toàn bộ monorepo</div>
        <div id="m07-body">
          <div id="m07-prompt" class="mono">{chars('› ' + o['prompt'], 'm07-c')}</div>
          <div id="m07-nodes">{nodes}</div>
          <span id="m07-result" class="chip">{e(o['result'])}</span>
          <div id="m07-src" class="muted">{e(o['source'])}</div>
        </div>
      </div>"""
    t_open = s["_lead"] + 0.2
    step = 0.03
    t_type = t_open + 0.4
    t_nodes = max(anchor(s, "nhìn thấy cả hệ thống"), t_type + len(o["prompt"]) * step + 0.3)
    t_res = max(anchor(s, "nên có thể sửa"), t_nodes + 0.8)
    js = f"""
    tl.fromTo("#m07-panel", {{ clipPath: "inset(0 100% 0 0 round 28px)" }}, {{ clipPath: "inset(0 0% 0 0 round 28px)", duration: 0.5, ease: "power3.inOut" }}, {t_open:.2f});
    tl.fromTo("#m07-prompt .ch", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: {step} }}, {t_type:.2f});
    tl.fromTo(".m07-n", {{ borderColor: "rgba(255,255,255,0.18)", opacity: 0.4 }}, {{ borderColor: "{TEAL}", opacity: 1, duration: 0.3, stagger: 0.1 }}, {t_nodes:.2f});
    tl.fromTo("#m07-result", {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2)" }}, {t_res:.2f});
    tl.fromTo("#m07-src", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {t_open + 0.6:.2f});"""
    return css, markup, js, [("typing", t_type, 0.3), ("pop", t_res + 0.05, 0.4)]


def ov_costs(s, o):
    css = f"""
    #m08-card {{ left: 1040px; top: 200px; width: 760px; padding: 36px 40px; }}
    #m08-title {{ font-size: 40px; font-weight: 800; margin-bottom: 20px; color: {AMBER}; }}
    .m08-i {{ display: flex; gap: 18px; align-items: center; font-size: 32px; padding: 16px 0; border-top: 1px solid rgba(255,255,255,0.08); }}
    .m08-b {{ width: 16px; height: 16px; border-radius: 4px; background: {AMBER}; flex: none; }}
    """
    items = "".join(f'<div id="m08-i{k}" class="m08-i"><span class="m08-b"></span><span>{e(t)}</span></div>' for k, t in enumerate(o["items"]))
    markup = f"""
      <div id="m08-card" class="card"><div id="m08-title">Cái giá của monorepo</div>{items}</div>"""
    t_card = anchor(s, "đầu tư vào công cụ") - 0.3
    ts = [anchor(s, "Thiết lập ban đầu"), anchor(s, "không đơn giản"), anchor(s, "dự án nhỏ")]
    ts[1] = max(ts[1], ts[0] + 0.6)
    js = f'\n    tl.fromTo("#m08-card", {{ x: 120, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.45, ease: "power3.out" }}, {t_card:.2f});'
    for k, t in enumerate(ts):
        js += f'\n    tl.fromTo("#m08-i{k}", {{ x: 40, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.3, ease: "power2.out" }}, {t:.2f});'
    return css, markup, js, []


def ov_claim(s, o):
    css = f"""
    #m09-claim {{ position: absolute; left: 160px; right: 160px; top: 270px; text-align: center; font-size: 100px; font-weight: 900; line-height: 1.15; letter-spacing: -0.03em; text-shadow: 0 8px 40px rgba(0,0,0,0.6); }}
    .m09-l {{ display: block; }}
    .acc {{ color: {AMBER}; }}
    """
    parts = [p.strip() + "." for p in o["text"].split(".") if p.strip()]
    lines = "".join(f'<span id="m09-l{k}" class="m09-l{" acc" if k == len(parts) - 1 else ""}">{e(p)}</span>' for k, p in enumerate(parts))
    markup = f"""
      <div id="m09-dim" style="position:absolute;inset:0;background:rgba(6,9,15,0.55)"></div>
      <div id="m09-claim" data-layout-allow-overflow>{lines}</div>"""
    t0 = round(s["_lead"] + s["_vd"] + 0.15, 2)
    js = f"""
    tl.fromTo("#m09-dim", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6, ease: "power2.out" }}, {t0 - 0.2:.2f});
    tl.fromTo(".m09-l", {{ y: 70, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.5, ease: "power4.out", stagger: 0.35 }}, {t0});"""
    return css, markup, js, [("impact-bass-1", t0 + 0.82, 0.5)]


OVERLAYS = {"rename": ov_rename, "repos": ov_repos, "merge": ov_merge, "commit": ov_commit, "ci": ov_ci,
            "graph": ov_graph, "agent": ov_agent, "costs": ov_costs, "claim": ov_claim}

if __name__ == "__main__":
    cli(PROJ, OVERLAYS)

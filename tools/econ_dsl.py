r"""Viết kịch bản kinh tế (giấy da vàng, minh họa đồng tiền/biểu đồ) bằng Python: from econ_dsl import *  (nghệ thuật: tools\econ_lib.py)

    f = Film(title="...", badge="Kinh tế · lạm phát", music="...")
    f.add("Hook", "Lời đọc…", ICON("pho", 600, 520, 1.6, at="một tô phở"), TAG("50.000", 1200, 400, at="năm mươi nghìn"), ...)
    f.save("lam-phat")        # ghi scenes.json + SCRIPT.md
Các phần tử trong một cảnh phải liệt kê THEO THỨ TỰ xuất hiện trong lời đọc. Toạ độ trong khung 1920x1080 (giữ nội dung trong y 150..880, chừa dải phụ đề phía dưới).
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _c(d):
    return {k: v for k, v in d.items() if v is not None}


def T(text, x, y, w=700, size=48, at=None, color=None, rot=None, h=None):
    return _c(dict(t="text", text=text, x=x, y=y, w=w, size=size, at=at, color=color, rot=rot, h=h))


def COIN(x, y, s=1.0, at=None, sym="₫", shrink=None, shrink_at=None, label=None, ly=None):
    return _c(dict(t="coin", x=x, y=y, s=s, at=at, sym=sym, shrink=shrink, shrink_at=shrink_at, label=label, ly=ly))


def STACK(x, y, n=5, s=1.0, at=None, label=None, ly=None):
    return _c(dict(t="stack", x=x, y=y, n=n, s=s, at=at, label=label, ly=ly))


def BILL(x, y, s=1.0, text="100.000", at=None, color=None, rot=None, shrink=None, shrink_at=None, label=None, ly=None, w=None, h=None):
    return _c(dict(t="bill", x=x, y=y, s=s, text=text, at=at, color=color, rot=rot, shrink=shrink, shrink_at=shrink_at, label=label, ly=ly, w=w, h=h))


def TAG(text, x, y, s=1.0, at=None, strike=False, color=None):
    return _c(dict(t="tag", text=text, x=x, y=y, s=s, at=at, strike=strike or None, color=color))


def ICON(kind, x, y, s=1.0, at=None, label=None, ly=None, lsize=None, rot=None, shrink=None, shrink_at=None):
    return _c(dict(t="icon", kind=kind, x=x, y=y, s=s, at=at, label=label, ly=ly, lsize=lsize, rot=rot, shrink=shrink, shrink_at=shrink_at))


def BASKET(x, y, items, s=1.0, at=None, at_items=None, label=None, ly=None):
    return _c(dict(t="basket", x=x, y=y, items=items, s=s, at=at, at_items=at_items, label=label, ly=ly))


def SCALE(x, y, tilt=0, left="coins", right="bread", nl=6, nr=2, s=1.0, at=None, label=None, ly=None):
    return _c(dict(t="scale", x=x, y=y, tilt=tilt, left=left, right=right, nl=nl, nr=nr, s=s, at=at, label=label, ly=ly))


def BARS(x, y, w, h, data, title=None, max=None, at=None, at_bars=None):
    """data: [[nhãn, giá trị, màu(tuỳ chọn), chữ hiện trên cột(tuỳ chọn)], ...]. Nhãn xuống dòng bằng '|'."""
    return _c(dict(t="bars", x=x, y=y, w=w, h=h, data=data, title=title, max=max, at=at, at_bars=at_bars))


def LINE(x, y, w, h, pts, title=None, color=None, at=None, xl=None, yl=None, end=None, endx=None, endy=None, endanchor=None, xmin=None, xmax=None, ymin=None, ymax=None, dur=None):
    """pts: [[x, y], ...] theo giá trị thật; xl: nhãn trục X theo từng điểm; yl: [[giá trị, nhãn], ...]."""
    return _c(dict(t="line", x=x, y=y, w=w, h=h, pts=pts, title=title, color=color, at=at, xl=xl, yl=yl, end=end, endx=endx, endy=endy, endanchor=endanchor,
                   xmin=xmin, xmax=xmax, ymin=ymin, ymax=ymax, dur=dur))


def ARROW(x, y, dir="up", s=1.0, at=None, color=None):
    return _c(dict(t="arrow", x=x, y=y, dir=dir, s=s, at=at, color=color))


def BADGE(text, x, y, s=1.0, at=None, color=None, fg=None):
    return _c(dict(t="badge", text=text, x=x, y=y, s=s, at=at, color=color, fg=fg))


def BIG(text, y=140, at=None, sub=None):
    return _c(dict(t="big", text=text, y=y, at=at, sub=sub))


def CARD(title, rows, x, y, w=700, at=None, at_lines=None, rot=None):
    return _c(dict(t="card", title=title, rows=rows, x=x, y=y, w=w, at=at, at_lines=at_lines, rot=rot))


def STAT(text, label, x, y, s=1.0, at=None, color=None, w=None):
    return _c(dict(t="stat", text=text, label=label, x=x, y=y, s=s, at=at, color=color, w=w))


def STAMP(text, x, y, s=1.0, at=None, color=None, rot=None):
    return _c(dict(t="stamp", text=text, x=x, y=y, s=s, at=at, color=color, rot=rot))


def TIMELINE(x, y, items, w=1500, at=None, at_items=None):
    """items: [[ngày, nhãn, màu(tuỳ chọn)], ...]; xuống dòng bằng '|'."""
    return _c(dict(t="timeline", x=x, y=y, items=items, w=w, at=at, at_items=at_items))


class Film:
    def __init__(self, title, badge, music, brief="", clock_w=250, tail=4.0):
        self.meta = dict(title=title, aspect="16:9", badge_label=badge, clock_w=clock_w,
                         voice={"engine": "vieneu", "preset": "Hải Đăng", "ref_audio": None}, voice_samples=[],
                         style="econ", music_prompt=music, tail=tail, no_clock=True)
        self.brief, self.scenes = brief, []

    def add(self, clock, narration, *items, bg="parchment"):
        self.scenes.append({"id": f"s{len(self.scenes) + 1:02d}", "clock": clock, "narration": narration,
                            "overlay": {"kind": "econ", "bg": bg, "items": list(items)}})

    def save(self, slug):
        d = ROOT / slug
        d.mkdir(exist_ok=True)
        self.scenes[-1]["overlay"]["final"] = True
        (d / "scenes.json").write_text(json.dumps({**self.meta, "scenes": self.scenes}, ensure_ascii=False, indent=1), encoding="utf-8")
        md = [f"# {self.meta['title']}", "", self.brief, ""]
        for s in self.scenes:
            md += [f"**{s['id']}** · {s['clock']}", "", s["narration"], ""]
        (d / "SCRIPT.md").write_text("\n".join(md), encoding="utf-8")
        print(f"ghi {d / 'scenes.json'}: {len(self.scenes)} cảnh")

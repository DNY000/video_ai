r"""Viết kịch bản doodle gọn bằng Python: from doodle_dsl import *  (xem tools\doodle_lib.py cho nhân vật/nền/đạo cụ).

    f = Film(title="...", badge="Góc tối · quán bar", music="...")
    f.add("Ngày 1", "Lời đọc…", "bar", A("girl", 480, "stand", "worried"), S(0, "Ví còn 40 nghìn!", at="ví còn"), ...)
    f.save("bar-goc-toi")      # ghi scenes.json (+ SCRIPT.md để đọc)
Các phần tử trong một cảnh phải liệt kê THEO THỨ TỰ xuất hiện trong lời đọc.
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def _clean(d):
    return {k: v for k, v in d.items() if v is not None}


def A(who, x, pose="stand", face="blank", s=None, hold=None, flip=False, anim=None, then=None, color=None):
    return _clean(dict(t="actor", who=who, x=x, pose=pose, face=face, s=s, hold=hold, flip=flip or None, anim=anim, then=then, color=color))


def S(by, text, at=None, think=False):
    return _clean(dict(t="say", by=by, text=text, at=at, think=think or None))


def P(kind, x, y, s=1.0, text=None, at=None):
    return _clean(dict(t="prop", kind=kind, x=x, y=y, s=s, text=text, at=at))


def FX(text, x, y, s=1.0, at=None, color=None):
    return _clean(dict(t="fx", text=text, x=x, y=y, s=s, at=at, color=color))


def BIG(text, y=400, at=None, bg=None):
    return _clean(dict(t="big", text=text, y=y, at=at, bg=bg))


def L(title, items, x, y, w=640, icon="dot", at=None, at_lines=None):
    return _clean(dict(t="list", title=title, items=items, x=x, y=y, w=w, icon=icon, at=at, at_lines=at_lines))


def C(title, lines, x, y, at=None, at_lines=None):
    return _clean(dict(t="chat", title=title, lines=lines, x=x, y=y, at=at, at_lines=at_lines))


def N(title, lines, x, y, w=560, rot=-3, at=None, at_lines=None):
    return _clean(dict(t="paper", title=title, lines=lines, x=x, y=y, w=w, rot=rot, at=at, at_lines=at_lines))


class Film:
    def __init__(self, title, badge, music, brief="", clock_w=270, tail=4.0):
        self.meta = dict(title=title, aspect="16:9", badge_label=badge, clock_w=clock_w,
                         voice={"engine": "vieneu", "preset": "Hải Đăng", "ref_audio": None}, voice_samples=[],
                         style="doodle", music_prompt=music, tail=tail)
        self.brief, self.scenes = brief, []

    def add(self, clock, narration, bg, *items):
        self.scenes.append({"id": f"s{len(self.scenes) + 1:02d}", "clock": clock, "narration": narration,
                            "overlay": {"kind": "doodle", "bg": bg, "items": list(items)}})

    def save(self, slug):
        d = ROOT / slug
        d.mkdir(exist_ok=True)
        self.scenes[-1]["overlay"]["final"] = True
        (d / "scenes.json").write_text(json.dumps({**self.meta, "scenes": self.scenes}, ensure_ascii=False, indent=1), encoding="utf-8")
        md = [f"# {self.meta['title']}", "", self.brief, ""]
        for s in self.scenes:
            md += [f"**{s['id']}** · {s['clock']} · nền `{s['overlay']['bg']}`", "", s["narration"], ""]
        (d / "SCRIPT.md").write_text("\n".join(md), encoding="utf-8")
        print(f"ghi {d / 'scenes.json'}: {len(self.scenes)} cảnh")

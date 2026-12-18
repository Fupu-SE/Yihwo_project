"""辩证法与逻辑学 · 150s · 1080x1920 / 30fps · 无音轨 + 大字幕."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

import manimgx as m
from timeline import TimedScene

sys.path.insert(0, r"C:\Users\24283\.dsh\profiles\desktop\node_modules\dsh-motion\styles\whiteboard")
import theme

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
theme.apply_config()

FONT = "Noto Sans CJK SC"
BOARD, INK, BLUE, ORANGE = theme.BOARD, theme.INK, theme.BLUE, theme.ORANGE
MUTED, GHOST = theme.MUTED, theme.GHOST

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
STICKERS = Path(r"D:\视频\林枫熠火（姐姐）视频制作\素材库\林枫·熠火表情包")


def T(text, size=40, color=INK, weight="NORMAL"):
    return m.Text(text, font=FONT, font_size=size, color=color, weight=weight)


def chapter(text):
    return T(text, 26, MUTED).to_corner(m.UL, buff=0.55)


def title(text):
    return T(text, 50, INK, "BOLD").move_to([0.05, 3.34, 0])


def caps(a, b=None, size=42, color_b=ORANGE):
    g = m.VGroup(T(a, size, INK).move_to([0.05, 0.55, 0]))
    if b:
        g.add(T(b, size, color_b).move_to([0.05, -0.09, 0]))
    return g


def stamp(text, size=42, pos=(0.05, 2.78)):
    p3 = [pos[0], pos[1], 0]
    label = T(text, size, ORANGE, "BOLD").move_to(p3)
    box = m.RoundedRectangle(width=label.width + 0.52, height=label.height + 0.52,
                            corner_radius=0.06, color=ORANGE, stroke_width=5).move_to(p3)
    g = m.VGroup(box, label)
    g.rotate(-4 * m.DEGREES)
    return g


def ruler(x0=-1.85, x1=1.95, y=1.95):
    line = m.Line([x0, y, 0], [x1, y, 0], color=INK, stroke_width=3)
    ticks = m.VGroup(*[
        m.Line([x, y, 0], [x, y - (0.26 if i % 5 == 0 else 0.13), 0], color=INK, stroke_width=2)
        for i, x in enumerate(np.linspace(x0, x1, 16))
    ])
    return m.VGroup(line, ticks)


def wave(y=1.95, x0=-1.9, x1=1.95, amp=0.38, freq=1.3, color=BLUE, sw=4):
    g = m.FunctionGraph(lambda x: amp * np.sin(freq * x) + 0.04, x_range=[x0, x1], color=color, stroke_width=sw)
    g.move_to([(x0 + x1) / 2, y + 0.02, 0])
    return g


def square_aa(w=1.55, h=1.1):
    box = m.RoundedRectangle(width=w, height=h, corner_radius=0.08, color=INK, stroke_width=4)
    label = T("A = A", 40, INK)
    label.move_to(box)
    return m.VGroup(box, label)


def balance(wide=1.45, y=1.95):
    beam = m.Line([-wide, y, 0], [wide, y, 0], color=INK, stroke_width=4)
    post = m.Line([0, y, 0], [0, y - 0.82, 0], color=INK, stroke_width=4)
    base = m.Line([-0.62, y - 0.82, 0], [0.62, y - 0.82, 0], color=INK, stroke_width=4)
    pans = m.VGroup()
    for sx in (-wide, wide):
        pans.add(m.Line([sx, y, 0], [sx, y - 0.36, 0], color=INK, stroke_width=3))
        arc = m.Arc(radius=0.42, start_angle=0, angle=-np.pi, color=INK, stroke_width=3)
        arc.move_to([sx, y - 0.36, 0])
        pans.add(arc)
    return m.VGroup(base, post, beam, pans)


def books(x=1.42, y=2.05):
    g = m.VGroup()
    for i, w in enumerate([0.78, 0.90, 0.72]):
        r = m.Rectangle(width=w, height=0.20, color=MUTED, stroke_width=3)
        r.move_to([x, y + 0.11 + i * 0.22, 0])
        g.add(r)
    return g


def scribble(x=1.45, y=1.35, r=0.42):
    pts = []
    for t in np.linspace(0, 6.4 * np.pi, 90):
        pts.append([x + r * np.cos(t) * (0.55 + 0.45 * np.sin(2.3 * t)),
                    y + r * 0.62 * np.sin(1.7 * t), 0])
    return m.VGroup(*[m.Line(pts[i], pts[i + 1], color=ORANGE, stroke_width=3) for i in range(len(pts) - 1)])


def cross(mob, size=0.34, color=ORANGE, sw=5):
    c = mob.get_center()
    a = m.Line([-size, size, 0], [size, -size, 0], color=color, stroke_width=sw).move_to(c)
    b = m.Line([-size, -size, 0], [size, size, 0], color=color, stroke_width=sw).move_to(c)
    return m.VGroup(a, b)


class Main(TimedScene):
    late_threshold = 0.35

    def at(self, t):
        d = float(t) - float(self.time)
        if d > 0.002:
            self.wait(d)

    def keep(self, *mobs, show=False):
        self.cur.extend(mobs)
        if show:
            self.add(*mobs)

    def clear(self, run_time=0.28):
        # 只淡出此刻还在台上的人：对已淡出的对象再跑一次 FadeOut 会把它重新点亮
        live = []
        for x in self.cur:
            if x in self.mobjects:
                live.append(x)
            else:
                for ch in getattr(x, "submobjects", None) or []:
                    if ch in self.mobjects:
                        live.append(ch)
        if live:
            self.play(*[m.FadeOut(x) for x in live], run_time=run_time)
            self.remove(*live)
        self.cur = []

    def mouth_open(self):
        if self.mouth != "open":
            self.add(self.img_open)
            self.mouth = "open"

    def mouth_close(self):
        if self.mouth != "close":
            self.remove(self.img_open)
            self.mouth = "close"

    def sticker(self, name, h=1.28, pos=(1.58, 2.05)):
        img = m.ImageMobject(str(STICKERS / name), scale_to_resolution=1080)
        img.scale(h / img.height)
        frame = m.RoundedRectangle(width=img.width + 0.2, height=img.height + 0.2,
                                   corner_radius=0.09, color=INK, stroke_width=3)
        frame.set_fill("#FFFFFF", 1.0)
        frame.move_to([pos[0], pos[1], 0])
        img.move_to(frame)
        return m.VGroup(frame, img)

    def construct(self):
        self.add(theme.backdrop())
        self.img_close = m.ImageMobject(str(ASSETS / "char-close.png"), scale_to_resolution=1080)
        self.img_close.move_to(m.ORIGIN)
        self.img_open = m.ImageMobject(str(ASSETS / "char-open.png"), scale_to_resolution=1080)
        self.img_open.move_to(m.ORIGIN)
        self.add(self.img_close)
        self.mouth = "close"
        self.cur = []

        # ===== S01 0-11 立靶 =====
        self.cue("s01")
        l1 = T("苏系辩证法？", 52, INK, "BOLD").move_to([0.05, 2.95, 0])
        l2 = T("西方逻辑学？", 52, INK, "BOLD").move_to([0.05, 2.22, 0])
        self.keep(l1, l2)
        self.play(m.Write(l1), run_time=0.55)
        self.play(m.Write(l2), run_time=0.45)
        self.at(2.4)
        cap = caps("这真是令人哭笑不得的", "反智言论。")
        self.keep(cap)
        self.play(m.FadeIn(cap), run_time=0.4)
        self.at(4.2)
        self.mouth_open()
        self.at(9.6)
        self.mouth_close()
        self.at(11)

        # ===== S02 11-19 划掉靶子 =====
        self.cue("s02")
        x1 = cross(l1, size=0.30)
        x2 = cross(l2, size=0.30)
        self.keep(x1, x2)
        self.play(m.Create(x1), m.Create(x2), run_time=0.45)
        self.at(12.8)
        self.play(m.FadeOut(l1), m.FadeOut(l2), m.FadeOut(x1), m.FadeOut(x2), m.FadeOut(cap), run_time=0.45)
        cap2 = caps("先放下无意义的争辩，", "看我们要研究什么。")
        self.play(m.FadeIn(cap2), run_time=0.35)
        cap = cap2
        self.keep(cap2)
        self.at(14.4)
        ring = m.Circle(radius=0.46, color=INK, stroke_width=3).move_to([0.05, 2.00, 0])
        dot = m.Dot([0.05, 2.00, 0], radius=0.07, color=ORANGE)
        tag = T("同一个对象", 26, MUTED).move_to([0.05, 1.32, 0])
        self.keep(ring, dot, tag)
        self.play(m.Create(ring), m.FadeIn(dot), run_time=0.5)
        self.play(m.FadeIn(tag), run_time=0.3)
        self.mouth_open()
        self.at(19)

        # ===== S03 19-33 三律 =====
        self.cue("s03")
        self.mouth_close()
        self.clear()
        self.keep(title("思维的规律"), show=True)
        rows = []
        data = [("同一律", "A 就是 A"), ("矛盾律", "不能同时是 A 与非 A"), ("排中律", "要么 A，要么非 A")]
        for i, (k, v) in enumerate(data):
            y = 2.22 - i * 0.46
            r = m.VGroup(T(k, 30, MUTED), T(v, 34, INK)).arrange(m.RIGHT, buff=0.28).move_to([0.05, y, 0])
            rows.append(r)
        self.keep(*rows)
        self.at(21.4)
        capf = caps("很多人以为它是", "西方独有的高级智慧。")
        self.play(m.FadeIn(capf), run_time=0.35)
        cap = capf
        self.keep(capf)
        for i, r in enumerate(rows):
            self.at(22.6 + i * 2.3)
            self.play(m.FadeIn(r), run_time=0.45)
        self.at(29.2)
        capg = caps("逻辑学研究思维的规律。")
        self.play(m.FadeOut(cap), run_time=0.16)
        self.play(m.FadeIn(capg), run_time=0.22)
        cap = capg
        self.keep(capg)
        self.at(31.2)
        self.mouth_open()
        self.at(33)

        # ===== S04 33-45 尺子 =====
        self.cue("s04")
        self.mouth_close()
        self.clear()
        self.keep(title("思维的底线"), show=True)
        ru = ruler(y=1.78)
        self.keep(ru)
        self.at(34.2)
        self.play(m.Create(ru), run_time=1.0)
        self.at(35.6)
        note = T("概念明确 · 判断准确 · 推理严密", 28, MUTED).move_to([0.05, 2.42, 0])
        self.keep(note)
        self.play(m.FadeIn(note), run_time=0.4)
        caps1 = caps("同一律、矛盾律、排中律", "要求概念明确、推理严密。")
        self.at(36.4)
        self.play(m.FadeIn(caps1), run_time=0.35)
        cap = caps1
        self.keep(caps1)
        self.at(45)

        # ===== S05 45-57 A=A =====
        self.cue("s05")
        self.clear()
        self.keep(title("形式逻辑的边界"), show=True)
        sq = square_aa()
        sq.move_to([0.05, 2.05, 0])
        self.keep(sq)
        self.play(m.Create(sq), run_time=0.8)
        caps2 = caps("可它是静态的、抽象的。", "框架之内，它是完美的。")
        self.at(46.8)
        self.play(m.FadeIn(caps2), run_time=0.35)
        cap = caps2
        self.keep(caps2)
        self.at(50.0)
        still = T("静态 · 抽象", 28, MUTED).move_to([0.05, 1.26, 0])
        self.keep(still)
        self.play(m.FadeIn(still), run_time=0.4)
        self.at(57)

        # ===== S06 57-70 底线 =====
        self.cue("s06")
        self.clear()
        self.keep(title("底线"), show=True)
        ru = ruler(y=1.78)
        wv = wave(y=1.78)
        self.keep(ru, wv)
        self.at(58.0)
        self.play(m.Create(ru), run_time=0.7)
        self.play(m.Create(wv), run_time=1.1)
        caps3 = caps("但世界在动。")
        self.at(59.4)
        self.play(m.FadeIn(caps3), run_time=0.3)
        self.keep(caps3)
        self.at(63.0)
        caps4 = caps("底线，", "不能丈量世界。", size=50)
        self.play(m.FadeOut(caps3), run_time=0.18)
        self.play(m.FadeIn(caps4), run_time=0.24)
        cap = caps4
        self.keep(caps4)
        self.mouth_open()
        self.at(67.4)
        self.mouth_close()
        self.at(70)

        # ===== S07 70-84 更高维度 =====
        self.cue("s07")
        self.clear()
        self.keep(title("更高维度的逻辑"), show=True)
        rise = m.FunctionGraph(lambda x: 0.24 * x + 0.30 * np.sin(1.5 * x), x_range=[-1.85, 1.95],
                               color=BLUE, stroke_width=4)
        rise.move_to([0.05, 1.52, 0])
        self.keep(rise)
        self.at(71.6)
        self.play(m.Create(rise), run_time=1.2)
        words = m.VGroup(*[T(w, 30, ORANGE if w == "发展" else INK) for w in ["运动", "变化", "发展"]])
        words.arrange(m.RIGHT, buff=0.42).move_to([0.05, 2.34, 0])
        self.keep(words)
        for i, w in enumerate(words):
            self.at(73.6 + i * 1.5)
            self.play(m.FadeIn(w), run_time=0.35)
        caps5 = caps("辩证法不是反逻辑，", "它是更高维度的逻辑。")
        self.at(76.6)
        self.play(m.FadeIn(caps5), run_time=0.35)
        cap = caps5
        self.keep(caps5)
        self.mouth_open()
        self.at(84)

        # ===== S08 84-96 两种看 =====
        self.cue("s08")
        self.mouth_close()
        self.clear()
        self.keep(title("两种「看」"), show=True)
        up_line = m.Line([-1.72, 2.46, 0], [0.88, 2.46, 0], color=INK, stroke_width=3)
        up_box = m.Rectangle(width=0.56, height=0.56, color=INK, stroke_width=3).move_to([1.34, 2.46, 0])
        low_wave = wave(y=1.56, amp=0.30)
        self.keep(up_line, up_box, low_wave)
        self.at(85.2)
        self.play(m.Create(up_line), m.Create(up_box), run_time=0.8)
        self.at(87.0)
        self.play(m.Create(low_wave), run_time=1.1)
        caps6 = caps("形式逻辑研究静态的事物，", "辩证法研究运动和发展。")
        self.at(89.2)
        self.play(m.FadeIn(caps6), run_time=0.35)
        cap = caps6
        self.keep(caps6)
        self.at(96)

        # ===== S09 96-108 形而上学 =====
        self.cue("s09")
        self.clear()
        self.keep(title("形而上学"), show=True)
        low_wave = wave(y=1.58, amp=0.32)
        broken = m.VGroup(
            m.Line([-1.80, 2.48, 0], [-0.62, 2.48, 0], color=INK, stroke_width=3),
            m.Line([-0.18, 2.62, 0], [1.02, 2.30, 0], color=INK, stroke_width=3),
            m.Line([-0.18, 2.34, 0], [1.00, 2.66, 0], color=INK, stroke_width=3),
        )
        self.keep(low_wave, broken)
        self.at(97.4)
        self.play(m.Create(low_wave), run_time=1.0)
        self.at(99.4)
        self.play(m.Create(broken), run_time=0.8)
        caps7 = caps("用静止的 A=A", "解释对立统一的社会，")
        self.at(101.0)
        self.play(m.FadeIn(caps7), run_time=0.35)
        cap = caps7
        self.keep(caps7)
        self.mouth_open()
        self.at(108)

        # ===== S10 108-120 两条岔路 =====
        self.cue("s10")
        self.mouth_close()
        self.clear()
        self.keep(title("两条岔路"), show=True)
        p1 = m.Line([-1.85, 2.22, 0], [0.46, 2.22, 0], color=INK, stroke_width=3)
        p2 = m.Line([-1.85, 1.34, 0], [0.46, 1.34, 0], color=INK, stroke_width=3)
        bk = books(x=1.02, y=2.20)
        sk = scribble(x=1.00, y=1.34, r=0.28)
        t1 = T("故纸堆", 26, MUTED).move_to([-1.44, 1.86, 0])
        t2 = T("诡辩", 26, ORANGE).move_to([-1.44, 0.98, 0])
        self.keep(p1, p2, bk, sk, t1, t2)
        self.at(109.4)
        self.play(m.Create(p1), m.Create(p2), run_time=0.7)
        self.at(110.6)
        self.play(m.FadeIn(bk), m.FadeIn(t1), run_time=0.5)
        self.play(m.Create(sk), m.FadeIn(t2), run_time=0.8)
        caps8 = caps("没有辩证法的逻辑学，", "会沦为故纸堆；")
        self.at(113.0)
        self.play(m.FadeIn(caps8), run_time=0.35)
        cap = caps8
        self.keep(caps8)
        self.at(116.6)
        caps8b = caps("离开逻辑框架的辩证法，", "才是真正的诡辩。")
        self.play(m.FadeOut(caps8), run_time=0.16)
        self.play(m.FadeIn(caps8b), run_time=0.22)
        cap = caps8b
        self.keep(caps8b)
        self.at(120)

        # ===== S11 120-134 庸俗辩证法 =====
        self.cue("s11")
        self.clear()
        self.keep(title("我们真正反对的"), show=True)
        st = stamp("凡事都有两面性", size=36, pos=(0.05, 2.26))
        self.keep(st)
        self.at(121.6)
        self.play(m.FadeIn(st, scale=1.14), run_time=0.22)
        bal = balance(wide=1.10, y=1.78)
        self.keep(bal)
        self.at(123.4)
        self.play(m.Create(bal), run_time=0.9)
        caps9 = caps("我们真正要批判的，", "不是逻辑学。")
        self.at(125.6)
        self.play(m.FadeIn(caps9), run_time=0.35)
        cap = caps9
        self.keep(caps9)
        self.mouth_open()
        self.at(129.4)
        caps9b = caps("是打着「辩证法」旗号的", "庸俗辩证法。")
        self.play(m.FadeOut(caps9), run_time=0.16)
        self.play(m.FadeIn(caps9b), run_time=0.22)
        cap = caps9b
        self.keep(caps9b)
        self.at(134)

        # ===== S12 134-150 主要矛盾 + 收势 =====
        self.cue("s12")
        self.clear()
        items = []
        for i, txt in enumerate(["抓住主要矛盾", "具体问题具体分析", "实事求是"]):
            y = 2.46 - i * 0.62
            tick = m.Line([-1.05, y - 0.15, 0], [-0.85, y - 0.32, 0], color=ORANGE, stroke_width=5)
            tick2 = m.Line([-0.85, y - 0.32, 0], [-0.52, y + 0.14, 0], color=ORANGE, stroke_width=5)
            body = T(txt, 40, INK).next_to([-0.20, y, 0], m.RIGHT, buff=0.0)
            g = m.VGroup(m.VGroup(tick, tick2), body)
            items.append(g)
        self.keep(*items)
        for i, g in enumerate(items):
            self.at(135.4 + i * 2.6)
            self.play(m.Create(g), run_time=0.55)
        caps10 = caps("真正的辩证法，", "是抓住主要矛盾。")
        self.at(136.2)
        self.play(m.FadeIn(caps10), run_time=0.35)
        cap = caps10
        self.keep(caps10)
        self.at(141.8)
        caps10b = caps("具体问题具体分析，", "实事求是。")
        self.play(m.FadeOut(caps10), run_time=0.16)
        self.play(m.FadeIn(caps10b), run_time=0.22)
        cap = caps10b
        self.keep(caps10b)
        self.at(145.0)
        self.clear(0.4)
        q1 = T("苏系辩证法？", 40, MUTED).move_to([-0.30, 2.55, 0])
        q2 = T("西方逻辑学？", 40, MUTED).move_to([-0.30, 1.82, 0])
        qx = m.VGroup(cross(q1, size=0.34), cross(q2, size=0.34))
        self.keep(q1, q2, qx)
        self.play(m.FadeIn(q1), m.FadeIn(q2), run_time=0.45)
        self.play(m.Create(qx), run_time=0.4)
        self.mouth_open()
        self.at(150)
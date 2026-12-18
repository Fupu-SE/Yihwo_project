
"""辩证法与逻辑学 · 150s · 1080x1920 / 30fps · 满版色块 + 动力字（画幅 8 x 14.22）."""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

import manimgx as m
from timeline import TimedScene

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#17130F"

FONT = "Noto Sans CJK SC"
INK = "#17130F"
CREAM = "#F6F0E4"
RED = "#E0303B"
YELLOW = "#FFC93C"
NAVY = "#132A45"
TEAL = "#1E9C8A"
PINK = "#FF5D73"

FW, FH = 8.0, 14.2222
ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


def T(s, size=40, color=CREAM, weight="NORMAL", **kw):
    return m.Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def field(color):
    r = m.Rectangle(width=FW + 0.5, height=FH + 0.5, color=color, stroke_width=0)
    r.set_fill(color, 1.0)
    return r


def tick(pos, color=RED, s=0.34):
    a = m.Line([pos[0] - s, pos[1] - 0.16, 0], [pos[0] - 0.03, pos[1] - 0.34, 0], color=color, stroke_width=9)
    b = m.Line([pos[0] - 0.03, pos[1] - 0.34, 0], [pos[0] + s, pos[1] + 0.26, 0], color=color, stroke_width=9)
    return m.VGroup(a, b)


def mark_x(pos, color=RED, s=0.34):
    a = m.Line([pos[0] - s, pos[1] + s, 0], [pos[0] + s, pos[1] - s, 0], color=color, stroke_width=9)
    b = m.Line([pos[0] - s, pos[1] - s, 0], [pos[0] + s, pos[1] + s, 0], color=color, stroke_width=9)
    return m.VGroup(a, b)


class Main(TimedScene):
    late_threshold = 0.35

    def at(self, t):
        d = float(t) - float(self.time)
        if d > 0.002:
            self.wait(d)

    # ---------- 舞台 ----------
    def shot(self, color, wipe=0.34, with_sister=False):
        old_field = getattr(self, "field", None)
        content = [x for x in self.live if x is not old_field and x in self.mobjects]
        for extra in (self.img_close, self.img_open):
            if extra in self.mobjects:
                self.remove(extra)
        self.mouth_now = "close"
        if content:
            self.play(*[m.FadeOut(x) for x in content], run_time=0.16)
            self.remove(*content)
        f = field(color).shift(m.DOWN * (FH + 0.6))
        self.add(f)
        self.play(f.animate.shift(m.UP * (FH + 0.6)), run_time=wipe, rate_func=m.smooth)
        if old_field is not None and old_field in self.mobjects:
            self.remove(old_field)
        self.field = f
        self.live = [f]
        if with_sister:
            self.add(self.img_close)
            self.live.append(self.img_close)

    def put(self, *mobs):
        self.add(*mobs)
        self.live.extend(mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def drop(self, *mobs):
        alive = [x for x in mobs if x in self.mobjects]
        if alive:
            self.remove(*alive)
        for x in alive:
            if x in self.live:
                self.live.remove(x)

    def rise(self, mob, lag=0.07, dy=0.5, run_time=0.8):
        # 整块淡入上浮：中文不要用 Write（字形会同时画描边与填充，动画中途出现重叠残影）
        self.add(mob)
        self.play(m.FadeIn(mob, shift=m.UP * 0.35), run_time=run_time)
        return mob

    def punch(self, mob, k=1.4, run_time=0.24):
        mob.scale(k).set_opacity(0.0)
        self.add(mob)
        self.play(mob.animate.scale(1 / k).set_opacity(1.0), run_time=run_time)
        return mob

    def mouth(self, state):
        if self.img_close not in self.mobjects:
            return
        if state == "open" and self.mouth_now != "open":
            self.add(self.img_open)
            self.mouth_now = "open"
        elif state == "close" and self.mouth_now != "close":
            self.remove(self.img_open)
            self.mouth_now = "close"

    def sister(self):
        if self.img_close not in self.mobjects:
            self.add(self.img_close)

    def construct(self):
        self.live = []
        self.mouth_now = "close"
        self.img_close = m.ImageMobject(str(ASSETS / "char-close.png"), scale_to_resolution=1080)
        self.img_close.move_to(m.ORIGIN)
        self.img_open = m.ImageMobject(str(ASSETS / "char-open.png"), scale_to_resolution=1080)
        self.img_open.move_to(m.ORIGIN)
        self.add(self.img_close)
        self.live.append(self.img_close)

        # ================= S01 0-11 =================
        self.cue("s01")
        self.shot(INK, wipe=0.01)
        h1 = self.put(T("苏系辩证法？", 64, CREAM, "BOLD").move_to([0.0, 4.62, 0]))
        self.rise(h1, run_time=0.7)
        h2 = self.put(T("西方逻辑学？", 64, CREAM, "BOLD").move_to([0.0, 3.72, 0]))
        self.at(1.6)
        self.rise(h2, run_time=0.8)
        bar = m.Rectangle(width=7.0, height=0.14, color=RED, stroke_width=0)
        bar.set_fill(RED, 1.0).move_to([0.0, 2.95, 0])
        self.at(3.0)
        self.put(bar)
        self.play(m.GrowFromCenter(bar), run_time=0.35)
        sub = self.put(T("这真是令人哭笑不得的反智言论。", 36, CREAM).move_to([0.0, -0.28, 0]))
        self.at(4.2)
        self.play(m.FadeIn(sub, shift=m.UP * 0.35), run_time=0.45)
        self.at(6.4)
        self.mouth("open")
        self.at(10.2)
        self.mouth("close")
        self.at(11)

        # ================= S02 11-19 =================
        self.cue("s02")
        self.shot(RED)
        a1 = self.put(T("先放下争辩", 62, CREAM, "BOLD").move_to([0.0, 4.75, 0]))
        self.rise(a1, run_time=0.6)
        a2 = self.put(T("同一个对象", 96, INK, "BOLD").move_to([0.0, 2.55, 0]))
        self.at(13.2)
        self.punch(a2, k=1.35)
        a3 = self.put(T("看我们到底在研究什么。", 36, CREAM).move_to([0.0, -0.20, 0]))
        self.at(14.8)
        self.play(m.FadeIn(a3, shift=m.UP * 0.3), run_time=0.4)
        self.at(19)

        # ================= S03 19-33 =================
        self.cue("s03")
        self.shot(YELLOW)
        b0 = self.put(T("思维的规律", 60, INK, "BOLD").move_to([0.0, 4.95, 0]))
        self.rise(b0, run_time=0.55)
        rows = [
            ("同一律", "A 就是 A"),
            ("矛盾律", "不能同时是 A 与非 A"),
            ("排中律", "要么 A，要么非 A"),
        ]
        for i, (k, v) in enumerate(rows):
            yy = 3.55 - i * 0.95
            g = m.VGroup(T(k, 40, INK, "BOLD"), T(v, 36, INK)).arrange(m.RIGHT, buff=0.28).move_to([0.0, yy, 0])
            g.shift(m.LEFT * 0.9).set_opacity(0.0)
            self.at(21.4 + i * 2.1)
            self.put(g)
            self.play(g.animate.shift(m.RIGHT * 0.9).set_opacity(1.0), run_time=0.42)
        c1 = self.put(T("很多人以为它是西方独有的高级智慧。", 34, INK).move_to([0.0, -0.35, 0]))
        self.at(23.4)
        self.play(m.FadeIn(c1, shift=m.UP * 0.3), run_time=0.35)
        self.at(29.2)
        self.drop(c1)
        c2 = self.put(T("逻辑学研究思维的规律。", 40, INK, "BOLD").move_to([0.0, -0.35, 0]))
        self.play(m.FadeIn(c2, shift=m.UP * 0.3), run_time=0.35)
        self.at(31.4)
        self.mouth("open")
        self.at(33)

        # ================= S04 33-45 人物 =================
        self.cue("s04")
        self.mouth("close")
        self.shot(CREAM, with_sister=True)
        d0 = self.put(T("理性思维的底线", 56, INK, "BOLD").move_to([0.0, 4.85, 0]))
        self.rise(d0, run_time=0.5)
        line = m.Line([-3.25, 3.35, 0], [3.25, 3.35, 0], color=INK, stroke_width=4)
        ticks = m.VGroup(*[
            m.Line([x, 3.35, 0], [x, 3.35 - (0.34 if i % 5 == 0 else 0.17), 0],
                   color=RED if i % 5 == 0 else INK, stroke_width=3)
            for i, x in enumerate(np.linspace(-3.25, 3.25, 16))
        ])
        self.at(34.4)
        self.put(line, ticks)
        self.play(m.Create(line), m.Create(ticks), run_time=0.8)
        e1 = self.put(T("同一律、矛盾律、排中律", 40, INK).move_to([0.0, 0.85, 0]))
        e2 = self.put(T("要求概念明确、推理严密。", 40, RED, "BOLD").move_to([0.0, 0.02, 0]))
        self.at(37.0)
        self.play(m.FadeIn(e1, shift=m.UP * 0.25), run_time=0.35)
        self.play(m.FadeIn(e2, shift=m.UP * 0.25), run_time=0.35)
        self.at(45)

        # ================= S05 45-57 =================
        self.cue("s05")
        self.shot(NAVY)
        fr = m.Rectangle(width=6.6, height=3.0, color=RED, stroke_width=4).move_to([0.0, 2.55, 0])
        self.at(45.4)
        self.put(fr)
        self.play(m.Create(fr), run_time=0.5)
        eq = T("A = A", 130, CREAM, "BOLD", fill_opacity=0.0, stroke_width=3).move_to([0.0, 2.55, 0])
        self.at(46.2)
        self.put(eq)
        self.play(eq.animate.set_fill(CREAM, 1.0), run_time=0.65)
        f1 = self.put(T("可它是静态的、抽象的。", 40, YELLOW).move_to([0.0, 0.10, 0]))
        self.at(48.4)
        self.play(m.FadeIn(f1, shift=m.UP * 0.25), run_time=0.35)
        f2 = self.put(T("框架之内，它是完美的。", 40, CREAM).move_to([0.0, -0.72, 0]))
        self.at(51.0)
        self.play(m.FadeIn(f2, shift=m.UP * 0.25), run_time=0.35)
        self.at(57)

        # ================= S06 57-70 金句 =================
        self.cue("s06")
        self.shot(YELLOW)
        g1 = self.put(T("底线", 180, INK, "BOLD").move_to([0.0, 3.70, 0]))
        self.at(57.6)
        self.punch(g1, k=1.5, run_time=0.26)
        cut = m.Rectangle(width=7.4, height=0.18, color=RED, stroke_width=0)
        cut.set_fill(RED, 1.0).move_to([0.0, 2.18, 0])
        self.at(58.8)
        self.put(cut)
        self.play(m.GrowFromCenter(cut), run_time=0.25)
        g2 = self.put(T("不能丈量世界", 64, INK, "BOLD").move_to([0.0, 1.35, 0]))
        self.at(59.6)
        self.play(m.FadeIn(g2, shift=m.UP * 0.45), run_time=0.45)
        g3 = self.put(T("但世界在动。", 36, RED, "BOLD").move_to([0.0, -0.45, 0]))
        self.at(61.4)
        self.play(m.FadeIn(g3), run_time=0.3)
        self.at(64.2)
        self.mouth("open")
        self.at(67.6)
        self.mouth("close")
        self.at(70)

        # ================= S07 70-84 =================
        self.cue("s07")
        self.shot(TEAL)
        h0 = self.put(T("更高维度的逻辑", 56, CREAM, "BOLD").move_to([0.0, 4.95, 0]))
        self.rise(h0, run_time=0.55)
        for i, (w, col) in enumerate([("运动", CREAM), ("变化", CREAM), ("发展", INK)]):
            g = T(w, 76, col, "BOLD").move_to([-2.35 + i * 2.35, 2.55, 0])
            self.at(72.4 + i * 1.15)
            self.put(g)
            self.punch(g, k=1.4, run_time=0.22)
        i1 = self.put(T("辩证法不是反逻辑，", 40, CREAM).move_to([0.0, 0.25, 0]))
        self.at(76.6)
        self.play(m.FadeIn(i1, shift=m.UP * 0.25), run_time=0.35)
        i2 = self.put(T("它是更高维度的逻辑。", 40, INK, "BOLD").move_to([0.0, -0.58, 0]))
        self.at(77.8)
        self.play(m.FadeIn(i2, shift=m.UP * 0.25), run_time=0.35)
        self.at(84)

        # ================= S08 84-96 对半 =================
        self.cue("s08")
        old = list(self.live)
        top = m.Rectangle(width=FW + 0.5, height=FH / 2 + 0.2, color=NAVY, stroke_width=0)
        top.set_fill(NAVY, 1.0).move_to([0.0, FH / 4 + 0.12, 0])
        bot = m.Rectangle(width=FW + 0.5, height=FH / 2 + 0.2, color=CREAM, stroke_width=0)
        bot.set_fill(CREAM, 1.0).move_to([0.0, -FH / 4 - 0.12, 0])
        self.add(top, bot)
        self.remove(*old)
        self.field = top
        self.live = [top, bot]
        j1 = T("静态的事物", 54, CREAM, "BOLD").move_to([0.0, 5.95, 0])
        l1 = m.Line([-3.0, 4.95, 0], [1.55, 4.95, 0], color=CREAM, stroke_width=4)
        box = m.Rectangle(width=0.7, height=0.7, color=CREAM, stroke_width=4).move_to([2.45, 4.95, 0])
        self.at(85.0)
        self.put(j1)
        self.play(m.FadeIn(j1), m.Create(l1), m.Create(box), run_time=0.7)
        self.put(l1, box)
        wv = m.FunctionGraph(lambda x: 0.55 * np.sin(0.9 * x) + 0.03, x_range=[-3.2, 3.2], color=TEAL, stroke_width=6)
        wv.move_to([0.0, -1.75, 0])
        self.at(87.2)
        self.put(wv)
        self.play(m.Create(wv), run_time=0.9)
        j2 = T("运动 · 变化 · 发展", 54, INK, "BOLD").move_to([0.0, -3.30, 0])
        self.at(88.8)
        self.put(j2)
        self.play(m.FadeIn(j2, shift=m.UP * 0.3), run_time=0.45)
        k1 = T("形式逻辑研究静态的事物，", 34, INK).move_to([0.0, -5.05, 0])
        k2 = T("辩证法研究运动和发展。", 34, INK, "BOLD").move_to([0.0, -5.90, 0])
        self.at(90.4)
        self.put(k1, k2)
        self.play(m.FadeIn(k1), m.FadeIn(k2), run_time=0.35)
        self.at(96)

        # ================= S09 96-108 =================
        self.cue("s09")
        self.shot(PINK)
        m0 = T("形而上学", 110, INK, "BOLD").move_to([0.0, 3.85, 0])
        self.at(96.6)
        self.put(m0)
        self.punch(m0, k=1.4, run_time=0.24)
        br = m.VGroup(
            m.Line([-3.4, 1.95, 0], [-0.5, 1.95, 0], color=INK, stroke_width=8),
            m.Line([0.5, 2.30, 0], [3.4, 1.55, 0], color=INK, stroke_width=8),
        )
        self.at(98.6)
        self.put(br)
        self.play(m.Create(br), run_time=0.5)
        n1 = T("用静止的 A=A", 40, INK).move_to([0.0, 0.10, 0])
        n2 = T("解释对立统一的社会。", 40, INK, "BOLD").move_to([0.0, -0.75, 0])
        self.at(100.4)
        self.put(n1, n2)
        self.play(m.FadeIn(n1, shift=m.UP * 0.25), run_time=0.3)
        self.play(m.FadeIn(n2, shift=m.UP * 0.25), run_time=0.3)
        self.at(108)

        # ================= S10 108-120 人物 =================
        self.cue("s10")
        self.shot(CREAM)
        self.sister()
        o0 = T("两条岔路", 56, INK, "BOLD").move_to([0.0, 4.95, 0])
        self.rise(o0)
        self.put(o0)
        p1 = m.Line([-3.6, 3.15, 0], [1.05, 3.15, 0], color=INK, stroke_width=4)
        p2 = m.Line([-3.6, 1.95, 0], [1.05, 1.95, 0], color=INK, stroke_width=4)
        self.at(109.6)
        self.put(p1, p2)
        self.play(m.Create(p1), m.Create(p2), run_time=0.6)
        bk = m.VGroup(*[
            m.Rectangle(width=w, height=0.22, color=INK, stroke_width=3).move_to([2.05, 3.15 + 0.13 + i * 0.26, 0])
            for i, w in enumerate([0.95, 1.15, 0.85])
        ])
        sk = m.VGroup(*[
            m.Line([2.05 + 0.52 * np.cos(t) * (0.55 + 0.45 * np.sin(2.3 * t)), 1.95 + 0.48 * np.sin(1.7 * t), 0],
                   [2.05 + 0.52 * np.cos(t + 0.06) * (0.55 + 0.45 * np.sin(2.3 * (t + 0.06))),
                    1.95 + 0.48 * np.sin(1.7 * (t + 0.06)), 0], color=RED, stroke_width=4)
            for t in np.linspace(0, 6.2 * np.pi, 90)
        ])
        t1 = T("故纸堆", 32, INK).move_to([-2.85, 2.72, 0])
        t2 = T("诡辩", 32, RED, "BOLD").move_to([-2.85, 1.52, 0])
        self.at(111.2)
        self.put(bk, t1)
        self.play(m.FadeIn(bk), m.FadeIn(t1), run_time=0.45)
        self.put(sk, t2)
        self.play(m.Create(sk), m.FadeIn(t2), run_time=0.7)
        q1 = T("没有辩证法的逻辑学，会沦为故纸堆；", 34, INK).move_to([0.0, 0.75, 0])
        q2 = T("离开逻辑框架的辩证法，才是诡辩。", 34, RED).move_to([0.0, -0.20, 0])
        self.at(114.0)
        self.put(q1, q2)
        self.play(m.FadeIn(q1, shift=m.UP * 0.2), run_time=0.3)
        self.play(m.FadeIn(q2, shift=m.UP * 0.2), run_time=0.3)
        self.at(120)

        # ================= S11 120-134 =================
        self.cue("s11")
        self.shot(YELLOW)
        lab = T("凡事都有两面性", 56, CREAM, "BOLD")
        band = m.Rectangle(width=lab.width + 1.0, height=lab.height + 0.9, color=RED, stroke_width=0)
        band.set_fill(RED, 1.0)
        lab.rotate(-6 * m.DEGREES)
        band.rotate(-6 * m.DEGREES)
        lab.move_to(band)
        grp = m.VGroup(band, lab).move_to([0.0, 6.6, 0])
        self.at(120.8)
        self.put(grp)
        self.play(grp.animate.move_to([0.0, 3.95, 0]), run_time=0.3)
        r0 = T("各打五十大板", 84, INK, "BOLD").move_to([0.0, 1.75, 0])
        self.at(123.4)
        self.put(r0)
        self.punch(r0, k=1.35, run_time=0.22)
        s11 = T("我们真正要批判的，不是逻辑学。", 34, INK).move_to([0.0, -0.40, 0])
        self.at(126.0)
        self.put(s11)
        self.play(m.FadeIn(s11, shift=m.UP * 0.2), run_time=0.3)
        self.at(129.4)
        self.drop(s11)
        s11b = T("是打着「辩证法」旗号的庸俗辩证法。", 34, INK).move_to([0.0, -0.40, 0])
        self.put(s11b)
        self.play(m.FadeIn(s11b, shift=m.UP * 0.2), run_time=0.3)
        self.at(134)

        # ================= S12 134-150 人物 =================
        self.cue("s12")
        self.shot(CREAM)
        self.sister()
        u0 = T("真正的辩证法", 56, INK, "BOLD").move_to([0.0, 4.95, 0])
        self.rise(u0)
        self.put(u0)
        items = ["抓住主要矛盾", "具体问题具体分析", "实事求是"]
        gs = []
        for i, txt in enumerate(items):
            yy = 3.75 - i * 0.95
            g = m.VGroup(tick([-2.45, yy - 0.18], RED, 0.28), T(txt, 44, INK, "BOLD").move_to([0.55, yy, 0]))
            gs.append(g)
        for i, g in enumerate(gs):
            self.at(136.0 + i * 2.1)
            self.put(g)
            self.play(m.Create(g), run_time=0.45)
        self.at(145.4)
        for g in gs:
            self.drop(g)
        self.drop(u0)
        q1 = T("苏系辩证法？", 52, INK, "BOLD").move_to([0.0, 3.60, 0])
        q2 = T("西方逻辑学？", 52, INK, "BOLD").move_to([0.0, 2.45, 0])
        self.put(q1, q2)
        self.play(m.FadeIn(q1, shift=m.UP * 0.35), run_time=0.4)
        self.play(m.FadeIn(q2, shift=m.UP * 0.35), run_time=0.4)
        for q in (q1, q2):
            c = q.get_center()
            self.play(m.Create(mark_x([c[0] - q.width / 2 - 0.62, c[1]], RED, 0.28)), run_time=0.16)
        self.mouth("open")
        self.at(150)
"""祛魅老大哥 · 120s · 1080x1920(渲540x960) · 30fps · 静音

上屏字全部预制为透明 PNG（assets/text），逐帧只画位图。
"""
from __future__ import annotations

import random
from pathlib import Path

import manimgx as m

from timeline import TimedScene

FONT = "Noto Sans CJK SC"
INK = m.ManimColor("#0E0C0A")
BONE = m.ManimColor("#E8E0CC")
RED = m.ManimColor("#C42B22")
STEEL = m.ManimColor("#6F6A60")

m.config.pixel_width = 540
m.config.pixel_height = 960
m.config.frame_rate = 30
m.config.background_color = INK

W = float(m.config.frame_width)
H = float(m.config.frame_height)
ASSETS = Path(__file__).with_name("assets")
TEXT = ASSETS / "text"
POSTER = str(ASSETS / "bigbrother.png")


def bg(color):
    return m.Rectangle(width=W + 0.4, height=H + 0.4, fill_color=color,
                       fill_opacity=1, stroke_width=0)


def T(name):
    return m.ImageMobject(str(TEXT / f"{name}.png"))


class Main(TimedScene):
    def until(self, t: float) -> None:
        d = t - float(self.time)
        if d > 1e-3:
            self.wait(d)

    def slam(self, mob, rt: float = 0.12) -> None:
        mob.scale(1.08)
        self.add(mob)
        self.play(mob.animate.scale(1 / 1.08), run_time=rt)

    def construct(self) -> None:
        random.seed(7)
        # 1 ------------------------------------------------------- 0-9
        self.cue("poster")
        poster = m.ImageMobject(POSTER).scale_to_fit_width(W + 0.06)
        poster.move_to([0.0, -1.72, 0])
        slab = m.Rectangle(width=W + 0.4, height=3.5, fill_color=BONE,
                           fill_opacity=1, stroke_width=0).to_edge(m.UP, buff=0)
        rule = m.Rectangle(width=W + 0.4, height=0.12, fill_color=RED,
                           fill_opacity=1, stroke_width=0).to_edge(m.UP, buff=3.5)
        self.add(poster, slab, rule)
        self.add(T("big").move_to([0.0, 5.95, 0]))
        self.add(T("sub").move_to([0.0, 4.32, 0]))
        self.play(poster.animate.scale(1.05), run_time=8.0, rate_func=m.linear)
        self.until(9.0)

        # 2 ------------------------------------------------------- 9-18
        self.cue("questions")
        self.remove(*self.mobjects)
        self.add(bg(INK))
        self.add(m.Rectangle(width=0.12, height=11.0, fill_color=RED,
                             fill_opacity=1, stroke_width=0).move_to([-3.62, 0, 0]))
        for t, name, y in [(9.35, "q1", 4.6), (11.6, "q2", 1.1), (13.9, "q3", -2.3)]:
            self.until(t)
            self.slam(T(name).move_to([-3.45, y, 0], aligned_edge=m.LEFT))
        self.until(13.5)
        self.add(T("n1").move_to([-3.45, 5.78, 0], aligned_edge=m.LEFT))
        self.until(15.8)
        self.add(T("n2").move_to([-3.45, 2.32, 0], aligned_edge=m.LEFT))
        self.until(14.9)
        self.slam(T("q4").move_to([-3.45, -3.9, 0], aligned_edge=m.LEFT))
        self.until(18.0)

        # 3 ------------------------------------------------------- 18-28
        self.cue("absence")
        self.remove(*self.mobjects)
        self.add(bg(BONE))
        frame = m.Rectangle(width=4.6, height=5.6, stroke_color=INK,
                            stroke_width=7, fill_opacity=0).move_to([0.0, 0.9, 0])
        self.play(m.Create(frame), run_time=0.35)
        for _ in range(34):
            dot = m.Rectangle(width=0.07, height=0.07, fill_color=STEEL,
                              fill_opacity=0.55, stroke_width=0)
            dot.move_to([random.uniform(-2.0, 2.0), random.uniform(-1.6, 3.3), 0])
            self.add(dot)
        self.until(20.4)
        self.slam(T("never").move_to([0.0, -4.4, 0]))
        self.until(24.2)
        self.slam(T("paper").move_to([0.0, -5.95, 0]))
        self.until(28.0)

        # 4 ------------------------------------------------------- 28-40
        self.cue("posture")
        self.remove(*self.mobjects)
        self.add(bg(INK))
        screen = m.Rectangle(width=3.8, height=2.5, fill_color=RED,
                             fill_opacity=1, stroke_width=0).move_to([0.0, 3.4, 0])
        ring1 = m.Circle(radius=1.0, color=INK, stroke_width=5).move_to(screen)
        ring2 = m.Circle(radius=0.55, color=INK, stroke_width=5).move_to(screen)
        head = m.Circle(radius=0.42, color=BONE, stroke_width=7).move_to([0.0, -2.4, 0])
        body = m.Rectangle(width=0.86, height=1.9, color=BONE, stroke_width=7)
        body.move_to([0.0, -4.05, 0])
        person = m.VGroup(head, body)
        self.add(screen, ring1, ring2, person)
        self.until(30.2)
        self.slam(T("posture").move_to([0.0, -6.2, 0]))
        self.until(32.4)
        self.play(person.animate.shift(m.LEFT * 0.22), run_time=0.25, rate_func=m.linear)
        self.until(35.0)
        self.play(person.animate.shift(m.RIGHT * 0.38), run_time=0.25, rate_func=m.linear)
        self.until(40.0)

        # 5 ------------------------------------------------------- 40-50
        self.cue("rumor")
        self.remove(*self.mobjects)
        self.add(bg(INK))
        self.add(T("tiger_ghost").move_to([0.16, 0.82, 0]))
        self.add(T("tiger_ghost").move_to([-0.14, 0.6, 0]))
        self.add(T("tiger").move_to([0.0, 0.7, 0]))
        dot = m.Circle(radius=0.17, fill_color=RED, fill_opacity=1, stroke_width=0)
        dot.move_to([1.7, -2.0, 0])
        self.until(44.6)
        self.play(m.GrowFromCenter(dot), run_time=0.2)
        self.until(45.4)
        self.slam(T("rumor").move_to([0.0, -4.6, 0]))
        self.until(50.0)

        # 6 ------------------------------------------------------- 50-62
        self.cue("rule")
        self.remove(*self.mobjects)
        self.add(bg(INK))
        grid = m.VGroup()
        for k in range(7):
            x = -3.4 + k * 1.13
            grid.add(m.Line([x, -4.2, 0], [x, 4.4, 0], color=BONE, stroke_width=2))
        for k in range(8):
            y = -4.2 + k * 1.23
            grid.add(m.Line([-3.4, y, 0], [3.4, y, 0], color=BONE, stroke_width=2))
        grid.set_opacity(0.3)
        self.add(grid)
        sq = m.Rectangle(width=0.62, height=0.62, color=RED, stroke_width=7)
        sq.move_to([-2.83, 3.5, 0])
        self.add(sq)
        for jx, jy in [(1.15, -0.8), (-0.9, 2.2), (2.4, -2.6), (-2.3, -3.5),
                       (0.4, 0.3), (2.8, 3.9)]:
            self.play(sq.animate.move_to([jx, jy, 0]), run_time=0.22, rate_func=m.linear)
            self.wait(0.62)
        self.until(53.0)
        self.slam(T("rule1").move_to([0.0, -4.55, 0]))
        self.until(58.0)
        self.slam(T("rule2").move_to([0.0, -6.15, 0]))
        self.until(62.0)

        # 7 ------------------------------------------------------- 62-74
        self.cue("vanish")
        self.remove(*self.mobjects)
        self.add(bg(BONE))
        cards = m.VGroup()
        for k in range(5):
            card = m.Rectangle(width=1.24, height=3.4, stroke_color=INK, stroke_width=3)
            card.move_to([-2.8 + k * 1.4, 1.0, 0])
            cards.add(card)
            for r in range(3):
                line = m.Line([-0.45, 0, 0], [0.45, 0, 0], color=STEEL, stroke_width=2)
                line.move_to(card.get_center() + m.UP * (0.75 - r * 0.62))
                cards.add(line)
        self.add(cards)
        self.until(64.2)
        cover = m.Rectangle(width=1.3, height=3.5, fill_color=INK,
                            fill_opacity=1, stroke_width=0).move_to([0.0, 1.0, 0])
        self.play(m.FadeIn(cover), run_time=0.18)
        self.until(66.2)
        strike = m.Line([-0.62, 1.4, 0], [0.62, 0.6, 0], color=RED, stroke_width=10)
        self.play(m.Create(strike), run_time=0.22)
        self.until(67.2)
        self.slam(T("vanish").move_to([0.0, -3.2, 0]))
        self.until(74.0)

        # 8 ------------------------------------------------------- 74-86
        self.cue("selfwatch")
        self.remove(*self.mobjects)
        self.add(bg(BONE))
        form = m.VGroup()
        for k in range(5):
            y = 3.4 - k * 1.5
            form.add(m.Line([-3.2, y, 0], [3.2, y, 0], color=INK, stroke_width=3))
        form.add(m.Line([-0.3, 3.4, 0], [-0.3, -2.6, 0], color=INK, stroke_width=3))
        self.add(form)

        def tick(cx, cy):
            a = m.Line([cx - 0.32, cy + 0.06, 0], [cx - 0.04, cy - 0.3, 0],
                       color=RED, stroke_width=9)
            b = m.Line([cx - 0.04, cy - 0.3, 0], [cx + 0.42, cy + 0.38, 0],
                       color=RED, stroke_width=9)
            self.play(m.Create(a), m.Create(b), run_time=0.22)

        self.until(76.4)
        tick(-2.2, 1.9)
        self.until(79.2)
        tick(1.1, -0.9)
        self.until(80.2)
        self.slam(T("seeall").move_to([0.0, -4.2, 0]))
        self.until(82.6)
        self.slam(T("believe").move_to([0.0, -5.5, 0]))
        self.until(86.0)

        # 9 ------------------------------------------------------- 86-98
        self.cue("apparatus")
        self.remove(*self.mobjects)
        self.add(bg(BONE))
        self.add(T("dept").move_to([-3.1, 6.3, 0], aligned_edge=m.LEFT))
        lines = m.VGroup()
        for k in range(7):
            y = 4.7 - k * 1.2
            lines.add(m.Line([-3.2, y, 0], [3.2, y, 0], color=INK, stroke_width=3))
        for k in range(3):
            x = -3.2 + k * 3.2
            lines.add(m.Line([x, 4.7, 0], [x, -2.5, 0], color=INK, stroke_width=3))
        redact = m.Rectangle(width=6.4, height=1.18, fill_color=INK,
                             fill_opacity=1, stroke_width=0).move_to([0.0, 2.3, 0])
        self.add(lines, redact)
        small = m.ImageMobject(POSTER).scale_to_fit_height(2.2)
        small.move_to([2.45, 5.6, 0])
        small.rotate(-4 * m.DEGREES)
        self.add(small)
        self.until(89.4)
        self.slam(T("apparatus").move_to([0.0, -6.1, 0]))
        self.until(92.0)
        stamp = m.Circle(radius=0.95, color=RED, stroke_width=10).move_to([1.95, -4.1, 0])
        st = T("stamp").move_to(stamp.get_center())
        grp = m.VGroup(stamp, st)
        grp.scale(1.9)
        self.add(grp)
        self.play(grp.animate.scale(1 / 1.9), run_time=0.18)
        self.until(98.0)

        # 10 ------------------------------------------------------ 98-110
        self.cue("disenchant")
        for at, num, glyph, size in [(98.2, "c1n", "c1", 300),
                                     (102.2, "c2n", "c2", 300),
                                     (106.2, "c3n", "c3", 210)]:
            self.until(at)
            self.remove(*self.mobjects)
            self.add(bg(BONE))
            self.add(T(num).move_to([-3.1, 5.9, 0], aligned_edge=m.LEFT))
            g = T(glyph).move_to([0.0, 0.4, 0])
            self.add(g)
            slash = m.Line([g.get_left()[0] - 0.25, g.get_bottom()[1] - 0.25, 0],
                           [g.get_right()[0] + 0.25, g.get_top()[1] + 0.25, 0],
                           color=RED, stroke_width=16)
            self.play(m.Create(slash), run_time=0.26)
        self.until(110.0)

        # 11 ------------------------------------------------------ 110-120
        self.cue("close")
        self.remove(*self.mobjects)
        self.add(bg(INK))
        self.add(m.ImageMobject(POSTER).scale_to_fit_height(2.1).move_to([-2.75, 5.2, 0]))
        self.add(T("pre").move_to([-3.3, 2.85, 0], aligned_edge=m.LEFT))
        self.add(T("calm").move_to([-3.45, 0.55, 0], aligned_edge=m.LEFT))
        self.until(114.0)
        band = m.Rectangle(width=W + 0.4, height=4.6, fill_color=RED,
                           fill_opacity=1, stroke_width=0).move_to([0.0, -4.8, 0])
        band.shift(m.DOWN * 5.2)
        self.add(band)
        self.play(band.animate.shift(m.UP * 5.2), run_time=0.34, rate_func=m.smooth)
        self.until(114.9)
        self.slam(T("warn").scale(0.94).move_to([0.0, -4.8, 0]), 0.14)
        self.until(119.2)
        self.add(bg(INK))
        self.until(120.0)

"""风格帧：三个关键时刻，只用来定 look，不进成片。"""
from __future__ import annotations

import manimgx as m

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#1c1c1c"

FONT = "Noto Sans CJK SC"
INK = "#f5f5f5"
BLUE = "#3b82f6"
YELLOW = "#fbbf24"
GREEN = "#22c55e"
GRAY = "#9ca3af"


def T(text, size=32, color=INK, weight="NORMAL"):
    return m.Text(text, font=FONT, font_size=size, color=color, weight=weight)


class Look(m.Scene):
    def construct(self) -> None:
        self.frame_title()
        self.wait(1.0)
        self.clear()
        self.frame_pen()
        self.wait(1.0)
        self.clear()
        self.frame_questions()
        self.wait(1.0)

    # A · 开场：两个名字，一条线
    def frame_title(self) -> None:
        a = T("私有制", 86, INK, "BOLD").move_to(m.UP * 1.9)
        rule = m.Line(m.LEFT * 1.25, m.RIGHT * 1.25, color=INK, stroke_width=2).move_to(m.UP * 1.02)
        b = T("公有制", 86, INK, "BOLD").move_to(m.DOWN * 0.2)
        rule2 = m.DashedLine(m.LEFT * 1.25, m.RIGHT * 1.25, color=GRAY, dash_length=0.09, stroke_width=2).move_to(m.DOWN * 1.12)
        tag = T("01 / 所有制的名字", 24, GRAY).move_to(m.DOWN * 3.3)
        self.play(m.FadeIn(a, shift=m.DOWN * 0.12), m.Create(rule), run_time=0.8, rate_func=m.ease_out_cubic)
        self.play(m.FadeIn(b, shift=m.DOWN * 0.12), m.Create(rule2), m.FadeIn(tag), run_time=0.8, rate_func=m.ease_out_cubic)

    # B · 签名帧：一支笔，三个规定
    def frame_pen(self) -> None:
        body = m.RoundedRectangle(width=0.62, height=2.2, corner_radius=0.07,
                                  color=BLUE, stroke_width=4).set_fill(BLUE, 0.05)
        nib = m.Polygon(
            [m.LEFT * 0.31, m.RIGHT * 0.31, m.DOWN * 0.62],
            color=BLUE, stroke_width=4,
        )
        nib.move_to(body.get_bottom(), aligned_edge=m.UP)
        band = m.Line(body.get_left() + m.UP * 0.42, body.get_right() + m.UP * 0.42,
                      color=BLUE, stroke_width=2)
        clip = m.Line(body.get_top() + m.RIGHT * 0.2, body.get_top() + m.DOWN * 0.7 + m.RIGHT * 0.2,
                      color=BLUE, stroke_width=3)
        pen = m.VGroup(body, nib, band, clip).rotate(-0.12).move_to(m.UP * 0.35)

        # 上：承认（外部规定）
        seal = m.Rectangle(width=0.52, height=0.52, color=GRAY, stroke_width=3).move_to(m.LEFT * 1.0 + m.UP * 2.55)
        seal_txt = T("承", 30, GRAY).move_to(seal)
        admit = m.DashedLine(seal.get_bottom(), pen.get_top() + m.UP * 0.06,
                             color=GRAY, dash_length=0.09, stroke_width=3)
        admit_label = T("承认", 28, GRAY).move_to(m.LEFT * 1.0 + m.UP * 3.3)

        # 左：意志
        me = m.Circle(radius=0.14, color=INK, stroke_width=2).move_to(m.LEFT * 1.62 + m.UP * 1.2)
        me_label = T("我", 28).next_to(me, m.LEFT, buff=0.2)
        will = m.Arrow(me.get_right() + m.RIGHT * 0.06, pen.get_left() + m.LEFT * 0.1,
                       color=YELLOW, stroke_width=5, buff=0.04)
        will_label = T("意志支配", 28, YELLOW).move_to(m.LEFT * 1.42 + m.DOWN * 0.62)

        # 右下：身体
        hand = m.Arc(radius=0.62, start_angle=-1.3, angle=2.3, color=GREEN, stroke_width=5)
        hand.move_to(pen.get_right() + m.RIGHT * 0.6 + m.DOWN * 0.55)
        body_label = T("身体占有", 28, GREEN).move_to(m.RIGHT * 1.3 + m.DOWN * 1.62)

        tag = T("02 / 一支笔", 24, GRAY).move_to(m.DOWN * 3.3)
        self.play(m.Create(pen), run_time=0.7, rate_func=m.ease_out_cubic)
        self.play(m.FadeIn(me), m.FadeIn(me_label), m.GrowArrow(will), m.FadeIn(will_label), run_time=0.6)
        self.play(m.Create(hand), m.FadeIn(body_label), run_time=0.5)
        self.play(m.Create(admit), m.FadeIn(seal), m.FadeIn(seal_txt), m.FadeIn(admit_label), m.FadeIn(tag), run_time=0.6)

    # C · 结论：四个问题
    def frame_questions(self) -> None:
        head = T("不是标签，是配置", 46, INK, "BOLD").move_to(m.UP * 2.5)
        sub = T("名义  /  实际", 26, GRAY).move_to(m.UP * 1.9)
        sep = m.Line(m.LEFT * 1.55, m.RIGHT * 1.55, color=GRAY, stroke_width=1).move_to(m.UP * 1.55)
        items = ["谁最终控制", "谁取得剩余", "谁承担风险", "谁监督问责"]
        dots, labels = [], []
        for i, s in enumerate(items):
            y = 0.75 - i * 1.05
            dot = m.Dot(m.LEFT * 1.5 + m.UP * y, radius=0.08, color=YELLOW)
            label = T(s, 34).next_to(dot, m.RIGHT, buff=0.28)
            dots.append(dot)
            labels.append(label)
        tail = T("看权利怎么配置，不看名字怎么叫", 26, GRAY).move_to(m.DOWN * 3.45)
        self.play(m.FadeIn(head), m.FadeIn(sub), m.Create(sep), run_time=0.5)
        self.play(m.LaggedStart(*[m.FadeIn(d, shift=m.RIGHT * 0.1) for d in dots], lag_ratio=0.15), run_time=0.9)
        self.play(m.LaggedStart(*[m.FadeIn(t, shift=m.RIGHT * 0.1) for t in labels], lag_ratio=0.15), run_time=0.9)
        self.play(m.FadeIn(tail), run_time=0.5)

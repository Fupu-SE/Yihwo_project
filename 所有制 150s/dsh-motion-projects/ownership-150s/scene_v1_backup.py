"""所有制：谁在真正占有？ · 150s · 1080x1920 / 30fps"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import manimgx as m
from timeline import TimedScene

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#1c1c1c"

FONT = "Noto Sans CJK SC"
INK = "#f5f5f5"
BLUE = "#3b82f6"
YELLOW = "#fbbf24"
GREEN = "#22c55e"
RED = "#ef4444"
GRAY = "#9ca3af"

TIMING = json.loads(Path(__file__).with_name("audio").joinpath("edge", "timing.json").read_text(encoding="utf-8"))
START = {int(item["id"]): float(item["start"]) for item in TIMING["lines"]}


def T(text, size=28, color=INK, weight="NORMAL"):
    return m.Text(text, font=FONT, font_size=size, color=color, weight=weight)


def hline(y, x=1.6, color=INK, width=2, dash=False):
    a, b = m.LEFT * x + m.UP * y, m.RIGHT * x + m.UP * y
    if dash:
        return m.DashedLine(a, b, color=color, dash_length=0.08, stroke_width=width)
    return m.Line(a, b, color=color, stroke_width=width)


def pen_group(height=2.2, color=BLUE):
    w = height * 0.28
    body = m.RoundedRectangle(width=w, height=height, corner_radius=0.07,
                              color=color, stroke_width=4).set_fill(color, 0.05)
    nib = m.Polygon(np.array([[-w / 2, 0, 0], [w / 2, 0, 0],
                              [w * 0.18, -height * 0.26, 0], [-w * 0.18, -height * 0.26, 0]]),
                    color=color, stroke_width=4)
    nib.move_to(body.get_bottom(), aligned_edge=m.UP)
    band = m.Line(body.get_left() + m.UP * height * 0.18,
                  body.get_right() + m.UP * height * 0.18, color=color, stroke_width=2)
    clip = m.Line(body.get_top() + m.RIGHT * w * 0.3,
                  body.get_top() + m.DOWN * height * 0.28 + m.RIGHT * w * 0.3,
                  color=color, stroke_width=3)
    return m.VGroup(body, nib, band, clip)


def figure(color=INK, scale=1.0, seated=False):
    head = m.Circle(radius=0.13 * scale, color=color, stroke_width=3)
    torso = m.RoundedRectangle(width=0.44 * scale, height=0.62 * scale, corner_radius=0.1 * scale,
                               color=color, stroke_width=3)
    torso.next_to(head, m.DOWN, buff=0.03 * scale)
    group = m.VGroup(head, torso)
    if not seated:
        legs = m.Line(torso.get_bottom() + m.LEFT * 0.1 * scale,
                      torso.get_bottom() + m.DOWN * 0.35 * scale + m.LEFT * 0.1 * scale,
                      color=color, stroke_width=3)
        legs2 = m.Line(torso.get_bottom() + m.RIGHT * 0.1 * scale,
                       torso.get_bottom() + m.DOWN * 0.35 * scale + m.RIGHT * 0.1 * scale,
                       color=color, stroke_width=3)
        group.add(legs, legs2)
    return group


class Main(TimedScene):
    def at(self, line_id: int, pad: float = 0.0) -> None:
        self.wait(max(0.02, START[line_id] + pad - float(self.time)))

    def construct(self) -> None:
        self.act1()
        self.act2()
        self.act3()
        self.act4()
        self.act5()
        self.wait(max(0.5, 150 - float(self.time)))

    # ================= 第一幕 =================
    def act1(self) -> None:
        self.cue("l1")
        a = T("私有制", 84, INK, "BOLD").move_to(m.UP * 1.85)
        b = T("公有制", 84, INK, "BOLD").move_to(m.DOWN * 0.15)
        r1 = hline(0.95, 1.25, INK)
        r2 = hline(-1.05, 1.25, GRAY, dash=True)
        tag = T("01 / 名字", 22, GRAY).move_to(m.DOWN * 3.35)
        self.play(m.FadeIn(a, shift=m.DOWN * 0.1), m.Create(r1), run_time=0.6, rate_func=m.ease_out_cubic)
        self.play(m.FadeIn(b, shift=m.DOWN * 0.1), m.Create(r2), m.FadeIn(tag), run_time=0.6, rate_func=m.ease_out_cubic)

        self.at(2, 0.55)
        q = T("什么是所有制？", 54, INK, "BOLD").move_to(m.DOWN * 0.15)
        ql = m.Line(m.LEFT * 1.45 + m.DOWN * 0.8, m.RIGHT * 1.45 + m.DOWN * 0.8, color=YELLOW, stroke_width=3)
        self.play(m.FadeOut(m.VGroup(a, b, r1, r2, tag), shift=m.UP * 0.25), run_time=0.4)
        self.play(m.FadeIn(q), m.Create(ql), run_time=0.6, rate_func=m.ease_out_cubic)

        self.at(3, -0.25)
        thing = m.Rectangle(width=0.95, height=0.95, color=BLUE, stroke_width=3).set_fill(BLUE, 0.08).move_to(m.UP * 0.25)
        thing_t = T("物", 30, BLUE).move_to(thing)
        top = T("意志支配", 30, YELLOW).move_to(m.UP * 3.05)
        left = T("身体占有", 30, GREEN).move_to(m.LEFT * 1.3 + m.DOWN * 1.65)
        right = T("社会承认", 30, GRAY).move_to(m.RIGHT * 1.3 + m.DOWN * 1.65)
        c1 = m.Line(top.get_bottom() + m.DOWN * 0.12, thing.get_top() + m.UP * 0.05, color=GRAY, stroke_width=2)
        c2 = m.Line(left.get_top() + m.UP * 0.12, thing.get_left() + m.LEFT * 0.05 + m.DOWN * 0.15, color=GRAY, stroke_width=2)
        c3 = m.Line(right.get_top() + m.UP * 0.12, thing.get_right() + m.RIGHT * 0.05 + m.DOWN * 0.15, color=GRAY, stroke_width=2)
        self.play(m.FadeOut(q), m.FadeOut(ql), run_time=0.3)
        self.play(m.Create(thing), m.FadeIn(thing_t), run_time=0.4)
        self.play(m.FadeIn(top, shift=m.DOWN * 0.08), m.Create(c1), run_time=0.35)
        self.play(m.FadeIn(left, shift=m.UP * 0.08), m.Create(c2), run_time=0.35)
        self.play(m.FadeIn(right, shift=m.UP * 0.08), m.Create(c3), run_time=0.35)

        self.at(4, -0.25)
        bridge = m.DashedLine(left.get_right() + m.RIGHT * 0.15, right.get_left() + m.LEFT * 0.15,
                              color=GREEN, dash_length=0.08, stroke_width=2)
        people = T("人与人", 26, GREEN).move_to(m.DOWN * 2.25)
        self.play(m.Create(bridge), run_time=0.45)
        self.play(m.FadeIn(people), run_time=0.4)

        self.at(5, -0.25)
        seal = m.Rectangle(width=0.55, height=0.55, color=GRAY, stroke_width=3).move_to(m.RIGHT * 1.35 + m.DOWN * 0.75)
        seal_t = T("承", 30, GRAY).move_to(seal)
        dl = m.DashedLine(seal.get_left(), thing.get_right() + m.RIGHT * 0.05, color=GRAY, dash_length=0.07, stroke_width=2)
        self.play(m.FadeIn(seal), m.FadeIn(seal_t), run_time=0.4)
        self.play(m.Create(dl), run_time=0.5)
        self.play(m.Indicate(thing, color=YELLOW), run_time=0.6)

        self.at(6, -0.3)
        ring = m.Circle(radius=1.35, color=INK, stroke_width=2)
        word = T("所有制", 44, INK, "BOLD").move_to(m.UP * 0.2)
        self.play(m.FadeOut(m.VGroup(top, c1, left, c2, right, c3, people, bridge, seal, seal_t, dl, thing, thing_t),
                            shift=m.UP * 0.15), run_time=0.5)
        self.play(m.Create(ring), m.FadeIn(word), run_time=0.7, rate_func=m.ease_out_cubic)
        self.wait(max(0.1, 29.1 - float(self.time)))
        self.play(m.FadeOut(m.VGroup(ring, word)), run_time=0.35)

    # ================= 第二幕 =================
    def act2(self) -> None:
        self.cue("l7")
        pen = pen_group(2.2).move_to(m.UP * 0.3)
        self.play(m.Create(pen), run_time=0.7, rate_func=m.ease_out_cubic)

        self.at(8, -0.2)
        c = pen.get_center()
        box = m.VGroup(
            m.DashedLine(c + m.LEFT * 0.58 + m.UP * 1.25, c + m.RIGHT * 0.58 + m.UP * 1.25, color=GRAY, dash_length=0.08, stroke_width=2),
            m.DashedLine(c + m.LEFT * 0.58 + m.DOWN * 1.25, c + m.RIGHT * 0.58 + m.DOWN * 1.25, color=GRAY, dash_length=0.08, stroke_width=2),
            m.DashedLine(c + m.LEFT * 0.58 + m.UP * 1.25, c + m.LEFT * 0.58 + m.DOWN * 1.25, color=GRAY, dash_length=0.08, stroke_width=2),
            m.DashedLine(c + m.RIGHT * 0.58 + m.UP * 1.25, c + m.RIGHT * 0.58 + m.DOWN * 1.25, color=GRAY, dash_length=0.08, stroke_width=2),
        )
        deal = T("合法交易", 24, GRAY).move_to(m.RIGHT * 1.3 + m.UP * 1.75)
        self.play(m.Create(box), m.FadeIn(deal), run_time=0.6)

        self.at(9, -0.2)
        me = m.Circle(radius=0.14, color=INK, stroke_width=2).move_to(m.LEFT * 1.72 + m.UP * 1.15)
        me_t = T("我", 26).move_to(m.LEFT * 1.72 + m.UP * 1.6)
        will = m.Arrow(me.get_right() + m.RIGHT * 0.06, pen.get_left() + m.LEFT * 0.06,
                       color=YELLOW, stroke_width=5, buff=0.04)
        will_t = T("意志支配", 28, YELLOW).move_to(m.LEFT * 1.62 + m.DOWN * 0.05)
        self.play(m.FadeIn(me), m.FadeIn(me_t), m.GrowArrow(will), m.FadeIn(will_t), run_time=0.7)

        self.at(10, -0.2)
        hand = m.Arc(radius=0.62, start_angle=-1.3, angle=2.3, color=GREEN, stroke_width=5)
        hand.move_to(pen.get_right() + m.RIGHT * 0.62 + m.DOWN * 0.3)
        hand_t = T("身体占有", 28, GREEN).move_to(m.RIGHT * 1.28 + m.DOWN * 1.05)
        self.play(m.Create(hand), m.FadeIn(hand_t), run_time=0.6)

        self.at(11)
        broken = T("关系解除", 30, GRAY).move_to(m.UP * 0.3)
        self.play(m.FadeOut(pen), m.FadeOut(box), m.FadeOut(deal), run_time=0.3)
        self.play(m.FadeIn(broken), run_time=0.4)
        self.wait(max(0.1, 52.8 - float(self.time)))
        pen2 = pen_group(2.2).move_to(m.UP * 0.3)
        self.play(m.FadeOut(broken), m.Create(pen2), run_time=0.5)
        self.wait(max(0.1, 57.0 - float(self.time)))
        self.play(m.FadeOut(m.VGroup(pen2, me, me_t, will, will_t, hand, hand_t)), run_time=0.35)

    # ================= 第三幕 =================
    def act3(self) -> None:
        self.cue("l12")
        dot = m.Dot(m.UP * 0.4, radius=0.09, color=BLUE)
        self.play(m.FadeIn(dot), run_time=0.25)
        self.play(m.Transform(dot, m.Line(m.LEFT * 1.4 + m.DOWN * 0.9, m.RIGHT * 1.4 + m.DOWN * 0.9,
                                          color=BLUE, stroke_width=4)), run_time=0.5, rate_func=m.ease_out_cubic)
        floor = hline(0.55, 1.5, INK, 3)
        belts = m.Line(m.LEFT * 1.4 + m.DOWN * 0.9, m.RIGHT * 1.4 + m.DOWN * 0.9, color=BLUE, stroke_width=4)
        boxes = m.VGroup(*[m.Rectangle(width=0.3, height=0.3, color=BLUE, stroke_width=2)
                           .move_to(m.LEFT * 0.35 + m.RIGHT * 0.7 * i + m.DOWN * 0.72) for i in range(3)])
        self.play(m.Create(floor), run_time=0.7, rate_func=m.ease_out_cubic)
        self.play(m.Create(boxes), run_time=0.4)

        self.at(13, -0.35)
        table = hline(1.0, 1.15, GRAY, 3)
        bosses = m.VGroup(*[figure(GRAY, 0.95, seated=True).move_to(m.LEFT * 0.8 + m.RIGHT * 0.8 * i + m.UP * 1.4)
                            for i in range(3)])
        label = T("董事会", 26, GRAY).move_to(m.UP * 2.15)
        self.play(m.Create(table), m.FadeIn(bosses), m.FadeIn(label), run_time=0.6)
        cmds = m.VGroup(*[m.Arrow(m.LEFT * 0.8 + m.RIGHT * 0.8 * i + m.UP * 0.85,
                                  m.LEFT * 0.8 + m.RIGHT * 0.8 * i + m.DOWN * 0.15,
                                  color=YELLOW, stroke_width=4, buff=0.05) for i in range(3)])
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in cmds], lag_ratio=0.2), run_time=0.8)

        self.at(14, -0.3)
        worker = figure(GREEN, 1.1).move_to(m.LEFT * 1.35 + m.DOWN * 0.2)
        arm = m.Line(m.LEFT * 1.35 + m.DOWN * 0.4, m.LEFT * 1.05 + m.DOWN * 0.85, color=GREEN, stroke_width=3)
        wl = T("劳动者", 26, GREEN).move_to(m.DOWN * 1.75)
        self.play(m.FadeIn(worker), m.Create(arm), m.FadeIn(wl), run_time=0.6)

        self.at(15, -0.3)
        ghost = m.VGroup(*[m.Circle(radius=0.11, color=GRAY, stroke_width=2)
                           .move_to(m.LEFT * 0.8 + m.RIGHT * 0.8 * i + m.UP * 1.35) for i in range(3)])
        missed = T("一面未见", 26, GRAY).move_to(m.UP * 2.15)
        self.play(m.FadeOut(bosses, shift=m.UP * 0.35), m.FadeOut(label), run_time=0.55)
        self.play(m.FadeIn(ghost), m.FadeIn(missed), run_time=0.45)
        self.wait(max(0.1, 86.0 - float(self.time)))
        self.play(m.FadeOut(m.VGroup(floor, belts, boxes, table, ghost, missed, cmds, worker, arm, wl, dot)),
                  run_time=0.4)

    # ================= 第四幕 =================
    def act4(self) -> None:
        self.cue("l16")
        floor = hline(0.55, 1.5, INK, 3)
        belts = m.Line(m.LEFT * 1.4 + m.DOWN * 0.9, m.RIGHT * 1.4 + m.DOWN * 0.9, color=BLUE, stroke_width=4)
        owner = T("集体所有", 26, GRAY).move_to(m.LEFT * 1.3 + m.UP * 2.3)
        owner_ul = m.Line(m.LEFT * 1.85 + m.UP * 2.02, m.LEFT * 0.75 + m.UP * 2.02, color=GRAY, stroke_width=2)
        self.play(m.Create(floor), m.Create(belts), m.FadeIn(owner), m.Create(owner_ul), run_time=0.7)

        self.at(17, -0.3)
        paper = m.Rectangle(width=0.8, height=1.0, color=GRAY, stroke_width=2).move_to(m.RIGHT * 1.78 + m.UP * 2.55)
        lns = m.VGroup(*[m.Line(m.RIGHT * 1.48 + m.UP * (2.8 - 0.17 * i), m.RIGHT * 2.08 + m.UP * (2.8 - 0.17 * i),
                                color=GRAY, stroke_width=1) for i in range(4)])
        law = T("法律", 24, GRAY).move_to(m.RIGHT * 1.78 + m.UP * 1.7)
        self.play(m.Create(paper), m.Create(lns), m.FadeIn(law), run_time=0.6)

        self.at(18, -0.35)
        boss = figure(INK, 1.85, seated=True).move_to(m.UP * 1.3)
        self.play(m.FadeIn(boss), run_time=0.5)
        a1 = m.Arrow(m.LEFT * 1.9 + m.UP * 1.15, m.LEFT * 0.5 + m.UP * 1.2, color=YELLOW, stroke_width=3, buff=0.05)
        a2 = m.Arrow(m.RIGHT * 1.9 + m.UP * 1.15, m.RIGHT * 0.5 + m.UP * 1.2, color=YELLOW, stroke_width=3, buff=0.05)
        self.play(m.GrowArrow(a1), m.GrowArrow(a2), run_time=0.6)

        self.at(19, -0.3)
        worker = figure(GRAY, 1.05).move_to(m.LEFT * 1.1 + m.DOWN * 0.3)
        wl = T("工人", 24, GRAY).move_to(m.LEFT * 1.1 + m.DOWN * 1.55)
        self.play(m.FadeIn(worker), m.FadeIn(wl), run_time=0.45)
        d1 = m.DashedLine(worker.get_top() + m.RIGHT * 0.15, boss.get_left() + m.LEFT * 0.12,
                          color=RED, dash_length=0.08, stroke_width=2)
        xa = m.Line(m.LEFT * 0.72 + m.UP * 0.6, m.LEFT * 0.52 + m.UP * 0.4, color=RED, stroke_width=3)
        xb = m.Line(m.LEFT * 0.52 + m.UP * 0.6, m.LEFT * 0.72 + m.UP * 0.4, color=RED, stroke_width=3)
        q = T("监督？问责？", 24, RED).move_to(m.RIGHT * 0.7 + m.DOWN * 1.55)
        self.play(m.Create(d1), m.Create(xa), m.Create(xb), m.FadeIn(q), run_time=0.6)

        self.at(20, -0.3)
        profit = m.Arrow(m.RIGHT * 0.85 + m.DOWN * 1.0, m.RIGHT * 0.85 + m.UP * 0.35,
                         color=YELLOW, stroke_width=4, buff=0.05)
        pl = T("收益", 24, YELLOW).move_to(m.RIGHT * 1.25 + m.DOWN * 0.25)
        self.play(m.GrowArrow(profit), m.FadeIn(pl), run_time=0.5)
        self.play(m.Indicate(owner, color=GRAY), run_time=0.5)
        self.wait(max(0.1, 114.0 - float(self.time)))
        self.play(m.FadeOut(m.VGroup(floor, belts, owner, owner_ul, paper, lns, law, boss, a1, a2,
                                     worker, wl, d1, xa, xb, q, profit, pl)),
                  run_time=0.4)

    # ================= 第五幕 =================
    def act5(self) -> None:
        self.cue("l21")
        self.clear()
        left = T("名义", 40, INK, "BOLD").move_to(m.LEFT * 1.05 + m.UP * 2.45)
        right = T("实际", 40, INK, "BOLD").move_to(m.RIGHT * 1.05 + m.UP * 2.45)
        div = m.DashedLine(m.UP * 2.05, m.DOWN * 0.35, color=GRAY, dash_length=0.1, stroke_width=2)
        lf = T("法条 · 登记", 24, GRAY).move_to(m.LEFT * 1.05 + m.UP * 1.55)
        rt = T("控制 · 收益", 24, GRAY).move_to(m.RIGHT * 1.05 + m.UP * 1.55)
        self.play(m.FadeIn(left), m.FadeIn(right), m.Create(div), m.FadeIn(lf), m.FadeIn(rt), run_time=0.7)

        self.at(22, -0.3)
        strike = m.Line(lf.get_left() + m.LEFT * 0.06, lf.get_right() + m.RIGHT * 0.06, color=RED, stroke_width=3)
        note = T("只看条文，不够", 26, RED).move_to(m.DOWN * 0.35)
        self.play(m.Create(strike), m.FadeIn(note), run_time=0.5)

        self.at(23, -0.35)
        rows_t = ["谁最终控制", "谁取得剩余", "谁承担风险", "谁监督问责"]
        rows = []
        for i, s in enumerate(rows_t):
            y = 2.2 - i * 0.95
            d = m.Dot(m.LEFT * 1.55 + m.UP * y, radius=0.075, color=YELLOW)
            rows.append((d, T(s, 32).next_to(d, m.RIGHT, buff=0.25)))
        self.play(m.FadeOut(m.VGroup(left, right, div, lf, rt, strike, note)), run_time=0.4)
        self.play(m.LaggedStart(*[m.FadeIn(d, shift=m.RIGHT * 0.08) for d, _ in rows], lag_ratio=0.12), run_time=0.7)
        self.play(m.LaggedStart(*[m.FadeIn(t, shift=m.RIGHT * 0.08) for _, t in rows], lag_ratio=0.12), run_time=0.7)

        self.at(24, -0.25)
        q1 = T("所有制，是受社会承认和制度保障的", 23, GRAY).move_to(m.DOWN * 1.7)
        q2 = T("排他性支配关系。", 23, GRAY).move_to(m.DOWN * 2.15)
        self.play(m.FadeIn(q1), m.FadeIn(q2), run_time=0.55)

        self.at(25, -0.25)
        tag = T("公有？私有？", 24, GRAY).move_to(m.UP * 3.15)
        strike2 = m.Line(tag.get_left() + m.LEFT * 0.08, tag.get_right() + m.RIGHT * 0.08, color=RED, stroke_width=3)
        final = T("看权利怎么配置，不看名字怎么叫", 26, YELLOW).move_to(m.DOWN * 3.3)
        self.play(m.FadeIn(tag), run_time=0.3)
        self.play(m.Create(strike2), run_time=0.4)
        self.play(m.FadeIn(final), run_time=0.6)
        self.wait(max(0.5, 150 - float(self.time)))

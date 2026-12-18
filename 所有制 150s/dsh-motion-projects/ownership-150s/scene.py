"""所有制：谁在真正占有？ · 142.6s · 1080x1920 / 30fps · 跟拍"""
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
END = 142.6


def T(text, size=40, color=INK, weight="NORMAL"):
    return m.Text(text, font=FONT, font_size=size, color=color, weight=weight)


def stack(a, b, size=44, color=INK, gap=0.12):
    top = T(a, size, color, "BOLD")
    bottom = T(b, size, color, "BOLD")
    bottom.next_to(top, m.DOWN, buff=gap)
    group = m.VGroup(top, bottom)
    return group


def hline(y, x=1.55, color=INK, width=3, dash=False):
    a, b = m.LEFT * x + m.UP * y, m.RIGHT * x + m.UP * y
    if dash:
        return m.DashedLine(a, b, color=color, dash_length=0.1, stroke_width=width)
    return m.Line(a, b, color=color, stroke_width=width)


def pen_group(height=2.4, color=BLUE):
    w = height * 0.28
    body = m.RoundedRectangle(width=w, height=height, corner_radius=0.07,
                              color=color, stroke_width=5).set_fill(color, 0.05)
    nib = m.Polygon(np.array([[-w / 2, 0, 0], [w / 2, 0, 0],
                              [w * 0.18, -height * 0.26, 0], [-w * 0.18, -height * 0.26, 0]]),
                    color=color, stroke_width=5)
    nib.move_to(body.get_bottom(), aligned_edge=m.UP)
    band = m.Line(body.get_left() + m.UP * height * 0.18,
                  body.get_right() + m.UP * height * 0.18, color=color, stroke_width=3)
    clip = m.Line(body.get_top() + m.RIGHT * w * 0.3,
                  body.get_top() + m.DOWN * height * 0.28 + m.RIGHT * w * 0.3,
                  color=color, stroke_width=4)
    return m.VGroup(body, nib, band, clip)


def figure(color=INK, scale=1.0, seated=False):
    head = m.Circle(radius=0.15 * scale, color=color, stroke_width=4)
    torso = m.RoundedRectangle(width=0.5 * scale, height=0.7 * scale, corner_radius=0.12 * scale,
                               color=color, stroke_width=4)
    torso.next_to(head, m.DOWN, buff=0.03 * scale)
    group = m.VGroup(head, torso)
    if not seated:
        legs = m.Line(torso.get_bottom() + m.LEFT * 0.12 * scale,
                      torso.get_bottom() + m.DOWN * 0.4 * scale + m.LEFT * 0.12 * scale,
                      color=color, stroke_width=4)
        legs2 = m.Line(torso.get_bottom() + m.RIGHT * 0.12 * scale,
                       torso.get_bottom() + m.DOWN * 0.4 * scale + m.RIGHT * 0.12 * scale,
                       color=color, stroke_width=4)
        group.add(legs, legs2)
    return group


class Main(TimedScene):
    def at(self, line_id: int, pad: float = 0.0) -> None:
        self.wait(max(0.02, START[line_id] + pad - float(self.time)))

    def flash(self, opacity=0.22, dur=0.12) -> None:
        rect = m.Rectangle(width=4.7, height=8.2, color=INK, stroke_width=0)
        rect.set_fill(INK, opacity)
        self.add(rect)
        self.play(m.FadeOut(rect), run_time=dur, rate_func=m.linear)

    def pop(self, mob, start=1.35, run=0.3) -> None:
        mob.scale(start)
        self.add(mob)
        self.play(mob.animate.scale(1.0 / start), run_time=run, rate_func=m.ease_out_cubic)

    def punch(self, mob, times=1.06, run=0.18) -> None:
        self.play(mob.animate.scale(times), run_time=run, rate_func=m.ease_out_cubic)
        self.play(mob.animate.scale(1.0 / times), run_time=run * 1.4, rate_func=m.ease_out_cubic)

    def construct(self) -> None:
        self.act1()
        self.act2()
        self.act3()
        self.act4()
        self.act5()
        self.wait(max(0.3, END - float(self.time)))

    # ================= 第一幕 =================
    def act1(self) -> None:
        self.cue("l1")
        a = T("私有制", 124, INK, "BOLD").move_to(m.UP * 1.75)
        b = T("公有制", 124, INK, "BOLD").move_to(m.DOWN * 0.35)
        r1 = hline(0.75, 1.3, INK, 4)
        r2 = hline(-1.35, 1.3, GRAY, 3, dash=True)
        self.flash(0.28, 0.12)
        self.pop(a, 1.5, 0.26)
        self.play(m.Create(r1), run_time=0.3)
        self.pop(b, 1.5, 0.26)
        self.play(m.Create(r2), run_time=0.3)

        self.at(2, -0.1)
        self.play(m.FadeOut(m.VGroup(a, b, r1, r2), shift=m.UP * 0.4), run_time=0.3)
        q1 = T("什么是", 96, INK, "BOLD").move_to(m.UP * 1.15)
        q2 = T("所有制？", 96, INK, "BOLD").move_to(m.DOWN * 0.45)
        ql = hline(-1.15, 1.5, YELLOW, 5)
        self.flash(0.22, 0.1)
        self.pop(q1, 1.4, 0.24)
        self.pop(q2, 1.4, 0.24)
        self.play(m.Create(ql), run_time=0.3)

        self.at(3, -0.2)
        thing = m.Rectangle(width=1.15, height=1.15, color=BLUE, stroke_width=5).set_fill(BLUE, 0.1).move_to(m.UP * 0.1)
        thing_t = T("物", 46, BLUE, "BOLD").move_to(thing)
        top = stack("意志", "支配", 48, YELLOW).move_to(m.UP * 3.1)
        left = stack("身体", "占有", 48, GREEN).move_to(m.LEFT * 1.5 + m.DOWN * 1.6)
        right = stack("社会", "承认", 48, GRAY).move_to(m.RIGHT * 1.5 + m.DOWN * 1.6)
        c1 = m.Line(top.get_bottom() + m.DOWN * 0.15, thing.get_top() + m.UP * 0.05, color=GRAY, stroke_width=3)
        c2 = m.Line(left.get_top() + m.UP * 0.15, thing.get_left() + m.LEFT * 0.05 + m.DOWN * 0.1, color=GRAY, stroke_width=3)
        c3 = m.Line(right.get_top() + m.UP * 0.15, thing.get_right() + m.RIGHT * 0.05 + m.DOWN * 0.1, color=GRAY, stroke_width=3)
        self.play(m.FadeOut(m.VGroup(q1, q2, ql)), run_time=0.22)
        self.pop(m.VGroup(thing, thing_t), 1.3, 0.24)
        self.pop(top, 1.25, 0.2)
        self.play(m.Create(c1), run_time=0.22)
        self.pop(left, 1.25, 0.2)
        self.play(m.Create(c2), run_time=0.22)
        self.pop(right, 1.25, 0.2)
        self.play(m.Create(c3), run_time=0.22)

        self.at(4, -0.2)
        bridge = m.DashedLine(left.get_right() + m.RIGHT * 0.2, right.get_left() + m.LEFT * 0.2,
                              color=GREEN, dash_length=0.09, stroke_width=3)
        people = T("人与人", 38, GREEN).move_to(m.DOWN * 2.55)
        self.play(m.Create(bridge), run_time=0.3)
        self.pop(people, 1.3, 0.22)

        self.at(5, -0.2)
        seal = m.Rectangle(width=0.72, height=0.72, color=GRAY, stroke_width=4).move_to(m.RIGHT * 1.52 + m.UP * 0.55)
        seal_t = T("承", 46, GRAY, "BOLD").move_to(seal)
        dl = m.DashedLine(seal.get_left(), thing.get_right() + m.RIGHT * 0.05, color=GRAY, dash_length=0.08, stroke_width=3)
        self.pop(m.VGroup(seal, seal_t), 1.4, 0.22)
        self.play(m.Create(dl), run_time=0.3)

        self.at(6, -0.25)
        ring = m.Circle(radius=1.55, color=INK, stroke_width=4)
        word = T("所有制", 64, INK, "BOLD").move_to(m.UP * 0.15)
        self.play(m.FadeOut(m.VGroup(top, c1, left, c2, right, c3, people, bridge, seal, seal_t, dl, thing, thing_t)),
                  run_time=0.25)
        self.flash(0.35, 0.12)
        self.pop(ring, 1.7, 0.3)
        self.pop(word, 1.7, 0.3)
        # 等在拍点上再砸一下
        self.wait(max(0.1, 26.4 - float(self.time)))
        self.punch(m.VGroup(ring, word), 1.08, 0.16)
        self.wait(max(0.1, 28.56 - float(self.time)))

    # ================= 第二幕 =================
    def act2(self) -> None:
        self.cue("l7")
        self.clear()
        self.flash(0.3, 0.1)
        pen = pen_group(2.4).move_to(m.UP * 0.25)
        self.pop(pen, 1.5, 0.28)

        self.at(8, -0.15)
        c = pen.get_center()
        box = m.VGroup(
            m.DashedLine(c + m.LEFT * 0.75 + m.UP * 1.4, c + m.RIGHT * 0.75 + m.UP * 1.4, color=GRAY, dash_length=0.09, stroke_width=3),
            m.DashedLine(c + m.LEFT * 0.75 + m.DOWN * 1.45, c + m.RIGHT * 0.75 + m.DOWN * 1.45, color=GRAY, dash_length=0.09, stroke_width=3),
            m.DashedLine(c + m.LEFT * 0.75 + m.UP * 1.4, c + m.LEFT * 0.75 + m.DOWN * 1.45, color=GRAY, dash_length=0.09, stroke_width=3),
            m.DashedLine(c + m.RIGHT * 0.75 + m.UP * 1.4, c + m.RIGHT * 0.75 + m.DOWN * 1.45, color=GRAY, dash_length=0.09, stroke_width=3),
        )
        deal = T("合法交易", 36, GRAY).move_to(m.RIGHT * 1.25 + m.UP * 2.05)
        self.play(m.Create(box), run_time=0.35)
        self.pop(deal, 1.3, 0.22)

        self.at(9, -0.2)
        me = m.Circle(radius=0.17, color=INK, stroke_width=3).move_to(m.LEFT * 1.62 + m.UP * 1.15)
        me_t = T("我", 40).move_to(m.LEFT * 1.62 + m.UP * 1.75)
        will = m.Arrow(me.get_right() + m.RIGHT * 0.08, pen.get_left() + m.LEFT * 0.08,
                       color=YELLOW, stroke_width=7, buff=0.05)
        will_t = stack("意志", "支配", 44, YELLOW).move_to(m.LEFT * 1.45 + m.DOWN * 0.35)
        self.pop(m.VGroup(me, me_t), 1.4, 0.22)
        self.play(m.GrowArrow(will), run_time=0.3)
        self.pop(will_t, 1.3, 0.22)

        self.at(10, -0.2)
        hand = m.Arc(radius=0.78, start_angle=-1.3, angle=2.3, color=GREEN, stroke_width=7)
        hand.move_to(pen.get_right() + m.RIGHT * 0.72 + m.DOWN * 0.25)
        hand_t = stack("身体", "占有", 44, GREEN).move_to(m.RIGHT * 1.35 + m.DOWN * 1.35)
        self.play(m.Create(hand), run_time=0.3)
        self.pop(hand_t, 1.3, 0.22)

        self.at(11)
        broken = T("关系解除", 64, GRAY, "BOLD").move_to(m.UP * 0.3)
        self.play(m.FadeOut(m.VGroup(pen, box, deal, me, me_t, will, will_t, hand, hand_t)), run_time=0.2)
        self.flash(0.3, 0.12)
        self.pop(broken, 1.5, 0.26)
        self.wait(max(0.1, 55.4 - float(self.time)))
        self.punch(broken, 1.1, 0.18)
        self.wait(max(0.1, 57.12 - float(self.time)))

    # ================= 第三幕 =================
    def act3(self) -> None:
        self.cue("l12")
        self.clear()
        self.flash(0.3, 0.1)
        belts = m.Line(m.LEFT * 1.45 + m.DOWN * 0.95, m.RIGHT * 1.45 + m.DOWN * 0.95, color=BLUE, stroke_width=6)
        boxes = m.VGroup(*[m.Rectangle(width=0.34, height=0.34, color=BLUE, stroke_width=3)
                           .move_to(m.LEFT * 0.4 + m.RIGHT * 0.8 * i + m.DOWN * 0.75) for i in range(3)])
        self.play(m.Create(belts), run_time=0.4)
        self.pop(boxes, 1.3, 0.24)

        self.at(13, -0.25)
        table = hline(1.15, 1.2, GRAY, 4)
        bosses = m.VGroup(*[figure(GRAY, 1.05, seated=True).move_to(m.LEFT * 0.85 + m.RIGHT * 0.85 * i + m.UP * 1.5)
                            for i in range(3)])
        label = T("董事会", 40, GRAY).move_to(m.UP * 2.55)
        self.play(m.Create(table), run_time=0.3)
        self.pop(bosses, 1.3, 0.24)
        self.pop(label, 1.2, 0.2)
        cmds = m.VGroup(*[m.Arrow(m.LEFT * 0.85 + m.RIGHT * 0.85 * i + m.UP * 1.0,
                                  m.LEFT * 0.85 + m.RIGHT * 0.85 * i + m.DOWN * 0.72,
                                  color=YELLOW, stroke_width=6, buff=0.05) for i in range(3)])
        self.play(m.LaggedStart(*[m.GrowArrow(a) for a in cmds], lag_ratio=0.12), run_time=0.45)

        self.at(14, -0.25)
        worker = figure(GREEN, 1.25).move_to(m.LEFT * 1.4 + m.DOWN * 0.2)
        arm = m.Line(m.LEFT * 1.4 + m.DOWN * 0.45, m.LEFT * 1.08 + m.DOWN * 0.9, color=GREEN, stroke_width=4)
        wl = T("劳动者", 40, GREEN).move_to(m.UP * -2.35)
        self.pop(worker, 1.3, 0.22)
        self.play(m.Create(arm), run_time=0.25)
        self.pop(wl, 1.2, 0.2)

        self.at(15, -0.25)
        ghost = m.VGroup(*[m.Circle(radius=0.13, color=GRAY, stroke_width=3)
                           .move_to(m.LEFT * 0.85 + m.RIGHT * 0.85 * i + m.UP * 1.45) for i in range(3)])
        missed = T("一面未见", 40, GRAY).move_to(m.UP * 2.55)
        self.play(m.FadeOut(bosses, shift=m.UP * 0.5), m.FadeOut(label), run_time=0.3)
        self.play(m.FadeIn(ghost), run_time=0.25)
        self.pop(missed, 1.3, 0.22)
        self.wait(max(0.1, 85.68 - float(self.time)))

    # ================= 第四幕 =================
    def act4(self) -> None:
        self.cue("l16")
        self.clear()
        self.flash(0.3, 0.1)
        floor = hline(0.6, 1.55, INK, 4)
        belts = m.Line(m.LEFT * 1.45 + m.DOWN * 0.95, m.RIGHT * 1.45 + m.DOWN * 0.95, color=BLUE, stroke_width=6)
        owner = T("集体所有", 38, GRAY).move_to(m.LEFT * 1.45 + m.UP * 2.7)
        ul = m.Line(m.LEFT * 2.05 + m.UP * 2.42, m.LEFT * 0.85 + m.UP * 2.42, color=GRAY, stroke_width=3)
        self.play(m.Create(floor), m.Create(belts), run_time=0.35)
        self.pop(owner, 1.2, 0.2)
        self.play(m.Create(ul), run_time=0.2)

        self.at(17, -0.25)
        paper = m.Rectangle(width=0.95, height=1.2, color=GRAY, stroke_width=3).move_to(m.RIGHT * 1.72 + m.UP * 2.75)
        lns = m.VGroup(*[m.Line(m.RIGHT * 1.38 + m.UP * (2.98 - 0.2 * i), m.RIGHT * 2.06 + m.UP * (2.98 - 0.2 * i),
                                color=GRAY, stroke_width=2) for i in range(4)])
        law = T("法律", 34, GRAY).move_to(m.RIGHT * 1.72 + m.UP * 1.82)
        self.pop(m.VGroup(paper, lns), 1.3, 0.22)
        self.pop(law, 1.2, 0.2)

        self.at(18, -0.3)
        boss = figure(INK, 2.0, seated=True).move_to(m.UP * 1.35)
        self.pop(boss, 1.35, 0.26)
        a1 = m.Arrow(m.LEFT * 1.95 + m.UP * 1.25, m.LEFT * 0.62 + m.UP * 1.3, color=YELLOW, stroke_width=5, buff=0.05)
        a2 = m.Arrow(m.RIGHT * 1.95 + m.UP * 1.25, m.RIGHT * 0.62 + m.UP * 1.3, color=YELLOW, stroke_width=5, buff=0.05)
        self.play(m.GrowArrow(a1), m.GrowArrow(a2), run_time=0.35)

        self.at(19, -0.25)
        worker = figure(GRAY, 1.15).move_to(m.LEFT * 1.15 + m.DOWN * 0.3)
        wl = T("工人", 36, GRAY).move_to(m.LEFT * 1.25 + m.DOWN * 1.75)
        self.pop(worker, 1.3, 0.22)
        self.pop(wl, 1.2, 0.2)
        d1 = m.DashedLine(worker.get_top() + m.RIGHT * 0.18, boss.get_left() + m.LEFT * 0.15,
                          color=RED, dash_length=0.09, stroke_width=3)
        xa = m.Line(m.LEFT * 0.8 + m.UP * 0.72, m.LEFT * 0.58 + m.UP * 0.5, color=RED, stroke_width=5)
        xb = m.Line(m.LEFT * 0.58 + m.UP * 0.72, m.LEFT * 0.8 + m.UP * 0.5, color=RED, stroke_width=5)
        q = T("监督？问责？", 36, RED).move_to(m.RIGHT * 0.75 + m.DOWN * 1.8)
        self.play(m.Create(d1), run_time=0.3)
        self.play(m.Create(xa), m.Create(xb), run_time=0.2)
        self.pop(q, 1.3, 0.22)

        self.at(20, -0.25)
        profit = m.Arrow(m.RIGHT * 0.95 + m.DOWN * 1.0, m.RIGHT * 0.95 + m.UP * 0.55,
                         color=YELLOW, stroke_width=6, buff=0.05)
        pl = T("收益", 36, YELLOW).move_to(m.RIGHT * 1.45 + m.DOWN * 0.2)
        self.play(m.GrowArrow(profit), run_time=0.3)
        self.pop(pl, 1.3, 0.2)
        self.punch(owner, 1.12, 0.2)
        self.wait(max(0.1, 114.24 - float(self.time)))

    # ================= 第五幕 =================
    def act5(self) -> None:
        self.cue("l21")
        self.clear()
        self.flash(0.32, 0.12)
        left = T("名义", 64, INK, "BOLD").move_to(m.LEFT * 1.05 + m.UP * 2.4)
        right = T("实际", 64, INK, "BOLD").move_to(m.RIGHT * 1.05 + m.UP * 2.4)
        div = m.DashedLine(m.UP * 1.95, m.DOWN * 0.4, color=GRAY, dash_length=0.12, stroke_width=3)
        lf = stack("法条", "登记", 34, GRAY).move_to(m.LEFT * 1.1 + m.UP * 1.25)
        rt = stack("控制", "收益", 34, GRAY).move_to(m.RIGHT * 1.1 + m.UP * 1.25)
        self.pop(m.VGroup(left, right), 1.4, 0.26)
        self.play(m.Create(div), run_time=0.3)
        self.pop(m.VGroup(lf, rt), 1.2, 0.2)

        self.at(22, -0.25)
        strike = m.Line(lf.get_left() + m.LEFT * 0.08, lf.get_right() + m.RIGHT * 0.08, color=RED, stroke_width=5)
        note = T("只看条文，不够", 44, RED, "BOLD").move_to(m.DOWN * 0.35)
        self.play(m.Create(strike), run_time=0.25)
        self.pop(note, 1.3, 0.22)

        self.at(23, -0.3)
        rows_t = ["谁最终控制", "谁取得剩余", "谁承担风险", "谁监督问责"]
        rows = []
        for i, s in enumerate(rows_t):
            y = 2.25 - i * 1.1
            d = m.Dot(m.LEFT * 1.6 + m.UP * y, radius=0.09, color=YELLOW)
            rows.append((d, T(s, 46, INK, "BOLD").next_to(d, m.RIGHT, buff=0.3)))
        self.play(m.FadeOut(m.VGroup(left, right, div, lf, rt, strike, note)), run_time=0.22)
        for d, t in rows:
            self.pop(m.VGroup(d, t), 1.35, 0.22)

        self.at(24, -0.2)
        q1 = T("所有制，是受社会承认", 34, GRAY).move_to(m.DOWN * 1.85)
        q2 = T("和制度保障的排他性支配关系。", 34, GRAY).move_to(m.DOWN * 2.45)
        self.pop(q1, 1.15, 0.2)
        self.pop(q2, 1.15, 0.2)

        self.at(25, -0.2)
        tag = T("公有？私有？", 34, GRAY).move_to(m.UP * 3.28)
        strike2 = m.Line(tag.get_left() + m.LEFT * 0.1, tag.get_right() + m.RIGHT * 0.1, color=RED, stroke_width=5)
        final = T("看权利怎么配置，", 40, YELLOW, "BOLD").move_to(m.DOWN * 3.15)
        final2 = T("不看名字怎么叫", 40, YELLOW, "BOLD").move_to(m.DOWN * 3.75)
        self.pop(tag, 1.2, 0.2)
        self.play(m.Create(strike2), run_time=0.25)
        self.pop(final, 1.25, 0.22)
        self.pop(final2, 1.25, 0.22)
        self.wait(max(0.3, END - float(self.time)))


"""type_test.py — 动力字试验片段（15s，只看转场）"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

import manimgx as m

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30

FONT = "Noto Sans CJK SC"
INK = "#17130F"
CREAM = "#F6F0E4"
RED = "#E0303B"
YELLOW = "#FFC93C"
NAVY = "#132A45"
TEAL = "#1E9C8A"

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


def T(s, size=46, color=CREAM, weight="NORMAL", **kw):
    return m.Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def rise(mob, lag=0.09, dy=0.42):
    return m.LaggedStart(*[m.FadeIn(g, shift=m.UP * dy) for g in mob], lag_ratio=lag)


def band(text, pad=0.26, color=RED, size=54, weight="BOLD", ang=0.0, pos=(0, 0, 0)):
    t = T(text, size, CREAM, weight)
    if ang:
        t.rotate(ang)
    box = m.Rectangle(width=t.width + pad, height=t.height + 0.34, color=color, stroke_width=0)
    box.set_fill(color, 1.0)
    if ang:
        box.rotate(ang)
    box.move_to(t)
    t.move_to(box)
    box.move_to([pos[0], pos[1], 0])
    t.move_to(box)
    return m.VGroup(box, t)


class TypeTest(m.Scene):
    def cut(self):
        self.remove(*list(self.mobjects))

    def construct(self):
        # ---------- A 0-3 深墨：逐字上浮 ----------
        self.camera.background_color = INK
        a1 = T("苏系辩证法？", 70, CREAM, "BOLD").move_to([0.0, 1.85, 0])
        a2 = a1
        underline = m.Rectangle(width=3.9, height=0.10, color=RED, stroke_width=0)
        underline.set_fill(RED, 1.0).move_to([0.0, 1.18, 0])
        self.play(rise(a1), run_time=1.1)
        self.play(m.GrowFromCenter(underline), run_time=0.35)
        self.wait(1.1)

        # ---------- B 3-6 朱红满版：砸入 + 横扫替换 ----------
        self.cut()
        self.camera.background_color = RED
        b1 = T("西方逻辑学？", 70, CREAM, "BOLD").move_to([0, 1.75, 0])
        b1.scale(1.45).set_opacity(0.0)
        self.add(b1)
        self.play(b1.animate.scale(1 / 1.45).set_opacity(1.0), run_time=0.28)
        bar = m.Rectangle(width=0.55, height=9.0, color=INK, stroke_width=0)
        bar.set_fill(INK, 1.0).move_to([-2.6, 0, 0])
        self.play(bar.animate.move_to([2.6, 0, 0]), run_time=0.55)
        self.remove(bar)
        self.wait(1.3)

        # ---------- C 6-9 明黄：巨型字砸下 ----------
        self.cut()
        self.camera.background_color = YELLOW
        c1 = T("底线", 170, INK, "BOLD").move_to([-0.15, 1.35, 0])
        c1.scale(1.7).set_opacity(0.0)
        self.add(c1)
        self.play(c1.animate.scale(1 / 1.7).set_opacity(1.0), run_time=0.24)
        c2 = T("不能丈量世界", 54, INK).move_to([0, 0.35, 0])
        c2.shift(m.DOWN * 0.5).set_opacity(0.0)
        self.add(c2)
        self.play(c2.animate.shift(m.UP * 0.5).set_opacity(1.0), run_time=0.5)
        self.wait(1.2)

        # ---------- D 9-12 深蓝：描边转实心 ----------
        self.cut()
        self.camera.background_color = NAVY
        d1 = T("A = A", 150, CREAM, "BOLD", fill_opacity=0.0, stroke_width=3)
        d1.move_to([0, 1.30, 0])
        frame = m.Rectangle(width=4.3, height=2.1, color=RED, stroke_width=4).move_to([0, 1.30, 0])
        self.play(m.Create(frame), run_time=0.5)
        self.add(d1)
        self.play(d1.animate.set_fill(CREAM, 1.0), run_time=0.7)
        d2 = T("形式逻辑的边界", 40, YELLOW).move_to([0, -0.15, 0])
        self.play(m.FadeIn(d2, shift=m.UP * 0.2), run_time=0.4)
        self.wait(0.9)

        # ---------- E 12-15 米白 + 角色：印章斜落 ----------
        self.cut()
        self.camera.background_color = CREAM
        sister = m.ImageMobject(str(ASSETS / "char-close.png"), scale_to_resolution=1080)
        sister.move_to(m.ORIGIN)
        self.add(sister)
        e1 = band("凡事都有两面性", size=50, ang=-7 * m.DEGREES, pos=(0.0, 1.72))
        e1.move_to([0.0, 2.70, 0])
        e1.set_opacity(0.0)
        self.add(e1)
        self.play(e1.animate.move_to([0.0, 1.72, 0]).set_opacity(1.0), run_time=0.26)
        e2 = T("坏事变好事，黑的说成白的", 40, INK).move_to([0, 0.62, 0])
        self.play(m.FadeIn(e2, shift=m.UP * 0.2), run_time=0.4)
        self.wait(1.0)
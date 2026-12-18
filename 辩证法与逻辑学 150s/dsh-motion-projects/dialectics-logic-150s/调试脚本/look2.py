
"""look2.py — 字体主导版试验：色块海报 + 动力字（只出帧）"""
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
BLUE = "#1F6FB2"
NAVY = "#132A45"
TEAL = "#1E9C8A"
PINK = "#FF6B6B"

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


def T(s, size=46, color=CREAM, weight="NORMAL", **kw):
    return m.Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)


def glyph_in(mob, shift=m.UP * 0.30):
    return m.LaggedStart(*[m.FadeIn(g, shift=shift) for g in mob], lag_ratio=0.10)


class Look2(m.Scene):
    def construct(self):
        # ---------- 帧一：深墨底 + 逐字上浮 + 朱红斜块 ----------
        self.camera.background_color = INK
        a = T("苏系辩证法？", 62, CREAM, "BOLD").move_to([-0.05, 1.55, 0])
        blk = m.Polygon(np.array([[-2.4, 2.6, 0], [2.4, 2.6, 0], [2.4, 3.3, 0], [-2.4, 3.0, 0]]),
                        color=RED, stroke_width=0)
        blk.set_fill(RED, 1)
        b = T("西方逻辑学？", 62, INK, "BOLD").move_to([-0.05, 2.86, 0])
        self.add(blk, b, a)
        self.wait(1.0)

        # ---------- 帧二：朱红全屏 + 米白字右滑 + 墨线划掉 ----------
        self.clear()
        self.camera.background_color = RED
        c = T("这真是令人哭笑不得的", 44, CREAM).move_to([0.0, 1.7, 0])
        d = T("反智言论。", 60, CREAM, "BOLD").move_to([0.0, 0.9, 0])
        strike = m.Line([-1.75, 0.9, 0], [1.75, 0.9, 0], color=INK, stroke_width=9)
        self.add(c, d, strike)
        self.wait(1.0)

        # ---------- 帧三：明黄底 + 巨型黑字砸下 + 红线 ----------
        self.clear()
        self.camera.background_color = YELLOW
        big = T("底线", 150, INK, "BOLD").move_to([-0.35, 1.05, 0])
        sub = T("不能丈量世界", 52, INK).move_to([0.0, -0.30, 0])
        line = m.Line([-2.1, 1.05, 0], [2.1, 1.05, 0], color=RED, stroke_width=10)
        self.add(big, sub, line)
        self.wait(1.0)

        # ---------- 帧四：深蓝底 + 描边字转实心 ----------
        self.clear()
        self.camera.background_color = NAVY
        eq = T("A = A", 130, color=CREAM, weight="BOLD", fill_opacity=0, stroke_width=3)
        eq.move_to([0, 1.1, 0])
        frame = m.Rectangle(width=3.6, height=1.9, color=CREAM, stroke_width=3).move_to([0, 1.1, 0])
        tag = T("形式逻辑的边界", 40, YELLOW).move_to([0, -0.35, 0])
        self.add(frame, eq, tag)
        self.wait(1.0)

        # ---------- 帧五：米白底 + 角色小尺寸在右下 + 斜排红字 ----------
        self.clear()
        self.camera.background_color = CREAM
        sister = m.ImageMobject(str(ASSETS / "char-close.png"), scale_to_resolution=1080)
        sister.move_to(m.ORIGIN)
        seal = T("凡事都有两面性", 54, CREAM, "BOLD").rotate(-7 * m.DEGREES).move_to([-0.15, 1.55, 0])
        band = m.Rectangle(width=4.6, height=1.0, color=RED, stroke_width=0)
        band.set_fill(RED, 1)
        band.rotate(-7 * m.DEGREES).move_to([-0.15, 1.55, 0])
        note = T("坏事变好事，黑的说成白的", 38, INK).move_to([0, 0.62, 0])
        self.add(sister, band, seal, note)
        self.wait(1.0)

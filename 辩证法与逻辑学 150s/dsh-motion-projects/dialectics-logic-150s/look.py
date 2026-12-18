
"""look.py — 风格帧：暖白板 × 全身姐姐 × 竖屏四段式（只出帧，不渲染成片）"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, r"C:\Users\24283\.dsh\profiles\desktop\node_modules\dsh-motion\styles\whiteboard")
import manimgx as m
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


def sister(parent, state="close"):
    im = m.ImageMobject(str(ASSETS / ("char-" + state + ".png")), scale_to_resolution=1080)
    im.move_to(m.ORIGIN)
    parent.add(im)
    return im


def chapter(parent, text):
    lab = T(text, 26, MUTED).to_corner(m.UL, buff=0.55)
    parent.add(lab)
    return lab


def captions(parent, a, b=None, color_b=ORANGE, size=46):
    g = m.VGroup(T(a, size, INK).move_to([0.05, 0.55, 0]))
    if b:
        g.add(T(b, size, color_b).move_to([0.05, -0.09, 0]))
    parent.add(g)
    return g


def sticker(parent, name, h=1.45, pos=(1.55, 1.55)):
    img = m.ImageMobject(str(STICKERS / name), scale_to_resolution=1080)
    img.scale(h / img.height)
    frame = m.RoundedRectangle(width=img.width + 0.22, height=img.height + 0.22,
                               corner_radius=0.1, color=INK, stroke_width=3)
    frame.set_fill("#FFFFFF", 1.0)
    frame.move_to([pos[0], pos[1], 0])
    img.move_to(frame)
    g = m.VGroup(frame, img)
    parent.add(g)
    return g


class Look(m.Scene):
    def construct(self):
        self.add(theme.backdrop())
        sister(self, "close")
        chapter(self, "辩证法与逻辑学")

        # ---- 帧一：立靶 ----
        l1 = T("苏系辩证法？", 52, INK, "BOLD").move_to([0.05, 2.95, 0])
        l2 = T("西方逻辑学？", 52, INK, "BOLD").move_to([0.05, 2.22, 0])
        
        cap = captions(self, "这真是令人哭笑不得的", "反智言论。")
        g1 = m.VGroup(l1, l2)
        self.add(g1)
        self.wait(1.0)

        # ---- 帧二：尺子量世界 ----
        self.remove(g1, cap)
        head = T("理性思维的底线", 50, INK, "BOLD").move_to([0.05, 3.05, 0])
        x0, x1, y = -1.85, 1.95, 1.95
        rule = m.Line([x0, y, 0], [x1, y, 0], color=INK, stroke_width=3)
        ticks = m.VGroup(*[
            m.Line([x, y, 0], [x, y - (0.26 if i % 5 == 0 else 0.13), 0], color=INK, stroke_width=2)
            for i, x in enumerate(np.linspace(x0, x1, 16))
        ])
        wave = m.FunctionGraph(lambda x: 0.38 * np.sin(1.3 * x) + 0.04, x_range=[x0, x1], color=BLUE, stroke_width=4)
        wave.move_to([0.05, y + 0.02, 0])
        cap2 = captions(self, "但世界在动。", "底线，不能丈量世界。")
        g2 = m.VGroup(head, rule, ticks, wave)
        self.add(g2)
        self.wait(1.0)

        # ---- 帧三：庸俗辩证法 ----
        self.remove(g2, cap2)
        seal = T("凡事都有两面性", 44, ORANGE, "BOLD")
        seal.rotate(-4 * m.DEGREES).move_to([0.05, 2.98, 0])
        box = m.RoundedRectangle(width=4.30, height=1.16, corner_radius=0.06, color=ORANGE, stroke_width=5)
        box.rotate(-4 * m.DEGREES).move_to([0.05, 2.98, 0])
        beam = m.Line([-1.45, 1.86, 0], [1.45, 1.86, 0], color=INK, stroke_width=4)
        post = m.Line([0, 1.86, 0], [0, 1.05, 0], color=INK, stroke_width=4)
        base = m.Line([-0.62, 1.05, 0], [0.62, 1.05, 0], color=INK, stroke_width=4)
        pans = m.VGroup()
        for sx in (-1.45, 1.45):
            pans.add(m.Line([sx, 1.86, 0], [sx, 1.50, 0], color=INK, stroke_width=3))
            arc = m.Arc(radius=0.44, start_angle=0, angle=-np.pi, color=INK, stroke_width=3)
            arc.move_to([sx, 1.50, 0])
            pans.add(arc)
        cap3 = captions(self, "坏事变好事，黑的说成白的，", "还说是辩证法。")
        g3 = m.VGroup(seal, box, beam, post, base, pans)
        self.add(g3)
        self.wait(1.0)
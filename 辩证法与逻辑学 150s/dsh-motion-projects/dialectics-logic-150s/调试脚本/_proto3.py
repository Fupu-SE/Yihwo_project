
"""白板原型3：三段式（内容 / 大字幕 / 半身讲解者）"""
from __future__ import annotations
import sys, numpy as np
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
ASSETS = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets"


def T(text, size=40, color=INK, weight="NORMAL"):
    return m.Text(text, font=FONT, font_size=size, color=color, weight=weight)


def sister(scene, h=2.95, x=-1.55, y=-2.95):
    im = m.ImageMobject(ASSETS + r"\bust-close.png", scale_to_resolution=1200)
    im.set(height=h)
    im.move_to([x, y, 0])
    scene.add(im)
    return im


class Proto3(m.Scene):
    def construct(self):
        self.add(theme.backdrop())
        sister(self)

        kick = T("01 ／ 什么是逻辑学", 26, MUTED).to_corner(m.UL, buff=0.55)
        self.add(kick)

        head = T("理性思维的底线", 50, INK, "BOLD").move_to([0.30, 2.72, 0])
        self.add(head)

        x0, x1, y = -1.85, 2.05, 1.10
        rule = m.Line([x0, y, 0], [x1, y, 0], color=INK, stroke_width=3)
        ticks = m.VGroup()
        for i in range(16):
            x = x0 + (x1 - x0) * i / 15
            ticks.add(m.Line([x, y, 0], [x, y - (0.26 if i % 5 == 0 else 0.13), 0], color=INK, stroke_width=2))
        curve = m.FunctionGraph(lambda x: 0.42 * np.sin(1.35 * x) + 0.03, x_range=[x0, x1], color=BLUE, stroke_width=4)
        curve.move_to([0.10, y + 0.02, 0])
        self.add(rule, ticks, curve)

        l1 = T("它要求概念明确、判断准确，", 46, INK).move_to([0, -0.92, 0])
        l2 = T("但它解释不了变化的世界。", 46, ORANGE).move_to([0, -1.62, 0])
        self.add(l1, l2)

        self.wait(1.0)

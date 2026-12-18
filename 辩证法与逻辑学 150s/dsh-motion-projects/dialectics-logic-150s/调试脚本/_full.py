
"""全身版原型：上内容 / 中字幕 / 下完整立像"""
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
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets"

def T(t, s=40, c=INK, w="NORMAL"):
    return m.Text(t, font=FONT, font_size=s, color=c, weight=w)

class P(m.Scene):
    def construct(self):
        self.add(theme.backdrop())
        im = m.ImageMobject(A + r"\char-close.png", scale_to_resolution=1080)
        im.move_to(m.ORIGIN)
        self.add(im)

        self.add(T("01 ／ 什么是逻辑学", 26, MUTED).to_corner(m.UL, buff=0.55))
        self.add(T("理性思维的底线", 50, INK, "BOLD").move_to([0.05, 3.05, 0]))

        x0, x1, y = -1.85, 1.95, 1.95
        rule = m.Line([x0, y, 0], [x1, y, 0], color=INK, stroke_width=3)
        ticks = m.VGroup(*[m.Line([x, y, 0], [x, y - (0.26 if i % 5 == 0 else 0.13), 0], color=INK, stroke_width=2)
                           for i, x in enumerate(np.linspace(x0, x1, 16))])
        wave = m.FunctionGraph(lambda x: 0.38 * np.sin(1.3 * x) + 0.04, x_range=[x0, x1], color=BLUE, stroke_width=4)
        wave.move_to([0.05, y + 0.02, 0])
        self.add(rule, ticks, wave)

        self.add(T("它要求概念明确、判断准确，", 46, INK).move_to([0.05, 0.55, 0]))
        self.add(T("但它解释不了变化的世界。", 46, ORANGE).move_to([0.05, -0.09, 0]))
        self.wait(1.0)

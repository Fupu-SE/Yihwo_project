
"""白板原型：暖白板 + 墨线姐姐 + 大字幕卡"""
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


class Proto(m.Scene):
    def construct(self):
        self.add(theme.backdrop())

        sister = m.ImageMobject(ASSETS + r"\sister-close.png", scale_to_resolution=1200)
        sister.set(height=5.9)
        sister.move_to([-1.35, -2.95, 0])
        self.add(sister)

        # 章节标
        kick = T("01 ／ 什么是逻辑学", 26, MUTED).to_corner(m.UL, buff=0.55)
        self.add(kick)

        # 论点
        a = T("它是", 46, INK).move_to([0.55, 3.05, 0])
        b = T("底线", 54, ORANGE, "BOLD").next_to(a, m.RIGHT, buff=0.12)
        self.add(a, b)

        # 图形：尺子 + 曲线
        x0, x1, y = -1.35, 2.05, 1.55
        rule = m.Line([x0, y, 0], [x1, y, 0], color=INK, stroke_width=3)
        ticks = m.VGroup()
        for i in range(15):
            x = x0 + (x1 - x0) * i / 14
            ticks.add(m.Line([x, y, 0], [x, y - (0.24 if i % 5 == 0 else 0.12), 0], color=INK, stroke_width=2))
        self.add(rule, ticks)

        curve = m.FunctionGraph(lambda x: 0.30 * np.sin(1.5 * x) + 0.02, x_range=[x0, x1], color=BLUE, stroke_width=4)
        curve.move_to([0.35, y + 0.02, 0])
        self.add(curve)

        # 字幕卡
        panel = m.Rectangle(width=4.5, height=1.62, color=BOARD, stroke_width=0)
        panel.set_fill(BOARD, 0.96)
        panel.move_to([0, -3.12, 0])
        rule2 = m.Line([-2.25, -2.31, 0], [2.25, -2.31, 0], color=GHOST, stroke_width=2)
        l1 = T("逻辑学是理性思维的底线，", 44, INK).move_to([0, -2.80, 0])
        l2 = T("但底线丈量不了世界。", 44, INK).move_to([0, -3.44, 0])
        self.add(panel, rule2, l1, l2)

        self.wait(1.0)

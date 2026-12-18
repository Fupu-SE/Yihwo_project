"""真实字句在 YaHei / Noto 下的渲染对照（出 1 秒片再抽帧，看到的是编码后的样子）。"""
from __future__ import annotations

import manimgx as m

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30

PAPER = "#E9E0CC"
INK = "#14100E"
RED = "#C8102E"


class Glyph2(m.Scene):
    def construct(self) -> None:
        m.config.background_color = PAPER
        m.config.background_color = "#101417"
        # 上：深底 红字（S01 的「感到虚无」）
        head = m.Text("感到虚无", font="Microsoft YaHei", font_size=168, color=RED, weight="BOLD")
        head.move_to([0, 4.2, 0])
        self.add(head)
        head2 = m.Text("感到虚无", font="Noto Sans CJK SC", font_size=168, color=RED, weight="BOLD")
        head2.move_to([0, 2.2, 0])
        self.add(head2)
        # 下：纸底 红字（S11 的「虚无」）
        low = m.Text("虚无", font="Microsoft YaHei", font_size=200, color=RED, weight="BOLD")
        low.move_to([0, -1.0, 0])
        self.add(low)
        low2 = m.Text("虚无", font="Noto Sans CJK SC", font_size=200, color=RED, weight="BOLD")
        low2.move_to([0, -4.2, 0])
        self.add(low2)
        self.wait(1.0)

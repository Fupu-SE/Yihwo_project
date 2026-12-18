"""字形瑕疵对照：同一组字在不同字体/描边设置下的渲染。"""
from __future__ import annotations

import manimgx as m

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#E9E0CC"

RED = "#C8102E"
INK = "#14100E"


class Glyph(m.Scene):
    def construct(self) -> None:
        rows = [
            ("Noto 默认", m.Text("虚无", font="Noto Sans CJK SC", font_size=200, color=RED, weight="BOLD")),
            ("Noto stroke0", m.Text("虚无", font="Noto Sans CJK SC", font_size=200, color=RED, weight="BOLD", stroke_width=0)),
            ("YaHei", m.Text("虚无", font="Microsoft YaHei", font_size=200, color=RED, weight="BOLD")),
            ("SimHei", m.Text("虚无", font="SimHei", font_size=200, color=RED, weight="BOLD")),
        ]
        for i, (name, text) in enumerate(rows):
            text.move_to([0, 4.5 - i * 3.0, 0])
            self.add(text)
            self.add(m.Text(name, font="Microsoft YaHei", font_size=40, color=INK).move_to([0, 5.6 - i * 3.0, 0]))
        self.wait(1.0)

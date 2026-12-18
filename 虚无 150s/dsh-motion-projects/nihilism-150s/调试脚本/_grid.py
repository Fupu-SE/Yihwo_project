"""坐标标定：确认 1080x1920 下可视坐标系的实际边界。"""
from __future__ import annotations

import manimgx as m

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#E9E0CC"

FONT = "Noto Sans CJK SC"


class Grid(m.Scene):
    def construct(self) -> None:
        for y in (-6, -4, -2, 0, 2, 4, 6):
            line = m.Line([-4, y, 0], [4, y, 0], color="#C8102E", stroke_width=3)
            self.add(line)
            self.add(m.Text(str(y), font=FONT, font_size=28, color="#14100E").move_to([-3.6, y + 0.28, 0]))
        for x in (-3, 0, 3):
            self.add(m.Line([x, -7.2, 0], [x, 7.2, 0], color="#14100E", stroke_width=2))
        self.add(m.Rectangle(width=8.0, height=14.22, color="#14100E", stroke_width=4))
        box = m.Rectangle(width=7.6, height=13.8, color="#14100E", stroke_width=2)
        self.add(box)
        self.add(m.Text("1080x1920 / 8 x 14.22", font=FONT, font_size=34, color="#14100E").move_to([0, 0, 0]))
        self.wait(1.0)

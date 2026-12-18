
import manimgx as m
m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#F6F0E4"

class M(m.Scene):
    def construct(self):
        for i, s in enumerate([40, 60, 80]):
            t = m.Text("一二三四五六七", font="Noto Sans CJK SC", font_size=s, color="#17130F")
            t.move_to([0, 4.0 - i * 4.0, 0])
            self.add(t)
        self.wait(0.2)

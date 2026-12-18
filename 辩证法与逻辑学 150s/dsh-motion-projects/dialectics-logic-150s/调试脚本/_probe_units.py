
import manimgx as m
m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#17130F"

class Probe(m.Scene):
    def construct(self):
        r = m.Rectangle(width=4.5, height=8.0, color="#E0303B", stroke_width=6)
        d3 = m.Dot([0, 3.0, 0], radius=0.12, color="#FFC93C")
        d7 = m.Dot([0, 7.0, 0], radius=0.12, color="#1E9C8A")
        lab = m.Text("4.5 x 8", font="Noto Sans CJK SC", font_size=60, color="#F6F0E4").move_to([0, -3.5, 0])
        self.add(r, d3, d7, lab)
        self.wait(0.2)

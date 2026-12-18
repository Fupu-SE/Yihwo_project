import manimgx as m

class Main(m.Scene):
    def construct(self):
        m.config.pixel_width = 1080
        m.config.pixel_height = 1920
        m.config.background_color = m.ManimColor("#E8E0CC")
        self.add(m.Rectangle(width=6, height=2, fill_color=m.ManimColor("#C42B22"), fill_opacity=1, stroke_width=0))
        self.wait(1.0)

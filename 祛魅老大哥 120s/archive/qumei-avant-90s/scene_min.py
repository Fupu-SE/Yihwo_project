import manimgx as m

class Main(m.Scene):
    def construct(self):
        m.config.pixel_width = 1080
        m.config.pixel_height = 1920
        m.config.background_color = m.ManimColor("#E8E0CC")
        t = m.Text("老大哥", font="Noto Sans CJK SC", font_size=180, weight="BOLD", color=m.ManimColor("#0E0C0A"))
        self.add(t)
        self.wait(1.0)

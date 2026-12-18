import manimgx as m
m.config.pixel_width = 1920
m.config.pixel_height = 1080
m.config.background_color = "#F1E8D6"
from pathlib import Path
A = Path(__file__).resolve().parent / "assets"
class Probe(m.Scene):
    def construct(self):
        r = m.Rectangle(width=400/135.0, height=400/135.0, color='#16130F', stroke_width=0)
        r.set_fill('#16130F', 1.0)
        r.move_to([-4.0, 0, 0])
        self.add(r)
        im = m.ImageMobject(str(A / 'mug_ji.png'))
        im.scale((400/135.0) / im.width)
        im.move_to([4.0, 0, 0])
        self.add(im)
        print('rect400', r.width, 'img400', im.width)
        self.wait(1)

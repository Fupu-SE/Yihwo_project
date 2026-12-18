
import sys
sys.path.insert(0, r"C:\Users\24283\.dsh\profiles\desktop\node_modules\dsh-motion\styles\whiteboard")
import manimgx as m
import theme
m.config.pixel_width = 1080
m.config.pixel_height = 1920
theme.apply_config()
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets\bust-close.png"

class Probe2(m.Scene):
    def construct(self):
        a = m.ImageMobject(A, scale_to_resolution=1200)
        a.move_to([-1.1, 2.0, 0])
        b = m.ImageMobject(A, scale_to_resolution=1200)
        b.scale(2.0 / b.height)
        b.move_to([1.1, 2.0, 0])
        self.add(a, b)
        self.wait(0.5)


import sys
sys.path.insert(0, r"C:\Users\24283\.dsh\profiles\desktop\node_modules\dsh-motion\styles\whiteboard")
import manimgx as m
import theme
m.config.pixel_width = 1080
m.config.pixel_height = 1920
theme.apply_config()
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets\bust-close.png"

class Cal(m.Scene):
    def construct(self):
        self.add(theme.backdrop())
        for i, target in enumerate([1.6, 2.4, 3.2]):
            im = m.ImageMobject(A, scale_to_resolution=1200)
            im.scale(target / im.height)
            x = -1.4 + i * 1.4
            im.move_to([x, 0.6, 0])
            box = m.Rectangle(width=im.width, height=im.height, color=theme.ORANGE, stroke_width=2)
            box.move_to([x, 0.6, 0])
            self.add(box, im)
            self.add(m.Text(f"{target}", font="Noto Sans CJK SC", font_size=28,
                            color=theme.INK).move_to([x, 0.6 - im.height / 2 - 0.3, 0]))
        self.wait(1.0)

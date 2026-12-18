
import manimgx as m
from pathlib import Path
m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#17130F"
A = Path(r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets")


def fld(c):
    r = m.Rectangle(width=8.5, height=14.7, color=c, stroke_width=0)
    r.set_fill(c, 1.0)
    return r


class Z(m.Scene):
    def construct(self):
        ch = m.ImageMobject(str(A / "char-close.png"), scale_to_resolution=1080)
        ch.move_to(m.ORIGIN)
        f1 = fld("#F6F0E4")
        self.add(f1, ch)
        self.wait(0.5)            # t=0.5 应看到人
        self.remove(f1, ch)
        f2 = fld("#1E9C8A")
        self.add(f2)
        self.wait(0.5)            # t=1.0 只有绿底
        self.add(ch)              # 再把人加回来（同样的顺序）
        self.wait(0.5)            # t=1.5 应再看到人
        self.add(m.Text("测试", font="Noto Sans CJK SC", font_size=60, color="#FFFFFF").move_to([0, 3.0, 0]))
        self.wait(0.5)

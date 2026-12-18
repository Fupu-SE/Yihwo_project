
from __future__ import annotations
import manimgx as m
m.config.pixel_width = 1080
m.config.pixel_height = 1920
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets\bust-close.png"

class Dbg2(m.Scene):
    def construct(self):
        im = m.ImageMobject(A, scale_to_resolution=1200)
        out = []
        out.append(f"init h={im.height} w={im.width}")
        im.scale(3.0 / im.height)
        out.append(f"scaled h={im.height} w={im.width}")
        im.move_to([0, 0, 0])
        out.append(f"center={im.get_center()} top={im.get_top()} bottom={im.get_bottom()}")
        open(r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\调试脚本\_dbg.txt", "w", encoding="utf-8").write("\n".join(out))
        self.add(im)
        self.wait(0.5)

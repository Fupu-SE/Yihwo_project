
from __future__ import annotations
import sys
sys.path.insert(0, r"C:\Users\24283\.dsh\profiles\desktop\node_modules\dsh-motion\styles\whiteboard")
import manimgx as m
m.config.pixel_width = 1080
m.config.pixel_height = 1920
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets\bust-close.png"

class Dbg(m.Scene):
    def construct(self):
        im = m.ImageMobject(A, scale_to_resolution=1200)
        print("HEIGHT", im.height, "WIDTH", im.width)
        im.set(height=3.0)
        print("AFTER SET", im.height, "WIDTH", im.width)
        im.scale(3.0 / im.height)
        print("AFTER SCALE", im.height, im.width)
        self.add(im)
        self.wait(0.5)

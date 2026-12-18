
import sys
import numpy as np
sys.path.insert(0, r"C:\Users\24283\.dsh\profiles\desktop\node_modules\dsh-motion\styles\whiteboard")
import manimgx as m
import theme
m.config.pixel_width = 1080
m.config.pixel_height = 1920
theme.apply_config()

class Map(m.Scene):
    def construct(self):
        self.add(theme.backdrop())
        w, h = 1080, 1920
        a = np.zeros((h, w, 4), dtype=np.uint8)
        # 已知位置的方块：x 100..300, y 200..400（图像坐标，从左上算）
        a[200:400, 100:300] = [220, 60, 40, 255]
        a[1200:1500, 700:1000] = [40, 90, 200, 255]
        im = m.ImageMobject(a, scale_to_resolution=min(w, h))
        im.move_to(m.ORIGIN)
        self.add(im)
        self.wait(0.5)

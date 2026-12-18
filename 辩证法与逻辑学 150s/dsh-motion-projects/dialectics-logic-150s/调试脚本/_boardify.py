
# 给姐姐做"白板体"：墨线描边 + 轻投影，让她像被画在板上的角色
from PIL import Image, ImageFilter
import numpy as np, os

SRC = r"D:\视频\林枫熠火（姐姐）视频制作\素材库"
OUT = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets"
os.makedirs(OUT, exist_ok=True)
INK = (35, 38, 44, 255)

def boardify(name):
    im = Image.open(os.path.join(SRC, name)).convert("RGBA")
    a = im.getchannel("A")
    dil = a.filter(ImageFilter.MaxFilter(9))
    outline = Image.eval(Image.merge("L", (dil,)).split()[0], lambda v: 255 if v > 8 else 0)
    # outline mask = dil minus original alpha
    ol = np.array(dil, dtype=np.int16) - np.array(a, dtype=np.int16)
    ol = np.clip(ol * 4, 0, 255).astype(np.uint8)
    ink_layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ink_layer.putalpha(Image.fromarray(ol))
    ink_solid = Image.new("RGBA", im.size, INK)
    ink_solid.putalpha(Image.fromarray(ol))
    # shadow
    sh = a.filter(ImageFilter.GaussianBlur(9))
    sh = sh.point(lambda v: int(v * 0.30))
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    shadow.putalpha(sh)
    canvas = Image.new("RGBA", im.size, (0, 0, 0, 0))
    canvas.alpha_composite(shadow, (0, 7))
    canvas.alpha_composite(ink_solid)
    canvas.alpha_composite(im)
    return canvas

for src, dst in [("姐-闭嘴.png", "sister-close.png"), ("姐-张嘴.png", "sister-open.png")]:
    img = boardify(src)
    img.save(os.path.join(OUT, dst))
    print("ok", dst, img.size)

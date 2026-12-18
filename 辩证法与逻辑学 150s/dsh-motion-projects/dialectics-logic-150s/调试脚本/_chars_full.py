
# 全身完整：1080x1920 透明画布，人物底边贴画面底，完整不裁
from PIL import Image
import os
W, H = 1080, 1920
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets"

BODY_H = 840          # = 3.5 单位（1 单位 = 240px）
CX = 540

def build(src, dst):
    im = Image.open(os.path.join(A, src)).convert("RGBA")
    k = BODY_H / im.height
    nw = int(round(im.width * k))
    im = im.resize((nw, BODY_H), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    left = int(CX - nw / 2)
    canvas.alpha_composite(im, (left, H - BODY_H))
    canvas.save(os.path.join(A, dst))
    print(dst, "w", nw, "h", BODY_H, "left", left, "right", left + nw, "top", H - BODY_H)

build("sister-close.png", "char-close.png")
build("sister-open.png", "char-open.png")


from PIL import Image
import os
W, H = 1080, 1920
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets"
BUST_H = 612
CX = 330

def build(src, dst):
    im = Image.open(os.path.join(A, src)).convert("RGBA")
    k = BUST_H / im.height
    nw = int(round(im.width * k))
    im = im.resize((nw, BUST_H), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(im, (int(CX - nw / 2), H - BUST_H))
    canvas.save(os.path.join(A, dst))
    print(dst, nw, BUST_H, "left", int(CX - nw / 2))

build("bust-close.png", "char-close.png")
build("bust-open.png", "char-open.png")

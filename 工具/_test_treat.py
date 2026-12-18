
from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, math
import numpy as np
BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
OUT  = os.path.join(SRC, "_test_treat.png")
PAPER=(241,232,214); RED=(208,48,34); INK=(22,19,15)
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
def F(s):
    return ImageFont.truetype(FONT, s)

def dots(im, size, cell=3, gamma=0.92, cap=1.0):
    im = ImageOps.autocontrast(im.convert("L"), cutoff=1)
    im = im.point(lambda i: int(255*((i/255.0)**gamma))).resize(size, Image.LANCZOS)
    sw, sh = size[0]//cell, size[1]//cell
    im = im.resize((sw, sh), Image.LANCZOS)
    tile = Image.new("RGB", size, PAPER); d = ImageDraw.Draw(tile); px = im.load()
    rmax = cell*0.5*1.06
    for y in range(sh):
        for x in range(sw):
            cov = min(cap, 1.0 - px[x, y]/255.0)
            r = rmax*math.sqrt(cov)
            if r < 0.4: continue
            cx, cy = x*cell+cell/2, y*cell+cell/2
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=INK)
    return tile

def three_tone(im, size, p1=38, p2=72):
    g = im.convert("L").resize(size, Image.LANCZOS)
    a = np.array(g)
    lo, hi = np.percentile(a, p1), np.percentile(a, p2)
    out = np.zeros(a.shape+(3,), dtype=np.uint8)
    out[:] = PAPER
    out[a < hi] = RED
    out[a < lo] = INK
    return Image.fromarray(out)

def four_tone(im, size, ps=(18, 42, 66)):
    g = im.convert("L").resize(size, Image.LANCZOS)
    a = np.array(g)
    t1, t2, t3 = [np.percentile(a, p) for p in ps]
    out = np.zeros(a.shape+(3,), dtype=np.uint8); out[:] = PAPER
    out[a < t3] = (222, 140, 120)
    out[a < t2] = RED
    out[a < t1] = INK
    return Image.fromarray(out)

jobs = [
    ("沙皇_宪兵熊猫眼.jpg", (52, 26, 332, 371), "沙皇"),
    ("梅特涅_女装.jpg",   (268, 80, 648, 548), "梅特涅"),
    ("基佐_金币眼.jpg",   (88, 56, 428, 475), "基佐"),
]
TW, TH = 300, 370
sheet = Image.new("RGB", (len(jobs)*(TW+16)+16, TH*3+90), (250,247,240))
d = ImageDraw.Draw(sheet)
for ci, (n, box, label) in enumerate(jobs):
    im = Image.open(os.path.join(SRC, n)).convert("RGB").crop(box)
    x = 16 + ci*(TW+16)
    d.text((x, 8), label, font=F(20), fill=(0,0,0))
    for ri, fn in enumerate([dots, three_tone, four_tone]):
        t = fn(im, (TW, TH))
        y = 44 + ri*(TH+12)
        sheet.paste(t, (x, y))
        d.rectangle([x, y, x+TW-1, y+TH-1], outline=(0,0,0), width=1)
        d.text((x+6, y+6), fn.__name__, font=F(16), fill=(255,255,255) if ri==0 else (0,0,0))
sheet.save(OUT, quality=92)
print("ok")


from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, math
import numpy as np

BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
OUT  = os.path.join(SRC, "_试印_三联_横版.png")
W, H = 1920, 1080
PAPER=(241,232,214); RED=(208,48,34); INK=(22,19,15); GRAY=(141,133,120)
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"

def F(size, weight="Black"):
    f = ImageFont.truetype(FONT, size)
    try: f.set_variation_by_name(weight)
    except Exception: pass
    return f

def tracked(d, xy, s, f, fill, tr=0):
    x, y = xy
    for c in s:
        d.text((x, y), c, font=f, fill=fill, anchor="ls")
        x += d.textlength(c, font=f) + tr
    return x

def halftone(path, box, size, cell=3, gamma=0.92):
    im = Image.open(path).convert("L").crop(box)
    im = ImageOps.autocontrast(im, cutoff=1)
    im = im.point(lambda i: int(255*((i/255.0)**gamma)))
    im = im.resize(size, Image.LANCZOS)
    sw, sh = max(1, size[0]//cell), max(1, size[1]//cell)
    sw, sh = size[0]//cell, size[1]//cell
    im = im.resize((sw, sh), Image.LANCZOS)
    tile = Image.new("RGB", size, PAPER)
    d = ImageDraw.Draw(tile); px = im.load()
    rmax = cell*0.5*1.06
    for y in range(sh):
        for x in range(sw):
            cov = 1.0 - px[x, y]/255.0
            r = rmax*math.sqrt(cov)
            if r < 0.4: continue
            cx, cy = x*cell+cell/2, y*cell+cell/2
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=INK)
    return tile

def paper_ground():
    arr = np.full((H, W, 3), PAPER, dtype=np.float32)
    sm = np.random.default_rng(7).normal(0, 3.2, (H//8, W//8)).astype(np.float32)
    m = np.array(Image.fromarray(((sm-sm.min())/(np.ptp(sm)+1e-6)*255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32)
    arr += (m-128)[..., None]*0.04
    arr += np.random.default_rng(3).normal(0, 1.8, (H, W)).astype(np.float32)[..., None]*0.35
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

img = paper_ground(); d = ImageDraw.Draw(img)

d.rectangle([0, 0, W, 88], fill=INK)
f = F(26, "Regular")
tracked(d, (96, 58), "0 2  ／  围  剿", f, PAPER, 2)
d.text((W-96, 58), "1 8 4 8 · 伦 敦", font=f, fill=PAPER, anchor="rs")

PW, PH, GAP = 520, 640, 24
x0 = (W - (PW*3 + GAP*2))//2
y0 = 150
panels = [
    (os.path.join(SRC, "沙皇_宪兵熊猫眼.jpg"),   "尼古拉一世", "欧洲宪兵", "01", (52, 26, 332, 371)),
    (os.path.join(SRC, "梅特涅_女装.jpg"),       "梅特涅",     "蝴蝶大臣", "02", (268, 80, 648, 548)),
    (os.path.join(SRC, "基佐_金币眼.jpg"),       "基佐",       "发财吧",   "03", (88, 56, 428, 475)),
]
for i, (p, name, tag, num, box) in enumerate(panels):
    x = x0 + i*(PW+GAP); y = y0
    t = halftone(p, box, (PW, PH), 3)
    img.paste(t, (x, y))
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x+PW-1, y+PH-1], outline=INK, width=2)
    bw = 74
    d.rectangle([x, y, x+bw, y+PH], fill=RED)
    fc = F(52, "Black"); yy = y+40
    for ch in name:
        d.text((x+bw/2, yy), ch, font=fc, fill=PAPER, anchor="ma")
        yy += 60
    d.rectangle([x, y+PH-50, x+PW, y+PH], fill=INK)
    d.text((x+bw+16, y+PH-34), tag, font=F(26, "Bold"), fill=PAPER, anchor="lm")
    d.text((x+PW-16, y+PH-34), num, font=F(26, "Bold"), fill=PAPER, anchor="rm")

d = ImageDraw.Draw(img)
yl = 862
tracked(d, (96, yl), "0 3  ／  原 句 重 排", F(24, "Regular"), INK, 2)
d.line([(96, yl+18), (96+330, yl+18)], fill=INK, width=3)
fb = F(86, "Black")
x = tracked(d, (96, yl+108), "沙皇、", fb, INK, 2)
tracked(d, (x, yl+108), "梅特涅和基佐", fb, RED, 2)
d.text((96, yl+172), "原句作「教皇和沙皇、梅特涅和基佐」——本季先做后三位。", font=F(22, "Regular"), fill=GRAY, anchor="ls")

d.rectangle([W-96-560, yl+92, W-96, yl+110], fill=RED)
tracked(d, (W-96-560, yl+148), "↓ 三 条 带 压 成 一 条 缝", F(20, "Regular"), GRAY, 1)
d.ellipse([W-96-30, yl+66, W-96-6, yl+92], fill=INK)

d.text((W-96, H-40), "试印 · 非成片帧", font=F(18, "Regular"), fill=GRAY, anchor="rs")
img.convert("RGB").save(OUT, quality=95)
print("ok", OUT)
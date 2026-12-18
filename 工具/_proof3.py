
from PIL import Image, ImageDraw, ImageFont
import os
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

def three_tone(im, size, p1=38, p2=72):
    from PIL import ImageFilter
    g = im.convert("L").resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.1))
    a = np.array(g)
    lo, hi = np.percentile(a, p1), np.percentile(a, p2)
    out = np.full(a.shape+(3,), PAPER, dtype=np.uint8)
    out[a < hi] = RED
    out[a < lo] = INK
    return Image.fromarray(out)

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

IW, IH, BAR, GAPB, GAP = 470, 640, 74, 6, 24
PW = BAR + GAPB + IW
x0 = (W - (PW*3 + GAP*2))//2
y0 = 140
panels = [
    ("沙皇_宪兵熊猫眼.jpg", "尼古拉一世", "欧洲宪兵", "01", (52, 26, 332, 371), 38, 72),
    ("梅特涅_女装.jpg",     "梅特涅",     "蝴蝶大臣", "02", (268, 80, 648, 548), 55, 90),
    ("基佐_金币眼.jpg",     "基佐",       "发财吧",   "03", (88, 56, 428, 475), 38, 72),
]
for i, (n, name, tag, num, box, p1, p2) in enumerate(panels):
    x = x0 + i*(PW+GAP); y = y0
    im = Image.open(os.path.join(SRC, n)).convert("RGB").crop(box)
    tone = three_tone(im, (IW, IH), p1, p2)
    img.paste(tone, (x+BAR+GAPB, y))
    d = ImageDraw.Draw(img)
    d.rectangle([x+BAR+GAPB, y, x+BAR+GAPB+IW-1, y+IH-1], outline=INK, width=2)
    d.rectangle([x, y, x+BAR-1, y+IH-1], fill=RED)
    fc = F(50, "Black"); yy = y+42
    for ch in name:
        d.text((x+BAR/2-1, yy), ch, font=fc, fill=PAPER, anchor="ma")
        yy += 58
    d.rectangle([x+BAR+GAPB, y+IH-46, x+BAR+GAPB+IW, y+IH], fill=INK)
    d.text((x+BAR+GAPB+16, y+IH-32), tag, font=F(25, "Bold"), fill=PAPER, anchor="lm")
    d.text((x+BAR+GAPB+IW-16, y+IH-32), num, font=F(25, "Bold"), fill=PAPER, anchor="rm")

yl = 828
tracked(d, (96, yl), "0 3  ／  原 句 重 排", F(24, "Regular"), INK, 2)
d.line([(96, yl+18), (96+330, yl+18)], fill=INK, width=3)
fb = F(84, "Black")
x = tracked(d, (96, yl+104), "沙皇、", fb, INK, 2)
tracked(d, (x, yl+104), "梅特涅和基佐", fb, RED, 2)
d.text((96, yl+166), "原句作「教皇和沙皇、梅特涅和基佐」——本季先做后三位", font=F(21, "Regular"), fill=GRAY, anchor="ls")

d.rectangle([W-96-540, yl+88, W-96, yl+106], fill=RED)
tracked(d, (W-96-540, yl+142), "↓ 三 条 带 压 成 一 条 缝", F(19, "Regular"), GRAY, 1)
d.ellipse([W-96-28, yl+62, W-96-4, yl+86], fill=INK)

d.text((W-96, H-38), "试印 · 非成片帧", font=F(18, "Regular"), fill=GRAY, anchor="rs")
img.convert("RGB").save(OUT, quality=95)
print("ok")


from PIL import Image, ImageDraw, ImageFont, ImageOps
import os, math

BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
OUT  = os.path.join(SRC, "_试印_通缉板.png")
W, H = 1080, 1920
PAPER=(241,232,214); RED=(208,48,34); INK=(22,19,15); GRAY=(141,133,120); YEL=(226,168,43)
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

def halftone(path, box, size, cell=3, gamma=1.05):
    im = Image.open(path).convert("L").crop(box)
    im = ImageOps.autocontrast(im).resize(size, Image.LANCZOS)
    sw, sh = max(1, size[0]//cell), max(1, size[1]//cell)
    small = im.resize((sw, sh), Image.LANCZOS)
    tile = Image.new("RGB", size, PAPER)
    d = ImageDraw.Draw(tile); px = small.load()
    rmax = cell*0.74
    for y in range(sh):
        for x in range(sw):
            cov = (1.0 - px[x, y]/255.0) ** gamma
            r = rmax*math.sqrt(cov)
            if r < 0.4: continue
            cx, cy = x*cell+cell/2, y*cell+cell/2
            d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=INK)
    return tile

def paper_ground():
    import numpy as np
    arr = np.full((H, W, 3), PAPER, dtype=np.float32)
    small = np.random.default_rng(7).normal(0, 3.2, (H//8, W//8)).astype(np.float32)
    m = np.array(Image.fromarray(((small-small.min())/(np.ptp(small)+1e-6)*255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32)
    arr += (m-128)[..., None]*0.04
    arr += np.random.default_rng(3).normal(0, 1.8, (H, W)).astype(np.float32)[..., None]*0.35
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")

def reg_marks(d, col, m=42, L=24):
    for x, y in [(m, m), (W-m, m), (m, H-m), (W-m, H-m)]:
        d.line([(x-L, y), (x+L, y)], fill=col, width=2)
        d.line([(x, y-L), (x, y+L)], fill=col, width=2)

img = paper_ground(); d = ImageDraw.Draw(img)

# header
d.rectangle([0, 0, W, 104], fill=INK)
f = F(26, "Regular")
tracked(d, (64, 68), "0 2  ／  围  剿", f, PAPER, 2)
d.text((W-64, 68), "1 8 4 8 · 伦 敦", font=f, fill=PAPER, anchor="rs")

M, GAP = 84, 16
TS = (W - M*2 - GAP)//2
x1, x2 = M, M+TS+GAP
y1, y2 = 232, 232+TS+GAP
tiles = [
    (x1, y1, os.path.join(SRC, "梅特涅_女装.jpg"),      (150,110,700,660), "梅特涅",   "蝴蝶大臣", "01"),
    (x2, y1, os.path.join(SRC, "沙皇_宪兵熊猫眼.jpg"),   (60,55,400,395),   "尼古拉一世", "欧洲宪兵", "02"),
    (x1, y2, os.path.join(SRC, "基佐_金币眼.jpg"),       (80,55,450,425),   "基佐",     "发财吧",   "03"),
]
for x, y, p, box, name, tag, num in tiles:
    t = halftone(p, box, (TS, TS), 3)
    img.paste(t, (x, y))
    d = ImageDraw.Draw(img)
    d.rectangle([x, y, x+TS-1, y+TS-1], outline=INK, width=2)
    # name bar
    bw = 62
    d.rectangle([x, y, x+bw, y+TS], fill=RED)
    fc = F(42, "Black")
    yy = y + 30
    for ch in name:
        d.text((x+bw/2, yy), ch, font=fc, fill=PAPER, anchor="ma")
        yy += 50
    # caption strip
    d.rectangle([x, y+TS-44, x+TS, y+TS], fill=INK)
    d.text((x+bw+14, y+TS-30), tag, font=F(22, "Bold"), fill=PAPER, anchor="lm")
    d.text((x+TS-14, y+TS-30), num, font=F(22, "Bold"), fill=PAPER, anchor="rm")

# 04 placeholder: 通谕当脸
x, y = x2, y2
d = ImageDraw.Draw(img)
d.rectangle([x, y, x+TS, y+TS], fill=INK)
cx, cy = x+TS//2, y+TS//2-30
d.rectangle([cx-120, cy-150, cx+120, cy+150], fill=INK, outline=PAPER, width=2)
d.rectangle([cx-16, cy-130, cx+16, cy+130], fill=RED)
d.rectangle([cx-100, cy-42, cx+100, cy-10], fill=RED)
tracked(d, (x+24, y+TS-90), "M I R A R I   V O S", F(20, "Regular"), PAPER, 1)
d.text((x+24, y+TS-64), "MDCCCXXXII", font=F(18, "Regular"), fill=GRAY, anchor="ls")
d.rectangle([x, y+TS-44, x+TS, y+TS], fill=RED)
d.text((x+76, y+TS-30), "诅咒现代", font=F(22, "Bold"), fill=PAPER, anchor="lm")
d.text((x+TS-14, y+TS-30), "04", font=F(22, "Bold"), fill=PAPER, anchor="rm")
d.rectangle([x, y, x+62, y+TS], fill=RED)
yy = y+30
for ch in "教皇":
    d.text((x+31, yy), ch, font=F(42, "Black"), fill=INK, anchor="ma")
    yy += 50

# 03 block: 原句重排
d = ImageDraw.Draw(img)
tracked(d, (M, 1268), "0 3  ／  原 句 重 排", F(24, "Regular"), INK, 2)
d.line([(M, 1286), (M+300, 1286)], fill=INK, width=3)
fb = F(66, "Black")
tracked(d, (M, 1386), "教皇和沙皇、", fb, INK, 2)
tracked(d, (M, 1470), "梅特涅和基佐", fb, RED, 2)
d.text((M, 1540), "旧欧洲的一切势力，都联合起来了。", font=F(26, "Regular"), fill=GRAY, anchor="ls")
d.text((W-M, 1540), "《共产党宣言》1848", font=F(22, "Regular"), fill=GRAY, anchor="rs")

# 挤压目标：一条红杠
d.rectangle([M, 1680, W-M, 1698], fill=RED)
tracked(d, (M, 1740), "↓ 四 条 带 压 成 一 条 缝", F(20, "Regular"), GRAY, 1)

# 幽灵墨点提示
d.ellipse([W-M-26, 1640, W-M-2, 1664], fill=INK)

reg_marks(d, INK)
d.text((W-84, H-56), "试印 · 非成片帧", font=F(18, "Regular"), fill=GRAY, anchor="rs")
img.convert("RGB").save(OUT, quality=95)
print("ok", OUT)

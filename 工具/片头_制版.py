
# -*- coding: utf-8 -*-
"""片头制版：三色照片 / 姐姐墨线圆像 / 纸底。只产出 PNG，不渲染视频。"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
SIS  = os.path.join(BASE, "素材库", "姐-闭嘴.png")
PROJ = os.path.join(BASE, "共产党宣言人物志 片头 15s", "dsh-motion-projects", "manifesto-cast-open-15s")
AS   = os.path.join(PROJ, "assets")
os.makedirs(AS, exist_ok=True)
PAPER = (241, 232, 214); RED = (208, 48, 34); INK = (22, 19, 15)

def three_tone(im, size, p1, p2, blur=2.0):
    g = im.convert("L").resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    a = np.array(g)
    lo, hi = np.percentile(a, p1), np.percentile(a, p2)
    out = np.full(a.shape + (3,), PAPER, dtype=np.uint8)
    out[a < hi] = RED
    out[a < lo] = INK
    return Image.fromarray(out)

def mug(name, box, p1, p2, out):
    im = Image.open(os.path.join(SRC, name)).convert("RGB").crop(box)
    three_tone(im, (920, 1280), p1, p2).save(os.path.join(AS, out))
    print("mug", out)

mug("梅特涅_女装.jpg",   (220, 60, 670, 686), 50, 85, "mug_met.png")
mug("基佐_金币眼.jpg",   (88, 50, 428, 523),  38, 72, "mug_ji.png")
mug("沙皇_宪兵熊猫眼.jpg", (52, 20, 332, 410),  38, 72, "mug_sha.png")

# 姐姐：墨线双色圆像（她是我们的人，不进红色）
im = Image.open(SIS).convert("RGBA").crop((225, 5, 715, 495)).resize((640, 640), Image.LANCZOS)
rgb, alpha = im.convert("RGB"), im.getchannel("A")
g = rgb.convert("L").filter(ImageFilter.GaussianBlur(1.0))
dark = np.array(g) < 120
canvas = np.full((640, 640, 4), PAPER + (255,), dtype=np.uint8)
canvas[dark] = INK + (255,)
out = Image.fromarray(canvas)
mask = Image.new("L", (640, 640), 0)
ImageDraw.Draw(mask).ellipse([0, 0, 639, 639], fill=255)
out.putalpha(ImageChops.multiply(alpha, mask))
out.save(os.path.join(AS, "sister_circle.png"))
print("sister ok")

# 纸底
W, H = 1920, 1080
arr = np.full((H, W, 3), PAPER, dtype=np.float32)
sm = np.random.default_rng(7).normal(0, 3.2, (H // 8, W // 8)).astype(np.float32)
m2 = np.array(Image.fromarray(((sm - sm.min()) / (np.ptp(sm) + 1e-6) * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), dtype=np.float32)
arr += (m2 - 128)[..., None] * 0.04
arr += np.random.default_rng(3).normal(0, 1.8, (H, W)).astype(np.float32)[..., None] * 0.35
Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(os.path.join(AS, "paper.png"))
print("paper ok")

# 校对拼版
sheet = Image.new("RGB", (920*3 + 40, 1280 + 40), (250, 247, 240))
for i, n in enumerate(["mug_met.png", "mug_ji.png", "mug_sha.png"]):
    sheet.paste(Image.open(os.path.join(AS, n)), (10 + i*(920+10), 10))
sheet.save(os.path.join(AS, "_check_mugs.png"))
print("ok")
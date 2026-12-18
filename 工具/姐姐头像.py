
import numpy as np
from PIL import Image, ImageDraw
SRC = r"D:\视频\林枫熠火（姐姐）视频制作\素材库\姐-闭嘴.png"
OUT = r"D:\视频\林枫熠火（姐姐）视频制作\共产党宣言人物志 片头 15s\dsh-motion-projects\manifesto-cast-open-15s\assets\sister_avatar.png"
PAPER = (241, 232, 214)
INK = (22, 19, 15)
im = Image.open(SRC).convert("RGBA")
a = np.array(im.getchannel("A"))
if a.min() > 250:
    rgb = np.array(im.convert("RGB")).astype(np.int16)
    white = (rgb[..., 0] > 240) & (rgb[..., 1] > 240) & (rgb[..., 2] > 240)
    im.putalpha(Image.fromarray(np.where(white, 0, 255).astype(np.uint8)))
crop = im.crop((190, 70, 810, 690)).resize((720, 720), Image.LANCZOS)
mask = Image.new("L", (720, 720), 0)
ImageDraw.Draw(mask).ellipse([0, 0, 719, 719], fill=255)
alpha = Image.composite(crop.getchannel("A"), Image.new("L", (720, 720), 0), mask)
canvas = Image.new("RGBA", (760, 760), (0, 0, 0, 0))
d = ImageDraw.Draw(canvas)
d.ellipse([10, 10, 749, 749], outline=PAPER + (255,), width=12)
d.ellipse([22, 22, 737, 737], fill=PAPER + (255,))
d.ellipse([22, 22, 737, 737], outline=INK + (255,), width=3)
canvas.paste(crop, (20, 20), alpha)
canvas.save(OUT)
print("ok")

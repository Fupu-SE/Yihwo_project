
import numpy as np
from PIL import Image, ImageFilter
SRC = r"D:\视频\林枫熠火（姐姐）视频制作\素材库\姐-闭嘴.png"
OUT = r"D:\视频\林枫熠火（姐姐）视频制作\共产党宣言人物志 片头 15s\dsh-motion-projects\manifesto-cast-open-15s\assets\sister_sticker.png"
PAPER = (241, 232, 214)
im = Image.open(SRC).convert("RGBA")
a = np.array(im.getchannel("A"))
if a.min() > 250:
    rgb = np.array(im.convert("RGB")).astype(np.int16)
    white = (rgb[..., 0] > 240) & (rgb[..., 1] > 240) & (rgb[..., 2] > 240)
    im.putalpha(Image.fromarray(np.where(white, 0, 255).astype(np.uint8)))
im = im.crop((80, 10, 1020, 1100))
alpha = im.getchannel("A")
w, h = im.size
pad = 12
size = (w + 2 * pad, h + 2 * pad)
pad_alpha = Image.new("L", size, 0)
pad_alpha.paste(alpha, (pad, pad))
grown = pad_alpha.filter(ImageFilter.MaxFilter(2 * pad + 1))
canvas = Image.new("RGBA", size, (0, 0, 0, 0))
canvas.paste(Image.new("RGBA", size, PAPER + (255,)), (0, 0), grown)
canvas.paste(im, (pad, pad), alpha)
canvas.save(OUT)
print("ok", size)

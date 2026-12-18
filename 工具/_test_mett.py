
from PIL import Image, ImageDraw, ImageFont
import os
import numpy as np
BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
OUT  = os.path.join(SRC, "_test_metternich.png")
PAPER=(241,232,214); RED=(208,48,34); INK=(22,19,15)
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
def F(s): return ImageFont.truetype(FONT, s)
def three_tone(im, size, p1, p2):
    g = im.convert("L").resize(size, Image.LANCZOS); a = np.array(g)
    lo, hi = np.percentile(a, p1), np.percentile(a, p2)
    out = np.full(a.shape+(3,), PAPER, dtype=np.uint8)
    out[a < hi] = RED; out[a < lo] = INK
    return Image.fromarray(out)
im = Image.open(os.path.join(SRC,"梅特涅_女装.jpg")).convert("RGB").crop((268,80,648,548))
combos = [(40,72),(50,85),(55,90),(60,94),(65,96)]
TW,TH=260,354
sheet=Image.new("RGB",(len(combos)*(TW+14)+14, TH+60),(250,247,240)); d=ImageDraw.Draw(sheet)
for i,(p1,p2) in enumerate(combos):
    t=three_tone(im,(TW,TH),p1,p2); x=14+i*(TW+14)
    sheet.paste(t,(x,40)); d.rectangle([x,40,x+TW-1,40+TH-1],outline=(0,0,0))
    d.text((x,12), f"p1={p1} p2={p2}", font=F(16), fill=(0,0,0))
sheet.save(OUT, quality=92); print("ok")

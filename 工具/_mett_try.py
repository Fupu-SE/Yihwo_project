
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
AS   = os.path.join(BASE, "共产党宣言人物志 片头 15s", "dsh-motion-projects", "manifesto-cast-open-15s", "assets")
PAPER=(241,232,214); RED=(208,48,34); INK=(22,19,15)
def tone(im, size, ps, blur=2.0):
    g = im.convert("L").resize(size, Image.LANCZOS).filter(ImageFilter.GaussianBlur(blur))
    a = np.array(g); ts=[np.percentile(a,p) for p in ps]
    out = np.full(a.shape+(3,), PAPER, dtype=np.uint8)
    out[a < ts[-1]] = RED
    if len(ts)>2: out[a < ts[-2]] = (222,140,120)
    out[a < ts[0]] = INK
    return Image.fromarray(out)
im1 = Image.open(os.path.join(SRC,"梅特涅_女装.jpg")).convert("RGB").crop((220,60,670,686))
im2 = Image.open(os.path.join(SRC,"梅特涅_女装.jpg")).convert("RGB").crop((250,70,620,585))
variants=[(im1,[50,85],"wide 3tone"),(im1,[15,45,80],"wide 4tone"),(im2,[48,88],"narrow 3tone")]
sheet=Image.new("RGB",(3*460+40,680),(250,247,240)); d=ImageDraw.Draw(sheet)
from PIL import ImageFont
f=ImageFont.truetype(r"C:\Windows\Fonts\NotoSansSC-VF.ttf",20)
for i,(src,ps,lab) in enumerate(variants):
    t=tone(src,(460,640),ps); x=10+i*470
    sheet.paste(t,(x,30)); d.text((x,6),lab,font=f,fill=(0,0,0))
sheet.save(os.path.join(AS,"_check_met.png")); print("ok")

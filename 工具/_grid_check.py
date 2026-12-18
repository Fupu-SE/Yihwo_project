
from PIL import Image, ImageDraw, ImageFont
import os
BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
SRC  = os.path.join(BASE, "素材库", "人物恶搞图")
OUT  = os.path.join(SRC, "_grid_check.png")
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
def F(s):
    f = ImageFont.truetype(FONT, s); return f
names = ["沙皇_宪兵熊猫眼.jpg", "梅特涅_女装.jpg", "基佐_金币眼.jpg"]
imgs = [Image.open(os.path.join(SRC, n)).convert("RGB") for n in names]
TH = 760
scaled = [im.resize((int(im.width*TH/im.height), TH), Image.LANCZOS) for im in imgs]
gap = 30
Wt = sum(s.width for s in scaled) + gap*(len(scaled)+1)
sheet = Image.new("RGB", (Wt, TH+60), (245,242,235))
d = ImageDraw.Draw(sheet)
x = gap
for s, n in zip(scaled, names):
    sheet.paste(s, (x, 30))
    d.rectangle([x, 30, x+s.width-1, 30+TH-1], outline=(0,0,0), width=1)
    k = TH/imgs[names.index(n)].height
    for gx in range(0, imgs[names.index(n)].width, 50):
        X = x + int(gx*k)
        d.line([(X, 30), (X, 30+TH)], fill=(255,0,255) if gx % 100 == 0 else (255,160,255), width=1)
        if gx % 100 == 0: d.text((X+2, 34), str(gx), font=F(13), fill=(200,0,120))
    for gy in range(0, imgs[names.index(n)].height, 50):
        Y = 30 + int(gy*k)
        d.line([(x, Y), (x+s.width, Y)], fill=(0,120,255) if gy % 100 == 0 else (150,200,255), width=1)
        if gy % 100 == 0: d.text((x+3, Y+1), str(gy), font=F(13), fill=(0,80,200))
    d.text((x, 4), n + "  " + str(imgs[names.index(n)].size), font=F(16), fill=(0,0,0))
    x += s.width + gap
sheet.save(OUT, quality=92)
print("ok", OUT, sheet.size)

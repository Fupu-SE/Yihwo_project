
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np, os, math

BASE = r"D:\视频\林枫熠火（姐姐）视频制作"
OUT  = os.path.join(BASE, "美学素材学习样本", "样张")
os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
PAPER=(241,232,214); RED=(208,48,34); INK=(24,22,20); GRAY=(141,133,120); YEL=(226,168,43)
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"

def F(size, weight="Black"):
    f = ImageFont.truetype(FONT, size); f.set_variation_by_name(weight); return f

def draw_tracked(d, xy, s, f, fill, tr=0):
    x,y = xy
    for c in s:
        d.text((x,y), c, font=f, fill=fill, anchor="ls")
        x += d.textlength(c, font=f) + tr
    return x

def layer(size): return Image.new("RGBA", size, (0,0,0,0))

def paste_rot(base, lay, center, angle):
    r = lay.rotate(angle, resample=Image.BICUBIC, expand=True)
    base.alpha_composite(r, (int(center[0]-r.width/2), int(center[1]-r.height/2)))

def paper_ground():
    arr = np.full((H,W,3), PAPER, dtype=np.float32)
    small = np.random.default_rng(7).normal(0,3.2,(H//8,W//8)).astype(np.float32)
    mott = np.array(Image.fromarray(((small-small.min())/(np.ptp(small)+1e-6)*255).astype(np.uint8)).resize((W,H), Image.BICUBIC), dtype=np.float32)
    arr += (mott-128)[...,None]*0.04
    arr += np.random.default_rng(3).normal(0,1.8,(H,W)).astype(np.float32)[...,None]*0.35
    return Image.fromarray(np.clip(arr,0,255).astype(np.uint8)).convert("RGBA")

def reg_marks(d, col, m=42, L=24):
    for x,y in [(m,m),(W-m,m),(m,H-m),(W-m,H-m)]:
        d.line([(x-L,y),(x+L,y)], fill=col, width=2)
        d.line([(x,y-L),(x,y+L)], fill=col, width=2)

def frame_a():
    img = paper_ground(); d = ImageDraw.Draw(img)
    d.polygon([(-40,1580),(80,1512),(470,1960),(330,1960)], fill=GRAY)
    lay = layer((1100,430)); ld = ImageDraw.Draw(lay)
    ld.rectangle([40,40,1060,390], fill=RED)
    paste_rot(img, lay, (540,570), -2.4)
    lay = layer((260,2060)); ld = ImageDraw.Draw(lay)
    ld.rectangle([60,20,200,2040], fill=INK)
    paste_rot(img, lay, (392,940), -1.1)
    d = ImageDraw.Draw(img)
    sq = Image.new("RGBA",(120,120),(0,0,0,0)); ImageDraw.Draw(sq).rectangle([30,30,90,90], fill=YEL)
    paste_rot(img, sq, (900,235), 11)
    f = F(26,"Regular")
    draw_tracked(d, (84,152), "第 一 章 ／ 所 有 制", f, INK, 2)
    d.line([(84,178),(300,178)], fill=INK, width=3)
    fnum = F(150,"Black")
    d.text((742,676), "01", font=fnum, fill=INK, anchor="ls")
    ft = F(104,"Black"); yy = 836
    for ch in "所有制":
        tw = d.textlength(ch, font=ft)
        d.text((872-tw/2, yy), ch, font=ft, fill=INK, anchor="la"); yy += 152
    ff = F(30,"Regular")
    draw_tracked(d, (528, 1810), "谁 拥 有 · 谁 分 配", ff, INK, 1)
    d.line([(528,1832),(936,1832)], fill=INK, width=2)
    reg_marks(d, INK)
    img.convert("RGB").save(os.path.join(OUT,"A-章节骨架.png"))

def portrait_circle(size):
    im = Image.open(os.path.join(BASE,"素材库","姐-张嘴.png")).convert("RGBA")
    crop = im.crop((225, 5, 715, 495)).resize((size,size), Image.LANCZOS)
    rgb, a = crop.convert("RGB"), crop.getchannel("A")
    arr = np.array(rgb).astype(np.int16)
    redm = (arr[...,0]>140)&(arr[...,0]-arr[...,1]>55)&(arr[...,0]-arr[...,2]>55)
    g = rgb.convert("L").filter(ImageFilter.GaussianBlur(0.6))
    bw = g.convert("1").convert("L").resize((size,size), Image.NEAREST)
    dark = np.array(bw) < 128
    canvas = np.full((size,size,4), PAPER+(255,), dtype=np.uint8)
    canvas[dark] = INK+(255,)
    canvas[redm] = RED+(255,)
    out = Image.fromarray(canvas)
    mask = Image.new("L",(size,size),0); ImageDraw.Draw(mask).ellipse([0,0,size-1,size-1], fill=255)
    out.putalpha(ImageChops.multiply(a, mask))
    return out

def frame_b():
    img = paper_ground(); d = ImageDraw.Draw(img)
    cx,cy,r = 285,930,255
    apex=(548,905)
    poly=[apex,(W+40,520),(W+40,1290),(520,970)]
    d.polygon(poly, fill=RED)
    d.line([apex,(W+40,520)], fill=PAPER, width=7)
    d.line([apex,(W+40,1290)], fill=PAPER, width=7)
    port = portrait_circle(r*2)
    img.alpha_composite(port, (cx-r, cy-r))
    d = ImageDraw.Draw(img)
    d.ellipse([cx-r,cy-r,cx+r,cy+r], outline=INK, width=9)
    ft=F(94,"Black"); lay=layer((460,180)); ld=ImageDraw.Draw(lay)
    x=20
    for ch in "剩余价值":
        ld.text((x,150), ch, font=ft, fill=PAPER, anchor="ls")
        x += ld.textlength(ch, font=ft)+8
    paste_rot(img, lay, (815,912), -5.5)
    d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,140], fill=INK); d.rectangle([0,H-140,W,H], fill=INK)
    f = F(30,"Regular")
    draw_tracked(d, (72,96), "02 ／ 商 品", f, PAPER, 2)
    tw = d.textlength("林枫熠火", font=f)
    d.text((W-72-tw, 96), "林枫熠火", font=f, fill=PAPER, anchor="ls")
    fb=F(27,"Regular")
    draw_tracked(d,(72,H-62),"具 体 劳 动 ／ 抽 象 劳 动", fb, PAPER, 1)
    reg_marks(d, INK)
    img.convert("RGB").save(os.path.join(OUT,"B-发声楔形.png"))

def frame_c():
    img=Image.new("RGBA",(W,H),RED+(255,)); d=ImageDraw.Draw(img)
    d.line([(-20,1660),(W+20,1520)], fill=INK, width=30)
    d.rectangle([0,0,W,104], fill=INK); d.rectangle([0,H-104,W,H], fill=INK)
    d.rectangle([64,150,W-64,H-150], outline=PAPER, width=2)
    f=F(24,"Regular")
    draw_tracked(d,(64,72),"И З Д А Н И Е ／ 引 文", f, PAPER, 2)
    d.text((W-64,72),"列 宁 · 1 9 2 0", font=f, fill=PAPER, anchor="rs")
    lay=layer((1200,900)); ld=ImageDraw.Draw(lay)
    lines=[("共产主义",162),("＝ 苏维埃政权",112),("＋ 全国电气化",112)]
    y=300
    for s,size in lines:
        ff=F(size,"Black"); x=90
        for ch in s:
            ld.text((x,y),ch,font=ff,fill=PAPER,anchor="ls")
            x+=ld.textlength(ch,font=ff)+4
        y+=int(size*1.08)
    paste_rot(img, lay, (560,1060), -3.2)
    d=ImageDraw.Draw(img)
    reg_marks(d, PAPER)
    img.convert("RGB").save(os.path.join(OUT,"C-引文海报.png"))

for fn in (frame_a,frame_b,frame_c): fn()
print("ok")

# ---- contact sheet ----
names = ["A-章节骨架.png","B-发声楔形.png","C-引文海报.png"]
caps  = ["A  章节骨架：轴 / 横杠 / 竖排标题","B  发声楔形：声音变成载词的形状","C  引文海报：整屏切换的引用语法"]
pad, cw, ch = 40, 540, 960
sheet = Image.new("RGB",(pad*4+cw*3, ch+pad*2+70),(250,247,240))
sd = ImageDraw.Draw(sheet)
for i,(n,c) in enumerate(zip(names,caps)):
    im = Image.open(os.path.join(OUT,n)).resize((cw,ch), Image.LANCZOS)
    x = pad+i*(cw+pad)
    sheet.paste(im,(x, pad))
    sd.text((x, pad+ch+34), c, font=F(22,"Medium"), fill=(60,56,50), anchor="lm")
sheet.save(os.path.join(OUT,"_三张样张.png"))
print("sheet ok")
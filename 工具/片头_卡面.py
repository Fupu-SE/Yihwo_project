
import os
from PIL import Image, ImageDraw, ImageFont
A = r"D:\视频\林枫熠火（姐姐）视频制作\共产党宣言人物志 片头 15s\dsh-motion-projects\manifesto-cast-open-15s\assets"
FONT = r"C:\Windows\Fonts\NotoSansSC-VF.ttf"
PAPER = (241, 232, 214); RED = (208, 48, 34); INK = (22, 19, 15)
CW, CH, BAR = 680, 940, 112
FACES = [("mug_met.png", "梅特涅"), ("mug_ji.png", "基佐"), ("mug_sha.png", "尼古拉一世")]

def font(size, weight="Black"):
    f = ImageFont.truetype(FONT, size)
    try:
        f.set_variation_by_name(weight)
    except Exception:
        pass
    return f

for idx, (asset, name) in enumerate(FACES):
    face = Image.new("RGB", (CW, CH), RED)
    ph = Image.open(os.path.join(A, asset)).convert("RGB")
    target_w = CW - BAR
    ratio = target_w / CH
    w, h = ph.size
    cw = int(h * ratio)
    if cw <= w:
        x0 = (w - cw) // 2
        ph = ph.crop((x0, 0, x0 + cw, h))
    ph = ph.resize((target_w, CH), Image.LANCZOS)
    face.paste(ph, (BAR, 0))
    d = ImageDraw.Draw(face)
    d.rectangle([BAR, 0, CW - 1, CH - 1], outline=INK, width=5)
    d.rectangle([0, 0, BAR - 1, CH - 1], fill=RED)
    f = font(44, "Black")
    step = 56
    top = (CH - step * len(name)) // 2
    for j, ch in enumerate(name):
        d.text((BAR // 2, top + j * step + step // 2), ch, font=f, fill=PAPER, anchor="mm")
    face.save(os.path.join(A, "card%d.png" % idx))
    sw = CW // 8
    for s in range(8):
        face.crop((s * sw, 0, (s + 1) * sw, CH)).save(os.path.join(A, "card%d_%d.png" % (idx, s)))
print("ok")

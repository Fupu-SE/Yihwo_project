# -*- coding: utf-8 -*-
"""方案 E：维也纳宫廷剧场海报 —— 早期女装大佬，梅特涅 (4:3)."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT = ROOT / "out"

S = 2
W, H = 1440, 1080
SW, SH = W * S, H * S
FONT_BD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_R = "C:/Windows/Fonts/msyh.ttc"

GOLD = (206, 168, 100)
GOLD_DIM = (206, 168, 100, 140)
CREAM = (243, 232, 208)
INK = (14, 8, 6, 255)


def radial_bg(w, h, inner=(44, 27, 21), outer=(8, 5, 4), cx=0.5, cy=0.46, r0=0.18, r1=0.95):
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    dx = (xx / w - cx) * (w / h)
    dy = (yy / h - cy)
    d = np.sqrt(dx * dx + dy * dy) / r1
    t = np.clip((d - r0) / (1 - r0), 0, 1)
    t = t * t * (3 - 2 * t)
    a = np.array(inner, dtype=float)[None, None, :]
    b = np.array(outer, dtype=float)[None, None, :]
    col = a * (1 - t[..., None]) + b * t[..., None]
    return Image.fromarray(np.clip(col, 0, 255).astype(np.uint8), "RGB")


def bbox_of(text, font, anchor="ls"):
    d = ImageDraw.Draw(Image.new("L", (10, 10)))
    return d.textbbox((0, 0), text, font=font, anchor=anchor), d.textlength(text, font=font)


def draw_gold(canvas, cx, baseline, text, font, sw=0, hi=(253, 243, 216), lo=(206, 156, 78),
              shadow=True):
    bb, w = bbox_of(text, font)
    x = cx - w / 2 - bb[0]
    y = baseline - (bb[3] if bb[3] > 0 else 0) + 0
    # bbox in anchor ls has top<0; baseline is y. Place using bbox top: draw at (x, y_img) where y_img = baseline + bb[1]? 
    # simpler: draw at baseline anchor directly with offsets
    if shadow:
        lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((cx, baseline + int(6 * S)), text, font=font, fill=(0, 0, 0, 130),
                                 anchor="ms", stroke_width=sw, stroke_fill=(0, 0, 0, 130))
        canvas.alpha_composite(lay)
    if sw > 0:
        lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((cx, baseline), text, font=font, fill=INK,
                                 anchor="ms", stroke_width=sw, stroke_fill=INK)
        canvas.alpha_composite(lay)
    mask = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(mask).text((cx, baseline), text, font=font, fill=255, anchor="ms")
    grad = np.linspace(0, 1, canvas.size[1])[:, None, None]
    hi_a = np.array(hi, dtype=float)[None, None, :]
    lo_a = np.array(lo, dtype=float)[None, None, :]
    col = np.repeat(hi_a * (1 - grad) + lo_a * grad, canvas.size[0], axis=1)
    grad_img = Image.fromarray(col.astype(np.uint8)).convert("RGBA")
    grad_img.putalpha(mask)
    canvas.alpha_composite(grad_img)


def draw_solid(canvas, cx, baseline, text, font, fill, sw=0, shadow=True):
    if shadow:
        lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((cx + int(3 * S), baseline + int(5 * S)), text, font=font,
                                 fill=(0, 0, 0, 90), anchor="ms", stroke_width=sw,
                                 stroke_fill=(0, 0, 0, 90))
        canvas.alpha_composite(lay)
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((cx, baseline), text, font=font, fill=fill, anchor="ms",
                             stroke_width=sw, stroke_fill=INK)
    canvas.alpha_composite(lay)


def tracked(canvas, cx, baseline, text, font, fill, tracking):
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    dl = ImageDraw.Draw(lay)
    w = sum(dl.textlength(ch, font=font) for ch in text) + tracking * (len(text) - 1)
    x = cx - w / 2
    for ch in text:
        dl.text((x, baseline), ch, font=font, fill=fill, anchor="ls")
        x += dl.textlength(ch, font=font) + tracking
    canvas.alpha_composite(lay)


def diamond(d, cx, cy, r, fill):
    d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=fill)


def main():
    np.random.seed(3)
    canvas = radial_bg(SW, SH).convert("RGBA")
    d = ImageDraw.Draw(canvas)

    cx = SW / 2
    # ---------- gold frame (on layer for alpha) ----------
    fl = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    fd = ImageDraw.Draw(fl)
    for inset, wd, alpha in ((int(36 * S), int(2 * S), 190), (int(50 * S), int(1 * S), 130)):
        fd.rectangle([inset, inset, SW - inset - 1, SH - inset - 1],
                     outline=(206, 168, 100, alpha), width=wd)
    r = int(5 * S)
    for ox, oy in ((int(50 * S), int(50 * S)), (SW - int(50 * S), int(50 * S)),
                   (int(50 * S), SH - int(50 * S)), (SW - int(50 * S), SH - int(50 * S))):
        diamond(fd, ox, oy, r, (206, 168, 100, 200))
    canvas.alpha_composite(fl)

    # ---------- top kicker ----------
    kf = ImageFont.truetype(FONT_BD, int(26 * S))
    tracked(canvas, cx, int(104 * S), "维也纳宫廷剧院", kf, (218, 184, 122, 230), int(14 * S))
    lf = ImageFont.truetype(FONT_R, int(14 * S))
    tracked(canvas, cx, int(134 * S), "HOFBURGTHEATER · WIEN", lf, (206, 168, 100, 160), int(7 * S))
    # kicker ornament dropped for breathing room

    # ---------- title ----------
    t1 = ImageFont.truetype(FONT_BD, int(92 * S))
    draw_solid(canvas, cx, int(236 * S), "早期女装大佬", t1, CREAM + (255,), int(6 * S))

    t2 = ImageFont.truetype(FONT_BD, int(150 * S))
    draw_gold(canvas, cx, int(382 * S), "梅特涅", t2, sw=int(6 * S))

    ol = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ol)
    od.line([(cx - int(90 * S), int(412 * S)), (cx + int(90 * S), int(412 * S))],
            fill=(206, 168, 100, 120), width=int(1 * S))
    diamond(od, cx, int(412 * S), int(4 * S), (206, 168, 100, 170))
    canvas.alpha_composite(ol)

    # ---------- framed portrait ----------
    met = Image.open(ASSETS / "梅特涅-红裙.jpg").convert("RGB")
    pw = int(340 * S)
    ph = int(pw * met.height / met.width)
    met = met.resize((pw, ph), Image.LANCZOS)
    matte = int(12 * S)
    fx, fy = int(cx - pw / 2), int(428 * S)
    total_w, total_h = pw + 2 * matte, ph + 2 * matte
    # shadow
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([fx, fy, fx + total_w, fy + total_h], fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(int(14 * S)))
    canvas.alpha_composite(sh, (int(6 * S), int(10 * S)))
    # matte + gold line
    d.rectangle([fx, fy, fx + total_w - 1, fy + total_h - 1], fill=(244, 233, 210, 255))
    d.rectangle([fx, fy, fx + total_w - 1, fy + total_h - 1],
                outline=(188, 148, 84, 255), width=int(2 * S))
    canvas.paste(met, (fx + matte, fy + matte))
    d.rectangle([fx + matte - int(1 * S), fy + matte - int(1 * S),
                 fx + matte + pw, fy + matte + ph],
                outline=(120, 84, 40, 255), width=int(1 * S))

    cf = ImageFont.truetype(FONT_R, int(18 * S))
    cly = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(cly).text((cx, fy + total_h + int(24 * S)),
                             "克莱门斯·冯·梅特涅 · 1848.3.13 · 维也纳", font=cf,
                             fill=(206, 168, 100, 195), anchor="ms")
    canvas.alpha_composite(cly)

    # ---------- girl sticker ----------
    girl = Image.open(ASSETS / "姐-生气.png").convert("RGBA")
    gsize = int(150 * S)
    girl = girl.resize((gsize, gsize), Image.LANCZOS)
    gb = int(9 * S)
    gcard = Image.new("RGBA", (gsize + 2 * gb, gsize + 2 * gb), (245, 234, 214, 255))
    gcard.alpha_composite(girl, (gb, gb))
    gcard = gcard.rotate(-6, expand=True, resample=Image.BICUBIC)
    gx, gy = int(cx + pw / 2 - int(90 * S)), fy - int(22 * S)
    gsh = Image.new("RGBA", gcard.size, (0, 0, 0, 0))
    gsh.putalpha(gcard.getchannel("A").point(lambda v: int(v * 0.5)))
    gsh = gsh.filter(ImageFilter.GaussianBlur(int(8 * S)))
    canvas.alpha_composite(gsh, (gx + int(10 * S), gy + int(12 * S)))
    canvas.alpha_composite(gcard, (gx, gy))

    # ---------- bottom ----------
    # bottom line intentionally dropped to keep the frame clean

    # ---------- side ornaments ----------
    def vtext(x, ymid, text, font, fill, gap):
        lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        dl = ImageDraw.Draw(lay)
        lh = font.size + gap
        total = lh * len(text) - gap
        y = ymid - total / 2
        for ch in text:
            dl.text((x, y), ch, font=font, fill=fill, anchor="ma")
            y += lh
        canvas.alpha_composite(lay)

    vf = ImageFont.truetype(FONT_BD, int(34 * S))
    vtext(int(268 * S), int(720 * S), "蝴蝶大臣", vf, (206, 168, 100, 160), int(16 * S))
    bf2 = ImageFont.truetype(FONT_BD, int(80 * S))
    vtext(int(1188 * S), int(720 * S), "1848", bf2, (206, 168, 100, 46), int(8 * S))

    # ---------- finishing ----------
    out = canvas.convert("RGB")
    arr = np.asarray(out, dtype=float)
    out = Image.fromarray(np.clip(arr + np.random.normal(0, 2.4, arr.shape[:2] + (1,)), 0, 255)
                          .astype(np.uint8), "RGB")
    final = out.resize((W, H), Image.LANCZOS)
    final = final.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=3))
    final.save(OUT / "方案E_剧场_1440x1080.png")
    final.save(OUT / "方案E_剧场_1440x1080.jpg", quality=93, subsampling=2, optimize=True)
    print("saved E")


if __name__ == "__main__":
    main()

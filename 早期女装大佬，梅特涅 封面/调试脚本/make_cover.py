# -*- coding: utf-8 -*-
"""4:3 cover: 早期女装大佬，梅特涅 (红裙梅特涅主体 + 姐姐反应贴纸)."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT = ROOT / "out"
OUT.mkdir(parents=True, exist_ok=True)

S = 2                    # supersample
W, H = 1440, 1080        # 4:3
SW, SH = W * S, H * S

FONT_BD = "C:/Windows/Fonts/msyhbd.ttc"

INK = (21, 7, 9, 255)
CREAM = (246, 236, 212, 255)
GOLD_HI = (253, 243, 216, 255)
GOLD_LO = (223, 174, 82, 255)
RED = (158, 18, 32, 255)
RED_SHADOW = (120, 15, 26, 190)
GOLD = (216, 176, 106, 255)


def load_rgba(path):
    return Image.open(path).convert("RGBA")


def vgrad(w, h, top, bottom):
    t = np.linspace(0.0, 1.0, h)[:, None]
    a = np.array(top[:3], dtype=float)[None, :]
    b = np.array(bottom[:3], dtype=float)[None, :]
    col = a * (1 - t) + b * t
    img = np.repeat(col[:, None, :], w, axis=1)
    return Image.fromarray(img.astype(np.uint8), "RGB")


def vignette(img, strength=0.34, inner=0.52):
    w, h = img.size
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h / 2) / (h * 0.62)) ** 2)
    t = np.clip((d - inner) / (1 - inner), 0, 1)
    t = t * t * (3 - 2 * t)
    f = 1 - strength * t
    arr = np.asarray(img, dtype=float) * f[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def add_grain(img, sigma=3.2):
    arr = np.asarray(img, dtype=float)
    noise = np.random.normal(0, sigma, (arr.shape[0], arr.shape[1], 1))
    return Image.fromarray(np.clip(arr + noise, 0, 255).astype(np.uint8), "RGB")


def text_box(text, font, sw):
    d = ImageDraw.Draw(Image.new("L", (10, 10)))
    return d.textbbox((0, 0), text, font=font, stroke_width=sw)


def draw_tracked(canvas, xy, text, font, fill, tracking):
    d = ImageDraw.Draw(canvas)
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill, anchor="lm")
        x += d.textlength(ch, font=font) + tracking


def draw_solid(canvas, xy, text, font, fill, sw, shadow=None):
    bb = text_box(text, font, sw)
    x, y = xy[0] - bb[0], xy[1] - bb[1]
    if shadow is not None:
        (sx, sy), scol = shadow
        lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((x + sx, y + sy), text, font=font, fill=scol,
                                 stroke_width=sw, stroke_fill=scol)
        canvas.alpha_composite(lay)
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((x, y), text, font=font, fill=fill,
                             stroke_width=sw, stroke_fill=INK)
    canvas.alpha_composite(lay)


def draw_gradient(canvas, xy, text, font, sw, hi, lo, shadow=None):
    bb = text_box(text, font, sw)
    x, y = xy[0] - bb[0], xy[1] - bb[1]
    if shadow is not None:
        (sx, sy), scol = shadow
        lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        ImageDraw.Draw(lay).text((x + sx, y + sy), text, font=font, fill=scol,
                                 stroke_width=sw, stroke_fill=scol)
        canvas.alpha_composite(lay)
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((x, y), text, font=font, fill=INK,
                             stroke_width=sw, stroke_fill=INK)
    canvas.alpha_composite(lay)
    mask = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(mask).text((x, y), text, font=font, fill=255)
    grad = vgrad(canvas.size[0], canvas.size[1], hi, lo).convert("RGBA")
    grad.putalpha(mask)
    canvas.alpha_composite(grad)


def alpha_at(img, pos):
    """clamped alpha_composite so layers sliding off the canvas don't crash"""
    x, y = pos
    w, h = img.size
    if x >= SW or y >= SH or x + w <= 0 or y + h <= 0:
        return
    canvas.alpha_composite(img, (x, y))


def shadow_of(im, blur, opacity):
    sh = im.getchannel("A").filter(ImageFilter.GaussianBlur(blur))
    out = Image.new("RGBA", im.size, (0, 0, 0, 255))
    out.putalpha(sh.point(lambda v: int(v * opacity)))
    return out


canvas = None  # set in main


def main():
    global canvas
    np.random.seed(7)
    canvas = vgrad(SW, SH, (28, 15, 19), (9, 6, 7)).convert("RGBA")

    # ---------- portrait ----------
    met = load_rgba(ASSETS / "梅特涅-红裙.jpg").convert("RGB")
    met = ImageEnhance.Contrast(met).enhance(1.05)
    met = ImageEnhance.Color(met).enhance(1.04)
    met = met.convert("RGBA")
    scale = SH / met.height
    pw = int(round(met.width * scale))
    met = met.resize((pw, SH), Image.LANCZOS)
    fade = int(150 * S)
    mask = Image.new("L", (pw, SH), 255)
    md = ImageDraw.Draw(mask)
    for x in range(fade):
        md.line([(x, 0), (x, SH)], fill=int(255 * (x / fade) ** 1.35))
    canvas.paste(met, (SW - pw, 0), mask)

    # ---------- kicker ----------
    chip_font = ImageFont.truetype(FONT_BD, int(38 * S))
    kick_font = ImageFont.truetype(FONT_BD, int(32 * S))
    d = ImageDraw.Draw(canvas)
    bb = d.textbbox((0, 0), "早期", font=chip_font)
    ch_w, ch_h = bb[2] - bb[0], bb[3] - bb[1]
    pad_x, pad_y = int(20 * S), int(12 * S)
    chip = [int(56 * S), int(96 * S),
            int(56 * S) + ch_w + 2 * pad_x,
            int(96 * S) + ch_h + 2 * pad_y]
    d.rounded_rectangle(chip, radius=int(12 * S), fill=RED)
    d.text((chip[0] + pad_x - bb[0], chip[1] + pad_y - bb[1]), "早期",
           font=chip_font, fill=CREAM)
    cy = (chip[1] + chip[3]) / 2
    draw_tracked(canvas, (chip[2] + int(22 * S), cy), "维也纳 · 1848", kick_font,
                 GOLD, int(12 * S))

    # ---------- title ----------
    t1_font = ImageFont.truetype(FONT_BD, int(146 * S))
    draw_solid(canvas, (int(56 * S), int(204 * S)), "女装大佬", t1_font, CREAM,
               int(12 * S), shadow=((int(14 * S), int(16 * S)), RED_SHADOW))
    t2_font = ImageFont.truetype(FONT_BD, int(216 * S))
    draw_gradient(canvas, (int(56 * S), int(396 * S)), "梅特涅", t2_font,
                  int(13 * S), GOLD_HI, GOLD_LO,
                  shadow=((int(14 * S), int(16 * S)), RED_SHADOW))

    # ---------- girl sticker ----------
    girl = load_rgba(ASSETS / "姐-生气.png")
    base = int(352 * S)
    girl = girl.resize((base, base), Image.LANCZOS)
    border = int(14 * S)
    cw = base + 2 * border
    card = Image.new("RGBA", (cw, cw), (0, 0, 0, 0))
    cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, cw - 1, cw - 1], radius=int(30 * S),
                         fill=(252, 250, 244, 255))
    card.alpha_composite(girl, (border, border))
    card = card.rotate(4, expand=True, resample=Image.BICUBIC)
    gx = int(34 * S)
    gy = SH - int(12 * S) - card.size[1]
    sh_lay = shadow_of(card, int(10 * S), 0.55)
    alpha_at(sh_lay, (gx + int(14 * S), gy + int(20 * S)))
    alpha_at(card, (gx, gy))

    # ---------- seal ----------
    r = int(62 * S)
    seal = Image.new("RGBA", (2 * r + int(40 * S), 2 * r + int(40 * S)), (0, 0, 0, 0))
    sd = ImageDraw.Draw(seal)
    cx, cy = seal.size[0] // 2, seal.size[1] // 2
    sd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(128, 16, 23, 235))
    sd.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(216, 176, 106, 170),
               width=int(3 * S))
    sd.ellipse([cx - r + int(10 * S), cy - r + int(10 * S),
                cx + r - int(10 * S), cy + r - int(10 * S)],
               outline=(216, 176, 106, 120), width=int(2 * S))
    yf = ImageFont.truetype(FONT_BD, int(46 * S))
    bb2 = sd.textbbox((0, 0), "1848", font=yf)
    sd.text((cx - (bb2[2] - bb2[0]) / 2 - bb2[0], cy - (bb2[3] - bb2[1]) / 2 - bb2[1]),
            "1848", font=yf, fill=CREAM)
    seal = seal.rotate(-8, expand=True, resample=Image.BICUBIC)
    ax, ay = int(1178 * S), int(80 * S)
    alpha_at(shadow_of(seal, int(8 * S), 0.5), (ax + int(10 * S), ay + int(14 * S)))
    alpha_at(seal, (ax, ay))

    # ---------- finishing ----------
    out = vignette(canvas.convert("RGB"), 0.34, 0.52)
    out = add_grain(out, 3.2)
    final = out.resize((W, H), Image.LANCZOS)
    final = final.filter(ImageFilter.UnsharpMask(radius=1.4, percent=55, threshold=2))
    final.save(OUT / "封面_4x3_1440x1080.png")
    final.save(OUT / "封面_4x3_1440x1080.jpg", quality=93, subsampling=2, optimize=True)
    print("saved", final.size)


if __name__ == "__main__":
    main()

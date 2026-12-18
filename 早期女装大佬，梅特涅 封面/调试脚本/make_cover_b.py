# -*- coding: utf-8 -*-
"""方案 B v2：1848 年被审查的报纸头版 (4:3)."""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT = ROOT / "out"

S = 2
W, H = 1440, 1080
SW, SH = W * S, H * S
FONT_BD = "C:/Windows/Fonts/msyhbd.ttc"
FONT_R = "C:/Windows/Fonts/msyh.ttc"

INK = (26, 20, 14, 255)
INK_SOFT = (74, 60, 44, 255)
PAPER_TOP = (244, 232, 206)
PAPER_BOT = (231, 215, 182)


def vgrad(w, h, top, bottom):
    t = np.linspace(0.0, 1.0, h)[:, None]
    a = np.array(top, dtype=float)[None, :]
    b = np.array(bottom, dtype=float)[None, :]
    col = a * (1 - t) + b * t
    return Image.fromarray(np.repeat(col[:, None, :], w, axis=1).astype(np.uint8), "RGB")


def paper(w, h):
    base = vgrad(w, h, PAPER_TOP, PAPER_BOT)
    arr = np.asarray(base, dtype=float)
    rng = np.random.default_rng(11)
    grain = rng.normal(0, 4.0, (h, w, 1))
    arr = np.clip(arr + grain, 0, 255)
    small = rng.normal(0, 1, (h // 24 + 1, w // 24 + 1, 1))
    blot = np.asarray(Image.fromarray(((small - small.min()) / (small.max() - small.min()) * 255)
                                      .astype(np.uint8)[..., 0]).resize((w, h), Image.BICUBIC),
                      dtype=float)[..., None]
    arr = arr * (0.95 + 0.09 * blot)
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt(((xx - w / 2) / (w * 0.72)) ** 2 + ((yy - h / 2) / (h * 0.72)) ** 2)
    v = 1 - 0.20 * np.clip((d - 0.55) / 0.45, 0, 1)
    arr = arr * v[..., None]
    return Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB")


def rect_stamp(size, lines, rot, color=(172, 22, 30)):
    img = Image.new("RGBA", size, (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    w, h = size
    for off, wid in ((0, 5), (14, 2)):
        d.rectangle([off, off, w - 1 - off, h - 1 - off], outline=color + (255,), width=wid)
    small = ImageFont.truetype(FONT_BD, int(h * 0.11))
    big = ImageFont.truetype(FONT_BD, int(h * 0.30))
    top, mid, bot = lines
    d.text((w / 2, h * 0.26), top, font=small, fill=color + (255,), anchor="mm")
    d.text((w / 2, h * 0.53), mid, font=big, fill=color + (255,), anchor="mm")
    d.text((w / 2, h * 0.79), bot, font=small, fill=color + (255,), anchor="mm")
    return img.rotate(rot, expand=True, resample=Image.BICUBIC)


def round_stamp(r, big, small, rot, color=(172, 22, 30)):
    img = Image.new("RGBA", (2 * r + 30, 2 * r + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    c = (r + 15, r + 15)
    for rr, wd in ((r, 5), (r - 12, 2)):
        d.ellipse([c[0] - rr, c[1] - rr, c[0] + rr, c[1] + rr],
                  outline=color + (255,), width=wd)
    bf = ImageFont.truetype(FONT_BD, int(r * 0.62))
    sf = ImageFont.truetype(FONT_BD, int(r * 0.15))
    d.text((c[0], c[1] - r * 0.08), big, font=bf, fill=color + (255,), anchor="mm")
    d.text((c[0], c[1] + r * 0.42), small, font=sf, fill=color + (255,), anchor="mm")
    return img.rotate(rot, expand=True, resample=Image.BICUBIC)


def main():
    canvas = paper(SW, SH).convert("RGBA")
    d = ImageDraw.Draw(canvas)

    # ---------- masthead ----------
    mf = ImageFont.truetype(FONT_BD, int(46 * S))
    tracked(d, (int(44 * S), int(54 * S)), "维也纳日报", mf, INK, int(8 * S))
    rf = ImageFont.truetype(FONT_R, int(22 * S))
    d.text((SW - int(44 * S), int(54 * S)),
           "WIEN · 1848 年 3 月 13 日 · 第 8 号", font=rf, fill=INK_SOFT, anchor="rs")
    for yy, wd in ((int(96 * S), 3), (int(102 * S), 1)):
        d.line([(int(44 * S), yy), (SW - int(44 * S), yy)], fill=INK, width=wd)
    d.line([(int(44 * S), int(116 * S)), (SW - int(44 * S), int(116 * S))],
           fill=INK_SOFT, width=int(1 * S))

    # ---------- headline ----------
    hf = ImageFont.truetype(FONT_BD, int(84 * S))
    hl_x, hl_y = int(44 * S), int(232 * S)
    d.text((hl_x, hl_y), "早期女装大佬，", font=hf, fill=INK, anchor="ls")
    w_head = d.textlength("早期女装大佬，", font=hf)
    d.text((hl_x + w_head - int(16 * S), hl_y), "梅特涅", font=hf, fill=INK, anchor="ls")
    # editor's red underline under 女装大佬
    pre = d.textlength("早期", font=hf)
    seg = d.textlength("女装大佬", font=hf)
    uy = hl_y + int(16 * S)
    d.line([(hl_x + pre + int(4 * S), uy), (hl_x + pre + seg - int(4 * S), uy)],
           fill=(172, 22, 30, 235), width=int(7 * S))

    # ---------- subhead ----------
    sf = ImageFont.truetype(FONT_BD, int(28 * S))
    d.text((int(44 * S), int(302 * S)), "——蝴蝶大臣的最后一次翩翩起舞", font=sf,
           fill=INK, anchor="ls")
    mf2 = ImageFont.truetype(FONT_R, int(20 * S))
    d.text((int(44 * S), int(342 * S)),
           "1848 年 3 月 13 日 · 维也纳东门检查站记录（已解密）", font=mf2,
           fill=INK_SOFT, anchor="ls")

    # ---------- pull quote ----------
    bar = int(6 * S)
    d.rectangle([int(44 * S), int(398 * S), int(44 * S) + bar, int(486 * S)],
                fill=(172, 22, 30, 235))
    qf = ImageFont.truetype(FONT_R, int(25 * S))
    lines = ["神圣同盟是束缚各族人民的蛛网，", "梅特涅就是坐在正中的蜘蛛。"]
    for i, ln in enumerate(lines):
        d.text((int(66 * S), int(428 * S) + i * int(46 * S)), ln, font=qf, fill=INK, anchor="ls")
    d.text((int(702 * S), int(518 * S)), "—— 卡尔·马克思", font=mf2, fill=INK_SOFT, anchor="rs")
    d.line([(int(44 * S), int(548 * S)), (int(702 * S), int(548 * S))],
           fill=INK_SOFT, width=int(1 * S))
    d.text((int(44 * S), int(580 * S)), "本期关键词：均势 · 神圣同盟 · 卡尔斯巴德决议 · 书报审查",
           font=mf2, fill=INK_SOFT, anchor="ls")

    # ---------- portrait ----------
    met = Image.open(ASSETS / "梅特涅-红裙.jpg").convert("RGB")
    pw = int(420 * S)
    ph = int(pw * met.height / met.width)
    met = met.resize((pw, ph), Image.LANCZOS)
    px, py = int(792 * S), int(372 * S)
    matte = int(14 * S)
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([px - matte + int(8 * S), py - matte + int(12 * S),
                                  px + pw + matte + int(8 * S), py + ph + matte + int(12 * S)],
                                 fill=(40, 28, 16, 60))
    sh = sh.filter(ImageFilter.GaussianBlur(int(10 * S)))
    canvas.alpha_composite(sh)
    d.rectangle([px - matte, py - matte, px + pw + matte, py + ph + matte],
                fill=(250, 246, 236, 255))
    d.rectangle([px - matte, py - matte, px + pw + matte, py + ph + matte],
                outline=(60, 48, 34, 255), width=int(2 * S))
    canvas.paste(met, (px, py))
    cf = ImageFont.truetype(FONT_R, int(20 * S))
    d.text((px, py + ph + matte + int(10 * S)), "图 / 梅特涅伯爵夫人（存疑）",
           font=cf, fill=INK_SOFT, anchor="ls")

    # ---------- girl photo ----------
    girl = Image.open(ASSETS / "姐-生气.png").convert("RGB")
    girl = ImageEnhance.Color(girl).enhance(0.72)
    gsize = int(280 * S)
    girl = girl.resize((gsize, gsize), Image.LANCZOS)
    gmatte = int(12 * S)
    gphoto = Image.new("RGB", (gsize + 2 * gmatte, gsize + 2 * gmatte), (250, 246, 236))
    gphoto.paste(girl, (gmatte, gmatte))
    gphoto = gphoto.convert("RGBA").rotate(-3.2, expand=True, resample=Image.BICUBIC)
    gx, gy = int(50 * S), int(612 * S)
    gsh = Image.new("RGBA", gphoto.size, (0, 0, 0, 0))
    gsh.putalpha(gphoto.getchannel("A").point(lambda v: int(v * 0.42)))
    gsh = gsh.filter(ImageFilter.GaussianBlur(int(8 * S)))
    canvas.alpha_composite(gsh, (gx + int(8 * S), gy + int(12 * S)))
    canvas.paste(gphoto, (gx, gy))
    d.text((gx + int(6 * S), gy + gphoto.size[1] + int(24 * S)),
           "本刊驻维也纳记者", font=cf, fill=INK_SOFT, anchor="ls")

    # ---------- stamps ----------
    st = rect_stamp((int(250 * S), int(145 * S)),
                    ("维也纳警察总局", "审查通过", "1848.3.13"), -12)
    canvas.paste(st, (int(556 * S), int(638 * S)), st)
    rs = round_stamp(int(60 * S), "绝密", "TOP SECRET", 12)
    canvas.paste(rs, (int(1222 * S), int(196 * S)), rs)

    # ---------- finishing ----------
    out = canvas.convert("RGB")
    arr = np.asarray(out, dtype=float)
    out = Image.fromarray(np.clip(arr + np.random.normal(0, 2.0, arr.shape[:2] + (1,)), 0, 255)
                          .astype(np.uint8), "RGB")
    final = out.resize((W, H), Image.LANCZOS)
    final = final.filter(ImageFilter.UnsharpMask(radius=1.2, percent=60, threshold=3))
    final.save(OUT / "方案B_报纸_1440x1080.png")
    final.save(OUT / "方案B_报纸_1440x1080.jpg", quality=93, subsampling=2, optimize=True)
    print("saved B v2")


def tracked(d, xy, text, font, fill, tracking):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill, anchor="ls")
        x += d.textlength(ch, font=font) + tracking


if __name__ == "__main__":
    main()

"""人物丝印：按肤色/白衣/牛仔布把人物从户外背景里抠出来，再压成红-墨-纸三色。"""
from __future__ import annotations

import argparse

import numpy as np
from PIL import Image, ImageFilter

Image.MAX_IMAGE_PIXELS = None


def hex_rgb(text: str) -> np.ndarray:
    text = text.lstrip("#")
    return np.array([int(text[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def blur01(a: np.ndarray, r: float) -> np.ndarray:
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8), "L")
    return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32) / 255.0


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--src", required=True)
    p.add_argument("--dst", required=True)
    p.add_argument("--width", type=int, default=1600)
    p.add_argument("--red", default="#C8102E")
    p.add_argument("--ink", default="#14100E")
    p.add_argument("--paper", default="#E9E0CC")
    p.add_argument("--t1", type=float, default=0.34)
    p.add_argument("--t2", type=float, default=0.66)
    p.add_argument("--feather", type=float, default=2.0)
    p.add_argument("--crop", default="", help="x0,y0,x1,y1（相对比例 0-1）")
    p.add_argument("--alpha", action="store_true", help="输出透明底（人物以外全透明）")
    args = p.parse_args()

    img = Image.open(args.src).convert("RGB")
    if args.crop:
        x0, y0, x1, y1 = (float(v) for v in args.crop.split(","))
        w0, h0 = img.size
        img = img.crop((round(w0 * x0), round(h0 * y0), round(w0 * x1), round(h0 * y1)))
    h = round(img.height * args.width / img.width)
    img = img.resize((args.width, h), Image.LANCZOS).filter(ImageFilter.MedianFilter(5))

    rgb = np.asarray(img, dtype=np.float32) / 255.0
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    mx = np.maximum(np.maximum(r, g), b)
    mn = np.minimum(np.minimum(r, g), b)
    sat = (mx - mn) / np.maximum(mx, 1e-4)
    lum = 0.299 * r + 0.587 * g + 0.114 * b

    warm = (r - g) > 0.05
    pale = (sat < 0.12) & (lum > 0.55)
    denim = (b - r) > 0.04
    green = (g > r) & (g > b) & (sat > 0.08)
    keep = (warm | pale | denim) & ~green
    keep = blur01(keep.astype(np.float32), args.feather)
    keep = (keep > 0.45).astype(np.float32)
    keep = blur01(keep, args.feather * 0.6)
    keep = (keep > 0.5).astype(np.float32)

    lo, hi = np.percentile(lum[keep > 0.5], 3), np.percentile(lum[keep > 0.5], 97)
    lum = np.clip((lum - lo) / max(hi - lo, 1e-6), 0, 1)

    red = hex_rgb(args.red) / 255.0
    ink = hex_rgb(args.ink) / 255.0
    paper = hex_rgb(args.paper) / 255.0

    out = np.empty_like(rgb)
    out[:] = red
    out[lum < args.t1] = ink
    out[lum > args.t2] = paper
    out = out * keep[..., None] + red * (1 - keep[..., None])

    if args.alpha:
        rgba = np.dstack([np.clip(out * 255, 0, 255), np.clip(keep * 255, 0, 255)])
        Image.fromarray(rgba.astype(np.uint8), "RGBA").save(args.dst)
    else:
        Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8), "RGB").save(args.dst)
    print(f"{args.dst}  {args.width}x{h}")


if __name__ == "__main__":
    main()
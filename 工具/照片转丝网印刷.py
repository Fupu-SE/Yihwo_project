"""把照片压成丝网印刷 / 丝印海报风（红-墨-纸三色）。

户外照片的背景（树叶、天空、街面）没有意义，直接用"绿色分离 + 椭圆窗"压成纯红；
窗内的人按亮度切三档：暗→墨、中→红、亮→纸，最后补一道细轮廓线，像套色没对准。

用法：
  python 照片转丝网印刷.py --src in.png --dst out.png --width 1800 \
      --red "#C8102E" --ink "#14100E" --paper "#E9E0CC" \
      --t1 0.30 --t2 0.62 --blur 2.0 --median 7 --window 0.58
"""
from __future__ import annotations

import argparse

import numpy as np
from PIL import Image, ImageFilter

Image.MAX_IMAGE_PIXELS = None


def hex_rgb(text: str) -> np.ndarray:
    text = text.lstrip("#")
    return np.array([int(text[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def smoothstep(edge0: float, edge1: float, x: np.ndarray) -> np.ndarray:
    t = np.clip((x - edge0) / max(edge1 - edge0, 1e-6), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--src", required=True)
    p.add_argument("--dst", required=True)
    p.add_argument("--width", type=int, default=1800)
    p.add_argument("--red", default="#C8102E")
    p.add_argument("--ink", default="#14100E")
    p.add_argument("--paper", default="#E9E0CC")
    p.add_argument("--t1", type=float, default=0.30)
    p.add_argument("--t2", type=float, default=0.62)
    p.add_argument("--blur", type=float, default=2.0)
    p.add_argument("--median", type=int, default=7)
    p.add_argument("--window", type=float, default=0.58, help="椭圆窗半径（相对短边），0 关闭")
    p.add_argument("--window-cy", type=float, default=0.55)
    p.add_argument("--outline", type=float, default=0.7)
    args = p.parse_args()

    img = Image.open(args.src).convert("RGB")
    h = round(img.height * args.width / img.width)
    img = img.resize((args.width, h), Image.LANCZOS)

    if args.median > 1:
        img = img.filter(ImageFilter.MedianFilter(size=args.median))
    if args.blur > 0:
        img = img.filter(ImageFilter.GaussianBlur(args.blur))

    rgb = np.asarray(img, dtype=np.float32) / 255.0
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    red = hex_rgb(args.red) / 255.0
    ink = hex_rgb(args.ink) / 255.0
    paper = hex_rgb(args.paper) / 255.0

    lum = 0.299 * r + 0.587 * g + 0.114 * b
    lo, hi = np.percentile(lum, 2), np.percentile(lum, 98)
    lum = np.clip((lum - lo) / max(hi - lo, 1e-6), 0.0, 1.0)

    out = np.empty_like(rgb)
    out[:] = red
    out[lum < args.t1] = ink
    out[lum > args.t2] = paper

    if args.outline > 0:
        edge = np.abs(lum - np.asarray(
            Image.fromarray((lum * 255).astype(np.uint8), "L").filter(ImageFilter.GaussianBlur(1.5)),
            dtype=np.float32) / 255.0)
        edge = smoothstep(0.03, 0.09, edge) * args.outline
        out = out * (1 - edge[..., None]) + ink * edge[..., None]

    if args.window > 0:
        hh, ww = lum.shape
        yy, xx = np.mgrid[0:hh, 0:ww]
        cx, cy = 0.5 * ww, args.window_cy * hh
        rad = args.window * min(hh, ww)
        d = np.sqrt(((xx - cx) / rad) ** 2 + ((yy - cy) / rad) ** 2)
        inside = 1.0 - smoothstep(0.82, 1.05, d)
        out = out * inside[..., None] + red * (1 - inside[..., None])

    Image.fromarray(np.clip(out * 255, 0, 255).astype(np.uint8), "RGB").save(args.dst)
    print(f"{args.dst}  {args.width}x{h}")


if __name__ == "__main__":
    main()

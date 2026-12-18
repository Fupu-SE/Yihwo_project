"""把彩照压成双色调，供构成主义拼贴使用。

用法：
  python 图片转双色调.py --src a.png --dst b.png --dark "#14100E" --light "#E9E0CC" \
      [--crop x0,y0,x1,y1] [--width 1200] [--gamma 1.0] [--mono]
"""
from __future__ import annotations

import argparse

import numpy as np
from PIL import Image, ImageOps


def hex_rgb(text: str) -> tuple[int, int, int]:
    text = text.lstrip("#")
    return tuple(int(text[i:i + 2], 16) for i in (0, 2, 4))  # type: ignore[return-value]


def duotone(img: Image.Image, dark, light, gamma: float) -> Image.Image:
    gray = ImageOps.autocontrast(img.convert("L"), cutoff=(1, 1))
    a = np.asarray(gray, dtype=np.float32) / 255.0
    a = np.power(a, gamma)
    d = np.asarray(dark, dtype=np.float32)
    l = np.asarray(light, dtype=np.float32)
    out = d[None, None, :] + (l - d)[None, None, :] * a[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), "RGB")


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--src", required=True)
    p.add_argument("--dst", required=True)
    p.add_argument("--dark", default="#14100E")
    p.add_argument("--light", default="#E9E0CC")
    p.add_argument("--crop", default="")
    p.add_argument("--width", type=int, default=0)
    p.add_argument("--gamma", type=float, default=1.0)
    p.add_argument("--mono", action="store_true", help="保留原色，只裁切/缩放")
    args = p.parse_args()

    img = Image.open(args.src).convert("RGB")
    if args.crop:
        box = tuple(int(float(v)) for v in args.crop.split(","))
        img = img.crop(box)  # type: ignore[assignment]
    if args.width and img.width != args.width:
        h = round(img.height * args.width / img.width)
        img = img.resize((args.width, h), Image.LANCZOS)
    if not args.mono:
        img = duotone(img, hex_rgb(args.dark), hex_rgb(args.light), args.gamma)

    Image.MAX_IMAGE_PIXELS = None
    img.save(args.dst)
    print(f"{args.dst}  {img.width}x{img.height}")


if __name__ == "__main__":
    main()

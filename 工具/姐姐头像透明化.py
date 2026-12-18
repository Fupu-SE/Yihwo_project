
import numpy as np
from PIL import Image
SRC = r"D:\dsh-backup-20261204-162557\attachments\v1\objects\9b\9b8990d302cdecf76766eacd56b661fe08a9faab09e6f54927343b07b175e2e7"
OUT = r"D:\视频\林枫熠火（姐姐）视频制作\共产党宣言人物志 片头 15s\dsh-motion-projects\manifesto-cast-open-15s\assets\sister_hd.png"
im = Image.open(SRC).convert("RGB")
a = np.array(im.convert("L")).astype(np.float32)
alpha = np.clip((170.0 - a) / 70.0, 0.0, 1.0)
mask = alpha > 0.04
ys, xs = np.where(mask)
cx, cy = (xs.min() + xs.max()) / 2.0, (ys.min() + ys.max()) / 2.0
s = int(max(xs.max() - xs.min(), ys.max() - ys.min()) + 40)
x0, y0 = int(cx - s / 2), int(cy - s / 2)
canvas = np.zeros((s, s, 4), dtype=np.uint8)
for ch, val in enumerate((22, 19, 15)):
    canvas[..., ch] = val
sub = np.zeros((s, s), dtype=np.float32)
ax0, ay0 = max(0, x0), max(0, y0)
ax1, ay1 = min(alpha.shape[1], x0 + s), min(alpha.shape[0], y0 + s)
sub[ay0 - y0:ay1 - y0, ax0 - x0:ax1 - x0] = alpha[ay0:ay1, ax0:ax1]
canvas[..., 3] = (sub * 255).astype(np.uint8)
Image.fromarray(canvas).save(OUT)
print("ok", s, "center", cx, cy)

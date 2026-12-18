
from PIL import Image
import os
A = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\assets"
for src, dst in [("sister-close.png","bust-close.png"), ("sister-open.png","bust-open.png")]:
    im = Image.open(os.path.join(A, src))
    # 上半身：头 + 肩 + 胸前的蝴蝶结（不含指示棍）
    crop = im.crop((40, 0, 800, 700))
    bbox = crop.getbbox()
    print(dst, crop.size, "alpha bbox", bbox)
    crop.save(os.path.join(A, dst))

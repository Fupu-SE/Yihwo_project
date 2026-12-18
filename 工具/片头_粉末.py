
import os
from PIL import Image
A = r"D:\视频\林枫熠火（姐姐）视频制作\共产党宣言人物志 片头 15s\dsh-motion-projects\manifesto-cast-open-15s\assets"
COLS, ROWS = 8, 10
for idx in range(3):
    im = Image.open(os.path.join(A, "card%d.png" % idx)).convert("RGB")
    w, h = im.size
    for r in range(ROWS):
        for c in range(COLS):
            box = (int(c * w / COLS), int(r * h / ROWS), int((c + 1) * w / COLS), int((r + 1) * h / ROWS))
            im.crop(box).save(os.path.join(A, "dust%d_%d%d.png" % (idx, r, c)))
print("ok")
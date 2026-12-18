
import os
from PIL import Image
A = r"D:\视频\林枫熠火（姐姐）视频制作\共产党宣言人物志 片头 15s\dsh-motion-projects\manifesto-cast-open-15s\assets"
for idx in range(3):
    im = Image.open(os.path.join(A, "card%d.png" % idx)).convert("RGB")
    w, h = im.size
    xe = [0, w // 3, 2 * w // 3, w]
    ye = [0, h // 3, 2 * h // 3, h]
    for r in range(3):
        for c in range(3):
            im.crop((xe[c], ye[r], xe[c + 1], ye[r + 1])).save(os.path.join(A, "card%d_%d%d.png" % (idx, r, c)))
print("ok")

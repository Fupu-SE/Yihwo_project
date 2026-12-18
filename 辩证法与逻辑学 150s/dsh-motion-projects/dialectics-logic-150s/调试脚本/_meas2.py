
from PIL import Image
import numpy as np
p = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\out\map.png"
a = np.array(Image.open(p).convert("RGB"))
H, W, _ = a.shape
print("frame", W, H)
red = (a[:,:,0] > 180) & (a[:,:,1] < 100) & (a[:,:,2] < 90)
blue = (a[:,:,2] > 150) & (a[:,:,0] < 90)
for name, mask in [("red", red), ("blue", blue)]:
    rows = np.where(mask.any(axis=1))[0]; cols = np.where(mask.any(axis=0))[0]
    if len(rows):
        print(name, "x", cols.min(), cols.max(), "y", rows.min(), rows.max())
    else:
        print(name, "none")
print("expected at 540x988 scale: red x 50-150 y(60+) ~ 70-170 ; blue x 350-500 y 620-800")

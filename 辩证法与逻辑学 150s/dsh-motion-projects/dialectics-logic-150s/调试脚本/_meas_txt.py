
from PIL import Image
import numpy as np
a = np.array(Image.open(r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\out\txt.png").convert("RGB"))
H, W, _ = a.shape
dark = (a.sum(axis=2) < 300)
rows_any = dark.any(axis=1)
groups, cur = [], None
for y in range(H):
    if rows_any[y]:
        cur = [y, y] if cur is None else [cur[0], y]
    else:
        if cur: groups.append(cur); cur = None
if cur: groups.append(cur)
print("frame", W, H, "px/unit", W/8)
for g in groups:
    if g[1]-g[0] < 8: continue
    d = dark[g[0]:g[1]+1, :]
    cols = np.where(d.any(axis=0))[0]
    w = cols.max()-cols.min()+1
    print("band", g, "w_px", w, "units", round(w/(W/8),2), "h_px", g[1]-g[0]+1)

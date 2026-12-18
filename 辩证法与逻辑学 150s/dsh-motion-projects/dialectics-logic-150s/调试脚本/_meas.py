
from PIL import Image
import numpy as np
p = r"D:\视频\林枫熠火（姐姐）视频制作\辩证法与逻辑学 150s\dsh-motion-projects\dialectics-logic-150s\out\probe2.png"
im = Image.open(p).convert("RGB")
a = np.array(im)
H, W, _ = a.shape
print("frame px", W, H)
body = a[60:, :, :]          # 去掉顶部 caption
dark = (body.sum(axis=2) < 300)
for name, sl in [("left", slice(0, W//2)), ("right", slice(W//2, W))]:
    d = dark[:, sl]
    rows = np.where(d.any(axis=1))[0]
    cols = np.where(d.any(axis=0))[0]
    if len(rows):
        print(name, "h_px", rows.max()-rows.min()+1, "w_px", cols.max()-cols.min()+1,
              "units_h", round((rows.max()-rows.min()+1)/ (H-60) * 8, 2))

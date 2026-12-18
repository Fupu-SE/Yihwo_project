
from PIL import Image
import glob, os
for p in [r"D:\视频\林枫熠火（姐姐）视频制作\素材库\姐-张嘴.png",
          r"D:\视频\林枫熠火（姐姐）视频制作\素材库\姐-闭嘴.png"] + sorted(glob.glob(r"D:\视频\林枫熠火（姐姐）视频制作\素材库\林枫·熠火表情包\*.png")):
    im = Image.open(p)
    print(os.path.basename(p), im.size, im.mode)

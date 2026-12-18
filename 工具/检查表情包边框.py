
from PIL import Image
import glob, os
for p in sorted(glob.glob(r"D:\视频\林枫熠火（姐姐）视频制作\素材库\林枫·熠火表情包\*.png")):
    im = Image.open(p).convert("RGB")
    print(os.path.basename(p), im.size, im.getpixel((2,2)), im.getpixel((im.size[0]//2, 5)))

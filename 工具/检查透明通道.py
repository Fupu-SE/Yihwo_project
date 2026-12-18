
from PIL import Image
for name in [r"姐-张嘴.png", r"姐-闭嘴.png"]:
    im = Image.open(r"D:\视频\林枫熠火（姐姐）视频制作\素材库" + "\\" + name).convert("RGBA")
    a = im.getchannel("A")
    h = a.histogram()
    total = im.size[0]*im.size[1]
    print(name, "size", im.size, "alpha=0 count", h[0], "pct", round(100*h[0]/total,1), "alpha=255", h[255])
    # sample corner
    print("  corner px", im.getpixel((2,2)), im.getpixel((im.size[0]-3, im.size[1]-3)))

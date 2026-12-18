from PIL import Image
a = Image.open(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/campus-duo.png")
b = Image.open(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/students-duo.png")
c = Image.open(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/cover.png")
W = 600
def fit(im):
    h = round(im.height * W / im.width)
    return im.resize((W, h), Image.LANCZOS)
ims = [fit(a), fit(b), fit(c)]
H = max(i.height for i in ims)
out = Image.new("RGB", (W * 3 + 20, H), "#101417")
x = 0
for i in ims:
    out.paste(i, (x, 0))
    x += W + 10
out.save(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/_check.png")
print(out.size)
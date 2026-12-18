from PIL import Image
names = ["d", "e"]
ims = [Image.open(rf'D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/_sp-{n}.png') for n in names]
W = 640
fit = [i.resize((W, round(i.height*W/i.width)), Image.LANCZOS) for i in ims]
H = max(i.height for i in fit)
out = Image.new("RGB", (W*2+12, H), "#101417")
x = 0
for i in fit:
    out.paste(i, (x, 0))
    x += W + 12
out.save(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/_sp-de.png")
print(out.size)
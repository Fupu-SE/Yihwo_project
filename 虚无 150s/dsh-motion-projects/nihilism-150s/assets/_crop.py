from PIL import Image
im = Image.open(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/_sp-f.png")
w, h = im.size
box = (round(w*0.035), round(h*0.02), round(w*0.965), round(h*0.865))
out = im.crop(box)
out.save(r"D:/视频/林枫熠火（姐姐）视频制作/虚无 150s/dsh-motion-projects/nihilism-150s/assets/students-silk.png")
print(out.size)
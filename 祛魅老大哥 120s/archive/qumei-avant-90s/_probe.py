
import time
t0=time.time()
import manimgx as m
print("import", round(time.time()-t0,2), flush=True)
m.config.pixel_width=1080; m.config.pixel_height=1920
for w in ["BOLD","BLACK"]:
    t=m.Text("老大哥", font="Noto Sans CJK SC", font_size=300, weight=w)
    print(w, round(t.width,3), round(t.height,3), flush=True)

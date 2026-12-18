import time,manimgx as m
m.config.pixel_width=1080;m.config.pixel_height=1920
t=time.time();x=m.Text("老大哥",font="Noto Sans CJK SC",font_size=72)
print("72",round(time.time()-t,2),x.width,x.height,flush=True)

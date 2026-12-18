import time,manimgx as m
m.config.pixel_width=1080;m.config.pixel_height=1920
t=time.time();x=m.Text("老大哥",font="SimHei",font_size=300,weight="BOLD")
print("300",round(time.time()-t,2),x.width,x.height,flush=True)

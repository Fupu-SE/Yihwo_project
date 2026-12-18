"""把上屏字烘成透明 PNG（135 px/单位），避开逐帧文字渲染的开销。"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).with_name("assets") / "text"
OUT.mkdir(parents=True, exist_ok=True)
FONT_FILE = "C:/Windows/Fonts/msyhbd.ttc"

INK = (14, 12, 10, 255)
BONE = (232, 224, 204, 255)
RED = (196, 43, 34, 255)
STEEL = (111, 106, 96, 255)

ITEMS = [
    ("big", "老大哥", 126, INK),
    ("sub", "在注视着你", 40, RED),
    ("q1", "他在哪里", 120, BONE),
    ("q2", "他是谁", 120, BONE),
    ("q3", "他什么时候", 92, BONE),
    ("q4", "注视你", 92, BONE),
    ("n1", "01", 32, STEEL),
    ("n2", "02", 32, STEEL),
    ("never", "他从不出现", 92, INK),
    ("paper", "出现的是纸", 92, RED),
    ("posture", "你按“有人在看”来安排动作", 38, BONE),
    ("tiger", "三人成虎", 120, BONE),
    ("rumor", "传闻重复多了就成真", 36, STEEL),
    ("rule1", "哪句话越界", 74, BONE),
    ("rule2", "猜不出来", 74, RED),
    ("vanish", "蒸发不通知", 78, INK),
    ("seeall", "不必看所有人", 66, INK),
    ("believe", "只需让人相信", 66, RED),
    ("dept", "友爱部 · 第三科", 30, STEEL),
    ("apparatus", "它只是一套机构", 66, INK),
    ("stamp", "已阅", 58, RED),
    ("c1n", "01  去脸", 40, STEEL),
    ("c1", "脸", 300, INK),
    ("c2n", "02  去魅", 40, STEEL),
    ("c2", "魅", 300, INK),
    ("c3n", "03  去全能", 40, STEEL),
    ("c3", "全能", 210, INK),
    ("pre", "现实很难出现“大洋国”", 38, STEEL),
    ("calm", "不必恐惧", 118, BONE),
    ("warn", "但要警惕", 118, BONE),
]

for name, text, size, color in ITEMS:
    font = ImageFont.truetype(FONT_FILE, int(round(size * 2.0)))
    box = font.getbbox(text)
    pad = 12
    w = box[2] - box[0] + pad * 2
    h = box[3] - box[1] + pad * 2
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.text((pad - box[0], pad - box[1]), text, font=font, fill=color)
    img.save(OUT / f"{name}.png")

# 半透明副本
img = Image.open(OUT / "tiger.png").copy()
alpha = img.getchannel("A").point(lambda v: int(v * 0.22))
img.putalpha(alpha)
img.save(OUT / "tiger_ghost.png")
print("baked", len(ITEMS) + 1)

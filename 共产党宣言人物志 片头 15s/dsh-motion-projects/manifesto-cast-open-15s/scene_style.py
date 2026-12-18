"""《共产党宣言》人物志 · 片头 · 四张风格帧（只出帧，不渲染成片）"""
from __future__ import annotations

from pathlib import Path

import manimgx as m

m.config.pixel_width = 1920
m.config.pixel_height = 1080
m.config.frame_rate = 30
m.config.background_color = "#F1E8D6"

FONT = "Noto Sans CJK SC"
PAPER, RED, INK, GRAY, ORANGE = "#F1E8D6", "#D03022", "#16130F", "#8D8578", "#D97757"
ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
PX = 135.0


def fx(px):
    return (px - 960.0) / PX


def fy(py):
    return (540.0 - py) / PX


def u(v):
    return v / PX


def T(s, size=34, color=INK, weight="BOLD"):
    return m.Text(s, font=FONT, font_size=size, color=color, weight=weight)


def block(w, h, color, cx=0.0, cy=0.0):
    r = m.Rectangle(width=u(w), height=u(h), color=color, stroke_width=0)
    r.set_fill(color, 1.0)
    r.move_to([cx, cy, 0])
    return r


def photo(name, w):
    im = m.ImageMobject(str(ASSETS / name))
    im.scale(u(w) / im.width)
    return im


def vtext(s, size, color=INK):
    g = m.VGroup()
    for ch in s:
        t = T(ch, size, color)
        if len(g) == 0:
            t.move_to([0, 0, 0])
        else:
            t.next_to(g[-1], m.DOWN, buff=0.10)
        g.add(t)
    return g


PANELS = [
    ("mug_met.png", "梅特涅", "蝴蝶大臣", "01"),
    ("mug_ji.png", "基佐", "发财吧", "02"),
    ("mug_sha.png", "尼古拉一世", "欧洲宪兵", "03"),
]


class StyleFrames(m.Scene):
    def construct(self):
        # ---------- A 幽灵 ----------
        a = m.VGroup()
        a.add(block(1920, 1080, PAPER))
        a.add(block(56, 880, INK, fx(660), fy(440)))
        drop = m.Circle(radius=u(52), color=INK, stroke_width=0)
        drop.set_fill(INK, 1.0)
        drop.move_to([fx(660), fy(900), 0])
        a.add(drop)
        a.add(T("0 1  ／  幽 灵", 24, INK, "NORMAL").move_to([fx(220), fy(70), 0]))
        a.add(T("1 8 4 8 · 伦 敦", 26, INK, "NORMAL").move_to([fx(1620), fy(70), 0]))
        a.add(T("一个幽灵，共产主义的幽灵，在欧洲游荡", 30, GRAY, "NORMAL").move_to([fx(1200), fy(720), 0]))
        self.add(a)
        self.wait(1.8)
        self.remove(a)

        # ---------- L 三联 ----------
        l = m.VGroup()
        l.add(block(1920, 1080, PAPER))
        l.add(block(1920, 88, INK, 0, fy(44)))
        l.add(T("0 2  ／  围 剿", 24, PAPER, "NORMAL").move_to([fx(210), fy(44), 0]))
        l.add(T("1 8 4 8 · 伦 敦", 24, PAPER, "NORMAL").move_to([fx(1650), fy(44), 0]))
        for i, (asset, name, tag, num) in enumerate(PANELS):
            left = 113 + i * 574
            l.add(block(78, 640, RED, fx(left + 39), fy(560)))
            ph = photo(asset, 460)
            ph.move_to([fx(left + 316), fy(560), 0])
            l.add(ph)
            frame = m.Rectangle(width=u(460), height=u(640), color=INK, stroke_width=2)
            frame.move_to([fx(left + 316), fy(560), 0])
            l.add(frame)
            l.add(block(460, 46, INK, fx(left + 316), fy(858)))
            nm = vtext(name, 26, PAPER)
            nm.move_to([fx(left + 39), fy(560), 0])
            l.add(nm)
            l.add(T(tag, 22, PAPER, "NORMAL").move_to([fx(left + 205), fy(858), 0]))
            l.add(T(num, 22, PAPER, "NORMAL").move_to([fx(left + 432), fy(858), 0]))
        self.add(l)
        self.wait(1.8)
        self.remove(l)

        # ---------- B 压缝 + 红楔 ----------
        b = m.VGroup()
        b.add(block(1920, 1080, RED))
        b.add(block(1920, 150, INK, 0, fy(75)))
        b.add(block(1920, 150, INK, 0, fy(1005)))
        b.add(block(1920, 10, PAPER, 0, 0))
        wedge = m.Polygon([fx(560), 0, 0], [fx(1920), u(292), 0], [fx(1920), u(-292), 0])
        wedge.set_fill(PAPER, 1.0)
        wedge.set_stroke(INK, width=4)
        b.add(wedge)
        b.add(T("0 4  ／  合 围", 24, PAPER, "NORMAL").move_to([fx(220), fy(75), 0]))
        self.add(b)
        self.wait(1.8)
        self.remove(b)

        # ---------- C 标题 ----------
        c = m.VGroup()
        c.add(block(1920, 1080, PAPER))
        title = T("共产党宣言", 118, INK)
        title.move_to([fx(700), fy(400), 0])
        c.add(title)
        sub = T("人物志", 50, INK)
        sub.next_to(title, m.RIGHT, buff=0.22)
        sub.align_to(title, m.DOWN)
        c.add(sub)
        rr = m.Rectangle(width=title.width, height=u(9), color=RED, stroke_width=0)
        rr.set_fill(RED, 1.0)
        rr.move_to([title.get_center()[0], fy(566), 0])
        c.add(rr)
        c.add(T("三种权力，一句话", 30, ORANGE, "NORMAL").move_to([fx(700), fy(626), 0]))
        sis = photo("sister_circle.png", 240)
        sis.move_to([fx(190), fy(870), 0])
        c.add(sis)
        c.add(T("第 一 集 · 梅 特 涅", 22, GRAY, "NORMAL").move_to([fx(1600), fy(1000), 0]))
        self.add(c)
        self.wait(2.0)
"""《共产党宣言》人物志 · 片头 · 15s · 1920x1080 / 30fps · 六拍"""
from __future__ import annotations

from pathlib import Path

import manimgx as m
from timeline import TimedScene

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
LEFT0, STEP, YC = 113, 574, fy(520)


class Main(TimedScene):
    def setup(self):
        super().setup()
        self.cur = []

    def at(self, t):
        d = float(t) - float(self.time)
        if d > 0.002:
            self.wait(d)

    def put(self, *mobs):
        for mob in mobs:
            self.add(mob)
            self.cur.append(mob)
        return mobs[0] if len(mobs) == 1 else mobs

    def cut(self):
        alive = [x for x in self.cur if x in self.mobjects]
        if alive:
            self.remove(*alive)
        self.cur = []

    def panel(self, idx, t0):
        asset, name, tag, num = PANELS[idx]
        left = LEFT0 + idx * STEP
        self.at(t0)
        parts = []
        parts.append(self.put(block(78, 640, RED, fx(left + 39), YC)))
        parts.append(self.put(block(460, 46, INK, fx(left + 316), YC - u(297))))
        ph = photo(asset, 460)
        ph.move_to([fx(left + 316), YC, 0])
        ph.shift([u(40), 0, 0])
        parts.append(self.put(ph))
        fr = m.Rectangle(width=u(460), height=u(640), color=INK, stroke_width=2)
        fr.move_to([fx(left + 316), YC, 0])
        fr.shift([u(40), 0, 0])
        parts.append(self.put(fr))
        self.play(ph.animate.shift([u(-40), 0, 0]), fr.animate.shift([u(-40), 0, 0]), run_time=0.10, rate_func=m.linear)
        chars = vtext(name, 26, PAPER)
        chars.move_to([fx(left + 39), YC, 0])
        for j, ch in enumerate(chars):
            self.at(t0 + 0.14 + j * 0.070)
            parts.append(self.put(ch))
        self.at(t0 + 0.18 + len(chars) * 0.070)
        parts.append(self.put(T(tag, 22, PAPER, "NORMAL").move_to([fx(left + 205), YC - u(297), 0])))
        parts.append(self.put(T(num, 22, PAPER, "NORMAL").move_to([fx(left + 432), YC - u(297), 0])))
        g = m.VGroup(*parts)
        self.panels.append(g)
        return g

    def construct(self):
        # ================= 01 幽灵 =================
        self.at(0.0)
        self.cue("ghost")
        self.put(block(1920, 1080, PAPER))
        self.at(0.10)
        axis = block(56, 880, INK, fx(660), fy(440) + u(760))
        self.put(axis)
        self.play(axis.animate.move_to([fx(660), fy(440), 0]), run_time=0.14, rate_func=m.linear)
        drop = m.Circle(radius=u(52), color=INK, stroke_width=0)
        drop.set_fill(INK, 1.0)
        drop.move_to([fx(660), fy(898), 0])
        drop.scale(0.06)
        self.put(drop)
        self.put(T("0 1  ／  幽 灵", 24, INK, "NORMAL").move_to([fx(210), fy(70), 0]))
        self.put(T("1 8 4 8 · 伦 敦", 26, INK, "NORMAL").move_to([fx(1640), fy(70), 0]))
        self.at(0.34)
        self.play(drop.animate.scale(16.7), run_time=1.35, rate_func=m.linear)
        self.at(1.05)
        self.put(T("一个幽灵，共产主义的幽灵，在欧洲游荡", 30, GRAY, "NORMAL").move_to([fx(1200), fy(720), 0]))
        self.at(2.2)

        # ================= 02 围剿 =================
        self.cue("lineup")
        self.cut()
        self.panels = []
        self.put(block(1920, 1080, PAPER))
        self.put(block(1920, 88, INK, 0, fy(44)))
        self.put(T("0 2  ／  围 剿", 24, PAPER, "NORMAL").move_to([fx(200), fy(44), 0]))
        self.put(T("1 8 4 8 · 伦 敦", 24, PAPER, "NORMAL").move_to([fx(1660), fy(44), 0]))
        for i, t0 in enumerate([2.42, 3.52, 4.72]):
            self.panel(i, t0)
        self.at(6.4)

        # ================= 03 重排 =================
        self.cue("resort")
        self.at(6.55)
        self.play(
            self.panels[2].animate.shift([u(-2 * STEP), 0, 0]),
            self.panels[0].animate.shift([u(STEP), 0, 0]),
            self.panels[1].animate.shift([u(STEP), 0, 0]),
            run_time=0.22,
            rate_func=m.linear,
        )
        self.at(7.05)
        l1 = T("沙皇、", 64, INK)
        l2 = T("梅特涅和基佐", 64, RED)
        l2.next_to(l1, m.RIGHT, buff=0.06)
        line = m.VGroup(l1, l2)
        line.move_to([fx(860), fy(922), 0])
        self.put(l1, l2)
        note = T("原句作「教皇和沙皇、梅特涅和基佐」——本季先做后三位", 20, GRAY, "NORMAL")
        note.move_to([fx(860), fy(1002), 0])
        self.at(7.5)
        self.put(note)
        self.at(8.0)
        for g in self.panels:
            if g in self.mobjects:
                self.remove(g)
        for i in range(3):
            left = LEFT0 + i * STEP
            self.put(block(546, 12, RED, fx(left + 273), 0))
        self.at(8.35)
        self.put(block(1920, 12, RED, 0, 0))
        self.at(8.8)

        # ================= 04 合围 =================
        self.cue("tighten")
        self.cut()
        self.put(block(1920, 1080, RED))
        self.put(block(1920, 10, PAPER, 0, 0))
        top = block(1920, 150, INK, 0, fy(75) - u(170))
        bot = block(1920, 150, INK, 0, fy(1005) + u(170))
        self.put(top, bot)
        self.at(8.95)
        self.play(top.animate.move_to([0, fy(75), 0]), bot.animate.move_to([0, fy(1005), 0]), run_time=0.35, rate_func=m.linear)
        self.at(9.32)
        self.put(T("0 4  ／  合 围", 24, PAPER, "NORMAL").move_to([fx(205), fy(75), 0]))
        self.at(9.55)
        wedge = m.Polygon([fx(560), 0, 0], [fx(1920), u(292), 0], [fx(1920), u(-292), 0])
        wedge.set_fill(PAPER, 1.0)
        wedge.set_stroke(INK, width=4)
        wedge.shift([u(1380), 0, 0])
        self.put(wedge)
        self.play(wedge.animate.shift([u(-1380), 0, 0]), run_time=0.50, rate_func=m.linear)
        self.at(10.4)

        # ================= 05 标题 =================
        self.cue("title")
        self.cut()
        self.put(block(1920, 1080, PAPER))
        title_chars = [T(c, 118, INK) for c in "共产党宣言"]
        adv = title_chars[0].width * 1.03
        x0 = fx(700) - 2.0 * adv
        for j, ch in enumerate(title_chars):
            ch.move_to([x0 + j * adv, fy(400), 0])
        for j, ch in enumerate(title_chars):
            self.at(10.55 + j * 0.062)
            self.put(ch)
        tw = 4 * adv + title_chars[0].width
        dummy = T("人物志", 50, INK)
        dummy.move_to([x0 + tw + u(64) + dummy.width / 2.0, fy(400) - u(34), 0])
        self.at(10.92)
        self.put(dummy)
        rr = m.Rectangle(width=u(10), height=u(9), color=RED, stroke_width=0)
        rr.set_fill(RED, 1.0)
        rr.move_to([x0 + tw / 2.0, fy(566), 0])
        self.put(rr)
        self.at(11.10)
        self.play(rr.animate.stretch_to_fit_width(tw), run_time=0.18, rate_func=m.linear)
        self.at(11.45)
        self.put(T("三种权力，一句话", 30, ORANGE, "NORMAL").move_to([x0 + tw / 2.0, fy(626), 0]))
        self.at(11.75)
        self.put(T("第 一 集 · 梅 特 涅", 22, GRAY, "NORMAL").move_to([fx(1600), fy(1000), 0]))
        self.at(14.4)

        # ================= 06 签名 =================
        self.cue("sign")
        sis = photo("sister_circle.png", 240)
        sis.move_to([fx(190), fy(870), 0])
        self.put(sis)
        self.at(14.86)
        self.put(block(1920, 1080, INK))
        self.at(15.0)
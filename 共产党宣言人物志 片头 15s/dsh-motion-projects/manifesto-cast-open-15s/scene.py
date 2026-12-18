"""《共产党宣言》人物志 · 片头 · 10s · 挤 → 爆 → 淹 → 头像提问"""
from __future__ import annotations

from pathlib import Path

import manimgx as m
from timeline import TimedScene

m.config.pixel_width = 1920
m.config.pixel_height = 1080
m.config.frame_rate = 30
m.config.background_color = "#F1E8D6"

FONT = "Noto Sans CJK SC"
PAPER, RED, INK, GRAY = "#F1E8D6", "#D03022", "#16130F", "#8D8578"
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


CARD_W, CARD_H = 340, 470
CARD_CY = 500
NEW_L, PUSH = 1480, 230
FINAL_L = [NEW_L - 2 * PUSH, NEW_L - PUSH, NEW_L]
STRIPS = 8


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

    def shake(self, dx=4, dy=0, t=0.06):
        alive = [x for x in self.cur if x in self.mobjects]
        if not alive:
            return
        self.play(*[x.animate.shift([u(dx), u(dy), 0]) for x in alive], run_time=t / 2.0, rate_func=m.linear)
        self.play(*[x.animate.shift([u(-dx), u(-dy), 0]) for x in alive], run_time=t / 2.0, rate_func=m.linear)

    def card(self, idx):
        im = photo("card%d.png" % idx, CARD_W)
        im.move_to([fx(NEW_L + CARD_W / 2.0), fy(CARD_CY), 0])
        im.rotate(-3 * m.DEGREES)
        im.shift([u(520), 0, 0])
        self.put(im)
        return im

    def boom(self, idx, left):
        cols, rows = 8, 10
        tw, th = CARD_W / float(cols), CARD_H / float(rows)
        cells = []
        for r in range(rows):
            for cc in range(cols):
                tile = photo("dust%d_%d%d.png" % (idx, r, cc), tw)
                tile.move_to([fx(left + (cc + 0.5) * tw), fy(CARD_CY - CARD_H / 2.0 + (r + 0.5) * th), 0])
                cells.append(tile)
        grp = m.VGroup(*cells)
        grp.rotate(-3 * m.DEGREES)
        self.put(*cells)
        moves = []
        for r in range(rows):
            for cc in range(cols):
                tile = cells[r * cols + cc]
                f = ((idx * 37 + r * 13 + cc * 7) % 17) / 16.0
                dist = 0.55 + 1.05 * f
                dx = (cc - (cols - 1) / 2.0) * 165 * dist
                dy = ((rows - 1) / 2.0 - r) * 135 * dist
                ang = (f - 0.5) * 70.0 + ((idx + r + cc) % 5 - 2) * 6.0
                moves.append(tile.animate.shift([u(dx), u(dy), 0]).rotate(ang * m.DEGREES).scale(0.03))
        self.play(*moves, run_time=0.32, rate_func=m.ease_out_sine)

    def construct(self):
        self.at(0.0)
        self.cue("axis")
        self.put(block(1920, 1080, PAPER))
        axis = block(1500, 42, RED)
        axis.rotate(45 * m.DEGREES)
        axis.move_to([fx(420), fy(420), 0])
        axis.shift([u(-780), u(780), 0])
        self.put(axis)
        self.play(axis.animate.shift([u(780), u(-780), 0]), run_time=0.18, rate_func=m.linear)

        self.at(0.55)
        self.cue("trio")
        c0 = self.card(0)
        self.play(c0.animate.shift([u(-520), 0, 0]), run_time=0.24, rate_func=m.ease_out_sine)
        self.shake(3)

        self.at(1.15)
        c1 = self.card(1)
        self.play(
            c0.animate.shift([u(-PUSH), 0, 0]),
            c1.animate.shift([u(-520), 0, 0]),
            run_time=0.30,
            rate_func=m.ease_in_out_sine,
        )
        self.shake(3)

        self.at(1.68)
        c2 = self.card(2)
        cards = [c0, c1, c2]
        self.play(
            c0.animate.shift([u(-PUSH), 0, 0]),
            c1.animate.shift([u(-PUSH), 0, 0]),
            c2.animate.shift([u(-520), 0, 0]),
            run_time=0.30,
            rate_func=m.ease_in_out_sine,
        )
        self.shake(4)
        self.at(2.30)
        # ===== 爆炸 =====
        self.cue("boom")
        for k, t0 in enumerate([2.45, 2.68, 2.91]):
            self.at(t0)
            self.remove(cards[k])
            self.cur = [x for x in self.cur if x is not cards[k]]
            self.boom(k, FINAL_L[k])
        self.at(3.35)

        for x in list(self.cur):
            if x in self.mobjects:
                self.remove(x)
        self.cur = []
        self.put(block(1920, 1080, PAPER))
        self.cue("flood")
        slab = block(2100, 1080, RED, fx(960), 0)
        seam = block(18, 1080, PAPER, fx(960 - 1050 - 9), 0)
        hair = block(5, 1080, INK, fx(960 - 1050 - 24), 0)
        wave = m.VGroup(slab, seam, hair)
        wave.shift([u(1700), 0, 0])
        self.put(wave)
        self.play(wave.animate.shift([u(-1700), 0, 0]), run_time=0.32, rate_func=m.linear)
        self.shake(4)
        self.at(3.70)
        for x in list(self.cur):
            if x in self.mobjects:
                self.remove(x)
        self.cur = []
        self.put(block(1920, 1080, RED))
        self.at(4.10)

        self.cue("sister")
        sis = photo("sister_avatar.png", 600)
        sis.move_to([fx(960), fy(420), 0])
        sis.scale(1.14)
        sis.shift([u(-760), 0, 0])
        self.put(sis)
        self.play(sis.animate.shift([u(760), 0, 0]), run_time=0.12, rate_func=m.linear)
        self.play(sis.animate.scale(1 / 1.14), run_time=0.05, rate_func=m.linear)
        self.shake(6)
        self.at(5.05)

        self.cue("caption")
        text = "《共产党宣言》里的人都是谁？"
        glyphs = [T(c, 48, INK) for c in text]
        adv = T("国", 48, INK).width * 1.04
        x0 = fx(960) - (len(glyphs) - 1) * adv / 2.0
        for j, gl in enumerate(glyphs):
            gl.move_to([x0 + j * adv, fy(862), 0])
        for j, gl in enumerate(glyphs):
            self.at(5.10 + j * 0.045)
            self.put(gl)
        self.at(9.55)
        self.put(block(1920, 1080, INK))
        self.at(10.0)
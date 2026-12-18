"""风格帧：四个关键构图（非成片）。"""
from pathlib import Path

import manimgx as m

FONT = "Noto Sans CJK SC"
INK = m.ManimColor("#0E0C0A")
BONE = m.ManimColor("#E8E0CC")
RED = m.ManimColor("#C42B22")
STEEL = m.ManimColor("#6F6A60")

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = INK

W = float(m.config.frame_width)
H = float(m.config.frame_height)
ASSETS = Path(__file__).with_name("assets")
POSTER = str(ASSETS / "bigbrother.png")


def bg(color):
    return m.Rectangle(width=W + 0.4, height=H + 0.4, fill_color=color,
                       fill_opacity=1, stroke_width=0)


class StyleFrames(m.Scene):
    def construct(self):
        # ---------- A 0-9 海报全屏 ----------
        self.add(bg(INK))
        poster = m.ImageMobject(POSTER).scale_to_fit_width(W + 0.06)
        poster.move_to([0.0, -1.72, 0])
        self.add(poster)

        slab = m.Rectangle(width=W + 0.4, height=3.5, fill_color=BONE,
                           fill_opacity=1, stroke_width=0).to_edge(m.UP, buff=0)
        self.add(slab)
        t1 = m.Text("老大哥", font=FONT, font_size=126, weight="BOLD", color=INK)
        t1.move_to([0.0, 5.95, 0])
        t2 = m.Text("在注视着你", font=FONT, font_size=40, weight="BOLD", color=RED)
        t2.move_to([0.0, 4.32, 0])
        self.add(t1, t2)
        rule = m.Rectangle(width=W + 0.4, height=0.14, fill_color=RED,
                           stroke_width=0).next_to(slab, m.DOWN, buff=0)
        self.add(rule)

        self.wait(9.0)

        # ---------- B 9-18 三问 ----------
        self.remove(*self.mobjects)
        self.add(bg(INK))
        rows = [("他在哪里", 140, 4.6, "01"), ("他是谁", 140, 1.1, "02"),
                ("他什么时候", 92, -2.5, "03"), ("注视你", 92, -3.6, None)]
        for s, size, y, idx in rows:
            t = m.Text(s, font=FONT, font_size=size, weight="BOLD", color=BONE)
            t.move_to([-3.3, y, 0], aligned_edge=m.LEFT)
            self.add(t)
            if idx:
                num = m.Text(idx, font=FONT, font_size=32, color=STEEL)
                num.next_to(t, m.UP, buff=0.14).align_to(t, m.LEFT)
                self.add(num)
        bar = m.Rectangle(width=0.12, height=11.0, fill_color=RED, stroke_width=0)
        bar.move_to([-3.62, 0.0, 0])
        self.add(bar)

        self.wait(9.0)

        # ---------- 中间空场 ----------
        self.remove(*self.mobjects)
        self.add(bg(INK))
        self.wait(70.0)

        # ---------- C 88-96 机构 ----------
        self.add(bg(BONE))
        head = m.Text("友爱部 · 第三科", font=FONT, font_size=30, color=STEEL)
        head.move_to([-3.1, 6.3, 0], aligned_edge=m.LEFT)
        self.add(head)

        lines = m.VGroup()
        for k in range(7):
            y = 4.7 - k * 1.2
            lines.add(m.Line([-3.2, y, 0], [3.2, y, 0], color=INK, stroke_width=3))
        for k in range(3):
            x = -3.2 + k * 3.2
            lines.add(m.Line([x, 4.7, 0], [x, -2.5, 0], color=INK, stroke_width=3))
        cell = m.Rectangle(width=0.38, height=0.38, color=RED, stroke_width=7)
        cell.move_to([-0.9, 0.5, 0])
        redact = m.Rectangle(width=6.4, height=1.18, fill_color=INK,
                             fill_opacity=1, stroke_width=0)
        redact.move_to([0.0, 2.3, 0])
        self.add(lines, cell, redact)

        stamp = m.Circle(radius=0.95, color=RED, stroke_width=10)
        stamp.move_to([1.95, -4.1, 0])
        stamp_text = m.Text("已阅", font=FONT, font_size=60, weight="BOLD", color=RED)
        stamp_text.move_to(stamp.get_center())
        self.add(stamp, stamp_text)

        small = m.ImageMobject(POSTER).scale_to_fit_height(2.4)
        small.move_to([2.45, 5.65, 0])
        small.rotate(-4 * m.DEGREES)
        self.add(small)

        cap = m.Text("它只是一套机构", font=FONT, font_size=74, weight="BOLD", color=INK)
        cap.move_to([0.0, -6.1, 0])
        self.add(cap)

        self.wait(8.0)
        self.remove(*self.mobjects)
        self.add(bg(INK))
        self.wait(16.0)

        # ---------- D 112-120 收束 ----------
        self.add(bg(INK))
        photo = m.ImageMobject(POSTER).scale_to_fit_height(2.1)
        photo.move_to([-2.75, 5.2, 0])
        self.add(photo)
        pre = m.Text("现实很难出现“大洋国”", font=FONT, font_size=38, color=STEEL)
        pre.move_to([-3.3, 2.85, 0], aligned_edge=m.LEFT)
        self.add(pre)
        calm = m.Text("不必恐惧", font=FONT, font_size=128, weight="BOLD", color=BONE)
        calm.move_to([-3.3, 0.55, 0], aligned_edge=m.LEFT)
        self.add(calm)

        band = m.Rectangle(width=W + 0.4, height=4.6, fill_color=RED,
                           fill_opacity=1, stroke_width=0)
        band.move_to([0.0, -4.8, 0])
        self.add(band)
        warn = m.Text("但要警惕", font=FONT, font_size=142, weight="BOLD", color=BONE)
        warn.move_to([0.0, -4.8, 0])
        self.add(warn)

        self.wait(8.0)

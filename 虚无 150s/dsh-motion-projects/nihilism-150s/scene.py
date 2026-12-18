"""虚无 · 150s · 1080x1920 / 30fps · 先锋构成主义（满版色场 + 斜切 + 巨型字）."""
from __future__ import annotations

from pathlib import Path

import numpy as np

import manimgx as m
from timeline import TimedScene

m.config.pixel_width = 1080
m.config.pixel_height = 1920
m.config.frame_rate = 30
m.config.background_color = "#E9E0CC"

FONT = "Microsoft YaHei"
PAPER = "#E9E0CC"
INK = "#14100E"
RED = "#C8102E"
STEEL = "#6F6A60"
DEEP = "#101417"
FW, FH = 8.0, 14.2222
ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"


def T(s, size=44, color=INK, weight="NORMAL", max_w=None, **kw):
    t = m.Text(s, font=FONT, font_size=size, color=color, weight=weight, **kw)
    if max_w is not None and t.width > max_w:
        t.scale(max_w / t.width)
    return t


def field(color):
    r = m.Rectangle(width=FW, height=FH, color=color, stroke_width=0)
    r.set_fill(color, 1.0)
    return r


def band(color, width=1.0, angle=22.0, cx=0.0, cy=0.0, height=18.0):
    b = m.Rectangle(width=width, height=height, color=color, stroke_width=0)
    b.set_fill(color, 1.0)
    b.rotate(angle * m.DEGREES)
    b.move_to([cx, cy, 0])
    return b


def hline(x0, x1, y, color=INK, w=6):
    return m.Line([x0, y, 0], [x1, y, 0], color=color, stroke_width=w)


def vline(x, y0, y1, color=INK, w=6):
    return m.Line([x, y0, 0], [x, y1, 0], color=color, stroke_width=w)


def ruler(x0, y, length, ticks=12, color=INK, w=5, tick_h=0.22):
    g = m.VGroup(m.Line([x0, y, 0], [x0 + length, y, 0], color=color, stroke_width=w))
    for i in range(ticks + 1):
        x = x0 + length * i / ticks
        h = tick_h * 1.8 if i % 5 == 0 else tick_h
        g.add(m.Line([x, y, 0], [x, y - h, 0], color=color, stroke_width=max(2, w - 2)))
    return g


class Main(TimedScene):
    late_threshold = 0.35

    # ---------- 基础 ----------
    def at(self, t):
        d = float(t) - float(self.time)
        if d > 0.002:
            self.wait(d)

    def cut(self, color):
        for mob in list(self.mobjects):
            self.remove(mob)
        f = field(color)
        self.add(f)
        return f

    def rail(self, code, name, fg=INK, dim=STEEL, sq=RED, sq_fg=PAPER):
        sqr = m.Rectangle(width=0.72, height=0.58, color=sq, stroke_width=0)
        sqr.set_fill(sq, 1.0).move_to([-3.49, 6.38, 0])
        num = T(code, 30, sq_fg, "BOLD").move_to([-3.49, 6.38, 0])
        lab = T(name, 26, fg, "BOLD").move_to([-3.06, 6.38, 0], aligned_edge=m.LEFT)
        ln = hline(-3.52, 3.52, 6.02, color=dim, w=2)
        group = m.VGroup(sqr, num, lab, ln)
        self.add(group)
        return group

    def cap(self, a, b=None, size=44, c1=INK, c2=RED):
        g = m.VGroup(T(a, size, c1, max_w=7.1).move_to([0, -4.55, 0]))
        if b:
            g.add(T(b, size, c2, "BOLD", max_w=7.1).move_to([0, -5.45, 0]))
        self.play(m.FadeIn(g, shift=m.UP * 0.22), run_time=0.38)
        return g

    def rise(self, mob, dy=0.35, run_time=0.5, rate=m.ease_out_cubic):
        self.play(m.FadeIn(mob, shift=m.UP * dy), run_time=run_time, rate_func=rate)
        return mob

    def slam(self, mob, run_time=0.2):
        self.play(m.GrowFromCenter(mob), run_time=run_time, rate_func=m.ease_out_cubic)
        return mob

    # ---------- 镜头 ----------
    def s01(self):
        self.cue("s01")
        self.cut(DEEP)
        b1 = band(RED, width=0.72, angle=22, cx=2.55, cy=4.9)
        self.slam(b1, 0.24)
        t1 = T("大学生", 168, PAPER, "BOLD", max_w=7.0).move_to([-0.55, 4.45, 0])
        self.at(0.5)
        self.rise(t1, run_time=0.6)
        t2 = T("为什么", 168, PAPER, "BOLD", max_w=7.0).move_to([-0.55, 2.45, 0])
        self.at(1.1)
        self.rise(t2, run_time=0.6)
        t3 = T("感到虚无", 168, RED, "BOLD", max_w=6.6).move_to([-0.55, 0.45, 0])
        self.at(1.7)
        self.slam(t3, 0.26)
        line = hline(-3.4, 3.4, -0.55, color=STEEL, w=2)
        self.at(2.6)
        self.add(line)
        self.at(3.3)
        self.cap("这不是情绪问题。", "是结构问题。", c1=PAPER)
        self.at(9)

    def s02(self):
        self.cue("s02")
        self.cut(PAPER)
        self.rail("01", "高中")
        h = T("它给过你一个意义", 84, INK, "BOLD", max_w=7.0).move_to([-3.45, 5.05, 0], aligned_edge=m.LEFT)
        self.at(9.5)
        self.rise(h, run_time=0.55)
        rows = [("01", "唯一目标", "升学"), ("02", "唯一尺度", "分数"),
                ("03", "高频反馈", "排名"), ("04", "同频共同体", "班级")]
        for i, (n, lab, val) in enumerate(rows):
            y = 3.05 - i * 1.42
            sqr = m.Rectangle(width=0.72, height=0.62, color=RED, stroke_width=0)
            sqr.set_fill(RED, 1.0).move_to([-3.44, y, 0])
            num = T(n, 30, PAPER, "BOLD").move_to([-3.44, y, 0])
            v = T(val, 72, INK, "BOLD", max_w=4.4).move_to([-2.85, y, 0], aligned_edge=m.LEFT)
            l = T(lab, 30, STEEL).move_to([3.4, y, 0], aligned_edge=m.RIGHT)
            ln = hline(-3.45, 3.4, y - 0.62, color=STEEL, w=2)
            g = m.VGroup(sqr, num, v, l, ln)
            self.at(10.8 + i * 1.5)
            self.play(m.FadeIn(g, shift=m.UP * 0.25), run_time=0.42)
        self.at(17.4)
        self.cap("简单，粗暴，而且有效。")
        self.at(21)

    def s03(self):
        self.cue("s03")
        self.cut(RED)
        self.rail("02", "大学", fg=PAPER, dim="#8C3A38", sq=INK, sq_fg=PAPER)
        ghost = m.VGroup()
        names = ("目标", "尺度", "排名", "班级")
        for i, nm in enumerate(names):
            x = -1.6 if i % 2 == 0 else 1.6
            y = 5.05 if i < 2 else 3.85
            r = m.Rectangle(width=2.7, height=0.98, color=PAPER, stroke_width=3)
            r.move_to([x, y, 0])
            t = T(nm, 34, PAPER, "BOLD").move_to([x, y, 0])
            ghost.add(r, t)
        self.at(21.5)
        self.play(m.FadeIn(ghost), run_time=0.35)
        slash = band(INK, width=0.78, angle=-21, cx=0.25, cy=4.55, height=3.9)
        self.at(22.6)
        self.play(m.GrowFromCenter(slash), run_time=0.32)
        big = T("拆掉了", 160, PAPER, "BOLD", max_w=6.8).move_to([-0.5, 1.0, 0])
        self.at(23.8)
        self.slam(big, 0.24)
        self.at(25.6)
        self.cap("体系被拆得很干净。", "没有替代。", c1=PAPER, c2=INK)
        self.at(31)

    def s04(self):
        self.cue("s04")
        self.cut(PAPER)
        self.rail("03", "自由")
        big = T("自由", 200, INK, "BOLD", max_w=6.6).move_to([-1.55, 4.45, 0])
        self.at(31.6)
        self.rise(big, run_time=0.6)
        sq = m.Rectangle(width=3.3, height=3.3, color=RED, stroke_width=7)
        sq.move_to([0.15, 0.35, 0])
        self.at(32.8)
        self.play(m.Create(sq), run_time=0.8)
        lab = T("意义的一块空地", 30, STEEL).move_to([0.15, -1.65, 0])
        self.at(34.2)
        self.play(m.FadeIn(lab), run_time=0.35)
        self.at(35.0)
        self.cap("自由不生产意义。", "它只是意义的一块空地。")
        self.at(43)

    def s05(self):
        self.cue("s05")
        self.cut(DEEP)
        self.rail("04", "尺度", fg=PAPER, dim="#6E675C")
        h = T("一百把尺子", 96, PAPER, "BOLD", max_w=6.6).move_to([-3.45, 5.15, 0], aligned_edge=m.LEFT)
        self.at(43.5)
        self.rise(h, run_time=0.5)
        items = [("绩点", 5), ("实习", 8), ("竞赛", 11), ("社团", 16), ("外形", 24), ("家庭", 40)]
        xs = np.linspace(-3.0, 3.0, 6)
        top, bot = 3.45, -1.45
        for i, (nm, n) in enumerate(items):
            x = float(xs[i])
            col = RED if nm == "社团" else (PAPER if i % 2 == 0 else STEEL)
            g = m.VGroup(m.Line([x, bot, 0], [x, top, 0], color=col, stroke_width=5))
            for k in range(n + 1):
                y = bot + (top - bot) * k / n
                g.add(m.Line([x, y, 0], [x + 0.32, y, 0], color=col, stroke_width=3))
            self.at(44.4 + i * 0.55)
            self.play(m.Create(g), run_time=0.42)
            lab = T(nm, 30, col if col != STEEL else "#B9B2A2", "BOLD").move_to([x, -2.3, 0])
            self.play(m.FadeIn(lab), run_time=0.2)
        self.at(50.5)
        self.cap("每一个都在量你，而你不在同一把尺子上。", c1=PAPER)
        self.at(56)

    def s06(self):
        self.cue("s06")
        self.cut(PAPER)
        self.rail("05", "不可比")
        h = T("多元 ≠ 自由", 96, INK, "BOLD", max_w=6.6).move_to([-3.45, 5.15, 0], aligned_edge=m.LEFT)
        self.at(56.5)
        self.rise(h, run_time=0.55)
        r1 = ruler(-3.2, 2.35, 6.4, ticks=8, color=INK, w=6)
        r2 = ruler(-2.75, 1.35, 6.0, ticks=26, color=RED, w=5, tick_h=0.14)
        r3 = ruler(-3.45, 0.35, 6.9, ticks=4, color=STEEL, w=5)
        self.at(57.6)
        self.play(m.Create(r1), run_time=0.5)
        self.at(58.2)
        self.play(m.Create(r2), run_time=0.5)
        self.at(58.8)
        self.play(m.Create(r3), run_time=0.5)
        note = T("同一段路，三种读数", 28, STEEL).move_to([0, -0.5, 0])
        self.at(59.6)
        self.play(m.FadeIn(note), run_time=0.3)
        self.at(60.4)
        self.cap("尺子越多，越确认不了自己够不够好。", "努力与回报的因果链，也断了。")
        self.at(68)

    def s07(self):
        self.cue("s07")
        self.cut(RED)
        self.rail("06", "功绩", fg=PAPER, dim="#8C3A38", sq=INK, sq_fg=PAPER)
        old = T("我应当", 110, PAPER, "BOLD").move_to([-0.6, 4.5, 0])
        self.at(68.5)
        self.rise(old, run_time=0.45)
        c0 = old.get_center()
        strike = hline(c0[0] - old.width / 2 - 0.18, c0[0] + old.width / 2 + 0.18, c0[1] - 0.16, color=INK, w=11)
        self.at(69.8)
        self.play(m.Create(strike), run_time=0.3)
        new = T("我能", 170, INK, "BOLD").move_to([-0.9, 2.15, 0])
        self.at(70.8)
        self.slam(new, 0.24)
        self.at(72.2)
        self.cap("韩炳哲：规训，被内化为自我剥削。", "每一次失败，都成了个人能力的证明。", c1=PAPER, c2=INK)
        self.at(80)

    def s08(self):
        self.cue("s08")
        self.cut(PAPER)
        self.rail("07", "可信结构")
        h = T("一起活的人", 84, INK, "BOLD", max_w=6.4).move_to([-3.45, 5.15, 0], aligned_edge=m.LEFT)
        self.at(80.5)
        self.rise(h, run_time=0.5)
        band = m.ImageMobject(str(ASSETS / "students-silk.png"), scale_to_resolution=1080)
        band.scale(5.3 / band.width)
        band.move_to([0.0, 2.35, 0])
        frame_b = m.Rectangle(width=band.width + 0.12, height=band.height + 0.12,
                              color=INK, stroke_width=4).move_to([0.0, 2.35, 0])
        self.at(81.4)
        self.play(m.FadeIn(band), run_time=0.45)
        self.play(m.Create(frame_b), run_time=0.3)
        xs = np.linspace(-3.0, 3.0, 8)
        ys = np.linspace(-0.35, -2.25, 3)
        dots = m.VGroup(*[m.Dot([float(x), float(y), 0], radius=0.075, color=INK)
                          for y in ys for x in xs])
        self.at(83.4)
        self.play(m.FadeIn(dots), run_time=0.35)
        rng = np.random.default_rng(7)
        dsts = [[rng.uniform(-3.2, 3.2), rng.uniform(-2.6, 0.0), 0] for _ in dots]
        self.at(85.2)
        self.play(*[d.animate.move_to(p) for d, p in zip(dots, dsts)],
                  run_time=1.4, rate_func=m.ease_in_out_cubic)
        dots[9].set_color(RED)
        self.at(87.0)
        self.cap("信念，需要有人和你一起信。", "教室、同桌、那一小群人，散了。")
        self.at(92)

    def s09(self):
        self.cue("s09")
        self.cut(DEEP)
        self.rail("08", "毕业", fg=PAPER, dim="#6E675C")
        h = T("全部时间，都在准备", 84, PAPER, "BOLD", max_w=7.0).move_to([-3.45, 5.35, 0], aligned_edge=m.LEFT)
        self.at(92.5)
        self.rise(h, run_time=0.5)
        cover = m.ImageMobject(str(ASSETS / "cover.png"), scale_to_resolution=1080)
        cover.scale(3.15 / cover.width)
        cover.rotate(2.5 * m.DEGREES).move_to([-2.0, 2.0, 0])
        frame = m.Rectangle(width=cover.width + 0.14, height=cover.height + 0.14,
                            color=PAPER, stroke_width=4)
        frame.rotate(2.5 * m.DEGREES).move_to([-2.0, 2.0, 0])
        self.at(93.6)
        self.play(m.FadeIn(cover), run_time=0.5)
        self.play(m.Create(frame), run_time=0.3)
        q1 = T("失业？", 84, PAPER, "BOLD").move_to([1.65, 3.25, 0])
        q2 = T("就业？", 84, RED, "BOLD").move_to([1.65, 2.2, 0])
        self.at(95.2)
        self.play(m.FadeIn(q1, shift=m.RIGHT * 0.25), run_time=0.4)
        self.play(m.FadeIn(q2, shift=m.RIGHT * 0.25), run_time=0.4)
        ay = -1.05
        axis = hline(-3.4, 3.3, ay, color=PAPER, w=4)
        ticks = m.VGroup(*[m.Line([x, ay, 0], [x, ay - 0.24, 0], color=STEEL, stroke_width=3)
                           for x in np.linspace(-3.3, 3.2, 13)])
        self.at(97.2)
        self.play(m.Create(axis), m.Create(ticks), run_time=0.5)
        now = m.Dot([-3.1, ay, 0], radius=0.12, color=RED)
        arrow = m.Arrow([-3.0, ay, 0], [3.85, ay, 0], color=PAPER, stroke_width=4, buff=0.05)
        self.play(m.GrowFromCenter(now), m.GrowArrow(arrow), run_time=0.8)
        lab_now = T("现在", 24, RED, "BOLD").move_to([-3.1, ay - 0.55, 0])
        lab_end = T("毕业", 24, STEEL, "BOLD").move_to([3.35, ay + 0.5, 0])
        self.add(lab_now, lab_end)
        floor = hline(-3.45, 3.45, -2.75, color=STEEL, w=2)
        self.at(98.6)
        self.play(m.Create(floor), run_time=0.35)
        self.cap("而未来，迟迟不到。", c1=PAPER, c2=RED)
        self.at(104)

    def s10(self):
        self.cue("s10")
        self.cut(RED)
        self.rail("09", "反应", fg=PAPER, dim="#8C3A38", sq=INK, sq_fg=PAPER)
        a = T("内卷", 170, PAPER, "BOLD", max_w=6.4).move_to([-0.4, 3.5, 0]).rotate(-4 * m.DEGREES)
        self.at(104.5)
        self.slam(a, 0.24)
        b = T("躺平", 170, INK, "BOLD", max_w=6.4).move_to([0.45, 0.1, 0]).rotate(-4 * m.DEGREES)
        self.at(106.0)
        self.slam(b, 0.24)
        self.at(108.2)
        self.cap("他们感觉到了。", "只是说不出来。", c1=PAPER, c2=INK)
        self.at(114)

    def s11(self):
        self.cue("s11")
        self.cut(PAPER)
        self.rail("10", "公式")
        a = T("虚无", 130, RED, "BOLD").move_to([-2.35, 4.85, 0], aligned_edge=m.LEFT)
        self.at(114.6)
        self.rise(a, run_time=0.5)
        eq = m.Rectangle(width=5.6, height=0.16, color=RED, stroke_width=0)
        eq.set_fill(RED, 1.0).move_to([0.0, 3.85, 0])
        self.at(115.6)
        self.play(m.GrowFromCenter(eq), run_time=0.4)
        row = m.VGroup(
            T("自由", 78, INK, "BOLD"),
            T("＋", 66, STEEL),
            T("无效", 78, INK, "BOLD"),
            T("＋", 66, STEEL),
            T("没有当下", 78, INK, "BOLD"),
        ).arrange(m.RIGHT, buff=0.3).move_to([0.0, 2.7, 0])
        if row.width > 7.2:
            row.scale(7.2 / row.width)
        self.at(116.4)
        self.play(m.FadeIn(row, shift=m.DOWN * 0.2), run_time=0.55)
        self.at(118.4)
        self.cap("这不是情绪。", "这是一个结构。")
        self.at(130)

    def s12(self):
        self.cue("s12")
        self.cut(PAPER)
        self.rail("11", "拆解")
        rows = [("无效", "怀疑自己", 3.6), ("没有当下", "找不到落点", 0.9)]
        for i, (l_, r_, y) in enumerate(rows):
            lt = T(l_, 84, INK, "BOLD", max_w=2.7).move_to([-2.55, y, 0], aligned_edge=m.LEFT)
            ar = m.Arrow([0.35, y, 0], [1.45, y, 0], color=RED, stroke_width=6, buff=0.05)
            rt = T(r_, 58, PAPER, "BOLD", max_w=2.5).move_to([2.3, y, 0])
            box = m.Rectangle(width=2.7, height=1.02, color=RED, stroke_width=0)
            box.set_fill(RED, 1.0).move_to([2.3, y, 0])
            self.at(130.5 + i * 1.6)
            self.play(m.FadeIn(lt, shift=m.RIGHT * 0.2), m.Create(ar), m.FadeIn(box), run_time=0.55)
            self.play(m.FadeIn(rt), run_time=0.2)
        self.at(134.0)
        self.cap("一处指向自己，一处指向空。", c1=INK)
        self.at(141)

    def s13(self):
        self.cue("s13")
        self.cut(DEEP)
        wedge = m.Polygon([-4.1, -7.2, 0], [-4.1, -1.4, 0], [-1.5, -7.2, 0],
                          color=RED, stroke_width=0)
        wedge.set_fill(RED, 1.0)
        self.add(wedge)
        a = T("虚无不是没有答案", 96, PAPER, "BOLD", max_w=7.0).move_to([0, 3.7, 0])
        self.at(141.6)
        self.rise(a, run_time=0.6)
        b = T("是没有地方站。", 150, RED, "BOLD", max_w=6.8).move_to([0, 1.05, 0])
        self.at(143.2)
        self.slam(b, 0.26)
        ln = hline(-3.4, 3.4, -1.5, color=STEEL, w=2)
        self.at(145.0)
        self.play(m.Create(ln), run_time=0.4)
        sig = T("林枫熠火", 30, STEEL, "BOLD").move_to([0, -6.35, 0])
        self.at(145.8)
        self.play(m.FadeIn(sig), run_time=0.4)
        self.at(150)

    def construct(self):
        self.s01()
        self.s02()
        self.s03()
        self.s04()
        self.s05()
        self.s06()
        self.s07()
        self.s08()
        self.s09()
        self.s10()
        self.s11()
        self.s12()
        self.s13()
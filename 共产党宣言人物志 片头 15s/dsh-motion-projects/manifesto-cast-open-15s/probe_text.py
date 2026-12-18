import manimgx as m
m.config.pixel_width = 1920
m.config.pixel_height = 1080
m.config.background_color = "#F1E8D6"

class Probe(m.Scene):
    def construct(self):
        marks = m.VGroup()
        for x in (-6, -3, 0, 3, 6):
            marks.add(m.Line([x, -4, 0], [x, 4, 0], color='#D03022', stroke_width=1))
        for y in (-3, 0, 3):
            marks.add(m.Line([-7.1, y, 0], [7.1, y, 0], color='#D03022', stroke_width=1))
        self.add(marks)
        t1 = m.Text('甲', font='Noto Sans CJK SC', font_size=118, color='#16130F')
        t1.move_to([-3, 3, 0])
        self.add(t1)
        t2 = m.Text('乙乙', font='Noto Sans CJK SC', font_size=118, color='#16130F')
        t2.move_to([3, 3, 0])
        self.add(t2)
        t3 = m.Text('沙皇、', font='Noto Sans CJK SC', font_size=68, color='#16130F')
        t3.move_to([0, 0, 0])
        self.add(t3)
        t4 = m.Text('梅特涅和基佐', font='Noto Sans CJK SC', font_size=68, color='#D03022')
        t4.next_to(t3, m.RIGHT, buff=0.06)
        self.add(t4)
        print('W', round(t1.width, 3), round(t2.width, 3), round(t3.width, 3), round(t4.width, 3))
        print('C', t3.get_center(), t1.get_center())
        self.wait(1)

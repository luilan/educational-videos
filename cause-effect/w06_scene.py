"""Why? Cause and Effect, episode 6 — Don't Stop at the Good Moment.

Render from the repo root:  ./render.sh cause-effect w06
Our numbers: code/w06_good_moment/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w06_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 6"
R = json.loads((Path(__file__).parent / "code/w06_good_moment/results.json").read_text())
T20 = R["twenty"]
BL, OR = BLUE_C, ORANGE
FALSE = lambda k, how="limit 1.96": R[str(k)][how]["false winners"]


class MomentVideo(CauseScene):
    VIDEO = "w06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.test, self.line, self.one_look, self.many, self.numbers, self.why, self.gone, self.fix1, self.fix2, self.price, self.outro):
            f()

    # ---------------------------------------------------------------- helpers
    def button(self, t, c, x, y, s=1.0):
        return VGroup(RoundedRectangle(width=2.6, height=1.0, corner_radius=0.3, color=c, fill_color=c, fill_opacity=0.35, stroke_width=4), Text(t, font_size=32)).scale(s).move_to([x, y, 0])

    def frame(self, limit=1.96, name="limit"):
        X, Y = (lambda i: -5.2 + 9.6 * i / 100), (lambda z: -0.1 + 0.72 * z)
        g = VGroup(Line([X(0), Y(0), 0], [X(100), Y(0), 0], color=GREY_B, stroke_width=2))
        for s, c, t in ((1, OR, "orange wins"), (-1, BL, "blue wins")):
            g.add(DashedLine([X(0), Y(s * limit), 0], [X(100), Y(s * limit), 0], color=c), Text(t, font_size=24, color=c).move_to([X(100) + 1.35, Y(s * limit), 0]))
        g.add(Text("visitors", font_size=20, color=GREY_B).move_to([X(50), -3.05, 0]), Text("0", font_size=20, color=GREY_B).move_to([X(0), -3.05, 0]), Text("20,000", font_size=20, color=GREY_B).move_to([X(100), -3.05, 0]))
        return g, X, Y

    def path(self, z, X, Y, color=THIRD, width=4, until=100):
        z = [0] + list(z)
        return VMobject(color=color, stroke_width=width).set_points_as_corners([[X(i), Y(float(np.clip(z[i], -3.6, 3.6))), 0] for i in range(until + 1)])

    # ---------------------------------------------------------------- 1-2
    def hook(self):
        self.section(1)
        self.at("buttons")
        a, b = self.button("Buy", BL, -2.2, 1.6, 1.2), self.button("Buy", OR, 2.2, 1.6, 1.2)
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.at("day")
        d = Text("day 3", font_size=28, color=GREY_B).move_to([0, 0.3, 0])
        self.play(FadeIn(d), run_time=0.2)
        self.at("winning")
        w = Text("winning!", font_size=34, color=OR).move_to([2.2, 0.3, 0])
        self.play(FadeIn(w), b.animate.scale(1.15), run_time=0.3)
        self.at("stop")
        self.play(FadeIn(Text("stop the test?", font_size=34, color=THIRD).move_to([0, -0.9, 0])), run_time=0.3)
        self.at("exactly")
        self.play(FadeOut(w), b.animate.scale(1 / 1.15), FadeIn(Text("truth:  blue = orange", font_size=36, color=GOOD).move_to([0, -2.1, 0])), run_time=0.3)
        self.end_section()

    def test(self):
        self.section(2)
        self.clear_stage()
        coin = VGroup(Circle(0.6, color=THIRD, stroke_width=5, fill_color=THIRD, fill_opacity=0.15), Text("?", font_size=38, color=THIRD)).move_to([0, 2.3, 0])
        self.at("coin")
        self.play(GrowFromCenter(coin), run_time=0.3)
        a, b = self.button("Buy", BL, -3, 0.2), self.button("Buy", OR, 3, 0.2)
        self.at("blue")
        self.play(GrowArrow(self.arrow(coin.get_left(), a.get_top(), BL)), FadeIn(a), run_time=0.3)
        self.at("orange")
        self.play(GrowArrow(self.arrow(coin.get_right(), b.get_top(), OR)), FadeIn(b), run_time=0.3)
        self.at("10")
        self.play(*[FadeIn(Text("10% click", font_size=30, color=GREY_A).move_to([x, -0.8, 0])) for x in (-3, 3)], run_time=0.3)
        self.at("plan")
        self.play(FadeIn(Text("plan: 20,000 visitors", font_size=34, color=THIRD).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 3-4
    def line(self):
        self.section(3)
        self.clear_stage(0.3)
        fr, X, Y = self.frame()
        self.play(FadeIn(fr[0]), FadeIn(fr[5:]), FadeIn(self.title("who is ahead?")), run_time=0.2)
        self.at("wanders")
        i = T20["won"].index(True)
        self.play(Create(self.path(T20["z"][i], X, Y)), run_time=2.0, rate_func=linear)
        self.at("upper")
        self.play(FadeIn(fr[1:3]), run_time=0.3)
        self.at("lower")
        self.play(FadeIn(fr[3:5]), run_time=0.3)
        self.end_section()

    def one_look(self):
        self.section(4)
        _, X, Y = self.frame()
        self.at("end")
        self.play(Create(Rectangle(width=0.3, height=5.2, color=WHITE, stroke_width=3).move_to([X(100), Y(0), 0])), FadeIn(Text("one look", font_size=24).move_to([X(100) - 0.95, 2.55, 0])), run_time=0.4)
        self.at("5", "five")
        self.play(FadeIn(Text("only one look:  5% false winners", font_size=30, color=GOOD).move_to([-1.4, 2.4, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 5
    def many(self):
        self.section(5)
        self.clear_stage(0.3)
        self.at("hundred", "100")
        self.play(FadeIn(self.title("100 looks: stop at the first good moment", 3.3)), run_time=0.2)
        self.at("20")
        cells, wins, ends = VGroup(), VGroup(), VGroup()
        for n in range(20):
            c = np.array([-5.0 + 2.5 * (n % 5), 2.25 - 1.45 * (n // 5), 0])
            x, y = (lambda i, c=c: c[0] - 1.0 + 2.0 * i / 100), (lambda z, c=c: c[1] + 0.155 * z)
            f = VGroup(*[Line([x(0), y(s), 0], [x(100), y(s), 0], color=k, stroke_width=1.5) for s, k in ((1.96, OR), (0, GREY_D), (-1.96, BL))])
            cells.add(VGroup(f, self.path(T20["z"][n], x, y, GREY_A, 2)))
            if T20["won"][n]:
                k = T20["first"][n] // 200
                z = T20["z"][n][k - 1]
                wins.add(VGroup(Dot([x(k), y(z), 0], radius=0.1, color=THIRD), SurroundingRectangle(VGroup(f), color=THIRD, buff=0.13, stroke_width=3)))
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.03), run_time=0.7)
        self.at("nine", "9")
        self.play(LaggedStart(*[Create(w) for w in wins], lag_ratio=0.05), run_time=0.6)
        self.at("planned")
        self.play(FadeIn(Text(f"stopped as a winner: {sum(T20['won'])}      winner at the planned end: {sum(T20['end'])}", font_size=28, color=THIRD).move_to([0, -3.2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 6-8
    def numbers(self):
        self.section(6)
        self.clear_stage(0.3)
        self.play(FadeIn(self.title("false winners in 20,000 tests of two equal buttons", 2.9)), FadeIn(self.bar("1 look", FALSE(1), 1.9, GOOD, top=0.5)), run_time=0.3)
        for word, k, y, c in ((("5", "five"), 5, 1.1, THIRD), (("20",), 20, 0.3, THIRD), (("100",), 100, -0.5, BAD)):
            self.at(*word)
            self.play(FadeIn(self.bar(f"{k} looks", FALSE(k), y, c, top=0.5)), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(7)
        self.at("new")
        self.play(FadeIn(Text("every look: a new chance to be fooled", font_size=30, color=THIRD).move_to([0, -1.6, 0])), run_time=0.3)
        self.at("never")
        self.play(FadeIn(Text("you never stop at a boring moment", font_size=30, color=GREY_A).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    def gone(self):
        self.section(8)
        self.clear_stage()
        g = R["100 looks: winners that are gone at the end"]
        self.play(FadeIn(self.title("100 false winners, if the test goes on", 2.8)), run_time=0.2)
        q = VGroup(*[Square(0.3, stroke_width=0, fill_color=THIRD, fill_opacity=1) for _ in range(100)]).arrange_in_grid(5, 20, buff=0.1, flow_order="dr").move_to([0, 0.9, 0])
        self.at("last")
        self.play(FadeIn(q), run_time=0.3)
        self.at("86")
        n = round(100 * g)
        self.play(*[s.animate.set_fill(GREY_D, 0.6) for s in q[100 - n:]], run_time=0.6)
        self.play(FadeIn(Text(f"{n}% are gone at the planned end", font_size=32, color=BAD).move_to([0, -1.3, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 9-11
    def fix1(self):
        self.section(9)
        self.clear_stage()
        self.play(FadeIn(Text("repair 1", font_size=30, color=GREY_B).move_to([0, 2.6, 0])), run_time=0.2)
        self.at("decide")
        self.play(FadeIn(Text("decide the number first, and look once", font_size=36, color=GOOD).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("wait")
        line = Line([-4.5, -0.3, 0], [4.5, -0.3, 0], color=GREY_B, stroke_width=4)
        self.play(Create(line), FadeIn(Text("20,000 visitors", font_size=26, color=GREY_A).move_to([4.0, -0.9, 0])), FadeIn(Text("…waiting…", font_size=26, color=GREY_B).move_to([-0.6, -0.9, 0])), FadeIn(Dot([4.5, -0.3, 0], radius=0.16, color=GOOD)), run_time=0.4)
        self.end_section()

    def fix2(self):
        self.section(10)
        self.clear_stage()
        fr, X, Y = self.frame()
        self.play(FadeIn(Text("repair 2", font_size=30, color=GREY_B).move_to([-0.4, 3.2, 0])), FadeIn(fr), run_time=0.2)
        self.at("10")
        looks = VGroup(*[Line([X(10 * i), Y(-3), 0], [X(10 * i), Y(3), 0], color=GREY_C, stroke_width=2) for i in range(1, 11)])
        self.play(LaggedStart(*[Create(v) for v in looks], lag_ratio=0.05), run_time=0.5)
        self.at("stricter")
        L = R["strict limit"]["10"]
        self.play(*[fr[i].animate.set_y(Y(s * L)) for i, s in ((1, 1), (2, 1), (3, -1), (4, -1))], run_time=0.6)
        self.at("back")
        self.play(FadeOut(VGroup(fr, looks)), run_time=0.2)
        self.play(FadeIn(self.title("10 looks: false winners", 2.4, 26)), FadeIn(self.bar("usual limit", FALSE(10), 1.7, BAD, top=0.5)), FadeIn(self.bar("stricter limit", FALSE(10, "strict"), 1.0, GOOD, top=0.5)), run_time=0.3)
        self.at("really")
        self.play(FadeIn(self.title("one button really better (11.5% instead of 10%): visitors needed", -0.2, 26)), FadeIn(self.bar("one look", 20000, -0.9, GREY_B, top=20000, show="20,000")), run_time=0.3)
        self.at("half")
        v = R["10"]["strict"]["visitors, middle"]
        self.play(FadeIn(self.bar("stricter limit, typically", v, -1.6, GOOD, top=20000, show=f"{v:,.0f}")), run_time=0.3)
        self.end_section()

    def price(self):
        self.section(11)
        self.clear_stage(0.3)
        self.at("price")
        self.play(FadeIn(self.title("how often do we miss the better button?", 2.3)), run_time=0.3)
        self.at("14")
        self.play(FadeIn(self.bar("10 looks, stricter limit", 1 - R["10"]["strict"]["finds a real difference"], 1.3, THIRD, top=0.5)), run_time=0.3)
        self.at("instead")
        self.play(FadeIn(self.bar("one look at the end", 1 - R["1"]["limit 1.96"]["finds a real difference"], 0.5, GOOD, top=0.5)), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 12
    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.at("who")
        self.play(FadeIn(Text("Who decided when to stop? And when?", font_size=36, color=THIRD).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.0, 0])), FadeIn(study_footer()), run_time=0.3)
        self.at("20")
        d = VGroup(*[Dot(radius=0.2, color=GREY_C) for _ in range(20)]).arrange_in_grid(2, 10, buff=0.35).move_to([0, -1.1, 0])
        self.play(FadeIn(d), run_time=0.4)
        self.at("one")
        self.play(d[13].animate.set_color(YELLOW).scale(1.5), Flash(d[13], color=YELLOW, flash_radius=0.45), run_time=0.5)
        self.end_section()
        finish(self, hold=1.5)

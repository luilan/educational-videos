"""Why? Cause and Effect, episode 2 — The Hidden Third.

Render from the repo root:  ./render.sh cause-effect w02
Our numbers: code/w02_hidden_third/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from w02_script import NEXT, TAGLINE, TITLE
from cause_common import A_C, B_C, BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 2"
R = json.loads((Path(__file__).parent / "code/w02_hidden_third/results.json").read_text())
ONE = R["one"]
MID = lambda world, way: R[world][way]["middle"]
CODE = """lstsq([ice, ones], swimmers)               # 54 per 100
lstsq([ice, ones, temperature], swimmers)  #  0 per 100"""


class ThirdVideo(CauseScene):
    VIDEO = "w02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        self.t, self.ice, self.swim = (np.array(ONE[k]) for k in ("t", "ice", "swim"))
        for f in (self.hook, self.town, self.number, self.test, self.third, self.alike, self.equal, self.real, self.thermo, self.missing, self.code, self.outro):
            f()

    # ---------------------------------------------------------------- helpers
    def count(self, name, value, y, color, top=80):
        return self.bar(name, max(value, 0), y, color, top=top, show=f"{value:.0f}")

    def field(self):
        ax = Axes(x_range=[0, 1250, 200], y_range=[0, 820, 200], x_length=8.6, y_length=5.0, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([-1.3, 0.05, 0])
        lab = VGroup(Text("ice creams sold", font_size=22, color=A_C).next_to(ax.x_axis, DOWN, buff=0.2), Text("swimmers", font_size=22, color=B_C).next_to(ax.y_axis, UP, buff=0.12))
        return ax, lab

    def triangle(self, y=0.0, third="?"):
        a = self.note("ice cream", A_C, w=2.4, size=30).move_to([-3.2, y - 1.2, 0])
        b = self.note("swimmers", B_C, w=2.4, size=30).move_to([3.2, y - 1.2, 0])
        c = self.note(third, THIRD, size=30).move_to([0, y + 1.3, 0])
        return a, b, c, self.arrow(c.get_bottom(), a.get_top(), THIRD), self.arrow(c.get_bottom(), b.get_top(), THIRD)

    # ---------------------------------------------------------------- 1-3
    def hook(self):
        self.section(1)
        a, b, *_ = self.triangle(1.6)
        self.at("ice")
        self.play(FadeIn(a), run_time=0.3)
        self.at("swimming")
        self.play(FadeIn(b), run_time=0.3)
        self.at("should")
        self.play(GrowArrow(self.arrow(a.get_right(), b.get_left(), GREY_A)), FadeIn(Text("?", font_size=44, color=THIRD).move_to([0, 0.95, 0])), run_time=0.4)
        self.at("free")
        self.play(FadeIn(Text("free ice cream for more swimmers?", font_size=32, color=THIRD).move_to([0, -1.4, 0])), run_time=0.3)
        self.end_section()

    def town(self):
        self.section(2)
        self.clear_stage()
        self.ax, self.lab = self.field()
        self.play(FadeIn(self.ax), FadeIn(Text("made-up town, 120 days", font_size=22, color=GREY_B).move_to([4.6, 3.2, 0])), run_time=0.3)
        self.at("dot")
        self.dots = VGroup(*[Dot(self.ax.c2p(i, s), radius=0.06, color=GREY_A) for i, s in zip(self.ice, self.swim)])
        self.play(LaggedStart(*[FadeIn(d) for d in self.dots], lag_ratio=0.01), run_time=0.9)
        self.at("right")
        self.play(FadeIn(self.lab[0]), run_time=0.3)
        self.at("up")
        self.play(FadeIn(self.lab[1]), run_time=0.3)
        self.at("74")
        self.play(FadeIn(VGroup(Text("correlation", font_size=24, color=GREY_B), Text(f"{ONE['r']:.2f}", font_size=48, color=GOOD)).arrange(DOWN, buff=0.15).move_to([5.0, 1.6, 0])), run_time=0.3)
        self.end_section()

    def number(self):
        self.section(3)
        k = ONE["slope"] / 100
        m = self.swim.mean() - k * self.ice.mean()
        f = lambda x: self.ax.c2p(x, m + k * x)
        self.at("line")
        self.play(Create(Line(f(320), f(1200), color=THIRD, stroke_width=5)), run_time=0.5)
        self.at("hundred", "100")
        self.play(FadeIn(Text("+100 ice creams", font_size=26, color=A_C).move_to([5.0, 0.1, 0])), run_time=0.3)
        self.at("54")
        self.play(FadeIn(Text(f"+{ONE['slope']:.0f} swimmers", font_size=26, color=B_C).move_to([5.0, -0.5, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 4-5
    def test(self):
        self.section(4)
        self.clear_stage()
        F = R["free ice, no effect"]
        self.play(FadeIn(self.title("the same summer, twice", 2.8)), run_time=0.3)
        self.at("200")
        self.play(FadeIn(self.title("ice creams per day", 1.9, 24)), *[FadeIn(self.bar(n, v, y, A_C, top=1000, show=f"{v:.0f}")) for n, v, y in zip(("before", "200 free ones"), F["ice"], (1.2, 0.5))], run_time=0.4)
        self.at("before")
        self.play(FadeIn(self.title("swimmers per day", -0.5, 24)), FadeIn(self.bar("before", F["swimmers"][0], -1.2, B_C, top=1000, show=f"{F['swimmers'][0]:.0f}")), run_time=0.3)
        self.at("after")
        self.play(FadeIn(self.bar("after", F["swimmers"][1], -1.9, B_C, top=1000, show=f"{F['swimmers'][1]:.0f}")), run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(Text("nothing happened", font_size=32, color=BAD).move_to([0, -2.9, 0])), run_time=0.3)
        self.end_section()

    def third(self):
        self.section(5)
        self.clear_stage()
        a, b, c, ca, cb = self.triangle(0.7, "warm day")
        self.at("warm")
        self.play(FadeIn(c), run_time=0.3)
        self.at("sells")
        self.play(GrowArrow(ca), FadeIn(a), run_time=0.4)
        self.at("fills")
        self.play(GrowArrow(cb), FadeIn(b), run_time=0.4)
        self.at("arrow")
        no = DashedLine(a.get_right() + 0.15 * RIGHT, b.get_left() + 0.15 * LEFT, color=GREY_B)
        self.play(Create(no), FadeIn(Text("×", font_size=60, color=BAD).move_to(no)), run_time=0.4)
        self.at("third")
        self.play(FadeIn(Text("a confounder: it moves both", font_size=34, color=THIRD).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 6-7
    def alike(self):
        self.section(6)
        self.clear_stage()
        ax, lab = self.field()
        g = np.floor(self.t / 2).astype(int)
        ks = np.unique(g)
        col = dict(zip(ks, color_gradient([BLUE_D, YELLOW, RED_D], len(ks))))
        dots = VGroup(*[Dot(ax.c2p(i, s), radius=0.06, color=GREY_A) for i, s in zip(self.ice, self.swim)])
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(dots), run_time=0.3)
        self.at("groups")
        self.play(*[d.animate.set_color(col[k]) for d, k in zip(dots, g)], run_time=0.6)
        self.at("degrees")
        key = VGroup(*[Square(0.26, stroke_width=0, fill_color=col[k], fill_opacity=1) for k in ks]).arrange(RIGHT, buff=0.04)
        self.play(FadeIn(VGroup(Text("each color: 2 °C", font_size=22, color=GREY_A), key, Text("cool → hot", font_size=20, color=GREY_B)).arrange(DOWN, buff=0.15).move_to([5.0, 2.7, 0])), run_time=0.3)
        self.at("put")
        new = [(self.ice[j] - self.ice[g == g[j]].mean() + self.ice.mean(), self.swim[j] - self.swim[g == g[j]].mean() + self.swim.mean()) for j in range(len(g))]
        self.play(FadeOut(lab), FadeIn(Text("every group moved to the same center", font_size=22, color=GREY_B).next_to(ax.x_axis, DOWN, buff=0.2)), *[d.animate.move_to(ax.c2p(*p)) for d, p in zip(dots, new)], run_time=1.6)
        self.at("correlation")
        self.play(FadeIn(VGroup(Text("correlation", font_size=24, color=GREY_B), Text(f"{ONE['r']:.2f}", font_size=34, color=GREY_B)).arrange(DOWN, buff=0.15).move_to([5.0, 0.9, 0])), run_time=0.3)
        self.at("0", "zero")
        self.play(FadeIn(Text(f"→ {ONE['r inside 2']:.2f}", font_size=46, color=GOOD).move_to([5.0, -0.1, 0])), run_time=0.3)
        self.end_section()

    def equal(self):
        self.section(7)
        self.clear_stage()
        self.play(FadeIn(self.title("extra swimmers that come with 100 more ice creams", 2.6)), run_time=0.2)
        self.at("summers")
        self.play(FadeIn(self.title("typical of 2,000 summers", 2.0, 22)), run_time=0.3)
        self.at("54")
        self.play(FadeIn(self.count("simple line", MID("no effect", "nothing"), 1.1, BAD)), run_time=0.3)
        self.at("becomes")
        self.play(FadeIn(self.count("temperature held equal", MID("no effect", "temperature"), 0.3, GOOD)), run_time=0.3)
        self.at("truth")
        self.play(FadeIn(Text("truth: 0", font_size=32, color=GOOD).move_to([0, -0.9, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 8-10
    def real(self):
        self.section(8)
        self.clear_stage()
        self.at("second")
        self.play(FadeIn(self.title("second town: extra swimmers with 100 more ice creams", 2.6)), run_time=0.3)
        self.at("20")
        self.play(FadeIn(self.count("truth", 20, 1.5, A_C)), run_time=0.3)
        self.at("74")
        self.play(FadeIn(self.count("simple line", MID("true effect 20", "nothing"), 0.7, BAD)), run_time=0.3)
        self.at("says")
        self.play(FadeIn(self.count("temperature held equal", MID("true effect 20", "temperature"), -0.1, GOOD)), run_time=0.3)
        self.at("correct")
        self.play(FadeIn(Text("a real effect stays", font_size=32, color=GOOD).move_to([0, -1.5, 0])), run_time=0.2)
        self.end_section()

    def thermo(self):
        self.section(9)
        self.clear_stage()
        self.at("first")
        self.play(FadeIn(Text("limit 1:  a bad thermometer", font_size=34, color=THIRD).move_to([0, 2.8, 0])), FadeIn(self.title("false swimmers with 100 more ice creams (truth: 0)", 2.0, 24)), run_time=0.3)
        self.at("thermometer")
        self.play(FadeIn(self.count("simple line", MID("no effect", "nothing"), 1.2, GREY_B)), FadeIn(self.count("good thermometer", MID("no effect", "temperature"), 0.4, GOOD)), run_time=0.3)
        self.at("25")
        self.play(FadeIn(self.count("wrong by about 2 °C", MID("no effect", "bad thermometer (2 degrees)"), -0.4, BAD)), run_time=0.3)
        self.at("half")
        self.play(FadeIn(Text("badly measured, only half removed", font_size=28, color=GREY_A).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def missing(self):
        self.section(10)
        self.clear_stage()
        W = "no effect, with holidays"
        self.at("things")
        self.play(FadeIn(Text("limit 2:  what isn't in the table", font_size=34, color=THIRD).move_to([0, 2.8, 0])), run_time=0.3)
        self.at("holidays")
        self.play(FadeIn(self.title("third town, with school holidays (truth: 0)", 2.0, 24)), FadeIn(self.count("simple line", MID(W, "nothing"), 1.2, GREY_B)), run_time=0.3)
        self.at("temperature")
        self.play(FadeIn(self.count("temperature held equal", MID(W, "temperature"), 0.4, BAD)), run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(self.count("and holidays held equal", MID(W, "temperature and holiday"), -0.4, GOOD)), run_time=0.3)
        self.at("table")
        self.play(FadeIn(Text("only if somebody wrote the holidays down", font_size=28, color=GREY_A).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("column")
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        self.at("which")
        self.play(FadeIn(Text("which column is missing?", font_size=30, color=THIRD).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("what")
        self.play(FadeIn(Text("What could move both?", font_size=40, color=THIRD).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=36, color=YELLOW).move_to([0, 1.1, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("group")
        up = VGroup(*[Arrow([x - 0.9, y - 0.35, 0], [x + 0.9, y + 0.35, 0], buff=0, color=c, stroke_width=6) for x, y, c in ((-2.2, -0.5, A_C), (0, -1.2, B_C), (2.2, -1.9, GREY_A))])
        self.play(*[GrowArrow(a) for a in up], run_time=0.4)
        self.at("total")
        self.play(GrowArrow(Arrow([-3.6, 0.35, 0], [3.8, -2.6, 0], buff=0, color=BAD, stroke_width=5)), run_time=0.4)
        self.end_section()
        finish(self, hold=1.5)

"""Why? Cause and Effect, episode 1 — Two Lines Go Up.

Render from the repo root:  ./render.sh cause-effect w01
Our numbers: code/w01_two_lines/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from w01_script import NEXT, TAGLINE, TITLE
from cause_common import A_C, B_C, BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 1"
R = json.loads((Path(__file__).parent / "code/w01_two_lines/results.json").read_text())
T12, HUNT, ONE, TEMP = R["twelve"], R["hunt"]["1000"], R["one hunt"], R["temperature"]
OVER = lambda n, k: R["pairs"][str(n)][k]["over 0.5"]
CODE = """steps_a, steps_b = diff(a), diff(b)
print(corrcoef(steps_a, steps_b)[0, 1])"""
MONTHS = "JFMAMJJASOND"


def norm(v, first=12):
    """Put a line on the scale of its first year, so that two different things fit into one picture."""
    v = np.array(v, float)
    return (v - v[:first].mean()) / v[:first].std()


class LinesVideo(CauseScene):
    VIDEO = "w01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.walk, self.twelve, self.many, self.more, self.hunt, self.next_year, self.real, self.repair, self.not_cause, self.code, self.outro):
            f()

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        i = int(np.argmax(np.abs(T12["r"])))
        a, b = (self.trace(T12[k][i], c, 8.5, 2.8, [0, 0.9, 0], 5) for k, c in (("a", A_C), ("b", B_C)))
        self.at("lines")
        self.play(Create(a), Create(b), run_time=1.2)
        self.at("cause")
        q = VGroup(self.note("A", A_C, size=36), Text("→ ?", font_size=40), self.note("B", B_C, size=36)).arrange(RIGHT, buff=0.4).move_to([0, -1.6, 0])
        self.play(FadeIn(q), run_time=0.3)
        self.at("first")
        self.play(FadeIn(Text("trap 1: chance", font_size=34, color=THIRD).move_to([0, -2.9, 0])), run_time=0.3)
        self.end_section()

    def walk(self):
        self.section(2)
        self.clear_stage()
        y = np.array(T12["a"][0])
        ax = Axes(x_range=[0, 50, 10], y_range=[float(y.min()) - 1, float(y.max()) + 1, 100], x_length=11, y_length=4.6, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([0, 0, 0])
        ax.y_axis.set_opacity(0)
        P = [ax.c2p(i + 1, v) for i, v in enumerate(y)]
        self.play(FadeIn(ax.x_axis), FadeIn(self.title("a chance walk: every step is a random number")), run_time=0.2)
        self.at("up")
        steps = VGroup(*[Line(P[i], P[i + 1], color=A_C, stroke_width=5) for i in range(len(P) - 1)])
        for i in range(5):
            self.play(Create(steps[i]), run_time=0.25)
        self.at("starts")
        self.play(Create(steps[5:], lag_ratio=1), run_time=2.2, rate_func=linear)
        self.at("50")
        self.play(FadeIn(Text("50 steps", font_size=26, color=GREY_B).move_to([0, -2.9, 0])), run_time=0.3)
        self.at("no")
        self.play(FadeIn(Text("no story in it", font_size=32, color=THIRD).move_to([3.5, 2.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-5
    def twelve(self):
        self.section(3)
        self.clear_stage()
        self.at("neither")
        cells = VGroup()
        for i in range(12):
            c = [-4.8 + 3.2 * (i % 4), 1.95 - 2.05 * (i // 4), 0]
            cells.add(VGroup(self.trace(T12["a"][i], A_C, 2.4, 1.1, c), self.trace(T12["b"][i], B_C, 2.4, 1.1, c)))
        self.at("12", "twelve")
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.08), run_time=0.9)
        self.at("seven", "7")
        rs = VGroup(*[Text(f"{r:.2f}".replace("-", "−"), font_size=22, color=THIRD if abs(r) > .5 else GREY_B).move_to([-4.8 + 3.2 * (i % 4), 1.12 - 2.05 * (i // 4), 0]) for i, r in enumerate(T12["r"])])
        self.play(FadeIn(rs), run_time=0.3)
        self.play(*[Create(SurroundingRectangle(VGroup(cells[i], rs[i]), color=THIRD, buff=0.1, stroke_width=2)) for i, r in enumerate(T12["r"]) if abs(r) > .5], run_time=0.4)
        self.at("exactly")
        self.play(FadeIn(Text("correlation:  1 = exactly together,  0 = no link,  −1 = exactly opposite", font_size=22, color=GREY_A).move_to([0, -3.55, 0])), run_time=0.3)
        self.end_section()

    def many(self):
        self.section(4)
        self.clear_stage()
        self.at("20")
        self.play(FadeIn(self.title("20,000 pairs, 50 steps: correlation stronger than 0.5")), run_time=0.3)
        self.at("40")
        self.play(FadeIn(self.bar("chance walks", OVER(50, "walks"), 1.9, THIRD)), run_time=0.3)
        self.at("noise")
        n = OVER(50, "noise")
        self.play(FadeIn(self.bar("only noise", n, 1.1, GREY_B, show="under 1%")), run_time=0.3)
        self.end_section()

    def more(self):
        self.section(5)
        self.at("helps")
        self.play(FadeIn(self.title("chance walks with more steps", -0.1)), run_time=0.3)
        self.at("thousand", "1000")
        self.play(FadeIn(self.bar("100 steps", OVER(100, "walks"), -0.9, THIRD)), FadeIn(self.bar("1,000 steps", OVER(1000, "walks"), -1.6, THIRD)), run_time=0.3)
        self.at("wandering")
        self.play(FadeIn(Text("more data doesn't help here", font_size=30, color=BAD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-8
    def frame(self):
        ax = Axes(x_range=[0, 23.4, 1], y_range=[-3.5, 4.2, 10], x_length=11.6, y_length=4.4, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0, -0.1, 0])
        ax.y_axis.set_opacity(0)
        base = ax.c2p(0, -3.5)[1]
        lab = VGroup(*[Text(MONTHS[i % 12], font_size=18, color=GREY_B).move_to([ax.c2p(i, 0)[0], base - 0.25, 0]) for i in range(24)])
        years = VGroup(*[Text(t, font_size=24, color=GREY_A).move_to([ax.c2p(x, 0)[0], base - 0.65, 0]) for t, x in (("2011", 5.5), ("2012", 17.5))])
        line = Line([ax.c2p(0, 0)[0], base, 0], [ax.c2p(23.4, 0)[0], base, 0], color=GREY_B, stroke_width=2)
        cut = DashedLine([ax.c2p(11.5, 0)[0], base, 0], [ax.c2p(11.5, 0)[0], ax.c2p(0, 4.2)[1], 0], color=GREY_B)
        return ax, VGroup(line, lab, years, cut)

    def part(self, ax, v, a, b, color, width=5):
        return VMobject(color=color, stroke_width=width).set_points_as_corners([ax.c2p(i, v[i]) for i in range(a, b)])

    def hunt(self):
        self.section(6)
        self.clear_stage()
        self.ax, deco = self.frame()
        self.at("bikes")
        self.v = norm(R["bikes"])
        self.play(FadeIn(deco), FadeIn(Text("bikes rented in Washington", font_size=24, color=B_C).move_to([-3.6, 3.2, 0])), run_time=0.3)
        self.play(Create(self.part(self.ax, self.v, 0, 12, B_C)), run_time=0.7)
        self.at("thousand", "1000")
        g = np.random.default_rng(3).normal(size=(40, 12)).cumsum(-1)
        cloud = VGroup(*[self.part(self.ax, np.clip(norm(w), -3.4, 4), 0, 12, GREY_D, 1.5) for w in g])
        self.play(FadeIn(cloud), run_time=0.5)
        self.at("best")
        self.w = norm(ONE["walk"])
        self.play(FadeOut(cloud), Create(self.part(self.ax, self.w, 0, 12, THIRD)), FadeIn(Text("best of 1,000 chance lines", font_size=24, color=THIRD).move_to([2.6, 3.2, 0])), run_time=0.6)
        self.at("93")
        self.play(FadeIn(Text(f"{ONE['2011']:.2f}", font_size=34, color=GOOD).move_to([self.ax.c2p(1.5, 0)[0], 2.2, 0])), run_time=0.3)
        self.credit = Text("Data: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(self.credit), run_time=0.2)
        self.end_section()

    def next_year(self):
        self.section(7)
        self.at("2012")
        self.play(Create(self.part(self.ax, self.v, 11, 24, B_C)), run_time=0.7)
        self.at("best")
        self.play(Create(self.part(self.ax, np.clip(self.w, -3.45, 4.2), 11, 24, THIRD)), run_time=0.7)
        self.play(FadeIn(Text(f"{ONE['2012']:.2f}".replace("-", "−"), font_size=34, color=BAD).move_to([self.ax.c2p(13.2, 0)[0], 2.2, 0])), run_time=0.3)
        self.at("thousand", "1000")
        self.clear_stage(run_time=0.4)
        self.play(FadeIn(self.title("1,000 hunts: correlation of the best line, typically", 2.4)), run_time=0.2)
        self.at("96")
        self.play(FadeIn(self.bar("2011, searched", HUNT["2011"], 1.2, GOOD, show=f"{HUNT['2011']:.2f}")), run_time=0.3)
        self.at("second")
        self.play(FadeIn(self.bar("2012, new", HUNT["2012"], 0.4, BAD, show=f"{HUNT['2012']:.2f}")), run_time=0.3)
        self.end_section()

    def real(self):
        self.section(8)
        self.clear_stage()
        self.ax, deco = self.frame()
        t = norm(TEMP["values"])
        self.play(FadeIn(deco), FadeIn(Text("bikes", font_size=24, color=B_C).move_to([-3.6, 3.2, 0])), FadeIn(self.credit), Create(self.part(self.ax, self.v, 0, 24, B_C)), run_time=0.5)
        self.at("temperature")
        self.play(Create(self.part(self.ax, t, 0, 24, A_C)), FadeIn(Text("temperature", font_size=24, color=A_C).move_to([2.6, 3.2, 0])), run_time=0.8)
        self.at("93")
        self.play(FadeIn(Text(f"{TEMP['2011']:.2f}", font_size=34, color=GOOD).move_to([self.ax.c2p(1.5, 0)[0], 2.2, 0])), run_time=0.3)
        self.at("holds")
        self.play(FadeIn(Text(f"{TEMP['2012']:.2f}", font_size=34, color=GOOD).move_to([self.ax.c2p(13.2, 0)[0], 2.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def repair(self):
        self.section(9)
        self.clear_stage()
        self.at("changes")
        self.play(FadeIn(Text("1.  Compare the changes, not the levels.", font_size=32, color=THIRD).move_to([0, 2.7, 0])), FadeIn(self.title("chance walks, 50 steps: stronger than 0.5", 1.8, 24)), FadeIn(self.bar("the levels", OVER(50, "walks"), 1.1, THIRD)), run_time=0.3)
        self.at("disappear")
        self.play(FadeIn(self.bar("the changes", OVER(50, "changes of the walks"), 0.4, GOOD)), run_time=0.3)
        self.at("second")
        self.play(FadeIn(Text("2.  Test it on new data that you didn't search in.", font_size=32, color=THIRD).move_to([0, -1.2, 0])), run_time=0.3)
        self.end_section()

    def not_cause(self):
        self.section(10)
        self.clear_stage()
        self.at("survives")
        self.play(FadeIn(Text("the link survives", font_size=38, color=GOOD).move_to([0, 1.3, 0])), run_time=0.3)
        self.at("cause")
        self.play(FadeIn(Text("≠", font_size=52).move_to([0, 0.4, 0])), FadeIn(Text("a cause", font_size=38, color=BAD).move_to([0, -0.5, 0])), run_time=0.3)
        self.at("chance")
        self.play(FadeIn(Text("only: chance is a bad explanation", font_size=28, color=GREY_A).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("differences")
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        self.at("correlation")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("hidden")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.3, 0])), FadeIn(study_footer()), run_time=0.4)
        a, b, c = self.note("A", A_C, w=1.2, size=36).move_to([-2, -1, 0]), self.note("B", B_C, w=1.2, size=36).move_to([2, -1, 0]), self.note("?", THIRD, w=1.2, size=36).move_to([0, 0.9, 0])
        self.at("together")
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.at("neither")
        self.play(FadeIn(c), GrowArrow(self.arrow(c.get_bottom(), a.get_top(), THIRD)), GrowArrow(self.arrow(c.get_bottom(), b.get_top(), THIRD)), run_time=0.4)
        self.end_section()
        finish(self, hold=1.5)

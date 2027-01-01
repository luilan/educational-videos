"""Why? Cause and Effect, episode 8 — Back to Normal.

Render from the repo root:  ./render.sh cause-effect w08
Our numbers: code/w08_back_to_normal/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w08_script import NEXT, TAGLINE, TITLE
from cause_common import A_C, BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 8"
R = json.loads((Path(__file__).parent / "code/w08_back_to_normal/results.json").read_text())
T, NOTHING, FIVE, SHOPS, BIKES = R["tea"], R["tea does nothing"], R["tea brings 5"], R["shops"], R["bikes"]


def cup(color=THIRD, s=1.0):
    body = ArcPolygon([-0.3, 0.2, 0], [-0.2, -0.22, 0], [0.2, -0.22, 0], [0.3, 0.2, 0], angle=0.15, color=color, fill_color=color, fill_opacity=0.35, stroke_width=3)
    return VGroup(body, Arc(0.13, -PI / 2, PI, color=color, stroke_width=3).move_to([0.37, 0.02, 0])).scale(s)


class NormalVideo(CauseScene):
    VIDEO = "w08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.person, self.pick, self.later, self.why, self.both, self.bikes, self.luck, self.coin, self.real, self.ask, self.outro):
            f()

    # ---------------------------------------------------------------- 1-2
    def hook(self):
        self.section(1)
        face = lambda x, mouth, c: VGroup(Circle(0.75, color=c, stroke_width=5), Dot([-0.27, 0.2, 0], radius=0.08, color=c), Dot([0.27, 0.2, 0], radius=0.08, color=c), mouth).move_to([x, 0.9, 0])
        sad = Arc(0.38, PI / 5, 3 * PI / 5, color=BAD, stroke_width=5).move_to([0, -0.3, 0])
        glad = Arc(0.38, -4 * PI / 5, 3 * PI / 5, color=GOOD, stroke_width=5).move_to([0, -0.3, 0])
        self.at("terrible")
        self.play(FadeIn(face(-4, sad, BAD)), run_time=0.3)
        self.at("tea")
        c = cup(s=1.6).move_to([0, 0.9, 0])
        self.play(FadeIn(c), GrowArrow(self.arrow([-3.1, 0.9, 0], [-0.7, 0.9, 0])), run_time=0.3)
        self.at("better")
        self.play(GrowArrow(self.arrow([0.9, 0.9, 0], [3.1, 0.9, 0])), FadeIn(face(4, glad, GOOD)), run_time=0.3)
        self.at("works")
        self.play(FadeIn(Text("the tea works?", font_size=36, color=THIRD).move_to([0, -1.1, 0])), run_time=0.3)
        self.at("anyway", "better")
        self.play(FadeIn(Text("or: better anyway?", font_size=36, color=GREY_A).move_to([0, -2.0, 0])), run_time=0.25)
        self.end_section()

    def person(self):
        self.section(2)
        self.clear_stage()
        V = R["one person"]
        k = int(np.argmin(V))
        X, Y = (lambda i: -5.2 + 10.4 * i / (len(V) - 1)), (lambda v: 0.07 * (v - 60) + 0.3)
        P = [[X(i), Y(v), 0] for i, v in enumerate(V)]
        self.play(FadeIn(self.title("how do I feel today? (0 to 100 points)")), run_time=0.2)
        self.at("usual")
        u = DashedLine([-5.4, Y(60), 0], [5.4, Y(60), 0], color=GOOD)
        self.play(Create(u), FadeIn(Text("usual level: 60", font_size=24, color=GOOD).move_to([-4.2, -2.3, 0])), run_time=0.3)
        self.at("good")
        self.play(Create(VMobject(color=A_C, stroke_width=4).set_points_as_corners(P[:k + 1])), run_time=2.4, rate_func=linear)
        self.at("worst")
        d = Dot(P[k], radius=0.15, color=BAD)
        self.play(FadeIn(d), FadeIn(Text("worst day", font_size=26, color=BAD).next_to(d, DOWN, buff=0.15)), run_time=0.3)
        self.at("next")
        q = Text("?", font_size=44, color=THIRD).move_to([P[k][0] + 0.7, Y(50), 0])
        self.play(FadeIn(q), run_time=0.2)
        self.at("most")
        self.play(FadeOut(q), Create(VMobject(color=A_C, stroke_width=4).set_points_as_corners(P[k:])), run_time=0.5)
        self.end_section()

    # ---------------------------------------------------------------- 3-5
    Y = staticmethod(lambda v: 0.058 * (v - 60) + 0.35)

    def axis(self):
        g = VGroup(Line([-5.3, self.Y(10), 0], [-5.3, self.Y(100), 0], color=GREY_B, stroke_width=2))
        for v in (20, 40, 60, 80, 100):
            g.add(Text(str(v), font_size=20, color=GREY_B).move_to([-5.7, self.Y(v), 0]))
        return g

    def pick(self):
        self.section(3)
        self.clear_stage()
        g = np.random.default_rng(1)
        self.P = np.array(R["300 people"])
        self.j = g.uniform(-1.3, 1.3, 300)
        self.low = self.P[:, 0] < 40
        self.play(FadeIn(self.axis()), run_time=0.2)
        self.at("made")
        self.L = VGroup(*[Dot([-3.1 + j, self.Y(v), 0], radius=0.05, color=GREY_B) for j, v in zip(self.j, self.P[:, 0])])
        self.play(FadeIn(self.L), FadeIn(Text("today", font_size=28, color=GREY_A).move_to([-3.1, 3.2, 0])), FadeIn(Text("300 of them", font_size=20, color=GREY_B).move_to([-3.1, -3.3, 0])), run_time=0.4)
        self.at("bad")
        self.play(Create(DashedLine([-4.7, self.Y(40), 0], [-1.5, self.Y(40), 0], color=BAD)), *[d.animate.set_color(BAD).scale(1.6) if k else d.animate.set_opacity(0.35) for d, k in zip(self.L, self.low)], run_time=0.5)
        self.at("34")
        self.play(FadeIn(Text(f"average: {T['before']:.0f}", font_size=28, color=BAD).move_to([-0.35, self.Y(30), 0])), run_time=0.3)
        self.at("drink")
        self.c = cup(s=1.3).move_to([0, self.Y(62), 0])
        self.play(FadeIn(self.c), run_time=0.25)
        self.end_section()

    def later(self):
        self.section(4)
        self.at("later")
        D = VGroup(*[Dot([-3.1 + j, self.Y(a), 0], radius=0.08, color=BAD) for j, a, k in zip(self.j, self.P[:, 0], self.low) if k])
        to = [d.animate.move_to([2.6 + j, self.Y(b), 0]).set_color(THIRD) for d, j, b in zip(D, self.j[self.low], self.P[self.low, 1])]
        self.play(FadeIn(Text("one week later", font_size=28, color=GREY_A).move_to([2.6, 3.2, 0])), *to, run_time=0.8)
        self.at("91")
        self.play(FadeIn(Text(f"average: {T['after']:.0f}", font_size=28, color=THIRD).move_to([5.3, self.Y(55), 0])), FadeIn(Text(f"{100 * T['feel better']:.0f}% feel better", font_size=26, color=THIRD).move_to([5.3, self.Y(45), 0])), run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(Text("truth: the tea does nothing", font_size=32, color=GOOD).move_to([2.3, -3.2, 0])), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(self.title("a very bad day", 2.8, 32)), run_time=0.2)
        self.at("low")
        a = self.note("low level", A_C, w=3.2, size=32).move_to([-3, 1.5, 0])
        self.play(FadeIn(a), run_time=0.3)
        self.at("bad")
        b = self.note("bad luck", BAD, w=3.2, size=32).move_to([3, 1.5, 0])
        self.play(FadeIn(Text("+", font_size=44).move_to([0, 1.5, 0])), FadeIn(b), run_time=0.3)
        self.at("stays")
        self.play(FadeIn(Text("stays", font_size=32, color=A_C).move_to([-3, 0.4, 0])), run_time=0.3)
        self.at("doesnt")
        self.play(FadeIn(Text("usually goes away", font_size=32, color=GOOD).move_to([3, 0.4, 0])), b[0].animate.set_stroke(opacity=0.3), b[1].animate.set_opacity(0.3), run_time=0.3)
        self.at("regression")
        self.play(FadeIn(Text("regression to the mean", font_size=40, color=THIRD).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 6-8
    def both(self):
        self.section(6)
        self.clear_stage()
        y1, y2 = np.array(R["one town"])
        o = np.argsort(y1)
        lo, hi = set(o[:20]), set(o[-20:])
        Y = lambda v: 0.044 * (v - 100) - 0.05
        self.play(FadeIn(self.title("200 made-up shops: sales")), *[FadeIn(Text(t, font_size=26, color=GREY_A).move_to([x, 2.55, 0])) for t, x in (("year 1", -2.4), ("year 2", 2.4))], FadeIn(VGroup(*[Dot([-2.4, Y(v), 0], radius=0.04, color=GREY_C) for v in y1])), run_time=0.3)
        ln = lambda s, c: VGroup(*[Line([-2.4, Y(y1[i]), 0], [2.4, Y(y2[i]), 0], color=c, stroke_width=2.5) for i in s])
        self.at("worst")
        self.play(FadeIn(VGroup(*[Dot([-2.4, Y(y1[i]), 0], radius=0.08, color=BAD) for i in lo])), FadeIn(Text("worst 20:\na coach", font_size=26, color=BAD).move_to([-4.6, -1.4, 0])), run_time=0.3)
        self.at("best")
        self.play(FadeIn(VGroup(*[Dot([-2.4, Y(y1[i]), 0], radius=0.08, color=GOOD) for i in hi])), FadeIn(Text("best 20:\na prize", font_size=26, color=GOOD).move_to([-4.6, 1.5, 0])), run_time=0.3)
        self.at("later")
        self.play(FadeIn(VGroup(*[Dot([2.4, Y(v), 0], radius=0.04, color=GREY_C) for v in y2])), run_time=0.2)
        self.at("worst")
        self.play(Create(ln(lo, BAD)), FadeIn(Text(f"average:\n{y1[o[:20]].mean():.0f} → {y2[o[:20]].mean():.0f}", font_size=26, color=BAD).move_to([4.4, -1.0, 0])), run_time=0.4)
        self.at("best")
        self.play(Create(ln(hi, GOOD)), FadeIn(Text(f"average:\n{y1[o[-20:]].mean():.0f} → {y2[o[-20:]].mean():.0f}", font_size=26, color=GOOD).move_to([4.4, 1.2, 0])), run_time=0.4)
        self.at("nothing")
        self.play(FadeIn(Text("truth: the coach and the prize did nothing", font_size=28, color=THIRD).move_to([0, -3.1, 0])), run_time=0.25)
        self.end_section()

    def bikes(self):
        self.section(7)
        self.clear_stage()
        bar = lambda n, v, y, c: self.bar(n, v, y, c, top=6500, show=f"{v:,.0f}", x=1.2, w=4.6)
        self.at("bikes")
        self.play(FadeIn(self.title("bikes per day, Washington, average of 24 months")), run_time=0.3)
        self.at("worst")
        self.play(FadeIn(bar("worst day of the month", BIKES["worst day"], 2.2, BAD)), run_time=0.3)
        self.at("later")
        self.play(FadeIn(bar("one week later", BIKES["a week after the worst"], 1.5, THIRD)), run_time=0.3)
        self.at("normal")
        self.play(FadeIn(bar("average day", BIKES["average day"], -1.6, GREY_B)), run_time=0.3)
        self.at("best")
        self.play(FadeIn(bar("best day of the month", BIKES["best day"], 0.3, GOOD)), run_time=0.3)
        self.at("later")
        self.play(FadeIn(bar("one week later", BIKES["a week after the best"], -0.4, THIRD)), run_time=0.3)
        self.play(FadeIn(Text("Data: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.2)
        self.end_section()

    def luck(self):
        self.section(8)
        self.clear_stage()
        L = R["luck"]
        self.at("depends")
        self.play(FadeIn(self.title("how far do the worst come back to the average?", 2.7)), FadeIn(self.bar("no luck, only skill", L["0.0"], 1.6, A_C)), run_time=0.3)
        self.at("half")
        self.play(FadeIn(self.bar("half luck", L["0.5"], 0.8, THIRD)), run_time=0.3)
        self.at("all")
        self.play(FadeIn(self.bar("only luck", L["1.0"], 0.0, BAD, show="100%")), run_time=0.3)
        self.at("way")
        self.end_section()

    # ---------------------------------------------------------------- 9-10
    def coin(self):
        self.section(9)
        self.clear_stage()
        pt = lambda n, v, y, c: self.bar(n, v, y, c, top=25, show=f"+{v:.0f}")
        self.at("coin")
        q = VGroup(Circle(0.5, color=THIRD, stroke_width=5, fill_color=THIRD, fill_opacity=0.15), Text("?", font_size=32, color=THIRD)).move_to([-5.9, 2.5, 0])
        self.play(GrowFromCenter(q), FadeIn(self.title("a coin decides who gets the tea: points better after a week", 2.5, 25).shift(0.5 * RIGHT)), run_time=0.3)
        self.at("16")
        self.play(FadeIn(pt("with tea", NOTHING["tea: better by"], 1.5, THIRD)), run_time=0.3)
        self.at("without")
        self.play(FadeIn(pt("without tea", NOTHING["no tea: better by"], 0.8, GREY_B)), run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(Text("difference: 0", font_size=30, color=GOOD).move_to([4.4, 0.05, 0])), run_time=0.25)
        self.end_section()

    def real(self):
        self.section(10)
        pt = lambda n, v, y, c: self.bar(n, v, y, c, top=25, show=f"+{v:.0f}")
        self.at("really")
        self.play(FadeIn(self.title("another world: this tea really brings 5 points", -0.7, 26)), run_time=0.3)
        self.at("21")
        self.play(FadeIn(pt("with tea", FIVE["tea: better by"], -1.4, THIRD)), run_time=0.3)
        self.at("16")
        self.play(FadeIn(pt("without tea", FIVE["no tea: better by"], -2.1, GREY_B)), run_time=0.3)
        self.at("five", "5")
        self.play(FadeIn(Text("difference: 5", font_size=30, color=GOOD).move_to([4.4, -2.85, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-12
    def ask(self):
        self.section(11)
        self.clear_stage()
        self.at("worst")
        self.play(FadeIn(Text("started at the worst moment, and then it got better", font_size=30, color=GREY_A).move_to([0, 1.2, 0])), run_time=0.3)
        self.at("what")
        self.play(FadeIn(Text("What would have happened without it?", font_size=38, color=THIRD).move_to([0, -0.2, 0])), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.2, 0])), FadeIn(study_footer()), run_time=0.3)
        d = VGroup(*[Dot(radius=0.16, color=A_C) for _ in range(40)]).arrange_in_grid(4, 10, buff=0.3).move_to([0, -0.5, 0])
        self.play(FadeIn(d), run_time=0.3)
        self.at("what")
        keep = {3, 8, 17, 21, 26, 34}
        self.play(*[FadeOut(x) for i, x in enumerate(d) if i not in keep], run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

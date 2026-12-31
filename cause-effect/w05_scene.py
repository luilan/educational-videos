"""Why? Cause and Effect, episode 5 — How Many People?

Render from the repo root:  ./render.sh cause-effect w05
Our numbers: code/w05_how_many/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w05_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 5"
R = json.loads((Path(__file__).parent / "code/w05_how_many/results.json").read_text())
R3, HALF, LAST = R["app 3 points"], R["app 1.5 points"], R["app 3 points, with last year's score"]
APP, NO = BLUE_C, ORANGE
X = lambda v: -0.9 + (v - 3) * 0.62                       # points on the picture: the truth, 3, is near the middle


class ManyVideo(CauseScene):
    VIDEO = "w05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.school, self.twenty, self.find, self.power, self.curse, self.news, self.more, self.four, self.noise, self.check, self.outro):
            f()

    # ---------------------------------------------------------------- helpers
    def scale(self, y0=-2.4, y1=2.3):
        """A number line for the results, with 0 and the truth."""
        g = VGroup(Line([X(-5), y0, 0], [X(12), y0, 0], color=GREY_B, stroke_width=2))
        for v in (-3, 0, 3, 6, 9):
            g.add(Line([X(v), y0 - 0.07, 0], [X(v), y0 + 0.07, 0], color=GREY_B, stroke_width=2), Text(f"{v:+d}".replace("-", "−").replace("+0", "0"), font_size=22, color=GOOD if v == 3 else GREY_B).move_to([X(v), y0 - 0.32, 0]))
        return g, Line([X(3), y0, 0], [X(3), y1, 0], color=GOOD, stroke_width=3)

    def cloud(self, key, y0=-2.05, dy=0.21):
        D, F = R[key]["difference"], R[key]["find"]
        return VGroup(*[Dot([X(d), y0 + dy * i, 0], radius=0.085, color=GREY_A) for i, d in enumerate(D)]), F

    def num(self, name, v, y, color, top=9):
        return self.bar(name, v, y, color, top=top, show=f"{v:.1f}")

    # ---------------------------------------------------------------- 1-2
    def hook(self):
        self.section(1)
        card = lambda t, big, c, x: VGroup(RoundedRectangle(width=5.2, height=2.3, corner_radius=0.15, color=c), Text(t, font_size=24, color=GREY_B).shift(0.65 * UP), Text(big, font_size=36, color=c).shift(0.2 * DOWN)).move_to([x, 0.8, 0])
        self.at("nothing")
        self.play(FadeIn(card("small study 1", "nothing!", GREY_A, -3)), run_time=0.3)
        self.at("something")
        self.play(FadeIn(card("small study 2", "amazing!", THIRD, 3)), run_time=0.3)
        self.at("wrong")
        self.play(FadeIn(Text("both can be wrong", font_size=32, color=BAD).move_to([0, -1.2, 0])), run_time=0.3)
        self.at("too")
        self.play(FadeIn(Text("too few people", font_size=32, color=BAD).move_to([0, -2.0, 0])), run_time=0.25)
        self.end_section()

    def school(self):
        self.section(2)
        self.clear_stage()
        self.at("coin")
        g = np.random.default_rng(2)
        dots = lambda x, c: VGroup(*[Dot([x + g.uniform(-1.1, 1.1), 0.075 * v, 0], radius=0.07, color=c) for v in (lambda q: 10.4 * (q - q.mean()) / q.std())(g.normal(size=60))])
        a, b = dots(-2.6, APP), dots(2.0, NO)
        self.play(FadeIn(a), FadeIn(b), FadeIn(Text("app", font_size=30, color=APP).move_to([-2.6, 2.75, 0])), FadeIn(Text("no app", font_size=30, color=NO).move_to([2.0, 2.75, 0])), run_time=0.4)
        self.at("three", "3")
        self.play(FadeIn(Text("the app brings 3 points", font_size=30, color=GOOD).move_to([0, -2.7, 0])), a.animate.shift(0.225 * UP), run_time=0.5)
        self.at("typically")
        br = DoubleArrow([4.1, -0.78, 0], [4.1, 0.78, 0], buff=0, color=THIRD, stroke_width=5)
        self.play(GrowFromCenter(br), FadeIn(Text("typical:\n±10 points", font_size=26, color=THIRD).move_to([5.35, 0, 0])), run_time=0.4)
        self.play(FadeIn(Text("scores", font_size=22, color=GREY_B).rotate(PI / 2).move_to([-5, 0, 0])), run_time=0.2)
        self.end_section()

    # ---------------------------------------------------------------- 3-4
    def twenty(self):
        self.section(3)
        self.clear_stage()
        sc, tr = self.scale()
        self.play(FadeIn(sc), FadeIn(self.title("20 studies with 40 pupils each", 3.2)), run_time=0.3)
        self.at("dot")
        self.dots, self.F = self.cloud("twenty studies, 40")
        self.play(LaggedStart(*[FadeIn(d) for d in self.dots], lag_ratio=0.12), run_time=1.4)
        self.at("truth")
        self.play(Create(tr), FadeIn(Text("truth: 3", font_size=26, color=GOOD).move_to([X(3), 2.6, 0])), run_time=0.4)
        self.at("minus")
        D = R["twenty studies, 40"]["difference"]
        lo, hi = int(np.argmin(D)), int(np.argmax(D))
        self.play(*[Indicate(self.dots[i], scale_factor=2.2, color=THIRD) for i in (lo, hi)], run_time=0.7)
        self.end_section()

    def find(self):
        self.section(4)
        self.at("chance")
        self.play(FadeIn(Text("a find: chance alone makes it in fewer than 5 of 100 studies", font_size=26, color=THIRD).move_to([0, -3.3, 0])), run_time=0.3)
        self.at("two")
        self.play(*[d.animate.set_color(THIRD).scale(1.7) if f else d.animate.set_opacity(0.45) for d, f in zip(self.dots, self.F)], run_time=0.4)
        self.end_section()

    # ---------------------------------------------------------------- 5-7
    def squares(self, share, y=0.6):
        g = VGroup(*[Square(0.26, stroke_width=0, fill_color=THIRD if i < round(100 * share) else GREY_D, fill_opacity=1 if i < round(100 * share) else 0.7) for i in range(100)])
        return g.arrange_in_grid(5, 20, buff=0.08, flow_order="dr").move_to([0, y, 0])

    def power(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(self.title("4,000 studies with 40 pupils: how many find the effect?", 2.8)), run_time=0.3)
        self.at("14")
        q = self.squares(R3["40"]["finds"], 1.0)
        self.play(FadeIn(q), run_time=0.4)
        self.play(FadeIn(Text(f"{100 * R3['40']['finds']:.0f}% find it", font_size=30, color=THIRD).move_to([-3.0, -0.6, 0])), run_time=0.2)
        self.at("others")
        self.play(FadeIn(Text(f"{100 - 100 * R3['40']['finds']:.0f}%: “nothing found”", font_size=30, color=GREY_A).move_to([2.6, -0.6, 0])), run_time=0.3)
        self.at("doesnt")
        self.play(FadeIn(Text("nothing found  ≠  nothing there", font_size=34, color=BAD).move_to([0, -2.1, 0])), run_time=0.3)
        self.end_section()

    def curse(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(self.title("the studies with 40 pupils that find something", 2.7)), run_time=0.3)
        self.at("eight", "8")
        self.play(FadeIn(self.num("what they report", R3["40"]["average of the finds"], 1.6, BAD)), run_time=0.3)
        self.at("three", "3")
        self.play(FadeIn(self.num("truth", 3.0, 0.8, GOOD)), run_time=0.3)
        self.at("big")
        s = R3["40"]["smallest find"]
        x = lambda v: -1.0 + 5.4 * v / 9
        ln = DashedLine([x(s), 2.1, 0], [x(s), -0.1, 0], color=THIRD)
        self.play(Create(ln), FadeIn(Text(f"below {s:.1f}, no study passes", font_size=26, color=THIRD).move_to([x(s), -0.45, 0])), run_time=0.4)
        self.at("exaggerated")
        self.play(FadeIn(Text("only the exaggerated results get through", font_size=30, color=BAD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def news(self):
        self.section(7)
        self.clear_stage(0.3)
        self.at("winners", "winner")
        self.play(FadeIn(Text("the winner's curse", font_size=40, color=THIRD).move_to([0, 2.5, 0])), run_time=0.3)
        self.at("newspapers")
        p = VGroup(Rectangle(width=5.6, height=2.6, color=GREY_A, fill_color=GREY_E, fill_opacity=0.6), Text("THE DAILY FIND", font_size=22, color=GREY_B).shift(0.95 * UP), Text("Wonder app:", font_size=36).shift(0.25 * UP), Text("+8 points!", font_size=40, color=BAD).shift(0.5 * DOWN)).move_to([0, 0.1, 0])
        self.play(FadeIn(p, scale=0.8), run_time=0.4)
        self.at("no")
        self.play(FadeIn(Text("no study was faked", font_size=30, color=GREY_A).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 8-10
    def more(self):
        self.section(8)
        self.clear_stage(0.3)
        sc, tr = self.scale()
        self.at("400")
        d, F = self.cloud("twenty studies, 400")
        for a, f in zip(d, F):
            a.set_color(THIRD if f else GREY_B)
        self.play(FadeIn(sc), FadeIn(tr), FadeIn(self.title("20 studies with 400 pupils each", 3.2)), LaggedStart(*[FadeIn(a) for a in d], lag_ratio=0.05), run_time=0.8)
        r = R3["400"]
        self.at("82")
        self.play(FadeIn(Text(f"{100 * r['finds']:.0f}% find it", font_size=30, color=THIRD).move_to([4.6, 1.2, 0])), run_time=0.3)
        self.at("report")
        self.play(FadeIn(Text(f"they report {r['average of the finds']:.1f}", font_size=30, color=GOOD).move_to([4.6, 0.4, 0])), run_time=0.3)
        self.end_section()

    def four(self):
        self.section(9)
        self.clear_stage()
        self.at("depends")
        self.play(FadeIn(self.title("pupils needed, so that about 80% of the studies find it", 2.7)), FadeIn(self.bar("effect: 3 points", 400, 1.6, APP, top=1600, show="400")), run_time=0.3)
        self.at("half")
        b = self.bar("effect: 1.5 points", 1600, 0.8, BAD, top=1600, show="1,600")
        self.play(FadeIn(b[0]), FadeIn(b[2]), run_time=0.3)
        self.at("four", "4")
        self.play(GrowFromEdge(b[1], LEFT), run_time=0.5)
        self.at("1600")
        self.play(FadeIn(b[3]), run_time=0.2)
        self.play(FadeIn(Text("half the effect  →  four times the pupils", font_size=30, color=THIRD).move_to([0, -0.7, 0])), run_time=0.2)
        self.at("before")
        self.play(FadeIn(Text("decide the number BEFORE you start", font_size=30, color=GOOD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def noise(self):
        self.section(10)
        self.clear_stage()
        self.at("less")
        self.play(FadeIn(self.title("how many studies find the 3 points?", 2.7)), FadeIn(self.bar("200 pupils", R3["200"]["finds"], 1.6, GREY_B)), run_time=0.3)
        self.at("200")
        self.play(FadeIn(self.bar("200, with last year's score", LAST["200"]["finds"], 0.8, GOOD)), run_time=0.3)
        self.at("400")
        self.play(FadeIn(self.bar("400 pupils", R3["400"]["finds"], 0.0, GREY_B)), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-12
    def check(self):
        self.section(11)
        self.clear_stage()
        self.at("how")
        self.play(FadeIn(Text("1.  How many people?", font_size=36, color=THIRD).move_to([-4.6, 1.0, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("big")
        self.play(FadeIn(Text("2.  How big an effect could it see at all?", font_size=36, color=THIRD).move_to([-4.6, -0.3, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.3)
        self.at("dont")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=38, color=YELLOW).move_to([0, 2.3, 0])), FadeIn(study_footer()), run_time=0.3)
        g = np.random.default_rng(16)
        y = g.normal(size=60).cumsum() / np.sqrt(np.arange(1, 61))
        limit = 0.72
        P = [[-4.8 + 0.16 * i, -0.8 + 0.7 * v, 0] for i, v in enumerate(y)]
        self.at("looking")
        self.play(Create(VMobject(color=APP, stroke_width=5).set_points_as_corners(P)), FadeIn(DashedLine([-4.8, limit - 0.4, 0], [4.8, limit - 0.4, 0], color=THIRD)), run_time=1.0)
        self.end_section()
        finish(self, hold=1.5)

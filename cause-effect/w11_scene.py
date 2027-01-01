"""Why? Cause and Effect, episode 11 — Nature Flips the Coin.

Render from the repo root:  ./render.sh cause-effect w11
Our numbers: code/w11_nature_coin/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w11_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 11"
R = json.loads((Path(__file__).parent / "code/w11_nature_coin/results.json").read_text())
IX, SP = R["table IX"], R["same places"]
TOY = R["toy town, families choose"]
BL, OR = BLUE_C, ORANGE


def house(color=GREY_B, s=1.0, fill=0.8):
    return VGroup(Square(0.5, color=color, fill_color=color, fill_opacity=fill, stroke_width=2), Polygon([-0.33, 0.25, 0], [0.33, 0.25, 0], [0, 0.55, 0], color=color, fill_color=color, fill_opacity=fill, stroke_width=2)).scale(s)


class NatureCoinVideo(CauseScene):
    VIDEO = "w11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.companies, self.streets, self.doors, self.result, self.places, self.chance, self.toy, self.before, self.argument, self.rule, self.outro):
            f()

    def source(self, t):
        return Text(t, font_size=18, color=GREY_B).to_edge(DOWN, buff=0.3)

    # ---------------------------------------------------------------- 1-5: London
    def hook(self):
        self.section(1)
        g = np.random.default_rng(1)
        hs = VGroup(*[house(GREY_D, 0.8) for _ in range(30)]).arrange_in_grid(3, 10, buff=0.35).move_to([0, 0.5, 0])
        self.play(FadeIn(Text("London, 1854", font_size=36).move_to([0, 2.9, 0])), FadeIn(hs), run_time=0.4)
        self.at("kills")
        self.play(*[hs[i].animate.set_color(BAD) for i in g.choice(30, 9, replace=False)], run_time=0.5)
        self.at("water")
        self.play(FadeIn(Text("Dr. John Snow: it comes with the water", font_size=30, color=THIRD).move_to([0, -1.6, 0])), run_time=0.3)
        self.at("coin")
        self.play(FadeIn(Text("nobody can flip a coin about that…", font_size=28, color=GREY_A).move_to([0, -2.4, 0])), run_time=0.3)
        self.at("already")
        self.play(FadeIn(Text("…or did somebody already do it?", font_size=28, color=GOOD).move_to([0, -3.0, 0])), run_time=0.3)
        self.end_section()

    def companies(self):
        self.section(2)
        self.clear_stage()
        rv = VMobject(color=GREY_BROWN, stroke_width=34, stroke_opacity=0.7).set_points_smoothly([[-7.5, 1.9, 0], [-4.5, 1.2, 0], [-1.5, 1.7, 0], [1.5, 1.2, 0], [4.5, 1.7, 0], [7.5, 1.3, 0]])
        up = VMobject(color=TEAL_E, stroke_width=34, stroke_opacity=0.9).set_points_smoothly([[-7.5, 1.9, 0], [-6, 1.5, 0], [-4.5, 1.2, 0]])
        self.play(Create(rv), run_time=0.4)
        b = self.note("blue", BL, size=30, w=1.8).move_to([0.2, -0.6, 0])
        o = self.note("orange", OR, size=30).move_to([3.4, -0.6, 0])
        self.at("blue")
        self.play(FadeIn(b), run_time=0.25)
        self.at("orange")
        self.play(FadeIn(o), FadeIn(self.source("blue: Lambeth Company.  orange: Southwark and Vauxhall Company.")), run_time=0.25)
        pb, po = Line([0.2, -0.2, 0], [0.2, 1.3, 0], color=BL, stroke_width=8), Line([3.4, -0.2, 0], [3.4, 1.4, 0], color=OR, stroke_width=8)
        self.at("take")
        self.play(Create(pb), Create(po), run_time=0.4)
        self.at("middle")
        self.play(FadeIn(Text("the middle of the city: sewage", font_size=26, color=BAD).move_to([1.9, 2.5, 0])), run_time=0.3)
        self.at("1852")
        self.play(FadeIn(Text("1852", font_size=32, color=THIRD).move_to([-5.2, 3.1, 0])), run_time=0.2)
        self.at("moved")
        self.play(FadeOut(pb), b.animate.move_to([-5.2, -0.6, 0]), FadeIn(up), run_time=0.6)
        self.play(Create(Line([-5.2, -0.2, 0], [-5.2, 1.2, 0], color=BL, stroke_width=8)), FadeIn(Text("above the sewage", font_size=26, color=GOOD).move_to([-4.9, 2.4, 0])), run_time=0.3)
        self.at("orange")
        self.play(FadeIn(Text("stays", font_size=26, color=BAD).move_to([3.4, -1.4, 0])), run_time=0.25)
        self.end_section()

    def street(self, y, seed):
        """A street with two pipes; every house is joined to one of them."""
        g = np.random.default_rng(seed)
        out, lines = VGroup(), VGroup(Line([-6.2, y - 0.75, 0], [6.2, y - 0.75, 0], color=BL, stroke_width=5), Line([-6.2, y - 0.95, 0], [6.2, y - 0.95, 0], color=OR, stroke_width=5))
        for i in range(14):
            blue = g.random() < 0.5
            x = -5.85 + 0.9 * i
            out.add(VGroup(Line([x, y - 0.27, 0], [x, y - (0.75 if blue else 0.95), 0], color=BL if blue else OR, stroke_width=4), house(BL if blue else OR).move_to([x, y, 0])))
        return lines, out

    def streets(self):
        self.section(3)
        self.clear_stage()
        S = [self.street(y, k) for y, k in ((2.3, 5), (0.3, 6))]
        self.at("pipes")
        self.play(*[Create(s[0]) for s in S], run_time=0.5)
        self.at("one")
        self.play(*[LaggedStart(*[FadeIn(h) for h in s[1]], lag_ratio=0.05) for s in S], run_time=1.0)
        self.at("300", "300000")
        self.play(FadeIn(Text("300,000 people, two groups", font_size=32, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.at("most")
        self.play(FadeIn(Text("most of them don't even know", font_size=28, color=GREY_A).move_to([0, -2.4, 0])), FadeIn(self.source("the streets here are a drawing, not a map")), run_time=0.3)
        self.end_section()

    def doors(self):
        self.section(4)
        self.clear_stage()
        self.at("houses")
        hs = VGroup(*[house(GREY_C, 1.1) for _ in range(6)]).arrange(RIGHT, buff=1.0).move_to([0, 2.0, 0])
        self.play(FadeIn(hs), run_time=0.3)
        self.at("which")
        self.play(FadeIn(Text("Which water?", font_size=36, color=THIRD).move_to([0, 0.8, 0])), LaggedStart(*[h.animate.set_color(c) for h, c in zip(hs, (OR, OR, BL, OR, OR, GREY_C))], lag_ratio=0.25), run_time=1.0)
        self.at("bottle")
        bt = VGroup(Rectangle(width=0.5, height=0.8, color=WHITE, fill_color=OR, fill_opacity=0.5), Rectangle(width=0.22, height=0.25, color=WHITE).shift(0.53 * UP)).move_to([-4.6, -1.0, 0])
        self.play(FadeIn(bt), run_time=0.3)
        self.at("salt")
        self.play(FadeIn(self.title("salt in a gallon of water (grains)", -0.15, 24)), run_time=0.2)
        b = lambda n, v, y, c, s: self.bar(n, v, y, c, top=40, show=s, x=1.2)
        self.play(FadeIn(b("blue", 0.95, -0.8, BL, "1")), run_time=0.2)
        self.at("40")
        self.play(FadeIn(b("orange", 37.9, -1.5, OR, "38")), hs[5].animate.set_color(OR), run_time=0.3)
        self.end_section()

    def result(self):
        self.section(5)
        self.clear_stage()
        self.at("counts")
        self.play(FadeIn(self.title("deaths per 10,000 houses, first 7 weeks", 2.7)), FadeIn(self.source("John Snow, 1855, Table IX.  All houses of both companies.")), run_time=0.3)
        v = lambda n, x, y, c, s: self.bar(n, x, y, c, top=340, show=s, x=0.5, w=7.5)
        self.at("315")
        self.play(FadeIn(v("orange", IX["Southwark and Vauxhall"]["per 10,000 houses"], 1.4, OR, "315")), run_time=0.3)
        self.at("37")
        self.play(FadeIn(v("blue", IX["Lambeth"]["per 10,000 houses"], 0.5, BL, "37")), run_time=0.3)
        self.at("eight", "8")
        self.play(FadeIn(Text("more than 8 times as many", font_size=36, color=THIRD).move_to([0, -1.1, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 6-7: the same places
    def places(self):
        self.section(6)
        self.clear_stage()
        self.at("areas")
        gr = VGroup(*[VGroup(*[house(OR if k or i % 2 else BL, 0.5) for i in range(8)]).arrange_in_grid(2, 4, buff=0.15) for k in (0, 1)]).arrange(RIGHT, buff=2).move_to([0, 1.0, 0])
        lb = VGroup(Text("both", font_size=26, color=GREY_A).next_to(gr[0], DOWN), Text("only orange", font_size=26, color=GREY_A).next_to(gr[1], DOWN))
        self.play(FadeIn(gr), FadeIn(lb), run_time=0.3)
        self.at("worse")
        self.play(FadeIn(Text("maybe a worse area?", font_size=26, color=BAD).next_to(gr[1], UP)), run_time=0.3)
        self.at("table")
        self.clear_stage(0.3)
        D = SP["per 10,000 people"]
        X = lambda v: -2.6 + v * 0.088
        ax = VGroup(*[VGroup(Line([X(t), 2.75, 0], [X(t), -2.85, 0], color=GREY_D, stroke_width=1.5), Text(str(t), font_size=18, color=GREY_B).move_to([X(t), -3.05, 0])) for t in (0, 20, 40, 60)])
        self.play(FadeIn(ax), FadeIn(Text("deaths per 10,000 people, first 7 weeks", font_size=26, color=GREY_A).move_to([0, 3.2, 0])), FadeIn(self.source("15 areas with at least 1,000 people on each side.  John Snow, 1856, Table I; our calculation.")), run_time=0.3)
        rows = [(n, a, b) for n, (a, b) in sorted(D.items(), key=lambda q: -q[1][0])]
        Y = lambda i: 2.55 - 0.37 * i
        names = VGroup(*[Text(n, font_size=17, color=GREY_A).move_to([-2.85, Y(i), 0], aligned_edge=RIGHT) for i, (n, a, b) in enumerate(rows)])
        self.at("15")
        self.play(FadeIn(names), LaggedStart(*[FadeIn(Dot([X(b), Y(i), 0], radius=0.08, color=BL)) for i, (n, a, b) in enumerate(rows)], lag_ratio=0.03), run_time=0.5)
        self.at("orange")
        self.play(LaggedStart(*[AnimationGroup(Create(Line([X(b), Y(i), 0], [X(a), Y(i), 0], color=GREY_C, stroke_width=3)), FadeIn(Dot([X(a), Y(i), 0], radius=0.08, color=OR))) for i, (n, a, b) in enumerate(rows)], lag_ratio=0.05), run_time=1.0)
        self.at("15")
        self.play(FadeIn(Text("15 of 15", font_size=34, color=THIRD).move_to([5.4, 0.8, 0])), run_time=0.25)
        self.at("six", "6")
        self.play(FadeIn(Text("about 6 times", font_size=28, color=THIRD).move_to([5.4, 0.1, 0])), run_time=0.25)
        self.end_section()

    def chance(self):
        self.section(7)
        self.clear_stage()
        cs = VGroup(*[VGroup(Circle(radius=0.32, color=THIRD, fill_color=THIRD, fill_opacity=0.25), Text("H", font_size=24, color=THIRD)) for _ in range(15)]).arrange(RIGHT, buff=0.18).move_to([0, 1.3, 0])
        self.at("coin")
        self.play(FadeIn(Text("if the water didn't matter: a coin for every area", font_size=28, color=GREY_A).move_to([0, 2.6, 0])), run_time=0.3)
        self.at("15")
        self.play(LaggedStart(*[FadeIn(c, scale=0.5) for c in cs], lag_ratio=0.1), run_time=1.1)
        self.at("once")
        self.play(FadeIn(Text("15 heads in a row: once in 33,000", font_size=34, color=THIRD).move_to([0, -0.3, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 8-9: the toy town
    def pair(self, title, y, blue, orange, top, show):
        b = lambda n, v, yy, c: self.bar(n, v, yy, c, top=top, show=show(v), x=1.2, w=5.6)
        return VGroup(self.title(title, y + 0.65, 26), b("blue", blue, y, BL), b("orange", orange, y - 0.62, OR))

    def toy(self):
        self.section(8)
        self.clear_stage()
        self.at("toy")
        self.play(FadeIn(Text("our toy town: the water does nothing", font_size=32, color=GOOD).move_to([0, 3.1, 0])), run_time=0.3)
        self.at("families")
        self.play(FadeIn(Text("the families choose the company", font_size=28, color=GREY_A).move_to([0, 2.5, 0])), run_time=0.3)
        self.at("look")
        self.play(FadeIn(self.pair("sick people per 1,000", 1.35, TOY["sick per 1,000: blue"], TOY["orange"], 60, lambda v: f"{v:.0f}")), run_time=0.4)
        self.end_section()

    def before(self):
        self.section(9)
        self.at("before")
        self.play(FadeIn(self.pair("before: people per room", -0.6, TOY["people per room: blue"], TOY["people per room: orange"], 2.8, lambda v: f"{v:.1f}")), run_time=0.4)
        self.at("compare")
        self.play(FadeIn(self.pair("sick per 1,000, in equally crowded homes", -2.55, TOY["equally crowded: blue"], TOY["equally crowded: orange"], 60, lambda v: f"{v:.0f}")), run_time=0.4)
        self.end_section()

    # ---------------------------------------------------------------- 10-12
    def argument(self):
        self.section(10)
        self.clear_stage()
        self.at("alike")
        self.play(FadeIn(Text("Were the groups alike before?", font_size=36, color=THIRD).move_to([0, 2.8, 0])), run_time=0.3)
        y = 1.4
        for w, t, c in ((("owners",), "the owners chose the company…", GREY_A), (("earlier",), "…but years earlier, when both waters were dirty", GOOD), (("wrote",), "Snow: no difference between the people or the houses", GOOD), (("no",), "but he gave no table for it", BAD)):
            self.at(*w)
            if w == ("no",):                # "no difference" comes first, then "no table"
                self.at("table")
            self.play(FadeIn(Text(t, font_size=28, color=c).move_to([0, y, 0])), run_time=0.3)
            y -= 0.9
        self.end_section()

    def rule(self):
        self.section(11)
        self.clear_stage()
        self.at("luck")
        self.play(FadeIn(Text("luck, or an old decision, divided people", font_size=34, color=GOOD).move_to([0, 2.5, 0])), run_time=0.3)
        for w, t, y in (("who", "1.  Who decided?", 0.9), ("result", "2.  Did it have to do with the result?", 0.0), ("were", "3.  Were both groups alike before?", -0.9)):
            self.at(w)
            self.play(FadeIn(Text(t, font_size=32, color=THIRD).move_to([-4.2, y, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(Text("Next: " + NEXT, font_size=38, color=YELLOW).move_to([0, 2.4, 0])), FadeIn(study_footer()), run_time=0.3)
        ax = DashedLine([0, 1.5, 0], [0, -1.9, 0], color=GREY_B, stroke_width=3)
        self.at("twin")
        self.play(FadeIn(ax), Create(VMobject(color=OR, stroke_width=6).set_points_as_corners([[-3.5, -1.3, 0], [0, -0.7, 0], [3.5, -0.1, 0]])), Create(VMobject(color=BL, stroke_width=6).set_points_as_corners([[-3.5, -0.5, 0], [0, 0.1, 0], [3.5, 1.5, 0]])), run_time=0.7)
        self.end_section()
        finish(self, hold=1.5)

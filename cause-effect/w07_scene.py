"""Why? Cause and Effect, episode 7 — The Best of Twenty.

Render from the repo root:  ./render.sh cause-effect w07
Our numbers: code/w07_best_of_twenty/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w07_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 7"
R = json.loads((Path(__file__).parent / "code/w07_best_of_twenty/results.json").read_text())
LABS, AGAIN = np.array(R["ten labs"]), np.array(R["again"])
LIM, STRICT = R["limit in words"]["usual"], R["limit in words"]["strict, 20 teas"]
NONE, ONE = R["none works"], R["one works"]
TEA = "ginger mint sage nettle lemon rose fennel thyme anise rooibos malva hops clover linden jasmine cassia elder oat birch green".split()


def cup(color=GREY_A, s=1.0):
    body = ArcPolygon([-0.3, 0.2, 0], [-0.2, -0.22, 0], [0.2, -0.22, 0], [0.3, 0.2, 0], angle=0.15, color=color, fill_color=color, fill_opacity=0.35, stroke_width=3)
    return VGroup(body, Arc(0.13, -PI / 2, PI, color=color, stroke_width=3).move_to([0.37, 0.02, 0])).scale(s)


class TwentyVideo(CauseScene):
    VIDEO = "w07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.lab, self.ten, self.number, self.more, self.slices, self.fix1, self.fix2, self.real, self.price, self.ask, self.outro):
            f()

    # ---------------------------------------------------------------- 1-2
    def teas(self, y=0.0, label=False):
        g = VGroup()
        for i, t in enumerate(TEA):
            c = cup()
            g.add(VGroup(c, Text(t, font_size=18, color=GREY_B).next_to(c, DOWN, buff=0.1)) if label else c)
        for i, c in enumerate(g):
            c.move_to([-4.95 + 1.1 * (i % 10), y + (0.6 if i < 10 else -0.6), 0])
        return g

    def hook(self):
        self.section(1)
        p = VGroup(Rectangle(width=9.4, height=1.9, color=GREY_A, fill_color=GREY_E, fill_opacity=0.6), Text("STUDY SHOWS", font_size=22, color=GREY_B).shift(0.6 * UP), Text("Ginger tea improves your memory!", font_size=34, color=THIRD).shift(0.1 * DOWN)).move_to([0, 2.0, 0])
        self.play(FadeIn(p), run_time=0.3)
        self.at("coin")
        self.play(FadeIn(Text("a coin decides,  200 people", font_size=26, color=GOOD).move_to([0, 0.6, 0])), run_time=0.3)
        self.at("forgot")
        g = self.teas(-1.1)
        self.play(FadeIn(g[0]), run_time=0.2)
        self.play(g[0].animate.set_color(THIRD), run_time=0.2)
        self.at("tested")
        self.play(LaggedStart(*[FadeIn(c) for c in g[1:]], lag_ratio=0.03), run_time=0.6)
        self.play(FadeIn(Text("20 teas", font_size=32, color=BAD).move_to([0, -2.7, 0])), run_time=0.2)
        self.end_section()

    def lab(self):
        self.section(2)
        self.clear_stage()
        self.at("20")
        self.play(FadeIn(self.teas(1.7, label=True)), run_time=0.4)
        self.at("fair")
        self.play(FadeIn(Text("each tea: 200 people, and a coin decides who drinks it", font_size=26, color=GREY_A).move_to([0, -0.1, 0])), run_time=0.3)
        self.at("words")
        self.play(FadeIn(Text("memory test: about 50 words, give or take 10", font_size=26, color=GREY_A).move_to([0, -0.75, 0])), run_time=0.3)
        self.at("truth")
        self.play(FadeIn(Text("truth: no tea does anything", font_size=34, color=GOOD).move_to([0, -2.0, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 3
    X, Y = staticmethod(lambda i: -4.6 + 1.02 * i), staticmethod(lambda d: -0.1 + 0.5 * d)

    def chart(self, limit=LIM, color=GREY_A):
        g = VGroup(Line([-5.2, self.Y(0), 0], [5.1, self.Y(0), 0], color=GREY_B, stroke_width=2))
        for s in (1, -1):
            g.add(DashedLine([-5.2, self.Y(s * limit), 0], [5.1, self.Y(s * limit), 0], color=color))
        g.add(VGroup(*[Text(f"{v:+d}".replace("-", "−").replace("+0", "0"), font_size=20, color=GREY_B).move_to([-5.55, self.Y(v), 0]) for v in (-4, 0, 4)]))
        g.add(Text("words more with the tea", font_size=20, color=GREY_B).rotate(PI / 2).move_to([-6.25, self.Y(0), 0]))
        return g

    def ten(self):
        self.section(3)
        self.clear_stage()
        ch = self.chart()
        self.play(FadeIn(ch[0]), FadeIn(ch[3:]), FadeIn(self.title("our first ten labs, twenty teas each", 3.0)), run_time=0.2)
        self.at("dot")
        g = np.random.default_rng(1)
        D = [[Dot([self.X(i) + g.uniform(-0.28, 0.28), self.Y(v), 0], radius=0.06, color=GREY_B) for v in LABS[i]] for i in range(10)]
        self.play(LaggedStart(*[FadeIn(VGroup(*c)) for c in D], lag_ratio=0.08), FadeIn(VGroup(*[Text(str(i + 1), font_size=20, color=GREY_B).move_to([self.X(i), -2.5, 0]) for i in range(10)]), Text("lab", font_size=20, color=GREY_B).move_to([-5.45, -2.5, 0])), run_time=0.9)
        self.at("lines")
        self.play(Create(ch[1]), Create(ch[2]), run_time=0.4)
        self.at("five", "5")
        out = [d for c, v in zip(D, LABS) for d, w in zip(c, v) if abs(w) > LIM]
        cols = [i for i in range(10) if (np.abs(LABS[i]) > LIM).any()]
        assert len(cols) == 5
        self.play(*[d.animate.set_color(THIRD).scale(2) for d in out], *[Create(Rectangle(width=0.86, height=4.9, color=THIRD, stroke_width=2).move_to([self.X(i), self.Y(0), 0])) for i in cols], run_time=0.5)
        self.at("seems")
        self.play(FadeIn(Text("5 of 10 labs find a tea.  Truth: none works.", font_size=28, color=THIRD).move_to([0, -3.15, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 4-6
    def number(self):
        self.section(4)
        self.clear_stage(0.3)
        self.play(FadeIn(self.title("labs that find at least one tea (truth: none works)", 2.9)), run_time=0.2)
        self.at("65")
        self.play(FadeIn(self.bar("20 teas", NONE["20"]["at least one"], 0.3, BAD)), run_time=0.3)
        self.at("one", "1")
        self.play(FadeIn(self.bar("1 tea", .05, 1.9, GOOD)), run_time=0.3)
        self.at("tries")
        self.play(FadeIn(Text("20 tries for chance", font_size=30, color=THIRD).move_to([0, -1.9, 0])), run_time=0.25)
        self.end_section()

    def more(self):
        self.section(5)
        self.at("23")
        self.play(FadeIn(self.bar("5 teas", NONE["5"]["at least one"], 1.1, THIRD)), run_time=0.3)
        self.at("100")
        self.play(FadeIn(self.bar("100 teas", NONE["100"]["at least one"], -0.5, BAD)), run_time=0.3)
        self.at("always")
        self.play(FadeIn(Text("enough questions: always an exciting answer", font_size=30, color=GREY_A).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    def slices(self):
        self.section(6)
        self.clear_stage()
        self.at("one")
        c = cup(THIRD, 1.8).move_to([-5.0, 1.2, 0])
        self.play(FadeIn(c), FadeIn(Text("1 useless tea", font_size=24, color=THIRD).move_to([-5.0, 0.3, 0])), run_time=0.3)
        g = np.random.default_rng(3)
        P = VGroup(*[Dot([-2.6 + 0.42 * (i % 20), 2.6 - 0.34 * (i // 20), 0], radius=0.09, color=GREY_B) for i in range(200)])
        self.at("slice")
        self.play(FadeIn(P), run_time=0.3)
        lab = None
        for word, t, col in (("women", "only women", BLUE_C), ("left", "only left-handed people", ORANGE), ("born", "only born in May", PURPLE_B)):
            self.at(word)
            m = g.random(200) < .5
            new = Text(t, font_size=28, color=col).move_to([1.4, -1.15, 0])
            self.play(*[p.animate.set_color(col if k else GREY_D) for p, k in zip(P, m)], *( [FadeOut(lab)] if lab else []), FadeIn(new), run_time=0.35)
            lab = new
        self.at("20")
        self.play(FadeOut(lab), FadeIn(Text("20 groups of people", font_size=28, color=GREY_A).move_to([1.4, -1.15, 0])), run_time=0.3)
        self.at("43")
        self.play(FadeIn(self.bar("find something", R["sliced into 20 groups"], -2.1, BAD)), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 7-8
    def fix1(self):
        self.section(7)
        self.clear_stage()
        self.ch = self.chart()
        g = np.random.default_rng(1)
        self.D = [[Dot([self.X(i) + g.uniform(-0.28, 0.28), self.Y(v), 0], radius=0.06 if abs(v) < LIM else 0.12, color=GREY_B if abs(v) < LIM else THIRD) for v in LABS[i]] for i in range(10)]
        t = Text("repair 1: a stricter limit", font_size=32, color=GOOD).move_to([0, 3.1, 0])
        self.play(FadeIn(self.ch), FadeIn(t), *[FadeIn(VGroup(*c)) for c in self.D], run_time=0.3)
        self.at("stricter")
        self.play(self.ch[1].animate.set_y(self.Y(STRICT)).set_color(GOOD), self.ch[2].animate.set_y(self.Y(-STRICT)).set_color(GOOD), run_time=0.7)
        flat = [(d, v) for c, vs in zip(self.D, LABS) for d, v in zip(c, vs)]
        self.play(*[d.animate.set_color(GREY_B).scale(0.5) for d, v in flat if LIM < abs(v) < STRICT], run_time=0.3)
        self.at("20th")
        self.play(FadeIn(Text("5% / 20 questions = 0.25% for each", font_size=28, color=GREY_A).move_to([0, -2.75, 0])), run_time=0.3)
        self.at("together")
        self.play(FadeIn(Text("all 20 together: 5% false finds", font_size=28, color=GOOD).move_to([0, -3.3, 0])), run_time=0.3)
        self.end_section()

    def fix2(self):
        self.section(8)
        self.clear_stage()
        ch = self.chart()
        t = Text("repair 2: test the winner again, with new people", font_size=32, color=GOOD).move_to([0, 3.1, 0])
        cols = [i for i in range(10) if (np.abs(LABS[i]) > LIM).any()]
        self.play(FadeIn(ch), FadeIn(t), run_time=0.2)
        A, B, L = VGroup(), VGroup(), VGroup()
        for k, i in enumerate(cols):
            x = -3.9 + 2.0 * k
            v = LABS[i][np.abs(LABS[i]).argmax()]
            A.add(Dot([x - 0.35, self.Y(v), 0], radius=0.13, color=THIRD))
            B.add(Dot([x + 0.55, self.Y(AGAIN[i]), 0], radius=0.13, color=WHITE))
            L.add(Arrow(A[-1].get_center(), B[-1].get_center(), buff=0.16, stroke_width=3, color=GREY_B, max_tip_length_to_length_ratio=0.12))
        self.at("winner")
        self.play(FadeIn(A), FadeIn(Text("yellow: our five winners", font_size=24, color=THIRD).move_to([-2.6, -2.6, 0])), run_time=0.3)
        self.at("new")
        self.play(FadeIn(B), *[GrowArrow(a) for a in L], FadeIn(Text("white: the same teas, new people", font_size=24).move_to([2.7, -2.6, 0])), run_time=0.6)
        self.at("three", "3")
        assert 0.02 < NONE["20"]["winner holds with new people"] < 0.03
        self.play(FadeIn(Text("20,000 labs: 2 or 3 of 100 false winners pass again", font_size=28, color=GOOD).move_to([0, -3.25, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 9-10
    def real(self):
        self.section(9)
        self.clear_stage()
        self.at("new")
        self.play(FadeIn(self.title("new lab: 1 of the 20 teas brings 5 more words", 3.0)), run_time=0.3)
        self.at("stricter")
        self.play(FadeIn(self.title("finds the real tea", 2.2, 24)), FadeIn(self.bar("usual limit", ONE["usual: finds the real one"], 1.5, GREY_B)), run_time=0.3)
        self.at("70")
        self.play(FadeIn(self.bar("stricter limit", ONE["strict: finds the real one"], 0.8, THIRD)), run_time=0.3)
        self.at("89")
        self.play(FadeIn(self.bar("every find tested again", ONE["test every find again: finds the real one"], 0.1, GOOD)), run_time=0.3)
        self.end_section()

    def price(self):
        self.section(10)
        self.play(FadeIn(self.title("finds a false one, too", -0.75, 24)), *[FadeIn(self.bar(n, ONE[k], y, c)) for n, k, y, c in (("usual limit", "usual: at least one false", -1.4, BAD), ("stricter limit", "strict: at least one false", -2.1, GOOD), ("every find tested again", "test every find again: at least one false", -2.8, GOOD))], run_time=0.4)
        self.at("new")
        self.play(FadeIn(Text("price:\nnew people", font_size=26, color=THIRD).move_to([-5.6, 1.0, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-12
    def ask(self):
        self.section(11)
        self.clear_stage(0.3)
        self.at("how")
        self.play(FadeIn(Text("1.  How many things did they test?", font_size=36, color=THIRD).move_to([-4.6, 1.0, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("somebody")
        self.play(FadeIn(Text("2.  Did somebody find it again?", font_size=36, color=THIRD).move_to([-4.6, -0.3, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.3, 0])), FadeIn(study_footer()), run_time=0.3)
        x = np.linspace(0, 1, 60)
        y = -1.5 * np.exp(-((x - 0.45) / 0.11) ** 2) + 0.12 * np.sin(40 * x)
        P = [[-4.5 + 9 * a, 0.1 + b, 0] for a, b in zip(x, y)]
        self.at("terrible")
        self.play(Create(VMobject(color=BLUE_C, stroke_width=5).set_points_as_corners(P[:29])), run_time=0.4)
        self.at("drink")
        self.play(FadeIn(cup(THIRD, 1.3).move_to([0.5, -1.4, 0])), run_time=0.2)
        self.at("feel")
        self.play(Create(VMobject(color=BLUE_C, stroke_width=5).set_points_as_corners(P[28:])), run_time=0.5)
        self.end_section()
        finish(self, hold=1.5)

"""Find It: Search and Recommendations, episode 2 — Which Words Count?

Render from the repo root:  ./render.sh search q02
Our numbers: code/q02_words/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q02_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 2"
R = json.loads((Path(__file__).parent / "code/q02_words/results.json").read_text())
EX = R["example"]
CODE = """weight[w] = log(all_texts / texts_with[w])

points = 0
for w in question:
    if w in text:
        points += (1 + log(count[w])) * weight[w]"""
WAYS = [("count", "every time counts"), ("once", "every word once"), ("rare", "rare words count more"), ("count x rare", "how often × how rare"), ("log count x rare", "the 2nd time adds less")]


class WordsVideo(SearchScene):
    VIDEO = "q02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.test, self.count, self.why, self.once, self.rare, self.result, self.both, self.log, self.limits, self.code, self.outro):
            f()

    def row(self, k, y, color=A_C):
        v = R[WAYS[k][0]]["good in the first ten"]
        r = Rectangle(width=max(2.2 * v, 0.02), height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to([-0.6, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(WAYS[k][1], font_size=26, color=GREY_A).move_to([-0.85, y, 0], aligned_edge=RIGHT), Text(f"{v:.1f}", font_size=30).next_to(r, RIGHT, buff=0.2))

    def chart(self, upto):
        """The results of all ideas so far."""
        return VGroup(self.title("good texts in the first ten (average of 113 questions)", 3.2, 26), *[self.row(i, 2.3 - 0.8 * i, GREY_B if i < upto else A_C) for i in range(upto + 1)])

    def ask(self, y=2.9):
        return Text("“What problems of heat conduction in composite slabs have been solved so far?”", font_size=24, color=GREY_A).move_to([0, y, 0])

    def first(self, k, color, y):
        t = EX["ways"][k]["title"].rstrip(" .")
        cut = t.rfind(" ", 0, 62) if len(t) > 62 else len(t)
        lines = [t[:cut], t[cut + 1:]] if len(t) > 62 else [t]
        if len(lines) > 1 and len(lines[1]) > 62:
            lines[1] = lines[1][:lines[1].rfind(" ", 0, 60)] + " …"
        return self.note("\n".join(["1.  " + lines[0]] + ["     " + x for x in lines[1:]]), color, w=11.2, size=26).move_to([0, y, 0])

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        P = VGroup(*[Rectangle(width=0.42, height=0.56, stroke_width=1.5, color=GREY_B) for _ in range(142)]).arrange_in_grid(rows=6, buff=0.1).move_to([0, 0.9, 0])
        self.at("142")
        self.play(FadeIn(P), run_time=0.4)
        self.at("points")
        self.play(*[P[i].animate.set_fill(THIRD, o) for i, o in ((37, 0.9), (4, 0.5), (90, 0.6), (121, 0.35), (66, 0.25))], run_time=0.3)
        self.at("first")
        self.play(P[37].animate.scale(1.9).set_z_index(5), run_time=0.3)
        self.at("but")
        self.play(FadeIn(Text("Points for what?", font_size=40, color=THIRD).move_to([0, -2.4, 0])), run_time=0.2)
        self.end_section()

    def test(self):
        self.section(2)
        self.clear_stage()
        self.at("1960s", "sixties")
        self.play(FadeIn(self.title("the Cranfield test collection (1960s)", 3.1, 30)), run_time=0.3)
        G = VGroup(*[Dot(radius=0.045, color=GREY_B) for _ in range(1400)]).arrange_in_grid(rows=20, buff=0.065).move_to([0, 1.1, 0])
        self.at("1")
        self.play(FadeIn(G), FadeIn(Text("1,400 short texts about flight", font_size=28, color=GREY_A).move_to([0, -0.75, 0])), run_time=0.4)
        self.at("questions")
        self.play(FadeIn(Text("225 questions: 113 we use now, 112 stay locked until the last episode", font_size=28, color=A_C).move_to([0, -1.55, 0])), run_time=0.3)
        self.at("judged")
        self.play(*[G[i].animate.set_color(GOOD).scale(1.8) for i in (144, 310, 399, 505, 820, 1011, 1213, 1290)], FadeIn(Text("people judged which texts help: about 8 for each question", font_size=28, color=GOOD).move_to([0, -2.35, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-5
    def count(self):
        self.section(3)
        self.clear_stage()
        self.at("count")
        self.play(FadeIn(Text("idea 1: every time counts one point", font_size=32, color=THIRD).move_to([0, 3.1, 0])), run_time=0.3)
        self.at("ask")
        self.play(FadeIn(self.ask(2.1)), run_time=0.3)
        self.at("winner")
        self.win = self.first("count", BAD, 0.7)
        self.play(FadeIn(self.win), run_time=0.3)
        self.at("heat")
        self.play(FadeIn(Text("“heat”: 0 times", font_size=32, color=BAD).move_to([0, -0.8, 0])), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(4)
        self.clear_stage()
        w = EX["ways"]["count"]["words"]
        self.play(FadeIn(self.win.move_to([0, 2.7, 0])), run_time=0.2)

        def b(x, y, c):
            r = Rectangle(width=0.2 * w[x], height=0.5, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([-3.6, y, 0], aligned_edge=LEFT)
            return VGroup(r, Text(f"“{x}”", font_size=28, color=GREY_A).move_to([-3.85, y, 0], aligned_edge=RIGHT), Text(f"{w[x]} times", font_size=28).next_to(r, RIGHT, buff=0.2))
        self.at("36")
        self.play(FadeIn(b("of", 1.2, BAD)), run_time=0.3)
        self.at("17")
        self.play(FadeIn(b("in", 0.45, BAD)), run_time=0.3)
        self.at("long")
        self.play(FadeIn(Text(f"{EX['ways']['count']['length']} words long; the average text has 161", font_size=26, color=GREY_A).move_to([0, -0.5, 0])), run_time=0.3)
        self.at("first")
        self.play(FadeIn(Text("on all questions: 0.2 of the first ten are good", font_size=32, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def once(self):
        self.section(5)
        self.clear_stage()
        self.at("second")
        C = self.chart(1)
        self.play(FadeIn(C[:2]), run_time=0.3)
        self.at("better")
        self.play(FadeIn(C[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def rare(self):
        self.section(6)
        self.clear_stage()
        self.at("rare")
        self.play(FadeIn(Text("idea 3: rare words count more", font_size=32, color=THIRD).move_to([0, 3.1, 0])), FadeIn(Text("in how many of 1,400 texts?", font_size=22, color=GREY_B).move_to([-0.4, 2.3, 0])), FadeIn(Text("weight", font_size=22, color=GREY_B).move_to([4.8, 2.3, 0])), run_time=0.3)
        W = EX["weights"]

        def r(x, y):
            n, v = W[x]
            b = Rectangle(width=5.0 * n / 1400, height=0.5, stroke_width=0, fill_color=GREY_B, fill_opacity=0.9).move_to([-2.9, y, 0], aligned_edge=LEFT)
            return VGroup(b, Text(x, font_size=30).move_to([-3.2, y, 0], aligned_edge=RIGHT), Text(f"{n:,}", font_size=26, color=GREY_A).next_to(b, RIGHT, buff=0.2), Text(f"{v:.1f}", font_size=34, color=THIRD if v > 1 else BAD).move_to([4.8, y, 0]))
        self.at("nearly")
        self.play(FadeIn(r("of", 1.5)), run_time=0.3)
        self.at("heat")
        self.play(FadeIn(r("heat", 0.5)), run_time=0.3)
        self.at("slabs")
        self.play(FadeIn(r("slabs", -0.5)), run_time=0.3)
        self.at("says", "lot")
        self.play(FadeIn(Text("rare word found = strong sign", font_size=30, color=GOOD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def result(self):
        self.section(7)
        self.clear_stage()
        C = self.chart(2)
        self.play(FadeIn(C[:3]), run_time=0.2)
        self.at("2", "two")
        self.play(FadeIn(C[3]), run_time=0.3)
        self.at("question")
        self.play(FadeIn(self.first("rare", GOOD, -1.4)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-10
    def both(self):
        self.section(8)
        self.clear_stage()
        C = self.chart(3)
        self.play(FadeIn(C[:4]), run_time=0.2)
        self.at("often")
        self.play(FadeIn(C[4][1]), run_time=0.3)
        self.at("falls")
        self.play(FadeIn(C[4][0].set_fill(BAD)), FadeIn(C[4][2]), run_time=0.3)
        self.at("10", "ten")
        self.play(FadeIn(Text("ten times in the text  ≠  ten times as good", font_size=32, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def log(self):
        self.section(9)
        self.clear_stage()
        import numpy as np
        ax = Axes(x_range=[0, 10.5, 1], y_range=[0, 10.5, 5], x_length=4.6, y_length=3.6, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([-4.0, 0.2, 0])
        self.at("second")
        self.play(FadeIn(ax), FadeIn(Text("times in the text", font_size=20, color=GREY_B).next_to(ax, DOWN, buff=0.15)), FadeIn(Text("points", font_size=20, color=GREY_B).next_to(ax.c2p(0, 10.5), UP, buff=0.1)),
                  Create(ax.plot(lambda x: x, x_range=[1, 10], color=BAD, stroke_width=4)), run_time=0.3)
        self.play(Create(ax.plot(lambda x: 1 + np.log(x), x_range=[1, 10], color=GOOD, stroke_width=5)), run_time=0.5)
        self.at("gives")
        rows = VGroup()
        for i in range(5):
            v = R[WAYS[i][0]]["good in the first ten"]
            y = 2.0 - 0.75 * i
            r = Rectangle(width=max(1.0 * v, 0.02), height=0.46, stroke_width=0, fill_color=GOOD if i == 4 else GREY_B, fill_opacity=0.9).move_to([3.1, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(r, Text(WAYS[i][1], font_size=22, color=GREY_A).move_to([2.9, y, 0], aligned_edge=RIGHT), Text(f"{v:.1f}", font_size=26).next_to(r, RIGHT, buff=0.15)))
        self.play(FadeIn(rows), FadeIn(Text("good texts in the first ten", font_size=22, color=GREY_B).move_to([3.1, 2.75, 0])), run_time=0.3)
        self.at("luck", "difference")
        d = R["rare -> log count x rare"]
        self.play(FadeIn(Text(f"2.4 → 2.5: better for {d['better']} questions, worse for {d['worse']}. Maybe luck.", font_size=28, color=THIRD).move_to([0, -2.9, 0])), run_time=0.2)
        self.end_section()

    def limits(self):
        self.section(10)
        self.clear_stage()
        sq = lambda c, o: Square(0.7, color=c, stroke_width=2, fill_color=c, fill_opacity=o)
        self.at("eight", "8")
        self.play(FadeIn(Text("good texts for a question: about 8", font_size=28, color=GREY_A).move_to([0, 2.5, 0])), FadeIn(VGroup(*[sq(GOOD, 0.8) for _ in range(8)]).arrange(RIGHT, buff=0.12).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("show")
        self.play(FadeIn(Text("our first ten", font_size=28, color=GREY_A).move_to([0, 0.1, 0])), FadeIn(VGroup(*[sq(GOOD, 0.8) if i in (0, 3) else sq(GOOD, 0.35) if i == 7 else sq(GREY_B, 0.1) for i in range(10)]).arrange(RIGHT, buff=0.12).move_to([0, -0.8, 0])), run_time=0.3)
        self.at("them")
        self.play(FadeIn(Text("2 or 3 of them are good", font_size=30, color=THIRD).move_to([0, -2.0, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("weight")
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        self.at("add")
        self.play(highlight(hl, code, 5), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("long")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.3, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("more")
        page = lambda h, n: VGroup(Rectangle(width=1.5, height=h, color=GREY_B, stroke_width=2), *[Line([-0.55, h / 2 - 0.2 * (i + 1), 0], [0.55, h / 2 - 0.2 * (i + 1), 0], color=A_C if i % 5 == 2 else GREY_D, stroke_width=4) for i in range(n)])
        self.play(FadeIn(page(1.0, 4).move_to([-1.6, -0.3, 0])), FadeIn(page(3.2, 15).move_to([1.6, -0.5, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

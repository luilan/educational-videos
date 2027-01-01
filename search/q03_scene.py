"""Find It: Search and Recommendations, episode 3 — Long Texts Cheat.

Render from the repo root:  ./render.sh search q03
Our numbers: code/q03_length/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q03_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 3"
R = json.loads((Path(__file__).parent / "code/q03_length/results.json").read_text())
G = R["giants"]
NEW = "bm25, b = 0.75"
CODE = """k, b = 1.5, 0.75
size = 1 - b + b * length / average_length

points += weight[w] * count * (k + 1) / (count + k * size)"""


class LengthVideo(SearchScene):
    VIDEO = "q03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.giants, self.normal, self.divide, self.right, self.bm25, self.table, self.limit, self.result, self.dial, self.code, self.outro):
            f()

    def page(self, h, color=GREY_B, w=0.8, marks=()):
        n = int((h - 0.1) / 0.14)
        return VGroup(Rectangle(width=w, height=h, color=color, stroke_width=2), *[Line([-w / 2 + 0.12, h / 2 - 0.14 * (i + 1), 0], [w / 2 - 0.12, h / 2 - 0.14 * (i + 1), 0], color=THIRD if i in marks else GREY_D, stroke_width=3) for i in range(n)])

    def ten(self, giants, good, y, name):
        """The first ten results: giants, good texts, others (the averages, rounded)."""
        cols = [(BAD, 0.85)] * giants + [(GOOD, 0.85)] * good + [(GREY_B, 0.12)] * (10 - giants - good)
        sq = VGroup(*[Square(0.62, color=c, stroke_width=2, fill_color=c, fill_opacity=o) for c, o in cols]).arrange(RIGHT, buff=0.1).move_to([1.9, y, 0])
        return VGroup(Text(name, font_size=26, color=GREY_A).next_to(sq, LEFT, buff=0.4), sq)

    def scale_line(self, y=0.0):
        """Words per text, from 0 to 300; the average is marked."""
        X = lambda v: -5.2 + 10.4 * v / 300
        g = VGroup(Line([X(0), y, 0], [X(300), y, 0], color=GREY_B, stroke_width=2), *[VGroup(Line([X(v), y - 0.08, 0], [X(v), y + 0.08, 0], color=GREY_B, stroke_width=2), Text(str(v), font_size=20, color=GREY_B).move_to([X(v), y - 0.35, 0])) for v in (0, 100, 200, 300)])
        return g, X

    def mark(self, v, X, y, color, text, up=True, h=0.9):
        d = 1 if up else -1
        return VGroup(Dot([X(v), y, 0], radius=0.12, color=color), Line([X(v), y, 0], [X(v), y + d * h, 0], color=color, stroke_width=3), Text(f"{text}: {v:.0f}", font_size=26, color=color).move_to([X(v), y + d * (h + 0.3), 0]))

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        P = VGroup(*[self.page(0.95, w=0.7) for _ in range(10)]).arrange(RIGHT, buff=0.3).move_to([0, 1.2, 0])
        self.at("10", "ten")
        self.play(FadeIn(P), run_time=0.3)
        self.at("glue")
        self.play(*[p.animate.move_to([0, 3.0 - 0.62 * i, 0]).scale(0.62) for i, p in enumerate(P)], run_time=0.9)
        self.at("giant")
        big = SurroundingRectangle(P, color=BAD, buff=0.08)
        self.play(Create(big), FadeIn(Text("a giant", font_size=36, color=BAD).next_to(big, RIGHT, buff=0.5)), FadeIn(Text("10 texts in one", font_size=26, color=GREY_A).next_to(big, LEFT, buff=0.5)), run_time=0.3)
        self.end_section()

    def giants(self):
        self.section(2)
        self.clear_stage()
        self.at("add")
        self.play(FadeIn(self.title("1,400 texts  +  100 giants", 3.0, 32)), run_time=0.3)
        self.at("look")
        self.play(FadeIn(Text("the first ten results (average, rounded)", font_size=24, color=GREY_B).move_to([1.9, 2.1, 0])), FadeIn(self.ten(0, 3, 1.4, "without giants")), run_time=0.3)
        self.at("nine")
        self.play(FadeIn(self.ten(10, 0, 0.5, "with giants")), run_time=0.3)
        self.at("good")
        L = VGroup(*[VGroup(Square(0.24, stroke_width=0, fill_color=c, fill_opacity=o), Text(t, font_size=22, color=GREY_A)).arrange(RIGHT, buff=0.12) for c, o, t in ((BAD, 0.85, "giant"), (GOOD, 0.85, "good text"), (GREY_B, 0.3, "other"))]).arrange(RIGHT, buff=0.5).move_to([1.9, -0.3, 0])
        self.play(FadeIn(L), run_time=0.2)
        self.at("2", "two")
        self.play(FadeIn(Text(f"good texts:  {R['no']['good']:.1f}  →  {G['no']['good']:.1f}", font_size=40, color=THIRD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-5
    def normal(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(self.title("words in a text (library without giants)", 3.0)), run_time=0.2)
        self.ln, self.X = self.scale_line()
        self.at("average")
        self.avg = self.mark(R["average length"], self.X, 0, WHITE, "all texts", h=1.15)
        self.avg[2].become(Text("all texts: 161", font_size=26).move_to(self.avg[2]))
        self.play(FadeIn(self.ln), FadeIn(self.avg), run_time=0.3)
        self.at("first")
        self.play(FadeIn(self.mark(R["no"]["length of the first ten"], self.X, 0, BAD, "our first ten", h=0.5)), run_time=0.3)
        self.end_section()

    def divide(self):
        self.section(4)
        self.at("divide")
        self.play(FadeIn(Text("new:  points ÷ length", font_size=32, color=THIRD).move_to([-3.4, 2.1, 0])), run_time=0.3)
        self.at("short")
        self.play(FadeIn(self.mark(R["divide"]["length of the first ten"], self.X, 0, A_C, "points ÷ length", h=0.5)), run_time=0.3)
        self.at("without")
        self.low = Text(f"good texts in the first ten:  {R['no']['good']:.1f}  →  {R['divide']['good']:.1f}", font_size=32, color=A_C).move_to([0, -2.4, 0])
        self.play(FadeIn(self.low), run_time=0.3)
        self.end_section()

    def right(self):
        self.section(5)
        self.at("good")
        self.play(FadeOut(self.low), FadeIn(self.mark(R["length of a good text"], self.X, 0, GOOD, "good texts", up=False)), run_time=0.3)
        self.at("between")
        self.play(FadeIn(Text("wanted: something in between", font_size=32, color=THIRD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-8
    def bm25(self):
        self.section(6)
        self.clear_stage()
        self.at("1990s")
        self.play(FadeIn(Text("1990s", font_size=28, color=GREY_B).move_to([0, 2.0, 0])), run_time=0.2)
        self.at("bm25")
        self.play(FadeIn(Text("BM25", font_size=90, color=THIRD).move_to([0, 0.7, 0])), run_time=0.3)
        self.at("compares")
        self.play(FadeIn(Text("length of this text  ÷  average length", font_size=34).move_to([0, -1.1, 0])), run_time=0.3)
        self.end_section()

    @staticmethod
    def pts(r, t=1, k=1.5, b=0.75):
        return t * (k + 1) / (t + k * (1 - b + b * r))

    def table(self):
        self.section(7)
        self.clear_stage()
        self.at("once")
        self.play(FadeIn(self.title("the word is there once: points (before the weight)", 3.2)), run_time=0.2)
        for w, r, x, h, n in ((("average",), 1, -1.6, 0.9, "average"), (("short",), 0.5, -4.6, 0.45, "half as long"), (("four", "4"), 4, 1.5, 2.2, "4 times as long"), (("giant",), 10, 4.7, 3.8, "giant")):
            self.at(*w)
            p = self.page(h, w=0.9, marks=(1,)).move_to([x, -1.5 + h / 2, 0])
            self.play(FadeIn(p), FadeIn(Text(f"{self.pts(r):.1f}", font_size=44, color=THIRD).move_to([x, -2.05, 0])), FadeIn(Text(n, font_size=24, color=GREY_A).move_to([x, -2.75, 0])), run_time=0.25)
        self.end_section()

    def limit(self):
        self.section(8)
        self.clear_stage()
        ax = Axes(x_range=[0, 20.5, 5], y_range=[0, 3.3, 1], x_length=9, y_length=4.2, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([0, 0, 0])
        lab = VGroup(*[Text(str(v), font_size=20, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.15) for v in (5, 10, 15, 20)], *[Text(str(v), font_size=20, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in (1, 2, 3)], Text("times in a text of average length", font_size=24, color=GREY_A).next_to(ax.c2p(10, 0), DOWN, buff=0.55), Text("points", font_size=24, color=GREY_A).next_to(ax.c2p(0, 3.3), UP, buff=0.1))
        self.at("same")
        self.play(FadeIn(ax), FadeIn(lab), Create(ax.plot(lambda t: self.pts(1, t), x_range=[0, 20], color=GOOD, stroke_width=5)), run_time=0.8)
        self.at("gives")
        self.play(Create(DashedLine(ax.c2p(0, 2.5), ax.c2p(20.5, 2.5), color=THIRD)), FadeIn(Text("never more than 2.5", font_size=28, color=THIRD).next_to(ax.c2p(13, 2.5), UP, buff=0.15)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def result(self):
        self.section(9)
        self.clear_stage()
        d = R["no -> " + NEW]

        def row(name, v, y, c):
            r = Rectangle(width=1.9 * v, height=0.55, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([-1.2, y, 0], aligned_edge=LEFT)
            return VGroup(r, Text(name, font_size=26, color=GREY_A).move_to([-1.45, y, 0], aligned_edge=RIGHT), Text(f"{v:.1f}", font_size=32).next_to(r, RIGHT, buff=0.2))
        self.play(FadeIn(self.title("good texts in the first ten", 3.1)), FadeIn(row("without the length", R["no"]["good"], 2.2, GREY_B)), FadeIn(row("points ÷ length", R["divide"]["good"], 1.4, GREY_B)), run_time=0.2)
        self.at("three", "3")
        self.play(FadeIn(row("BM25", R[NEW]["good"], 0.6, GOOD)), run_time=0.3)
        self.at("44")
        self.play(FadeIn(Text(f"{d['better']} questions better,  {d['worse']} worse  (than without the length)", font_size=28, color=GREY_A).move_to([0, -0.5, 0])), run_time=0.3)
        self.at("giants")
        self.play(FadeIn(Text(f"giants in the first ten:  {G['no']['giants in the first ten']:.1f}  →  {G[NEW]['giants in the first ten']:.1f}", font_size=32, color=THIRD).move_to([0, -1.5, 0])), run_time=0.3)
        self.at("average")
        self.play(FadeIn(Text(f"length of the first ten:  {R['no']['length of the first ten']:.0f}  →  {R[NEW]['length of the first ten']:.0f} words", font_size=32, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def dial(self):
        self.section(10)
        self.clear_stage()
        pts = [(b, v) for k, b, v in R["grid"] if k == 1.5]
        ax = Axes(x_range=[0, 1.05, 0.25], y_range=[2, 3.3, 0.5], x_length=9, y_length=4.0, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([0, 0, 0])
        lab = VGroup(*[Text(t, font_size=22, color=GREY_B).next_to(ax.c2p(v, 2), DOWN, buff=0.15) for v, t in ((0, "0"), (0.5, "0.5"), (1, "1"))], *[Text(f"{v:.1f}", font_size=20, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in (2, 2.5, 3)],
                     Text("how strongly the length counts (b)", font_size=24, color=GREY_A).next_to(ax.c2p(0.5, 2), DOWN, buff=0.55), Text("good texts in the first ten", font_size=24, color=GREY_A).next_to(ax.c2p(0, 3.3), UP, buff=0.1).shift(1.3 * RIGHT))
        self.at("dial")
        self.play(FadeIn(ax), FadeIn(lab), run_time=0.3)
        P = [ax.c2p(*p) for p in pts]
        cut = next(i for i, (b, _) in enumerate(pts) if b == 0.5)
        line = lambda q, c: VGroup(VMobject(color=c, stroke_width=5).set_points_as_corners(q), *[Dot(x, radius=0.07, color=c) for x in q])
        self.at("0")
        self.play(FadeIn(line(P[:cut + 1], THIRD)), run_time=0.5)
        self.at("after")
        self.play(FadeIn(line(P[cut:], GOOD)), run_time=0.5)
        self.at("perfect")
        self.play(FadeIn(Text("the vertical axis starts at 2, not at 0", font_size=20, color=GREY_B).move_to([3.4, -1.2, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("often")
        hl.match_y(code.line_numbers[3])
        self.play(Create(hl), run_time=0.2)
        self.at("grows")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("any")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.8, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("count")
        rows = VGroup(*[VGroup(*[Square(0.5, color=GOOD if i in g else GREY_B, stroke_width=2, fill_color=GOOD if i in g else GREY_B, fill_opacity=0.8 if i in g else 0.1) for i in range(10)]).arrange(RIGHT, buff=0.1) for g in ((0, 1, 2), (7, 8, 9))]).arrange(DOWN, buff=0.35).move_to([0, 0, 0])
        self.play(FadeIn(rows), run_time=0.3)
        self.at("right")
        self.play(FadeIn(Text("both: 3 good texts. Equally good?", font_size=30, color=THIRD).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

"""Find It: Search and Recommendations, episode 4 — Is It Any Good?

Render from the repo root:  ./render.sh search q04
Our numbers: code/q04_measure/results.json.
"""
import json
import math
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q04_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 4"
R = json.loads((Path(__file__).parent / "code/q04_measure/results.json").read_text())
NO, DIV, BM = R["no length"], R["divide"], R["bm25"]
CODE = """points = 0
for place, text in enumerate(first_ten, 1):
    if text in good:
        points += 1 / log2(place + 1)

score = points / best_possible_points"""
OR = ORANGE


class MeasureVideo(SearchScene):
    VIDEO = "q04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.order, self.best, self.ceiling, self.first, self.winner, self.clear, self.one, self.twenty, self.advice, self.code, self.outro):
            f()

    def ten(self, good, y, name=None, size=0.72, x=0.6, n=10, color=GOOD):
        sq = VGroup(*[Square(size, color=color if i in good else GREY_B, stroke_width=2, fill_color=color if i in good else GREY_B, fill_opacity=0.85 if i in good else 0.1) for i in range(n)]).arrange(RIGHT, buff=0.1).move_to([x, y, 0])
        return VGroup(sq, *([Text(name, font_size=26, color=GREY_A).next_to(sq, LEFT, buff=0.35)] if name else []))

    def row(self, name, v, show, y, c, top=1.0, w=6.0, x0=-1.6):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.5, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=26, color=GREY_A).move_to([x0 - 0.25, y, 0], aligned_edge=RIGHT), Text(show, font_size=28).next_to(r, RIGHT, buff=0.2))

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("one", "1")
        self.a, self.b = self.ten((0, 1, 2), 1.7, "search A"), self.ten((7, 8, 9), 0.5, "search B")
        self.play(FadeIn(self.a), FadeIn(self.b), run_time=0.3)
        self.at("draw")
        self.t = Text("3 : 3, a draw?", font_size=40, color=THIRD).move_to([0.6, -1.2, 0])
        self.play(FadeIn(self.t), run_time=0.3)
        self.end_section()

    def order(self):
        self.section(2)
        self.at("points")
        self.play(FadeOut(self.t), FadeIn(Text("points for a good text on this place", font_size=24, color=GREY_B).move_to([0.6, 3.2, 0])), run_time=0.3)
        P = VGroup(*[Text(f"{1 / math.log2(i + 2):.1f}", font_size=24, color=THIRD).move_to([s.get_x(), 2.55, 0]) for i, s in enumerate(self.a[0])])
        self.at("1")
        self.play(FadeIn(P[0]), run_time=0.2)
        self.at("2")
        self.play(FadeIn(P[1]), run_time=0.2)
        self.play(LaggedStart(*[FadeIn(p) for p in P[2:9]], lag_ratio=0.3), run_time=0.9)
        self.at("10", "ten")
        self.play(FadeIn(P[9]), run_time=0.2)
        self.end_section()

    def best(self):
        self.section(3)
        self.at("best")
        self.play(FadeIn(self.ten(range(8), -1.0, "best possible")), run_time=0.3)
        T = R["two lists"]
        self.at("54")
        self.play(FadeIn(Text(f"A:  {T['top']:.2f}", font_size=40, color=GOOD).move_to([-1.9, -2.5, 0])), run_time=0.3)
        self.at("23")
        self.play(FadeIn(Text(f"B:  {T['bottom']:.2f}", font_size=40, color=BAD).move_to([3.1, -2.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def ceiling(self):
        self.section(4)
        self.clear_stage()
        g = sorted(R["good texts"], reverse=True)
        self.at("questions")
        w = 11.0 / len(g)
        B = VGroup(*[Rectangle(width=w * 0.8, height=0.11 * v, stroke_width=0, fill_color=GOOD if v >= 10 else A_C, fill_opacity=0.9).move_to([-5.5 + w * (i + 0.5), -1.6 + 0.055 * v, 0]) for i, v in enumerate(g)])
        line = DashedLine([-5.6, -1.6 + 1.1, 0], [5.6, -1.6 + 1.1, 0], color=THIRD)
        self.play(FadeIn(B), FadeIn(self.title("good texts for each of the 113 questions", 3.1)), run_time=0.3)
        self.at("arent")
        self.play(Create(line), FadeIn(Text("10", font_size=24, color=THIRD).next_to(line, RIGHT, buff=0.1)), FadeIn(Text(f"{R['fewer than ten good texts']} questions have fewer than ten", font_size=28, color=A_C).move_to([1.6, 1.0, 0])), run_time=0.3)
        self.at("7")
        self.play(FadeIn(Text(f"a perfect search:  {10 * R['best possible ten']:.1f} of the first ten", font_size=30, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.at("3")
        self.play(FadeIn(Text(f"ours:  {10 * BM['ten']['mean']:.1f}", font_size=30).move_to([0, -2.95, 0])), run_time=0.3)
        self.end_section()

    def first(self):
        self.section(5)
        self.clear_stage()
        self.at("only")
        t = self.ten((0,), 1.9, x=0)
        for s in t[0][1:]:
            s.set_opacity(0.15)
        self.play(FadeIn(t), FadeIn(Text("only the first place counts", font_size=28, color=GREY_A).move_to([0, 3.0, 0])), run_time=0.3)
        self.at("78")
        n = round(BM["first"]["mean"] * 113)
        D = VGroup(*[Dot(radius=0.1, color=GOOD if i < n else GREY_D) for i in range(113)]).arrange_in_grid(cols=23, buff=0.16).move_to([0, -0.3, 0])
        self.play(FadeIn(D), FadeIn(Text(f"BM25: the first text is good for {n} of 113 questions", font_size=30, color=THIRD).move_to([0, -2.3, 0])), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def winner(self):
        self.section(6)
        self.clear_stage()
        self.at("searches")
        L = VGroup(*[VGroup(Square(0.26, stroke_width=0, fill_color=c, fill_opacity=0.9), Text(t, font_size=26, color=GREY_A)).arrange(RIGHT, buff=0.15) for c, t in ((A_C, "length ignored"), (OR, "points ÷ length"))]).arrange(RIGHT, buff=1.0).move_to([0, 3.1, 0])
        self.play(FadeIn(L), run_time=0.3)
        self.at("good")
        a, b = 10 * NO["ten"]["mean"], 10 * DIV["ten"]["mean"]
        self.play(FadeIn(Text("good texts in the first ten", font_size=28).move_to([0, 2.2, 0])), FadeIn(self.row("", a, f"{a:.1f}", 1.5, A_C, 4, x0=-3)), FadeIn(self.row("", b, f"{b:.1f}", 0.9, OR, 4, x0=-3)), run_time=0.3)
        self.at("blue")
        self.play(FadeIn(Text("✓", font_size=40, color=GOOD).move_to([-3.5, 1.5, 0])), run_time=0.2)
        self.at("place")
        a, b = round(113 * NO["first"]["mean"]), round(113 * DIV["first"]["mean"])
        self.play(FadeIn(Text("questions with a good text on the first place", font_size=28).move_to([0, -0.2, 0])), FadeIn(self.row("", a, f"{a} of 113", -0.9, A_C, 113, x0=-3)), FadeIn(self.row("", b, f"{b} of 113", -1.5, OR, 113, x0=-3)), run_time=0.3)
        self.at("orange")
        self.play(FadeIn(Text("✓", font_size=40, color=GOOD).move_to([-3.5, -1.5, 0])), run_time=0.2)
        self.at("different")
        self.play(FadeIn(Text("different measure, different winner", font_size=32, color=THIRD).move_to([0, -2.7, 0])), run_time=0.3)
        self.end_section()

    def clear(self):
        self.section(7)
        self.clear_stage()
        names = [("ten", "share of good ones in the first ten"), ("found", "share of all good texts found"), ("first", "first text is good"), ("reach", "how soon the first good one"), ("order", "points for the place")]
        self.at("bm25")
        self.play(FadeIn(VGroup(*[Text(t, font_size=26, color=c).move_to([x, 2.9, 0]) for t, c, x in (("ignored", A_C, 1.4), ("÷ length", OR, 3.3), ("BM25", GOOD, 5.2))])), run_time=0.3)
        self.at("five", "5")
        rows = VGroup()
        for i, (k, t) in enumerate(names):
            y = 2.1 - 0.75 * i
            rows.add(VGroup(Text(t, font_size=26, color=GREY_A).move_to([-5.9, y, 0], aligned_edge=LEFT), *[Text(f"{e[k]['mean']:.2f}", font_size=28, color=GOOD if e is BM else WHITE).move_to([x, y, 0]) for e, x in ((NO, 1.4), (DIV, 3.3), (BM, 5.2))]))
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), run_time=0.9)
        self.at("clear")
        self.play(FadeIn(Text("BM25 wins every time", font_size=34, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-9
    def split(self, n, y):
        """One bar: BM25 looks better, a draw, or the other one looks better."""
        _, a, b, c = next(r for r in self.F if r[0] == n)
        g, x = VGroup(Text(f"{n} question" + ("s" if n > 1 else ""), font_size=26, color=GREY_A).move_to([-3.4, y, 0], aligned_edge=RIGHT)), -3.1
        for v, col in ((a, GOOD), (b, GREY_B), (c, BAD)):
            r = Rectangle(width=max(8.2 * v, 0.01), height=0.6, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x, y, 0], aligned_edge=LEFT)
            g.add(r)
            if v > 0.05:
                g.add(Text(f"{100 * v:.0f}%", font_size=24, color=BLACK).move_to(r))
            x += 8.2 * v
        return g

    def one(self):
        self.section(8)
        self.clear_stage()
        self.F = R["fewer questions"]["no length -> bm25"]
        self.play(FadeIn(self.title("BM25 against “length ignored”: what you would see", 3.2)), run_time=0.2)
        L = VGroup(*[VGroup(Square(0.24, stroke_width=0, fill_color=c, fill_opacity=0.9), Text(t, font_size=22, color=GREY_A)).arrange(RIGHT, buff=0.12) for c, t in ((GOOD, "BM25 looks better"), (GREY_B, "a draw"), (BAD, "the other looks better"))]).arrange(RIGHT, buff=0.6).move_to([0, 2.5, 0])
        self.at("try")
        self.play(FadeIn(L), FadeIn(self.split(1, 1.5)), run_time=0.3)
        self.at("five", "5")
        self.play(FadeIn(self.split(5, 0.6)), run_time=0.3)
        self.at("wrong", "draw")
        self.play(FadeIn(Text("good texts in the first ten, groups of questions drawn 20,000 times", font_size=20, color=GREY_B).move_to([0, -3.4, 0])), run_time=0.2)
        self.end_section()

    def twenty(self):
        self.section(9)
        self.at("20")
        self.play(FadeIn(self.split(20, -0.3)), run_time=0.3)
        self.at("small")
        self.play(FadeIn(Text("a small difference needs many more questions", font_size=30, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def advice(self):
        self.section(10)
        self.clear_stage()
        for i, (w, t) in enumerate((("need", "1.  One good answer, or all of them?"), ("measure", "2.  Choose the measure."), ("compare", "3.  Compare."))):
            self.at(w)
            self.play(FadeIn(Text(t, font_size=34).move_to([-5.4, 1.8 - 1.0 * i, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("afterwards")
        self.play(FadeIn(Text("never 3 before 2", font_size=34, color=THIRD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("good")
        hl.match_y(code.line_numbers[2])
        self.play(Create(hl), run_time=0.2)
        self.at("divided")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("one")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.9, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("whale")
        self.play(FadeIn(VGroup(self.note("whale", A_C, size=36), Text("≠", font_size=44, color=BAD), self.note("whales", B_C, size=36)).arrange(RIGHT, buff=0.6).move_to([0, 0, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

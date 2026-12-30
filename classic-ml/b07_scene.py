"""Classic Machine Learning, episode 7 — Ask Your Neighbours.

Render from the repo root:  ./render.sh classic-ml b07
Our numbers: code/b07_neighbours/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b07_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 7"
R = json.loads((Path(__file__).parent / "code/b07_neighbours/results.json").read_text())
T, U, C = R["test"], R["useless columns"], R["trial curve"]["scaled"]
SHARE = R["share of the squared distance"]
SULFUR = SHARE["total sulfur dioxide"] + SHARE["free sulfur dioxide"]
CODE = """X = (X - X.mean(0)) / X.std(0)          # scale
d = sqrt(((X - new) ** 2).sum(1))       # distances
near = argsort(d)[:15]
guess = grades[near].mean()"""


class NeighboursVideo(ClassicScene):
    VIDEO = "b07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.idea, self.similar, self.scale_columns, self.result, self.how_many, self.useless, self.line, self.code, self.outro):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def bar(self, name, value, y, color, top=0.8, text=None):
        m = self.score(name, value, y, color, top=top)
        m[3].become(Text(text or f"{value:.2f}", font_size=28).move_to(m[3], aligned_edge=LEFT))
        return m

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        G = R["grades"]
        big = max(G.values())
        cols = VGroup()
        for i, (g, n) in enumerate(G.items()):
            h = max(3.4 * n / big, 0.02)
            x = -4.5 + 1.5 * i
            cols.add(VGroup(Rectangle(width=1.0, height=h, stroke_width=0, fill_color=TRUTH, fill_opacity=0.9).move_to([x, -1.6 + h / 2, 0]), Text(g, font_size=28).move_to([x, -1.95, 0]),
                            Text(f"{n:,}", font_size=20, color=GREY_B).move_to([x, -1.4 + h, 0])))
        self.play(FadeIn(Text("Data: Wine Quality (Cortez, Cerdeira, Almeida, Matos, Reis), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.2)
        self.at("grade")
        self.play(FadeIn(cols), FadeIn(self.title(f"{R['wines']:,} wines and their grades")), run_time=0.4)
        self.at("chemistry")
        self.play(FadeIn(Text("11 measurements: alcohol, acidity, sugar, sulfur …", font_size=28, color=GUESS).move_to([0, -2.75, 0])), run_time=0.3)
        self.end_section()

    def idea(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        M = R["map"]
        at = lambda p: np.array([2.0 * p[0] - 2.2, 1.1 * p[1] - 0.7, 0])
        dots = VGroup(*[Dot(at(p), radius=0.06, color=GREY_B) for p in M["known"] if -2.3 < p[0] < 2.3 and abs(p[1]) < 2.6])
        self.at("keeps")
        self.play(FadeIn(dots), FadeIn(Text("two of the 11 measurements: alcohol (across) and acidity (up)", font_size=20, color=GREY_B).move_to([0, -3.5, 0])), run_time=0.4)
        self.at("new")
        w = Star(color=GUESS, fill_color=GUESS, fill_opacity=1).scale(0.2).move_to(at(M["wine"]))
        self.play(FadeIn(w), run_time=0.3)
        self.at("similar")
        near = VGroup(*[Dot(at(p), radius=0.11, color=TRUTH) for p in M["neighbours"]])
        self.play(FadeIn(near), *[Create(Line(w.get_center(), d.get_center(), color=TRUTH, stroke_width=2)) for d in near], run_time=0.5)
        self.at("six", "6")
        g = [n["grade"] for n in R["example"]["neighbours"]]
        self.play(FadeIn(Text("grades: " + "  ".join(map(str, g)), font_size=30, color=TRUTH).move_to([4.6, 1.6, 0])), run_time=0.3)
        self.at("average")
        self.play(FadeIn(Text(f"average: {np.mean(g):.1f}", font_size=34, color=GUESS).move_to([4.6, 0.7, 0])), run_time=0.3)
        self.at("tasters")
        self.play(FadeIn(Text(f"tasters: {R['example']['wine']['grade']}", font_size=34, color=GOOD).move_to([4.6, -0.2, 0])), run_time=0.3)
        self.at("called")
        self.play(FadeIn(self.title("k nearest neighbours, here k = 5", 3.4).set_color(GUESS)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-4
    def similar(self):
        self.section(3)
        self.clear_stage(run_time=0.3)
        self.at("distance")
        self.play(FadeIn(Text("distance² = difference² + difference² + …", font_size=36, color=GUESS).move_to([0, 2.3, 0])), run_time=0.3)
        self.at("alcohol")
        self.play(FadeIn(self.bar("alcohol: 2 percent more", 2, 0.7, GOOD, 40, "2")), run_time=0.3)
        self.at("sulfur")
        self.play(FadeIn(self.bar("sulfur: 40 milligrams more", 40, -0.1, BAD, 40, "40")), run_time=0.3)
        self.end_section()

    def scale_columns(self):
        self.section(4)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("share of the squared distance")), run_time=0.2)
        rest = 1 - SULFUR - SHARE["alcohol"]
        rows = [("2 sulfur columns", SULFUR, f"{100 * SULFUR:.0f}%", BAD), ("alcohol", SHARE["alcohol"], f"{100 * SHARE['alcohol']:.2f}%", GUESS), ("the 8 others", rest, f"{100 * rest:.1f}%", GREY_B)]
        B = [self.bar(n, v, 2.1 - 0.7 * i, c, 1, t) for i, (n, v, t, c) in enumerate(rows)]
        self.at("sulfur")
        self.play(FadeIn(B[0]), run_time=0.3)
        self.at("alcohol")
        self.play(FadeIn(B[1]), FadeIn(B[2]), run_time=0.3)
        self.at("scale")
        self.play(FadeIn(self.title("after scaling", -0.4)), run_time=0.2)
        self.play(*[FadeIn(self.bar(n, k / 11, -1.2 - 0.7 * i, c, 1, f"{k} of 11")) for i, (n, k, c) in enumerate((("2 sulfur columns", 2, BAD), ("alcohol", 1, GUESS), ("the 8 others", 8, GREY_B)))], run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def result(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title(f"wrong by how many grades?  ({R['parts'][2]:,} new wines)")), run_time=0.2)
        self.at("average")
        self.play(FadeIn(self.bar("always the average", T["average"], 2.0, GREY_B)), run_time=0.3)
        self.at("without")
        self.play(FadeIn(self.bar("neighbours, not scaled", T["raw"], 1.2, BAD)), run_time=0.3)
        self.at("with")
        self.play(FadeIn(self.bar("neighbours, scaled", T["scaled"], 0.4, GOOD)), run_time=0.3)
        self.at("same")
        self.play(FadeIn(Text("only the units changed", font_size=32, color=GUESS).move_to([0, -0.9, 0])), run_time=0.3)
        self.end_section()

    def how_many(self):
        self.section(6)
        self.clear_stage(run_time=0.3)
        ks = [int(k) for k in C]
        ax = Axes(x_range=[0, 3, 1], y_range=[0.54, 0.64, 0.02], x_length=9.5, y_length=4.0, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0.4, 0, 0])
        lab = VGroup(*[Text(f"{k:,}", font_size=20, color=GREY_B).next_to(ax.c2p(np.log10(k), 0.54), DOWN, buff=0.15) for k in (1, 3, 15, 100, 1000)],
                     *[Text(f"{v:.2f}", font_size=20, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in (0.56, 0.60, 0.64)])
        pts = [ax.c2p(np.log10(k), C[str(k)]) for k in ks]
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(self.title("error on the extra wines, by the number of neighbours")), FadeIn(Text("(the scale starts at 0.54)", font_size=18, color=GREY_B).move_to([0, 2.7, 0])), run_time=0.3)
        self.at("one", "1")
        self.play(FadeIn(Dot(pts[0], radius=0.11, color=BAD)), FadeIn(Text(f"k = 1   (on the test wines: {T['scaled, 1']:.2f})", font_size=24, color=BAD).next_to(pts[0], UR, buff=0.2)), run_time=0.3)
        self.at("thousand", "1000", "1")
        self.play(FadeIn(Dot(pts[-1], radius=0.11, color=BAD)), run_time=0.2)
        self.at("try")
        self.play(Create(VMobject(color=GUESS, stroke_width=5).set_points_as_corners(pts)), run_time=0.6)
        self.at("choose")
        p = pts[ks.index(R["k"]["scaled"])]
        self.play(FadeIn(Dot(p, radius=0.13, color=GOOD)), FadeIn(Text(f"k = {R['k']['scaled']}", font_size=30, color=GOOD).next_to(p, DOWN, buff=0.15)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def useless(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        near = lambda m: U[m]["nearest / typical distance"]
        self.at("100", "hundred")
        self.play(FadeIn(self.title("distance to the nearest wine (a typical wine = 100%)")), FadeIn(self.bar("11 real columns", near("0"), 2.2, GOOD, 1, f"{100 * near('0'):.0f}%")), run_time=0.3)
        self.at("nearest")
        self.play(FadeIn(self.bar("+ 100 random columns", near("100"), 1.5, BAD, 1, f"{100 * near('100'):.0f}%")), run_time=0.3)
        self.at("error")
        self.play(FadeIn(self.title("neighbours: wrong by how many grades?", 0.4)), FadeIn(self.bar("11 real columns", U["0"]["error"], -0.4, GOOD)), run_time=0.3)
        self.play(FadeIn(self.bar("+ 100 random columns", U["100"]["error"], -1.1, BAD)), run_time=0.3)
        self.end_section()

    def line(self):
        self.section(8)
        self.at("wrong")
        self.play(FadeIn(self.bar("straight line, 11", U["0"]["line"], -2.1, TRUTH)), run_time=0.3)
        self.at("random")
        self.play(FadeIn(self.bar("line, + 100 random", U["100"]["line"], -2.8, TRUTH)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def code(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("measure", 1), ("nearest", 2), ("average", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        self.at("method")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("plays")
        self.play(FadeIn(Text("Is it after 7 o'clock? Is it a workday?", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

"""Find It: Search and Recommendations, episode 10 — Almost the Nearest

Render from the repo root:  ./render.sh search q10
Our numbers: code/q10_nearest/results.json. The map with dots is a small example with two numbers per dot, calculated here.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q10_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 10"
R = json.loads((Path(__file__).parent / "code/q10_nearest/results.json").read_text())
N, Z = R["novels"], R["random"]
COL = (BLUE_C, GREEN_C, ORANGE, PURPLE_B, TEAL_C, PINK)
CODE = """best = nearest(centres, question, 20)
pieces = [p for g in best for p in group[g]]
pieces.sort(key=lambda p: -similarity(p, question))
return pieces[:10]"""


def small_map():
    """300 dots, 6 groups by k-means, and a question whose nearest dot is across the border"""
    rng = np.random.default_rng(5)
    P = np.column_stack([rng.uniform(-5.6, 5.6, 300), rng.uniform(-2.9, 2.3, 300)])
    C = P[:6].copy()
    for _ in range(30):
        g = np.linalg.norm(P[:, None] - C, axis=2).argmin(1)
        C = np.array([P[g == j].mean(0) for j in range(6)])
    while True:
        q = np.array([rng.uniform(-3.5, 3.5), rng.uniform(-1.6, 1.2)])
        d, c = np.linalg.norm(P - q, axis=1), np.linalg.norm(C - q, axis=1)
        i, j = d.argmin(), c.argmin()
        if g[i] != j and 0.18 < d[i] < 0.3 and d[g == j].min() > 1.6 * d[i]:
            return P, C, g, q, i, j, np.flatnonzero(g == j)[d[g == j].argmin()]


class NearestVideo(SearchScene):
    VIDEO = "q10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.groups, self.search, self.one, self.border, self.more, self.dial, self.matter, self.randoms, self.advice, self.code, self.outro):
            f()

    def row(self, name, v, show, y, c, top, w=5.6, x0=-1.4, h=0.6):
        r = Rectangle(width=max(w * v / top, 0.02), height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show, font_size=30).next_to(r, RIGHT, buff=0.2))

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.P, self.C, self.g, self.q, self.i, self.j, self.k = small_map()
        self.D = VGroup(*[Dot([x, y, 0], radius=0.055, color=GREY_B) for x, y in self.P])
        self.at("pieces")
        self.play(FadeIn(self.D), run_time=0.4)
        self.at("257")
        t = Text(f"{N['pieces']:,} vectors", font_size=34).move_to([0, 3.1, 0])
        self.play(FadeIn(t), run_time=0.3)
        self.at("question")
        self.Q = Star(5, outer_radius=0.2, color=THIRD, fill_color=THIRD, fill_opacity=1).move_to([*self.q, 0])
        self.play(FadeIn(self.Q), run_time=0.2)
        self.at("all")
        L = VGroup(*[Line(self.Q.get_center(), d.get_center(), color=THIRD, stroke_width=1, stroke_opacity=0.35) for d in self.D])
        self.play(FadeIn(L), run_time=0.5)
        self.at("shortcut")
        self.play(FadeOut(L), run_time=0.3)
        self.t = t
        self.end_section()

    def groups(self):
        self.section(2)
        self.at("rooms")
        self.play(FadeOut(self.t), FadeOut(self.Q), run_time=0.3)
        self.at("500")
        self.t = Text("500 groups (here: 6)", font_size=34).move_to([0, 3.1, 0])
        self.play(*[d.animate.set_color(COL[g]) for d, g in zip(self.D, self.g)], FadeIn(self.t), run_time=0.5)
        self.at("each")
        self.X = VGroup(*[Cross(scale_factor=0.16, stroke_color=WHITE, stroke_width=5).move_to([*c, 0]) for c in self.C])
        self.play(FadeIn(self.X), run_time=0.3)
        self.end_section()

    def search(self):
        self.section(3)
        self.at("question")
        self.play(FadeIn(self.Q), run_time=0.2)
        self.at("500")
        L = VGroup(*[Line(self.Q.get_center(), x.get_center(), color=THIRD, stroke_width=2) for x in self.X])
        self.play(FadeIn(L), run_time=0.3)
        self.at("room")
        self.play(FadeOut(L), *[d.animate.set_opacity(0.15) for d, g in zip(self.D, self.g) if g != self.j], *[x.animate.set_opacity(0.15) for n, x in enumerate(self.X) if n != self.j], run_time=0.5)
        self.at("pieces")
        self.r1 = Circle(0.16, color=WHITE, stroke_width=3).move_to(self.D[self.k])
        self.play(FadeIn(self.r1), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def one(self):
        self.section(4)
        v = N["open"]["1"]
        self.at("half")
        self.play(FadeOut(self.t), FadeIn(Text(f"looked at: {100 * v['looked at']:.1f}%", font_size=34, color=GOOD).move_to([-3.2, 3.1, 0])), run_time=0.3)
        self.at("28")
        self.play(FadeIn(Text(f"found: {100 * v['found']:.0f}%", font_size=34, color=BAD).move_to([3.2, 3.1, 0])), run_time=0.3)
        self.end_section()

    def border(self):
        self.section(5)
        self.at("border")
        n = self.g[self.i]
        self.play(*[d.animate.set_opacity(1) for d, g in zip(self.D, self.g) if g == n], run_time=0.3)
        zoom = VGroup(self.D, self.X, self.Q, self.r1)
        self.play(zoom.animate.scale(2.6, about_point=self.Q.get_center()).shift(-self.Q.get_center() + 0.3 * DOWN), *[FadeOut(m) for m in self.mobjects if m not in (self.D, self.X, self.Q, self.r1)], run_time=0.8)
        self.at("neighbor", "neighbour")
        a = self.D[self.i].get_center()
        self.play(FadeIn(Circle(0.3, color=GOOD, stroke_width=5).move_to(a)), run_time=0.3)
        self.at("seven", "7")
        s = 100 * (1 - N["the nearest piece is in the nearest group"])
        t = Text(f"{s:.0f}% of the questions: the nearest piece is in another group", font_size=30, color=THIRD).move_to([0, 3.3, 0])
        self.play(FadeIn(BackgroundRectangle(t, buff=0.2, fill_opacity=0.9)), FadeIn(t), run_time=0.3)
        self.end_section()

    def chart(self):
        """Found against looked at, one bar for each number of open rooms"""
        self.play(FadeIn(self.title("of the true ten nearest, found:", 3.1, 30)), run_time=0.2)
        return {k: self.row(f"{k} room" + ("s" if k != "1" else ""), v["found"], f"{100 * v['found']:.0f}%", 2.2 - 0.85 * i, BAD if k == "1" else A_C, 1) for i, (k, v) in enumerate((k, N["open"][k]) for k in ("1", "10", "20", "50"))}

    def more(self):
        self.section(6)
        self.clear_stage()
        B = self.chart()
        self.play(FadeIn(B["1"]), run_time=0.2)
        for cue, k in (("77", "10"), ("88", "20"), ("96", "50")):
            self.at(cue)
            self.play(FadeIn(B[k]), run_time=0.3)
        self.at("look")
        self.play(FadeIn(Text(f"looked at:  0.5%,  {100 * N['open']['10']['looked at']:.0f}%,  {100 * N['open']['20']['looked at']:.0f}%,  {100 * N['open']['50']['looked at']:.0f}% of all pieces", font_size=32, color=THIRD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-9
    def dial(self):
        self.section(7)
        self.clear_stage()
        c = np.array([0, -0.4, 0])
        arc = Arc(radius=2.3, start_angle=PI, angle=-PI, arc_center=c, color=GREY_B, stroke_width=6)
        needle = Line(c, c + 2.0 * UP, color=THIRD, stroke_width=8)
        self.at("dial")
        self.play(FadeIn(arc), FadeIn(needle), FadeIn(Dot(c, radius=0.14, color=THIRD)), run_time=0.3)
        self.at("one")
        self.play(Rotate(needle, 65 * DEGREES, about_point=c), FadeIn(Text("fast,\nmisses more", font_size=28, color=BAD, line_spacing=0.8).move_to([-4.4, 1.2, 0])), run_time=0.5)
        self.at("other")
        self.play(Rotate(needle, -130 * DEGREES, about_point=c), FadeIn(Text("slow,\nnearly perfect", font_size=28, color=GOOD, line_spacing=0.8).move_to([4.5, 1.2, 0])), run_time=0.6)
        self.at("20")
        a, b = N["seconds for all"], N["open"]["20"]["seconds"]
        self.play(Rotate(needle, 90 * DEGREES, about_point=c), run_time=0.4)
        self.at("16")
        self.play(FadeIn(Text(f"all: {1000 * a:.1f} ms     20 rooms: {1000 * b:.1f} ms     {a / b:.0f} times as fast", font_size=30, color=THIRD).move_to([0, -2.0, 0])), run_time=0.3)
        self.end_section()

    def matter(self):
        self.section(8)
        self.clear_stage()
        v = N["open"]["20"]
        self.at("similarity")
        self.play(FadeIn(self.title("similarity to the question (1 = the same direction)", 2.6, 28)), FadeIn(self.row("true ten", v["similarity true"], f"{v['similarity true']:.3f}", 1.0, GOOD, 1)), run_time=0.3)
        self.at("20")
        self.play(FadeIn(self.row("with 20 rooms", v["similarity found"], f"{v['similarity found']:.3f}", -0.1, A_C, 1)), run_time=0.3)
        self.at("also")
        self.play(FadeIn(Text("missed some, but got nearly as good ones", font_size=32, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def randoms(self):
        self.section(9)
        self.clear_stage()
        self.at("random")
        self.play(FadeIn(self.title("20 rooms: of the true ten nearest, found", 2.6, 28)), FadeIn(self.row("our novels", N["open"]["20"]["found"], f"{100 * N['open']['20']['found']:.0f}%", 1.0, A_C, 1)), run_time=0.3)
        self.at("28")
        self.play(FadeIn(self.row("random vectors", Z["open"]["20"]["found"], f"{100 * Z['open']['20']['found']:.0f}%", -0.1, BAD, 1)), run_time=0.3)
        self.at("real")
        self.play(FadeIn(Text("no real groups, no good shortcut", font_size=34, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def advice(self):
        self.section(10)
        self.clear_stage()
        for cue, t, y, c in (("questions", "1.  Take a few hundred questions.", 2.0, WHITE), ("everything", "2.  Compare them with everything, once.", 0.9, WHITE), ("miss", "3.  Count what the shortcut misses.", -0.2, WHITE), ("dial", "4.  Set the dial.", -1.3, THIRD)):
            self.at(cue)
            self.play(FadeIn(Text(t, font_size=34, color=c).move_to([-5.0, y, 0], aligned_edge=LEFT)), run_time=0.25)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("nearest")
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        self.at("collect")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("sort")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("better")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.9, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("words")
        a, b = self.note("words", A_C, size=36).move_to([-2.2, 0, 0]), self.note("meaning", ORANGE, size=36).move_to([2.2, 0, 0])
        self.play(FadeIn(a), run_time=0.2)
        self.at("meaning")
        self.play(FadeIn(b), FadeIn(Text("+", font_size=48, color=THIRD).move_to([(a.get_right()[0] + b.get_left()[0]) / 2, 0, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

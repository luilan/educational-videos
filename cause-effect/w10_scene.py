"""Why? Cause and Effect, episode 10 — Don't Control for Everything.

Render from the repo root:  ./render.sh cause-effect w10
Our numbers: code/w10_dont_control/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w10_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 10"
R = json.loads((Path(__file__).parent / "code/w10_dont_control/results.json").read_text())
S, C = R["400 on screen"], R["course"]
T, W, IN = np.array(S["talent"]), np.array(S["work"]), np.array(S["in"])
MINUS = "\u2212"
CAUSE, RESULT, COL = BLUE_C, GREEN_C, PURPLE_B
POS = {"drive": [-3.6, 2.2], "course": [-5.7, 0.3], "words": [-3.6, 0.3], "test": [-1.5, 0.3], "club": [-3.6, -1.9]}
TINT = {"drive": THIRD, "course": CAUSE, "words": GREY_A, "test": RESULT, "club": COL}


def num(v, d=0):
    s = f"{abs(v):.{d}f}"
    return (MINUS if v < 0 and float(s) else "") + s


class DontControlVideo(CauseScene):
    VIDEO = "w10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.town, self.exam, self.why, self.dice, self.course, self.columns, self.results, self.everything, self.coin, self.rule, self.outro):
            f()

    # ---------------------------------------------------------------- 1-4: the school
    def hook(self):
        self.section(1)
        self.play(FadeIn(Text("in our toy school", font_size=28, color=GREY_A).move_to([0, 2.9, 0])), run_time=0.3)
        self.at("talented")
        self.play(FadeIn(self.note("more talent", CAUSE, size=32).move_to([-3, 1.5, 0])), run_time=0.3)
        self.at("less")
        self.play(FadeIn(self.note("less hard work", RESULT, size=32).move_to([3, 1.5, 0])), GrowArrow(self.arrow([-1.55, 1.5, 0], [0.95, 1.5, 0])), run_time=0.3)
        self.at("lazy")
        self.play(FadeIn(Text("does talent make people lazy?", font_size=34, color=THIRD).move_to([0, 0, 0])), run_time=0.3)
        self.at("no")
        self.play(FadeIn(Text("No.", font_size=44, color=BAD).move_to([0, -1, 0])), run_time=0.3)
        self.at("itself")
        self.play(FadeIn(Text("the school made this pattern", font_size=34, color=GOOD).move_to([0, -2.1, 0])), run_time=0.3)
        self.end_section()

    P = staticmethod(lambda t, w: np.array([-2.6 + 1.05 * t, 0.1 + 0.95 * w, 0]))

    def town(self):
        self.section(2)
        self.clear_stage()
        ax = VGroup(Arrow([-6.1, -3.0, 0], [1.0, -3.0, 0], buff=0, stroke_width=3, color=GREY_B, max_tip_length_to_length_ratio=0.03), Arrow([-6.1, -3.0, 0], [-6.1, 3.2, 0], buff=0, stroke_width=3, color=GREY_B, max_tip_length_to_length_ratio=0.03))
        self.dots = VGroup(*[Dot(self.P(a, b), radius=0.05, color=GREY_B) for a, b in zip(T, W)])
        self.at("children")
        self.play(FadeIn(ax), LaggedStart(*[FadeIn(d) for d in self.dots], lag_ratio=0.002), run_time=0.7)
        self.side = Text("400 children in the town", font_size=28, color=GREY_A).move_to([4.1, 2.7, 0])
        self.play(FadeIn(self.side), run_time=0.2)
        self.at("talent")
        self.play(FadeIn(Text("more talent", font_size=24, color=CAUSE).move_to([-2.5, -3.35, 0])), run_time=0.3)
        self.at("work")
        self.play(FadeIn(Text("more hard work", font_size=24, color=RESULT).rotate(PI / 2).move_to([-6.45, 0, 0])), run_time=0.3)
        self.at("correlation")
        self.r0 = Text(f"correlation: {num(S['r town'], 2)}", font_size=28).move_to([4.1, 2.0, 0])
        self.play(FadeIn(self.r0), run_time=0.3)
        self.end_section()

    def exam(self):
        self.section(3)
        lim = min((T + W)[IN])
        self.at("count")
        cut = DashedLine(self.P(lim - 2.75, 2.75), self.P(lim + 2.9, -2.9), color=THIRD, stroke_width=4)
        self.play(Create(cut), FadeIn(Text("exam: talent + work", font_size=28, color=THIRD).move_to([4.1, 0.9, 0])), run_time=0.4)
        self.at("best")
        self.play(*[d.animate.set_color(GOOD) for d, i in zip(self.dots, IN) if i], run_time=0.4)
        self.at("only")
        self.play(*[d.animate.set_opacity(0.12) for d, i in zip(self.dots, IN) if not i], FadeIn(Text("80 children in the school", font_size=28, color=GOOD).move_to([4.1, -0.1, 0])), run_time=0.4)
        b, a = np.polyfit(T[IN], W[IN], 1)
        x0, x1 = T[IN].min(), T[IN].max()
        self.at("line")
        self.play(Create(Line(self.P(x0, a + b * x0), self.P(x1, a + b * x1), color=BAD, stroke_width=6)), run_time=0.4)
        self.at("minus")
        self.play(FadeIn(Text(f"correlation: {num(S['r school'], 2)}", font_size=32, color=BAD).move_to([4.1, -0.9, 0])), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(4)
        i = [k for k in np.where(IN)[0]]
        lo = min(i, key=lambda k: T[k])
        ring = lambda k: Circle(radius=0.17, color=THIRD, stroke_width=4).move_to(self.P(T[k], W[k]))
        self.at("who")
        self.play(Create(ring(lo)), run_time=0.3)
        self.at("little")
        e = Ellipse(width=3.6, height=2.9, color=BAD, stroke_width=3).move_to(self.P(-1.25, -1.15))
        self.at("both")
        self.play(Create(e), FadeIn(Text("not here", font_size=28, color=BAD).move_to(e)), run_time=0.3)
        self.at("result")
        self.clear_stage(0.3)
        a, b, c = self.note("talent", CAUSE, size=32).move_to([-3, 2.1, 0]), self.note("hard work", RESULT, size=32).move_to([3, 2.1, 0]), self.note("gets in", COL, size=32).move_to([0, -0.2, 0])
        self.play(FadeIn(a), FadeIn(b), FadeIn(c), GrowArrow(self.arrow(a.get_bottom(), c.get_corner(UL), COL)), GrowArrow(self.arrow(b.get_bottom(), c.get_corner(UR), COL)), run_time=0.4)
        self.at("collider")
        self.play(FadeIn(Text("a collider: one result, two causes", font_size=32, color=COL).move_to([0, -1.5, 0])), run_time=0.3)
        self.at("only")
        self.play(Create(SurroundingRectangle(c, color=BAD, buff=0.1, stroke_width=5)), run_time=0.3)
        self.at("causes")
        self.play(Create(DashedLine(a.get_right(), b.get_left(), color=BAD, stroke_width=5)), FadeIn(Text("seem connected", font_size=22, color=BAD).move_to([0, 2.5, 0])), run_time=0.3)
        self.end_section()

    def die(self, n, color=WHITE, s=1.5):
        p = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (-1, 0), (-1, -1), (1, 1), (1, 0), (1, -1)]}[n]
        return VGroup(RoundedRectangle(width=s, height=s, corner_radius=0.2, color=color, fill_color=GREY_E, fill_opacity=1), *[Dot([0.27 * s * x, 0.27 * s * y, 0], radius=0.075 * s, color=color) for x, y in p])

    def dice(self):
        self.section(5)
        self.clear_stage()
        q = lambda x: VGroup(RoundedRectangle(width=1.5, height=1.5, corner_radius=0.2, color=GREY_B, fill_color=GREY_E, fill_opacity=1), Text("?", font_size=48, color=GREY_B)).move_to([x, 1.4, 0])
        a, b = q(-1.6), q(1.6)
        self.at("dice")
        self.play(FadeIn(a), FadeIn(b), FadeIn(Text("+", font_size=44).move_to([0, 1.4, 0])), run_time=0.3)
        self.at("sum")
        self.play(FadeIn(Text("=  7", font_size=48, color=THIRD).move_to([3.5, 1.4, 0])), run_time=0.3)
        self.at("2", "two")
        self.play(FadeOut(a), FadeIn(self.die(2, CAUSE).move_to(a)), run_time=0.3)
        self.at("5", "five")
        self.play(FadeOut(b), FadeIn(self.die(5, RESULT).move_to(b)), run_time=0.3)
        self.at("talk", "talked")
        self.play(FadeIn(Text("all throws: no connection", font_size=28, color=GREY_A).move_to([0, -0.7, 0])), run_time=0.3)
        self.at("held")
        self.play(FadeIn(Text("only throws with the sum 7: a perfect connection", font_size=28, color=BAD).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 6-10: the course
    def node(self, k):
        t = Text(k, font_size=26, color=TINT[k])
        return VGroup(RoundedRectangle(width=1.35, height=0.66, corner_radius=0.12, color=TINT[k], stroke_width=3), t).move_to([*POS[k], 0])

    def course(self):
        self.section(6)
        self.clear_stage()
        self.N = {k: self.node(k) for k in POS}
        N = self.N
        arr = lambda p, q, c=GREY_B: Arrow(p, q, buff=0.06, color=c, stroke_width=4, tip_length=0.2, max_tip_length_to_length_ratio=0.4, max_stroke_width_to_length_ratio=10)
        direct = CurvedArrow(N["course"].get_top() + 0.15 * RIGHT + 0.05 * UP, N["test"].get_top() + 0.15 * LEFT + 0.05 * UP, angle=-PI / 4.5, color=GREY_B, stroke_width=4, tip_length=0.2)
        self.A = {"cw": arr(N["course"].get_right(), N["words"].get_left()), "wt": arr(N["words"].get_right(), N["test"].get_left()), "ct": direct,
                  "dc": arr(N["drive"].get_left() + 0.15 * DOWN, N["course"].get_top() + 0.25 * LEFT, THIRD), "dt": arr(N["drive"].get_right() + 0.15 * DOWN, N["test"].get_top() + 0.25 * RIGHT, THIRD), "dw": arr(N["drive"].get_bottom(), N["words"].get_top(), THIRD),
                  "cl": arr(N["course"].get_bottom(), N["club"].get_corner(UL), COL), "tl": arr(N["test"].get_bottom(), N["club"].get_corner(UR), COL)}
        self.at("equal")
        self.play(FadeIn(Text("which columns should we hold equal?", font_size=30, color=THIRD).move_to([0, 3.3, 0])), run_time=0.3)
        self.at("course")
        self.play(FadeIn(N["course"]), FadeIn(N["test"]), run_time=0.3)
        self.at("10")
        self.truth = Text("truth: +10 points", font_size=32, color=GOOD).move_to([3.5, 2.3, 0])
        self.play(FadeIn(self.truth), run_time=0.3)
        self.at("eight", "8")
        self.t1 = Text("8 from new words", font_size=26, color=GREY_A).move_to([3.5, 1.5, 0])
        self.play(FadeIn(N["words"]), GrowArrow(self.A["cw"]), GrowArrow(self.A["wt"]), FadeIn(self.t1), run_time=0.3)
        self.at("two", "2")
        self.t2 = Text("2 directly", font_size=26, color=GREY_A).move_to([3.5, 0.9, 0])
        self.play(Create(self.A["ct"]), FadeIn(self.t2), run_time=0.3)
        self.end_section()

    def columns(self):
        self.section(7)
        N, A = self.N, self.A
        L = [Text(t, font_size=26, color=c).move_to([3.5, y, 0]) for t, c, y in (("drive: came before", THIRD, -0.2), ("words: in the middle", GREY_A, -0.9), ("club: a common result", COL, -1.6))]
        self.at("drive")
        self.play(FadeIn(N["drive"]), FadeIn(L[0]), run_time=0.3)
        self.play(*[GrowArrow(A[k]) for k in ("dc", "dt", "dw")], run_time=0.3)
        self.at("words")
        self.play(Indicate(N["words"]), FadeIn(L[1]), run_time=0.4)
        self.at("club")
        self.play(FadeIn(N["club"]), FadeIn(L[2]), run_time=0.3)
        self.at("course")
        self.play(GrowArrow(A["cl"]), run_time=0.3)
        self.at("people")
        self.play(GrowArrow(A["tl"]), run_time=0.3)
        self.end_section()

    X0, U = 3.1, 0.11                                  # where 0 points is, and how long a point is

    def ebar(self, name, v, y, color):
        r = Rectangle(width=max(abs(v) * self.U, 0.03), height=0.42, stroke_width=0, fill_color=color, fill_opacity=0.9)
        r.move_to([self.X0, y, 0], aligned_edge=LEFT if v >= 0 else RIGHT)
        return VGroup(r, Text(name, font_size=22, color=GREY_A).move_to([self.X0 - 0.3, y, 0], aligned_edge=RIGHT), Text(num(v), font_size=28).move_to([self.X0 + max(v, 0) * self.U + 0.15, y, 0], aligned_edge=LEFT))

    def results(self):
        self.section(8)
        N = self.N
        keep = list(N.values()) + list(self.A.values())
        gone = [m for m in self.mobjects if not any(m is k for k in keep)]
        zero = VGroup(Line([self.X0, 2.1, 0], [self.X0, -2.9, 0], color=GREY_B, stroke_width=2), DashedLine([self.X0 + 10 * self.U, 2.1, 0], [self.X0 + 10 * self.U, -2.9, 0], color=GOOD, stroke_width=3), Text("truth: 10", font_size=20, color=GOOD).move_to([self.X0 + 10 * self.U, 2.35, 0]))
        self.play(*[FadeOut(m) for m in gone], FadeIn(zero), FadeIn(Text("held equal", font_size=22, color=GREY_B).move_to([self.X0 - 0.3, 2.35, 0], aligned_edge=RIGHT)), FadeIn(Text("what does the course bring?", font_size=28, color=THIRD).move_to([3.3, 3.2, 0])), run_time=0.35)
        ring = lambda k, c: SurroundingRectangle(N[k], color=c, buff=0.1, stroke_width=5)
        e = lambda k: C[k]["effect"]
        self.at("18")
        self.play(FadeIn(self.ebar("nothing", e("nothing"), 1.7, ORANGE)), run_time=0.3)
        self.at("drive")
        rd = ring("drive", GOOD)
        self.play(Create(rd), run_time=0.25)
        self.at("10")
        self.play(FadeIn(self.ebar("drive", e("drive"), 0.8, GOOD)), run_time=0.3)
        self.at("words")
        rw = ring("words", BAD)
        self.play(Create(rw), run_time=0.25)
        self.at("2", "two")
        self.play(FadeIn(self.ebar("drive, words", e("drive+words"), -0.1, BAD)), run_time=0.3)
        self.at("or")
        self.rc = ring("club", BAD)
        self.play(FadeOut(rw), Create(self.rc), run_time=0.25)
        self.play(FadeIn(self.ebar("drive, club", e("drive+club"), -1.0, BAD)), run_time=0.3)
        self.end_section()

    def everything(self):
        self.section(9)
        self.at("everything")
        self.play(Create(SurroundingRectangle(self.N["words"], color=BAD, buff=0.1, stroke_width=5)), run_time=0.3)
        self.at("minus")
        self.play(FadeIn(self.ebar("everything", C["drive+words+club"]["effect"], -1.9, BAD)), run_time=0.3)
        self.at("explains")
        keys = ("nothing", "drive", "drive+words", "drive+club", "drive+words+club")
        pct = [Text(f"{100 * C[k]['explained']:.0f}%", font_size=24, color=THIRD if k in ("drive", "drive+words+club") else GREY_B).move_to([6.25, y, 0]) for k, y in zip(keys, (1.7, 0.8, -0.1, -1.0, -1.9))]
        self.play(FadeIn(Text("explained", font_size=20, color=GREY_B).move_to([6.25, 2.35, 0])), run_time=0.2)
        self.at("83")
        self.play(FadeIn(pct[4]), run_time=0.3)
        self.at("65")
        self.play(*[FadeIn(p) for p in pct[:4]], run_time=0.3)
        self.at("prediction")
        self.play(FadeIn(Text("best prediction  ≠  best answer", font_size=30, color=THIRD).move_to([0, -3.3, 0])), run_time=0.3)
        self.end_section()

    def coin(self):
        self.section(10)
        self.clear_stage()
        self.at("coin")
        c = VGroup(Circle(radius=0.6, color=THIRD, fill_color=THIRD, fill_opacity=0.25), Text("coin", font_size=26, color=THIRD)).move_to([0, 2.4, 0])
        self.play(FadeIn(c), run_time=0.3)
        self.at("course")
        self.play(FadeIn(self.title("a coin decides who takes the course (truth: 10 points)", 1.2, 28)), run_time=0.3)
        b = lambda n, v, y, col: self.bar(n, abs(v), y, col, top=20, show=num(v))
        self.at("10")
        self.play(FadeIn(b("nothing held equal", C["nothing"]["effect with a coin"], 0.1, GOOD)), run_time=0.3)
        self.at("everything")
        self.play(FadeIn(b("everything held equal", C["drive+words+club"]["effect with a coin"], -0.8, BAD)), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-12
    def rule(self):
        self.section(11)
        self.clear_stage()
        self.at("when")
        self.play(FadeIn(Text("When did it happen?", font_size=38, color=THIRD).move_to([0, 2.9, 0])), run_time=0.3)
        ln = Arrow([-6, 1.0, 0], [6, 1.0, 0], buff=0, color=GREY_B, stroke_width=4, max_tip_length_to_length_ratio=0.03)
        k = self.note("the cause", CAUSE, size=28).move_to([0, 1.0, 0])
        k[0].set_fill(BLACK, 1)
        self.play(FadeIn(ln), FadeIn(k), run_time=0.2)
        self.at("before")
        self.play(FadeIn(Text("before, and could move both", font_size=26, color=GREY_A).move_to([-3.7, 1.7, 0])), run_time=0.3)
        self.at("hold")
        self.play(FadeIn(Text("hold it equal", font_size=32, color=GOOD).move_to([-3.7, 0.2, 0])), run_time=0.3)
        self.at("after")
        self.play(FadeIn(Text("after", font_size=26, color=GREY_A).move_to([3.7, 1.7, 0])), run_time=0.3)
        self.at("leave")
        self.play(FadeIn(Text("leave it out", font_size=32, color=BAD).move_to([3.7, 0.2, 0])), run_time=0.3)
        self.at("perfect")
        x = R["exception"]
        self.play(FadeIn(Text(f"an exception, built on purpose: an earlier column held equal gives {num(x['the earlier column held'])} instead of 10", font_size=22, color=GREY_A).move_to([0, -1.1, 0])), run_time=0.3)
        self.at("draw")
        self.play(FadeIn(Text("draw the arrows first", font_size=38, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(Text("Next: " + NEXT, font_size=38, color=YELLOW).move_to([0, 2.2, 0])), FadeIn(study_footer()), run_time=0.3)
        self.at("london")
        g = VGroup(*[Square(0.36, color=GREY_B, stroke_width=2, fill_color=BLUE_C if v else ORANGE, fill_opacity=0.7) for v in np.random.default_rng(3).random(36) < 0.5]).arrange_in_grid(3, 12, buff=0.16).move_to([0, 0, 0])
        self.play(FadeIn(Text("London, 1854", font_size=28, color=GREY_A).move_to([0, 1.3, 0])), FadeIn(g), run_time=0.3)
        self.at("two", "2")
        self.play(FadeIn(Text("two water companies, the same streets", font_size=26, color=GREY_A).move_to([0, -1.4, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

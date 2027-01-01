"""Why? Cause and Effect, episode 14 — The Whole Detective.

Render from the repo root:  ./render.sh cause-effect w14
Our numbers: code/w14_detective/results.json and many.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w14_script import TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 14"
H = Path(__file__).parent / "code/w14_detective"
R, M = json.loads((H / "results.json").read_text()), json.loads((H / "many.json").read_text())
D, SEAL = json.loads((H / "cases.json").read_text()), (H / "seal.txt").read_text().strip()
MINUS = "\u2212"
QUICK, DET = ORANGE, BLUE_C
KINDS = ("tea", "course", "apps", "coach", "towns", "vitamin")
NAME = {"tea": "tea", "course": "course", "apps": "app", "coach": "coach", "towns": "free bus", "vitamin": "vitamin"}


def num(v, plus=True):
    s = f"{abs(v):.0f}"
    return s if s == "0" else (MINUS if v < 0 else "+" if plus else "") + s


class DetectiveVideo(CauseScene):
    VIDEO = "w14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.seal, self.tea, self.course_app, self.coach, self.bus, self.vitamin, self.open, self.others, self.luck, self.many, self.questions, self.outro):
            f()

    def card(self, k, text="?", color=THIRD, s=1.0):
        return VGroup(RoundedRectangle(width=1.75, height=2.1, corner_radius=0.12, color=GREY_B, fill_color=GREY_E, fill_opacity=1, stroke_width=2), Text(NAME[k], font_size=24, color=GREY_A).shift(0.72 * UP), Text(text, font_size=44, color=color).shift(0.2 * DOWN)).scale(s)

    # ---------------------------------------------------------------- 1-2
    def hook(self):
        self.section(1)
        c = VGroup(*[self.card(k) for k in KINDS]).arrange(RIGHT, buff=0.3).move_to([0, 1.0, 0])
        self.play(LaggedStart(*[FadeIn(x, shift=0.3 * UP) for x in c], lag_ratio=0.15), run_time=1.0)
        self.at("works")
        self.play(FadeIn(Text("What works? What harms? What does nothing?", font_size=32, color=GREY_A).move_to([0, -1.0, 0])), run_time=0.3)
        self.at("locked")
        self.play(FadeIn(Text("the truth: drawn by chance, and locked away", font_size=30, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def seal(self):
        self.section(2)
        self.clear_stage()
        steps = [("1", "our plan goes online", GREY_A, "plan"), ("2", "with a fingerprint of the truth", THIRD, "fingerprint"), ("3", "then our answers", GREY_A, "answers"), ("4", "then we open the truth", GOOD, "only")]
        for i, (n, t, c, w) in enumerate(steps):
            y = (2.6, 1.7, -0.7, -1.6)[i]
            self.at(w)
            if n == "3":
                self.add(Text("every step is in the public code of this series, 1 January 2027", font_size=18, color=GREY_B).to_edge(DOWN, buff=0.35))
            self.play(FadeIn(VGroup(Text(n, font_size=30, color=c).move_to([-5.0, y, 0]), Text(t, font_size=32, color=c).move_to([-4.4, y, 0], aligned_edge=LEFT))), run_time=0.3)
            if n == "2":
                self.play(FadeIn(Text(SEAL[:32] + "\n" + SEAL[32:], font="DejaVu Sans Mono", font_size=24, color=GREY_B, line_spacing=0.7).move_to([-4.4, 0.6, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 3-7: the cases
    X = staticmethod(lambda v: 1.2 + 0.105 * v)

    def rng(self, a, y, c, name):
        X = self.X
        return VGroup(Line([X(a[1]), y, 0], [X(a[2]), y, 0], color=c, stroke_width=8), Dot([X(a[0]), y, 0], radius=0.12, color=c), Text(name, font_size=24, color=c).move_to([-2.6, y, 0], aligned_edge=RIGHT), Text(num(a[0]), font_size=30, color=c).move_to([X(a[2]) + 0.45 if a[0] > -5 else X(a[1]) - 0.45, y, 0]))

    def axis(self, y0, y1, lo=-15, hi=30, step=10):
        X = self.X
        t = [v for v in range(-60, 70, step) if lo <= v <= hi]
        return VGroup(Line([X(lo), y0, 0], [X(hi), y0, 0], color=GREY_B, stroke_width=2), DashedLine([X(0), y0, 0], [X(0), y1, 0], color=GREY_B, stroke_width=2), *[Text(num(v), font_size=18, color=GREY_B).move_to([X(v), y0 - 0.25, 0]) for v in t])

    def head(self, n, k, text, y=3.1):
        return Text(f"case {n}: {text}", font_size=32, color=THIRD).move_to([0, y, 0])

    def tea(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(self.head(1, "tea", "a tea")), run_time=0.2)
        d = {c: np.array(v) for c, v in D["tea"].items()}
        b1, b0 = d["before"][d["tea"]].mean(), d["before"][~d["tea"]].mean()
        self.at("choose")
        self.play(FadeIn(Text("people choose it themselves", font_size=28, color=GREY_A).move_to([0, 2.3, 0])), run_time=0.3)
        self.at("sleepers")
        self.play(FadeIn(Text(f"sleep score before:  with tea {b1:.0f},  without tea {b0:.0f}", font_size=28, color=BAD).move_to([0, 1.5, 0])), run_time=0.3)
        self.at("quick")
        self.play(FadeIn(self.axis(-1.9, 0.6)), run_time=0.2)
        self.at("two", "2")
        self.play(FadeIn(self.rng(R["tea"]["quick"], 0.1, QUICK, "quick answer")), run_time=0.3)
        self.at("equal")
        self.play(FadeIn(Text("sleep before held equal", font_size=24, color=GREY_A).move_to([0, -2.8, 0])), run_time=0.2)
        self.play(FadeIn(self.rng(R["tea"]["detective"], -0.9, DET, "our answer")), run_time=0.3)
        self.end_section()

    def course_app(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(self.head(2, "course", "a course")), run_time=0.2)
        c, f = np.array(D["course"]["course"]), np.array(D["course"]["finished"])
        self.at("half")
        g = VGroup(*[Dot(radius=0.07, color=GOOD if i < f.sum() else GREY_D) for i in range(c.sum())]).arrange_in_grid(4, 51, buff=0.09).move_to([0, 2.15, 0])
        self.play(FadeIn(g), FadeIn(Text(f"{c.sum()} started, {f.sum()} finished", font_size=24, color=GREY_A).move_to([0, 1.45, 0])), run_time=0.4)
        self.at("everybody")
        self.play(FadeIn(Text("count everybody", font_size=28, color=DET).move_to([-3.2, 0.8, 0])), run_time=0.3)
        self.at("no")
        self.play(FadeIn(Text("no clear effect", font_size=32).move_to([2.6, 0.8, 0])), run_time=0.3)
        self.at("three", "3")
        self.play(FadeIn(self.head(3, "apps", "the best of twenty apps", -0.2)), run_time=0.3)
        a = VGroup(*[RoundedRectangle(width=0.36, height=0.5, corner_radius=0.07, color=GREY_B, fill_color=THIRD if i == D["apps"]["best"] else GREY_E, fill_opacity=0.9, stroke_width=2) for i in range(20)]).arrange(RIGHT, buff=0.14).move_to([0, -1.1, 0])
        self.play(FadeIn(a), run_time=0.3)
        self.at("second")
        self.play(FadeIn(Text("only the second test counts", font_size=28, color=DET).move_to([-3.2, -2.1, 0])), run_time=0.3)
        self.at("no")
        self.play(FadeIn(Text("no clear effect", font_size=32).move_to([2.6, -2.1, 0])), run_time=0.3)
        self.end_section()

    def coach(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(self.head(4, "coach", "a coach for the worst shops")), FadeIn(self.axis(-1.0, 1.9)), run_time=0.3)
        self.at("21")
        self.play(FadeIn(self.rng(R["coach"]["quick"], 1.3, QUICK, "before and after")), run_time=0.3)
        self.at("without")
        self.play(FadeIn(Text("bad shops with a coach against bad shops without one", font_size=26, color=DET).move_to([0, -2.1, 0])), run_time=0.3)
        self.play(FadeIn(self.rng(R["coach"]["detective"], 0.2, DET, "our answer")), run_time=0.3)
        self.end_section()

    def bus(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(self.head(5, "towns", "a free bus")), run_time=0.2)
        b, o = D["towns"]["blue"], D["towns"]["orange"]
        lo, hi = min(o), max(b)
        X, Y = (lambda i: -6.0 + 0.5 * i), (lambda v: -2.2 + 4.3 * (v - lo) / (hi - lo))
        ln = lambda y, c: VMobject(color=c, stroke_width=5).set_points_as_corners([[X(i), Y(v), 0] for i, v in enumerate(y)])
        self.at("49")
        self.play(Create(ln(b, BLUE_C)), FadeIn(DashedLine([X(7.5), -2.3, 0], [X(7.5), 2.4, 0], color=THIRD, stroke_width=3)), FadeIn(Text("bus", font_size=20, color=THIRD).move_to([X(7.5), 2.55, 0])), FadeIn(Text(f"{num(R['towns']['quick'][0])} visitors", font_size=32, color=QUICK).move_to([X(5.5), -2.75, 0])), run_time=0.5)
        self.at("gap")
        gap = np.array(b) - np.array(o)
        GX, GY = (lambda i: 1.6 + 0.55 * i), (lambda v: -2.0 + 0.045 * v)
        self.play(Create(ln(o, ORANGE)), FadeIn(Text("the gap, before the bus", font_size=26, color=GREY_A).move_to([GX(3.5), 2.4, 0])), LaggedStart(*[FadeIn(Rectangle(width=0.36, height=GY(v) - GY(0), stroke_width=0, fill_color=BAD, fill_opacity=0.8).move_to([GX(i), GY(v / 2), 0])) for i, v in enumerate(gap[:8])], lag_ratio=0.08), run_time=0.8)
        m, q = np.polyfit(range(8), gap[:8], 1)
        self.at("growing")
        self.play(Create(Line([GX(-0.3), GY(q - 0.3 * m) + 0.12, 0], [GX(7.3), GY(q + 7.3 * m) + 0.12, 0], color=THIRD, stroke_width=4)), run_time=0.3)
        self.at("so")
        self.play(FadeIn(Text("we can't tell", font_size=36, color=DET).move_to([GX(3.5), -2.75, 0])), run_time=0.3)
        self.end_section()

    def vitamin(self):
        self.section(7)
        self.clear_stage()
        self.play(FadeIn(self.head(6, "vitamin", "a vitamin")), run_time=0.2)
        self.at("choose")
        self.play(FadeIn(Text("people choose it themselves", font_size=28, color=GREY_A).move_to([0, 2.1, 0])), run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(Text("nothing is known from before", font_size=28, color=BAD).move_to([0, 1.3, 0])), run_time=0.3)
        self.at("quick")
        self.play(FadeIn(self.axis(-1.0, 0.7)), FadeIn(self.rng(R["vitamin"]["quick"], 0.0, QUICK, "quick answer")), run_time=0.3)
        self.at("tell")
        self.play(FadeIn(Text("we can't tell", font_size=40, color=DET).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 8-10: the truth
    TX = staticmethod(lambda v: -1.6 + 0.105 * v)

    def row(self, k, i):
        y, X, r = 2.1 - 0.86 * i, self.TX, R[k]
        g = VGroup(Text(NAME[k], font_size=26).move_to([-6.3, y, 0], aligned_edge=LEFT))
        q = r["quick"]
        g.add(Line([X(q[1]), y + 0.15, 0], [X(q[2]), y + 0.15, 0], color=QUICK, stroke_width=7))
        a = r["detective"]
        g.add(Line([X(a[1]), y - 0.15, 0], [X(a[2]), y - 0.15, 0], color=DET, stroke_width=7) if a else Text("can't tell", font_size=22, color=DET).move_to([X(-14), y, 0]))
        return g, VGroup(Line([X(r["truth"]), y - 0.34, 0], [X(r["truth"]), y + 0.34, 0], color=GOOD, stroke_width=7), Text(num(r["truth"]), font_size=30, color=GOOD).move_to([6.1, y, 0]))

    def open(self):
        self.section(8)
        self.clear_stage()
        rows = [self.row(k, i) for i, k in enumerate(KINDS)]
        self.R2 = rows
        X = self.TX
        self.play(FadeIn(DashedLine([X(0), 2.6, 0], [X(0), -2.7, 0], color=GREY_B, stroke_width=2)), FadeIn(Text("0", font_size=18, color=GREY_B).move_to([X(0), -2.9, 0])), *[FadeIn(r[0]) for r in rows],
                  FadeIn(VGroup(Text("quick range", font_size=22, color=QUICK), Text("our range", font_size=22, color=DET), Text("truth", font_size=22, color=GOOD)).arrange(RIGHT, buff=0.8).move_to([0, 3.1, 0])), run_time=0.4)
        for w, i in ((("minus",), 0), (("zero", "0"), 1), (("zero", "0"), 2), (("plus",), 3)):
            self.at(*w)
            self.play(FadeIn(rows[i][1]), run_time=0.25)
        self.at("inside")
        self.play(*[Indicate(rows[i][1][0], color=GOOD, scale_factor=1.3) for i in range(4)], run_time=0.5)
        self.end_section()

    def others(self):
        self.section(9)
        self.at("15")
        self.play(FadeIn(self.R2[4][1]), run_time=0.3)
        self.at("vitamin")
        self.play(FadeIn(self.R2[5][1]), run_time=0.3)
        self.end_section()

    def luck(self):
        self.section(10)
        self.clear_stage()
        self.at("works")
        self.play(FadeIn(Text("works, harms, or no clear effect?", font_size=30, color=GREY_A).move_to([0, 2.9, 0])), run_time=0.3)
        self.at("five", "5")
        g = VGroup()
        for i, k in enumerate(KINDS):
            ok = R[k]["quick: right"]
            g.add(VGroup(Text(NAME[k], font_size=24, color=GREY_A), Text("✓" if ok else "✗", font_size=44, color=GOOD if ok else BAD).shift(0.7 * DOWN)).move_to([-5.0 + 2.0 * i, 1.5, 0]))
        self.play(LaggedStart(*[FadeIn(x) for x in g], lag_ratio=0.1), FadeIn(Text("the quick answers: 5 of 6 right", font_size=28, color=QUICK).move_to([0, 0.3, 0])), run_time=0.6)
        self.at("sizes")
        n = sum(R[k]["quick: truth in the range"] for k in KINDS)
        self.play(FadeIn(Text(f"but the true size is in their range only {n} times", font_size=28, color=BAD).move_to([0, -0.6, 0])), run_time=0.3)
        self.at("skill")
        self.play(FadeIn(Text("skill, or luck?", font_size=40, color=THIRD).move_to([0, -2.0, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-13
    def many(self):
        self.section(11)
        self.clear_stage()
        T = M["together"]
        self.at("12")
        self.play(FadeIn(self.title("12,000 new cases: right answers", 2.7, 30)), run_time=0.3)
        self.at("50")
        self.play(FadeIn(self.bar("quick", T["quick: right verdict"], 1.5, QUICK)), run_time=0.3)
        self.at("95")
        self.play(FadeIn(self.bar("ours, if we give one", T["detective: right verdict"], 0.7, DET)), run_time=0.3)
        self.at("fourth", "4th")
        self.play(FadeIn(self.bar("“we can't tell”", T["detective: can't tell"], -0.5, GREY_B)), run_time=0.3)
        self.end_section()

    def questions(self):
        self.section(12)
        self.clear_stage()
        for i, (w, t) in enumerate(((("decided",), "Who decided who gets it?"), (("missing",), "Who is missing?"), (("how",), "How often did they look?"), (("what",), "What was different before?"), (("compared",), "Compared with what?"))):
            self.at(*w)
            self.play(FadeIn(Text(t, font_size=36, color=THIRD).move_to([-3.4, 2.5 - 1.05 * i, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(13)
        self.clear_stage(0.25)
        self.play(FadeIn(study_footer()), FadeIn(Text("Why? Cause and Effect, From Scratch", font_size=34, color=GREY_A).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("watching")
        self.play(FadeIn(Text("14 episodes. Thank you for watching!", font_size=28, color=GREY_A).move_to([0, 1.5, 0])), run_time=0.3)
        self.at("works")
        self.play(FadeIn(Text("“It works!”", font_size=40).move_to([-2.6, -0.3, 0])), run_time=0.3)
        self.at("ask")
        self.play(FadeIn(Text("Why?", font_size=72, color=YELLOW).move_to([2.6, -0.3, 0]), scale=0.7), run_time=0.3)
        self.end_section()
        finish(self, hold=2.0)

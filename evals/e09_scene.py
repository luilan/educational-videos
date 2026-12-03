"""Evaluating LLMs, Hands-On, episode 9 — Calibration.

Render from the repo root:  ./render.sh evals e09
Numbers come from code/e09_calibration (calib.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e09_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 9"
C = json.load(open("code/e09_calibration/calib.json"))
A, K = C["arithmetic"], C["capitals"]
CODE = """for lo in np.arange(0, 1, 0.1):                        # ten bins of confidence
    b = (conf >= lo) & (conf < lo + 0.1)
    ece += b.mean() * abs(right[b].mean() - conf[b].mean())"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class CalibVideo(VoicedScene):
    VIDEO = "e09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.how()         # 2
        self.capitals()    # 3
        self.arith()       # 4
        self.informative() # 5
        self.stated()      # 6
        self.temperature() # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def diagram(self, center, size=4.2):
        ax = Axes(x_range=[0, 1, 0.5], y_range=[0, 1, 0.5], x_length=size, y_length=size, tips=False, axis_config={"color": GREY_C}).move_to(center)
        lab = VGroup(*[Text(f"{int(v * 100)}%", font_size=13, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.08) for v in (0, 0.5, 1)],
                     *[Text(f"{int(v * 100)}%", font_size=13, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0.5, 1)])
        xt = Text("confidence", font_size=15, color=GREY_B).next_to(ax, DOWN, buff=0.35)
        yt = Text("share right", font_size=15, color=GREY_B).rotate(PI / 2).next_to(ax, LEFT, buff=0.45)
        diag = DashedLine(ax.c2p(0, 0), ax.c2p(1, 1), color=GOOD)
        return ax, VGroup(ax, lab, xt, yt, diag)

    def points(self, ax, table, col):
        g = VGroup()
        for t in table:
            if not t.get("n"):
                continue
            p = ax.c2p(t["confidence"], t["accuracy"])
            g.add(VGroup(Line(ax.c2p(t["confidence"], t["confidence"]), p, color=BAD, stroke_width=2),
                         Dot(p, radius=0.04 + 0.012 * t["n"] ** 0.5, color=col)))
        return g

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("accuracy: how often is it right?", font_size=30, color=GREY_A).move_to([0, 1.0, 0])
        b = Text("calibration: when it is 80% sure, is it right 80% of the time?", font_size=28, color=SCORE_C).move_to([0, -0.3, 0])
        self.at("accuracy")
        self.play(FadeIn(a), run_time=0.4)
        self.at("calibration")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. how
    def how(self):
        self.section(2)
        self.clear_stage()
        ax, d = self.diagram([-2.6, -0.2, 0])
        steps = VGroup(Text("1. confidence = the probability the\n    model gives its own answer", font_size=18, color=GREY_A, line_spacing=0.8),
                       Text("2. sort answers into 10 bins by confidence", font_size=18, color=GREY_A),
                       Text("3. each bin: average confidence vs\n    share of its answers that are right", font_size=18, color=GREY_A, line_spacing=0.8),
                       Text("calibrated = on the diagonal", font_size=20, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.4, 0.2, 0])
        self.at("probability")
        self.play(FadeIn(d[:4]), FadeIn(steps[0]), run_time=0.5)
        self.at("bins")
        self.play(FadeIn(steps[1:3]), run_time=0.5)
        self.at("diagonal")
        self.play(Create(d[4]), FadeIn(steps[3]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. capitals
    def capitals(self):
        self.section(3)
        self.clear_stage()
        ax, d = self.diagram([-2.6, -0.2, 0])
        t = Text(f"capitals, multiple choice ({K['n']} answers)", font_size=22, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("capital")
        self.play(FadeIn(t), FadeIn(d), FadeIn(self.points(ax, K["table"], MODEL_C)), run_time=0.6)
        s = VGroup(Text(f"right: {pct(K['accuracy'])}", font_size=24, color=GREY_A), Text(f"average confidence: {pct(K['mean_confidence'])}", font_size=24, color=GREY_A),
                   Text(f"calibration error: {100 * K['ece']:.1f} points", font_size=24, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.4, 0.2, 0])
        self.at("97")
        self.play(FadeIn(s[:2]), run_time=0.4)
        self.at("gap")
        self.play(FadeIn(s[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. arithmetic
    def arith(self):
        self.section(4)
        self.clear_stage()
        ax, d = self.diagram([-2.6, -0.2, 0])
        t = Text(f"arithmetic, three solved examples ({A['n']} answers)", font_size=22, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("arithmetic")
        self.play(FadeIn(t), FadeIn(d), run_time=0.4)
        s = VGroup(Text(f"right: {pct(A['accuracy'])}", font_size=24, color=GREY_A), Text(f"average confidence: {pct(A['mean_confidence'])}", font_size=24, color=BAD),
                   Text(f"calibration error: {100 * A['ece']:.1f} points", font_size=24, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.4, 0.2, 0])
        self.at("62")
        self.play(FadeIn(s[0]), run_time=0.3)
        self.at("74")
        self.play(FadeIn(s[1]), run_time=0.3)
        self.at("below")
        self.play(FadeIn(self.points(ax, A["table"], MODEL_C)), run_time=0.6)
        self.at("12")
        self.play(FadeIn(s[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. informative
    def informative(self):
        self.section(5)
        self.clear_stage()
        pts = A["points"]
        base_y, unit = -2.2, 0.03
        bins = 10
        g = VGroup()
        for which, col, dx in ((True, GOOD, -0.18), (False, BAD, 0.18)):
            vals = [p["conf"] for p in pts if p["ok"] == which]
            for b in range(bins):
                n = sum(1 for v in vals if b / bins <= v < (b + 1) / bins or (b == bins - 1 and v == 1))
                x = -5.0 + b * 1.0 + dx
                g.add(Rectangle(width=0.34, height=max(0.02, n * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN))
        xl = VGroup(*[Text(f"{b * 10}%", font_size=13, color=GREY_B).move_to([-5.5 + b * 1.0, base_y - 0.22, 0]) for b in range(0, 11, 2)])
        bl = Line([-5.6, base_y, 0], [4.6, base_y, 0], color=GREY_C)
        xt = Text("confidence in its answer (the right answers' tall bar, far right, is cut at the top: 187)", font_size=14, color=GREY_B).move_to([-0.5, base_y - 0.55, 0])
        leg = VGroup(Text(f"right answers: average {pct(A['conf_when_right'])}", font_size=22, color=GOOD),
                     Text(f"wrong answers: average {pct(A['conf_when_wrong'])}", font_size=22, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-1.0, 2.3, 0])
        # cap the very tall last bar of right answers for display
        last_right = g[bins - 1]
        n_last = sum(1 for p in pts if p["ok"] and p["conf"] >= 0.9)
        if n_last * unit > 4.0:
            last_right.stretch_to_fit_height(4.0).move_to([last_right.get_center()[0], base_y, 0], aligned_edge=DOWN)
        xt = Text(f"confidence in its answer (the last green bar is cut: {n_last} answers)", font_size=14, color=GREY_B).move_to([-0.5, base_y - 0.55, 0])
        self.at("means")
        self.play(Create(bl), FadeIn(xl), FadeIn(xt), FadeIn(g), run_time=0.7)
        self.at("89")
        self.play(FadeIn(leg[0]), run_time=0.3)
        self.at("48")
        self.play(FadeIn(leg[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. stated
    def stated(self):
        self.section(6)
        self.clear_stage()
        q = Text("“How sure are you that your answer is correct? Reply with a number from 0 to 100.”", font_size=20, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("ask")
        self.play(FadeIn(q), run_time=0.4)
        pts = A["points"]
        vals = sorted({round(p["stated"], 2) for p in pts if p["stated"] is not None})
        base_y, unit = -2.0, 0.012
        g = VGroup()
        for k, v in enumerate(vals):
            for which, col, dx in ((True, GOOD, -0.3), (False, BAD, 0.3)):
                n = sum(1 for p in pts if p["stated"] is not None and round(p["stated"], 2) == v and p["ok"] == which)
                x = -3.5 + k * 2.2 + dx
                r = Rectangle(width=0.55, height=max(0.03, n * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(str(n), font_size=14, color=col).next_to(r, UP, buff=0.05)))
            g.add(Text(f"says {int(round(v * 100))}", font_size=16, color=GREY_B).move_to([-3.5 + k * 2.2, base_y - 0.25, 0]))
        bl = Line([-4.5, base_y, 0], [-3.5 + (len(vals) - 1) * 2.2 + 1.0, base_y, 0], color=GREY_C)
        self.at("80")
        self.play(Create(bl), FadeIn(g), run_time=0.6)
        s = VGroup(Text(f"when right: {100 * A['stated_when_right']:.1f} on average", font_size=22, color=GOOD),
                   Text(f"when wrong: {100 * A['stated_when_wrong']:.1f} on average", font_size=22, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.2, 1.3, 0])
        self.at("98")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. temperature
    def temperature(self):
        self.section(7)
        self.clear_stage()
        T = A["temperature"]
        ax, d = self.diagram([-2.6, -0.3, 0])
        t = Text(f"temperature scaling: confidence from softmax(scores / {T['T']:.1f}), T fitted on the other half", font_size=19, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("fixed")
        self.play(FadeIn(t), FadeIn(d), run_time=0.4)
        self.at("half")
        self.play(FadeIn(self.points(ax, T["table_after"], NOISE_C)), run_time=0.6)
        s = VGroup(Text("calibration error on the held-out half", font_size=20, color=GREY_A),
                   Text(f"before: {100 * T['ece_before_test_half']:.1f} points", font_size=26, color=BAD),
                   Text(f"after: {100 * T['ece_after_test_half']:.1f} points", font_size=26, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.4, 0.0, 0])
        self.at("drops")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("measure calibration, not just accuracy", font_size=28, color=SCORE_C),
                       Text("probabilities can carry information, and be recalibrated", font_size=26, color=GOOD),
                       Text("a small model's stated confidence carried none", font_size=26, color=BAD)).arrange(DOWN, buff=0.45)
        for it, cue in zip(items, ("measure", "recalibrated", "none")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("calibration")
        self.play(Create(hl), run_time=0.2)
        self.at("bin")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10. outro
    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

"""Evaluating LLMs, Hands-On, episode 8 — Overfitting the Benchmark.

Render from the repo root:  ./render.sh evals e08
Numbers come from code/e08_overfitting (overfit.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e08_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 8"
O = json.load(open("code/e08_overfitting/overfit.json"))
P = O["prompts"]
BEST = max(P, key=lambda p: p["test"])
CODE = """best = max(prompts, key=lambda p: score(p, test))      # chosen on the test ...
print(score(best, test), score(best, fresh))           # ... only fresh questions tell the truth"""


def corr(x, y):
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sum((a - mx) ** 2 for a in x) ** 0.5 * sum((b - my) ** 2 for b in y) ** 0.5)


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class OverfitVideo(VoicedScene):
    VIDEO = "e08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.spread()      # 3
        self.best()        # 4
        self.noise()       # 5
        self.bestk()       # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        steps = VGroup(Text("try many prompts", font_size=28, color=GREY_A), Text("keep the one with the best test score", font_size=28, color=GREY_A),
                       Text("report that score", font_size=28, color=GREY_A)).arrange(DOWN, buff=0.35).move_to([0, 0.6, 0])
        self.at("try")
        self.play(LaggedStart(*[FadeIn(s) for s in steps], lag_ratio=0.4), run_time=1.2)
        q = Text("what does it do to the number?", font_size=28, color=SCORE_C).move_to([0, -1.8, 0])
        self.at("what")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        grid = VGroup()
        for i in range(5):
            for s in range(8):
                grid.add(RoundedRectangle(width=0.55, height=0.4, corner_radius=0.06, color=interpolate_color(ManimColor(MODEL_C), ManimColor(CHECK_C), i / 4)))
        grid.arrange_in_grid(5, 8, buff=0.1).move_to([-3.2, 0.4, 0])
        gl = VGroup(Text("rows: 5 instructions", font_size=16, color=GREY_B), Text("columns: 8 sets of 3 solved examples", font_size=16, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(grid, DOWN, buff=0.3)
        self.at("40")
        self.play(FadeIn(grid, lag_ratio=0.02), FadeIn(gl), run_time=0.8)
        sets = VGroup(Text(f"test: {O['test_n']} questions", font_size=24, color=SCORE_C), Text("the set we choose on", font_size=17, color=GREY_B),
                      Text(f"fresh: {O['fresh_n']} new questions", font_size=24, color=GOOD), Text("same templates, never used to choose", font_size=17, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([3.4, 0.4, 0])
        self.at("test")
        self.play(FadeIn(sets[:2]), run_time=0.3)
        self.at("fresh")
        self.play(FadeIn(sets[2:]), run_time=0.3)
        self.end_section()

    def scatter(self):
        ax = Axes(x_range=[0.5, 0.7, 0.05], y_range=[0.5, 0.7, 0.05], x_length=5.6, y_length=5.0, tips=False, axis_config={"color": GREY_C}).move_to([-2.4, -0.3, 0])
        xl = VGroup(*[Text(f"{round(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(v, 0.5), DOWN, buff=0.08) for v in (0.5, 0.55, 0.6, 0.65, 0.7)])
        yl = VGroup(*[Text(f"{round(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0.5, v), LEFT, buff=0.08) for v in (0.5, 0.55, 0.6, 0.65, 0.7)])
        xt = Text("score on the test (100 questions)", font_size=16, color=SCORE_C).next_to(xl, DOWN, buff=0.12)
        yt = Text("score on fresh questions (200)", font_size=16, color=GOOD).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
        diag = DashedLine(ax.c2p(0.5, 0.5), ax.c2p(0.7, 0.7), color=CTRL_C)
        dots = VGroup(*[Dot(ax.c2p(p["test"], p["fresh"]), radius=0.07, color=MODEL_C) for p in P])
        return ax, VGroup(ax, xl, yl, xt, yt, diag), dots

    # ------------------------------------------------------------------ 3. spread
    def spread(self):
        self.section(3)
        self.clear_stage()
        line = NumberLine(x_range=[50, 70, 2], length=10, color=GREY_C).move_to([0, -0.3, 0])
        labs = VGroup(*[Text(f"{v}%", font_size=15, color=GREY_B).next_to(line.n2p(v), DOWN, buff=0.15) for v in range(50, 71, 4)])
        seen, dots = {}, VGroup()
        for p in sorted(P, key=lambda p: p["test"]):
            j = seen.get(p["test"], 0)
            seen[p["test"]] = j + 1
            dots.add(Dot(line.n2p(100 * p["test"]) + (0.22 + 0.18 * j) * UP, radius=0.07, color=SCORE_C))
        t = Text("the 40 prompts' scores on the test", font_size=24, color=GREY_A).to_edge(UP, buff=0.8)
        self.at("test")
        self.play(FadeIn(t), Create(line), FadeIn(labs), run_time=0.4)
        self.at("54")
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.04), run_time=1.2)
        self.end_section()

    # ------------------------------------------------------------------ 4. best
    def best(self):
        self.section(4)
        self.clear_stage()
        ax, frame, dots = self.scatter()
        self.play(FadeIn(frame), FadeIn(dots), run_time=0.5)
        bd = dots[P.index(BEST)]
        self.at("best")
        self.play(bd.animate.set_color(BAD).scale(1.6), run_time=0.4)
        mean_f = sum(p["fresh"] for p in P) / len(P)
        avg = DashedLine(ax.c2p(0.5, mean_f), ax.c2p(0.7, mean_f), color=GOOD)
        al = Text(f"average prompt on fresh questions: {pct(mean_f, 1)}", font_size=16, color=GOOD).next_to(avg, DOWN, buff=0.08).align_to(avg, RIGHT)
        r = VGroup(Text("the best on the test", font_size=22, color=BAD), Text(f"test: {pct(BEST['test'])}", font_size=26, color=SCORE_C),
                   Text(f"fresh: {pct(BEST['fresh'])}", font_size=26, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.8, 0.8, 0])
        self.play(FadeIn(r[:2]), run_time=0.3)
        self.at("59")
        self.play(FadeIn(r[2]), run_time=0.3)
        self.at("average")
        self.play(Create(avg), FadeIn(al), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5. noise
    def noise(self):
        self.section(5)
        self.clear_stage()
        ax, frame, dots = self.scatter()
        self.play(FadeIn(frame), FadeIn(dots), run_time=0.4)
        c = corr([p["test"] for p in P], [p["fresh"] for p in P])
        r = VGroup(Text(f"correlation: {c:.2f}", font_size=28, color=NOISE_C),
                   Text("100 questions: each score ± about 10 points", font_size=20, color=GREY_A),
                   Text("most of the spread is noise:", font_size=20, color=GREY_A),
                   Text("the best on the test was the luckiest draw", font_size=20, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.7, 0.4, 0])
        self.at("correlation")
        self.play(FadeIn(r[0]), run_time=0.3)
        self.at("10")
        self.play(FadeIn(r[1]), run_time=0.3)
        self.at("noise")
        self.play(FadeIn(r[2:]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. best of k
    def bestk(self):
        self.section(6)
        self.clear_stage()
        C = O["best_of_k"]
        ks = [c["k"] for c in C]
        ax = Axes(x_range=[0, len(ks) - 1, 1], y_range=[0.55, 0.7, 0.05], x_length=7.0, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([-1.4, -0.3, 0])
        xl = VGroup(*[Text(str(k), font_size=16, color=GREY_B).next_to(ax.c2p(i, 0.55), DOWN, buff=0.1) for i, k in enumerate(ks)])
        yl = VGroup(*[Text(f"{round(v * 100)}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0.55, 0.6, 0.65, 0.7)])
        xt = Text("prompts tried (choose the best on the test)", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.12)
        self.play(FadeIn(VGroup(ax, xl, yl, xt)), run_time=0.4)
        lt = VMobject(color=SCORE_C, stroke_width=4).set_points_as_corners([ax.c2p(i, c["test_of_chosen"]) for i, c in enumerate(C)])
        lf = VMobject(color=GOOD, stroke_width=4).set_points_as_corners([ax.c2p(i, c["fresh_of_chosen"]) for i, c in enumerate(C)])
        leg = VGroup(Text("its test score (what gets reported)", font_size=18, color=SCORE_C), Text("its score on fresh questions", font_size=18, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.2, 1.8, 0])
        self.play(Create(lt), Create(lf), FadeIn(leg), run_time=0.8)
        gaps = VGroup()
        for i, c in enumerate(C):
            if c["k"] in (1, 10, 40):
                gaps.add(VGroup(Line(ax.c2p(i, c["fresh_of_chosen"]), ax.c2p(i, c["test_of_chosen"]), color=BAD, stroke_width=3),
                                Text(f"+{100 * c['gap']:.0f}", font_size=18, color=BAD).next_to(ax.c2p(i, (c["test_of_chosen"] + c["fresh_of_chosen"]) / 2), RIGHT, buff=0.1)))
        for g, cue in zip(gaps, ("one", "10", "40")):
            self.at(cue)
            self.play(FadeIn(g), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("choosing by the test score uses up the test", font_size=28, color=BAD),
                       Text("make choices on a separate validation set", font_size=28, color=GOOD),
                       Text("look at the test once; say how many things you tried", font_size=26, color=SCORE_C)).arrange(DOWN, buff=0.45)
        for it, cue in zip(items, ("uses", "validation", "once")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("best")
        self.play(Create(hl), run_time=0.2)
        self.at("fresh")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. outro
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

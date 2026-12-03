"""Evaluating LLMs, Hands-On, episode 12 — Pass at k.

Render from the repo root:  ./render.sh evals e12
Numbers come from code/e12_pass_at_k (passk.json, tasks.py).
"""
import json
import random
import sys

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e12_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

sys.path.insert(0, "code/e12_pass_at_k")
from tasks import TASKS  # noqa: E402

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 12"
P = json.load(open("code/e12_pass_at_k/passk.json"))
S = P["summary"]
KS = ["1", "2", "5", "10", "20"]
TC = {"T=0.2": MODEL_C, "T=0.8": SCORE_C, "T=1.2": BAD}
CODE = """from math import comb
def estimate(n, c, k):               # n samples, c of them pass
    return 1 - comb(n - c, k) / comb(n, k)"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class PassKVideo(VoicedScene):
    VIDEO = "e12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.greedy()      # 3
        self.tries()       # 4
        self.temps()       # 5
        self.estimator()   # 6
        self.noise()       # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        tries = VGroup()
        for i, ok in enumerate((False, False, True, False)):
            b = RoundedRectangle(width=1.6, height=1.0, corner_radius=0.12, color=GOOD if ok else BAD)
            tries.add(VGroup(b, Text(f"try {i + 1}\n{'pass' if ok else 'fail'}", font_size=20, color=GOOD if ok else BAD, line_spacing=0.8).move_to(b)))
        tries.arrange(RIGHT, buff=0.4).move_to([0, 0.8, 0])
        self.at("once")
        self.play(LaggedStart(*[FadeIn(t) for t in tries], lag_ratio=0.25), run_time=1.0)
        d = Text("pass@k = the chance that at least one of k tries passes the tests", font_size=26, color=SCORE_C).move_to([0, -1.2, 0])
        self.at("chance")
        self.play(FadeIn(d), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        name, prompt, tests = TASKS[0]
        t = Text(prompt.strip() + "\n\n" + "\n".join(f"assert {c} == {w!r}" for c, w in tests), font=MONO, font_size=17, color=GREY_A, line_spacing=0.8)
        t.scale_to_fit_width(min(t.width, 6.6)).move_to([-3.1, 0.6, 0])
        box = SurroundingRectangle(t, color=GREY_D, buff=0.2)
        self.at("wrote")
        self.play(FadeIn(t), Create(box), run_time=0.5)
        facts = VGroup(Text(f"{len(TASKS)} functions, with unit tests", font_size=22, color=GREY_A),
                       Text(f"Qwen2.5-0.5B: {P['n']} samples per task", font_size=22, color=MODEL_C),
                       Text("at temperature 0.2, 0.8, 1.2", font_size=22, color=MODEL_C),
                       Text("every sample runs in a sandbox", font_size=22, color=CHECK_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.7, 0.6, 0])
        self.at("20")
        self.play(FadeIn(facts[:3]), run_time=0.4)
        self.at("sandbox")
        self.play(FadeIn(facts[3]), run_time=0.3)
        self.end_section()

    def axes(self):
        ax = Axes(x_range=[0, 4, 1], y_range=[0, 1, 0.25], x_length=7.0, y_length=4.2, tips=False, axis_config={"color": GREY_C}).move_to([-1.4, -0.3, 0])
        xl = VGroup(*[Text(k, font_size=16, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.1) for i, k in enumerate(KS)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.25, 0.5, 0.75, 1)])
        xt = Text("k (tries)", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.12)
        yt = Text("pass@k", font_size=16, color=GREY_B).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
        return ax, VGroup(ax, xl, yl, xt, yt)

    def curve(self, ax, T):
        pts = [ax.c2p(i, S[T][k]["unbiased"]) for i, k in enumerate(KS)]
        return VGroup(VMobject(color=TC[T], stroke_width=4).set_points_as_corners(pts), *[Dot(p, color=TC[T], radius=0.06) for p in pts])

    # ------------------------------------------------------------------ 3. greedy
    def greedy(self):
        self.section(3)
        self.clear_stage()
        base_y, unit = -2.0, 4.0
        items = [("most likely answer\n(greedy)", S["greedy"], GREY_B), ("one try at\ntemperature 0.2", S["T=0.2"]["1"]["unbiased"], MODEL_C)]
        g = VGroup()
        for k, (lab, v, col) in enumerate(items):
            x = -1.4 + k * 2.8
            r = Rectangle(width=1.4, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v), font_size=24, color=col).next_to(r, UP, buff=0.08), Text(lab, font_size=17, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        bl = Line([-2.6, base_y, 0], [2.6, base_y, 0], color=GREY_C)
        self.at("53")
        self.play(Create(bl), FadeIn(g[0]), run_time=0.4)
        self.at("57")
        self.play(FadeIn(g[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. more tries
    def tries(self):
        self.section(4)
        self.clear_stage()
        ax, fr = self.axes()
        self.ax = ax
        self.play(FadeIn(fr), run_time=0.4)
        c = self.curve(ax, "T=0.2")
        lab = Text("temperature 0.2", font_size=18, color=MODEL_C).next_to(c[-1], RIGHT, buff=0.2)
        self.at("help")
        self.play(Create(c[0]), FadeIn(c[1:]), FadeIn(lab), run_time=0.8)
        self.at("84")
        self.play(Indicate(c[4]), run_time=0.5)
        self.c02, self.l02, self.fr = c, lab, fr
        self.end_section()

    # ------------------------------------------------------------------ 5. temperature
    def temps(self):
        self.section(5)
        ax = self.ax
        c08, c12 = self.curve(ax, "T=0.8"), self.curve(ax, "T=1.2")
        leg = VGroup(*[Text(f"temperature {t[2:]}", font_size=18, color=TC[t]) for t in ("T=0.2", "T=0.8", "T=1.2")]).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.6, 0.0, 0])
        self.at("variety")
        self.play(FadeOut(self.l02), FadeIn(leg), run_time=0.3)
        self.at("41")
        self.play(Create(c08[0]), FadeIn(c08[1:]), run_time=0.8)
        n = VGroup(Text(f"k = 1:  {pct(S['T=0.2']['1']['unbiased'])} vs {pct(S['T=0.8']['1']['unbiased'])}", font_size=18, color=GREY_A),
                   Text(f"k = 10: {pct(S['T=0.2']['10']['unbiased'])} vs {pct(S['T=0.8']['10']['unbiased'])}", font_size=18, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.6, -1.6, 0])
        self.at("86")
        self.play(FadeIn(n), run_time=0.3)
        self.at("apart")
        self.play(Create(c12[0]), FadeIn(c12[1:]), run_time=0.6)
        d = Text("the best temperature depends on k", font_size=22, color=SCORE_C).to_edge(UP, buff=0.4)
        self.at("depends")
        self.play(FadeIn(d), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. estimator
    def estimator(self):
        self.section(6)
        self.clear_stage()
        f1 = VGroup(Text("unbiased:", font_size=22, color=GOOD), Text("1 − C(n − c, k) / C(n, k)", font=MONO, font_size=24, color=GOOD)).arrange(RIGHT, buff=0.3)
        f2 = VGroup(Text("naive:", font_size=22, color=BAD), Text("1 − (1 − c/n)^k", font=MONO, font_size=24, color=BAD)).arrange(RIGHT, buff=0.3)
        fs = VGroup(f1, f2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([-2.6, 1.6, 0])
        n = Text("n = 20 samples, c pass; k tries drawn without replacement", font_size=17, color=GREY_B).next_to(fs, DOWN, buff=0.25)
        self.at("count")
        self.play(FadeIn(f1), FadeIn(n), run_time=0.5)
        self.at("simpler")
        self.play(FadeIn(f2), run_time=0.4)
        base_y, unit = -2.4, 3.0
        g = VGroup()
        T = "T=1.2"
        for j, (lab, key, col) in enumerate((("unbiased", "unbiased", GOOD), ("naive", "naive", BAD))):
            v = S[T]["10"][key]
            x = 2.6 + j * 1.8
            r = Rectangle(width=1.1, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v), font_size=22, color=col).next_to(r, UP, buff=0.08), Text(lab, font_size=16, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
        ht = Text("pass@10 at temperature 1.2", font_size=18, color=GREY_A).move_to([3.5, 0.2, 0])
        bl = Line([1.8, base_y, 0], [5.2, base_y, 0], color=GREY_C)
        self.at("44")
        self.play(FadeIn(ht), Create(bl), FadeIn(g), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. noise
    def noise(self):
        self.section(7)
        self.clear_stage()
        rng = random.Random(0)
        T = "T=0.8"
        draws = [sum(rng.choice(t[T]) for t in P["tasks"]) / len(P["tasks"]) for _ in range(1000)]
        vals = sorted(set(round(d, 4) for d in draws))
        counts = {v: sum(1 for d in draws if round(d, 4) == v) for v in vals}
        line = NumberLine(x_range=[0.1, 0.7, 0.1], length=10, color=GREY_C).move_to([0, -2.0, 0])
        labs = VGroup(*[Text(f"{int(round(v * 100))}%", font_size=15, color=GREY_B).next_to(line.n2p(v), DOWN, buff=0.12) for v in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7)])
        bars = VGroup(*[Rectangle(width=0.28, height=c * 0.017, stroke_width=0, fill_color=NOISE_C, fill_opacity=0.85).move_to(line.n2p(v), aligned_edge=DOWN) for v, c in counts.items()])
        t = Text("pass@1 at temperature 0.8 from one sample per task (1,000 different draws)", font_size=20, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("single")
        self.play(FadeIn(t), Create(line), FadeIn(labs), run_time=0.4)
        self.play(FadeIn(bars, lag_ratio=0.05), run_time=0.8)
        r = Text(f"5th–95th percentile: {pct(S[T]['1']['one_draw_p5'])} to {pct(S[T]['1']['one_draw_p95'])}   (all 20 samples: {pct(S[T]['1']['unbiased'])})", font_size=20, color=NOISE_C).move_to([0, 2.3, 0])
        self.at("30")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("say which k and which temperature", font_size=28, color=SCORE_C),
                       Text("compare models at the same k", font_size=28, color=GREY_A),
                       Text("sample more than k per task; use the unbiased estimator", font_size=26, color=GOOD)).arrange(DOWN, buff=0.45)
        for it, cue in zip(items, ("say", "compare", "sample")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("unbiased")
        self.play(Create(hl), run_time=0.2)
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

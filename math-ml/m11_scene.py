"""Math for Machine Learning, Properly, episode 11 — Expectation and Variance.

Render from the repo root:  ./render.sh math-ml m11
Numbers: code/m11_expectation_variance/results.json (init.py). The exact distribution of the sum of 10 dice (drawn in
section 3) is computed here by convolution; it is arithmetic, not an experiment.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m11_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 11"
R = json.loads((Path(__file__).parent / "code/m11_expectation_variance/results.json").read_text())
CODE = """n = 768
W = torch.randn(n, n) * (2 / n) ** 0.5   # He
x = torch.relu(x @ W)"""


def sum_dist(k):
    p = np.ones(6) / 6
    d = np.array([1.0])
    for _ in range(k):
        d = np.convolve(d, p)
    return np.arange(k, 6 * k + 1), d


class VarianceVideo(VoicedScene):
    VIDEO = "m11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.expect()      # 2
        self.variance()    # 3
        self.neuron()      # 4
        self.stacks()      # 5-6
        self.defaults()    # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        rng = np.random.default_rng(3)
        vals = rng.standard_normal((5, 7)) / np.sqrt(768)
        grid = VGroup(*[Text(f"{v:+.3f}", font=MONO, font_size=22, color=GREY_A) for v in vals.flatten()]).arrange_in_grid(5, 7, buff=(0.35, 0.25))
        grid.move_to([0, 0.5, 0])
        self.play(FadeIn(grid, lag_ratio=0.01), run_time=1.0)
        t = Text("why these sizes?", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.8)
        self.at("specific")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def expect(self):
        self.section(2)
        self.clear_stage()
        d = R["dice"]
        dice = VGroup(*[VGroup(RoundedRectangle(width=0.8, height=0.8, corner_radius=0.12, color=WHITE),
                               Text(str(i), font_size=30)) for i in range(1, 7)]).arrange(RIGHT, buff=0.3).move_to([0, 1.8, 0])
        self.at("average")
        self.play(FadeIn(dice, lag_ratio=0.1), run_time=0.6)
        e1 = Text(f"E[one die] = (1 + 2 + … + 6) / 6 = {d['mean']}", font_size=28, color=YELLOW).move_to([0, 0.4, 0])
        self.at("3")
        self.play(FadeIn(e1), run_time=0.4)
        e2 = Text("E[a + b] = E[a] + E[b]   always", font=MONO, font_size=28).move_to([0, -0.8, 0])
        self.at("add")
        self.play(FadeIn(e2), run_time=0.4)
        e3 = Text(f"E[sum of 10 dice] = 10 × {d['mean']} = {d['sum10_mean']:g}", font_size=28, color=GREEN_B).move_to([0, -2.0, 0])
        self.at("35")
        self.play(FadeIn(e3), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def variance(self):
        self.section(3)
        self.clear_stage()
        d = R["dice"]
        f = Text("Var = average of (value − mean)²", font_size=26).to_edge(UP, buff=0.5)
        self.at("spread")
        self.play(FadeIn(f), run_time=0.4)
        b1 = VGroup(*[Rectangle(width=0.4, height=2.0, fill_color=BLUE_C, fill_opacity=0.8, stroke_width=0) for _ in range(6)]
                    ).arrange(RIGHT, buff=0.08).move_to([-4.0, -0.5, 0], aligned_edge=DOWN)
        l1 = Text(f"one die: Var {d['var']:.2f}", font_size=24, color=BLUE_B).next_to(b1, DOWN, buff=0.3)
        self.at("one")
        self.play(FadeIn(b1, lag_ratio=0.1), FadeIn(l1), run_time=0.6)
        xs, p = sum_dist(10)
        bars = VGroup(*[Rectangle(width=0.11, height=float(25 * pr), fill_color=GREEN_C, fill_opacity=0.85, stroke_width=0)
                        for pr in p]).arrange(RIGHT, buff=0.01).move_to([2.6, -0.5, 0], aligned_edge=DOWN)
        l2 = Text(f"sum of 10: Var 10 × {d['var']:.2f} = {d['sum10_var']:.1f}", font_size=24, color=GREEN_B).next_to(bars, DOWN, buff=0.3)
        self.at("independent")
        self.play(FadeIn(bars, lag_ratio=0.01), run_time=0.8)
        self.at("10")
        self.play(FadeIn(l2), run_time=0.4)
        l3 = Text(f"simulated: {d['sim_sum10_var']:.2f}", font_size=22, color=GREY_A).next_to(l2, DOWN, buff=0.15)
        self.at("simulation")
        self.play(FadeIn(l3), run_time=0.3)
        l4 = Text(f"average of 10 dice: Var {d['var']:.2f} / 10 = {d['avg10_var']:.3f}", font_size=24, color=YELLOW).move_to([0, 2.3, 0])
        self.at("averaging")
        self.play(FadeIn(l4), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def neuron(self):
        self.section(4)
        self.clear_stage()
        ne = R["neuron"]
        f = Text("w · x = w₁x₁ + w₂x₂ + … + w₇₆₈x₇₆₈", font=MONO, font_size=28).to_edge(UP, buff=0.6)
        self.at("neuron")
        self.play(FadeIn(f), run_time=0.4)
        s = Text("each term: variance 1   →   sum: variance 768", font_size=24, color=GREY_A).next_to(f, DOWN, buff=0.3)
        self.at("variances")
        self.play(FadeIn(s), run_time=0.4)
        ax = Axes(x_range=[-80, 80, 20], y_range=[0, 0.45, 0.1], x_length=11, y_length=3.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to([0, -1.4, 0])
        g = lambda sd: (lambda x: np.exp(-x * x / (2 * sd * sd)) / (sd * np.sqrt(2 * np.pi)))
        wide = ax.plot(lambda x: g(ne["std"])(x) * 8, x_range=[-80, 80], color=RED_C, stroke_width=4)
        lw = Text(f"spread {ne['std']:.1f}  (height ×8)", font_size=24, color=RED_C).next_to(ax.c2p(40, 0.12), UP, buff=0.1)
        self.add(ax)
        self.at("square")
        self.play(Create(wide), FadeIn(lw), run_time=0.8)
        narrow = ax.plot(lambda x: g(ne["std_scaled"])(x), x_range=[-5, 5, 0.05], color=GREEN_C, stroke_width=4, use_smoothing=False)
        ln = Text(f"weights × 1/√n: spread {ne['std_scaled']:.2f}", font_size=24, color=GREEN_C).next_to(ax.c2p(-40, 0.3), UP, buff=0.1)
        self.at("scale")
        self.play(Create(narrow), FadeIn(ln), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def stacks(self):
        self.section(5)
        self.clear_stage()
        st = R["stacks"]
        ax = Axes(x_range=[0, 20, 5], y_range=[-3, 2, 1], x_length=8, y_length=5, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.0, -0.3, 0])
        xl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(v, -3), DOWN, buff=0.1) for v in (0, 5, 10, 15, 20)])
        yl = VGroup(*[Text(lab, font_size=18, color=GREY_B).next_to(ax.c2p(0, e), LEFT, buff=0.1)
                      for e, lab in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"))])
        xt = Text("layer", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("size of the signal (log)", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)

        def curve(key, col):
            ys = np.log10(np.clip(st[key], 1e-3, 1e3))
            return VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(i, y) for i, y in enumerate(ys)])

        def lab(text, col, y):
            return Text(text, font_size=20, color=col).move_to([4.5, y, 0])

        self.at("stack")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.6)
        c1 = curve("linear s=1", WHITE)
        self.at("exactly")
        self.play(Create(c1), FadeIn(lab(f"1/√n: {st['linear s=1'][-1]:.2f}", WHITE, 2.2)), run_time=0.8)
        c2 = curve("linear s=0.8", BLUE_C)
        self.at("8")
        self.play(Create(c2), FadeIn(lab(f"0.8/√n: {st['linear s=0.8'][-1]:.3f}", BLUE_C, 1.6)), run_time=0.8)
        c3 = curve("linear s=1.25", RED_C)
        self.at("25")
        self.play(Create(c3), FadeIn(lab(f"1.25/√n: {st['linear s=1.25'][-1]:.0f}", RED_C, 1.0)), run_time=0.8)
        self.end_section()

        self.section(6)
        self.play(*[m.animate.set_stroke(opacity=0.25) for m in (c1, c2, c3)], run_time=0.3)
        c4 = curve("relu s=1", ORANGE)
        self.at("zeros")
        self.play(Create(c4), FadeIn(lab(f"ReLU, 1/√n: {st['relu s=1'][-1]:.4f}", ORANGE, 0.0)), run_time=0.9)
        c5 = curve("relu s=sqrt2 (He)", GREEN_C)
        self.at("multiply")
        self.play(Create(c5), FadeIn(lab(f"ReLU, √2/√n (He): {st['relu s=sqrt2 (He)'][-1]:.2f}", GREEN_C, -0.6)), run_time=0.9)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def defaults(self):
        self.section(7)
        self.clear_stage()
        td = R["torch_default"]
        ax = Axes(x_range=[0, 20, 5], y_range=[-8, 0, 2], x_length=8, y_length=4.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.0, -0.6, 0])
        xl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(v, -8), DOWN, buff=0.1) for v in (0, 10, 20)])
        yl = VGroup(*[Text(f"1e{e}" if e else "1", font_size=18, color=GREY_B).next_to(ax.c2p(0, e), LEFT, buff=0.1) for e in (-8, -6, -4, -2, 0)])
        h = Text(f"PyTorch default Linear: weight std 1/√(3n) = {td['weight_std']:.4f}   (He: {td['he_std']:.4f})", font_size=22).to_edge(UP, buff=0.5)
        self.at("default")
        self.play(FadeIn(h), Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.6)
        cnb = VMobject(color=BLUE_C, stroke_width=4).set_points_as_corners([ax.c2p(i, np.log10(v)) for i, v in enumerate(td["rms_no_bias"])])
        cb = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([ax.c2p(i, np.log10(v)) for i, v in enumerate(td["rms"])])
        l1 = Text(f"the input's signal: {td['rms_no_bias'][-1]:.0e}", font_size=20, color=BLUE_C).move_to([4.3, -2.2, 0])
        l2 = Text(f"with biases: {td['rms'][-1]:.3f}", font_size=20, color=YELLOW).move_to([4.3, 0.2, 0])
        self.at("fades")
        self.play(Create(cnb), FadeIn(l1), run_time=1.0)
        self.at("biases")
        self.play(Create(cb), FadeIn(l2), run_time=0.8)
        t = Text("→ normalisation layers", font_size=22, color=GREEN_B).move_to([4.3, -3.2, 0])
        self.at("normalization")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=32)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("draw")
        self.play(Create(hl), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

"""Math for Machine Learning, Properly, episode 13 — Bayes' Rule.

Render from the repo root:  ./render.sh math-ml m13
Numbers: code/m13_bayes/results.json (bayes.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m13_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 13"
R = json.loads((Path(__file__).parent / "code/m13_bayes/results.json").read_text())
CODE = """# MAP with a Gaussian prior = ridge regression
w = np.linalg.solve(X.T @ X / n + lam * np.eye(d), X.T @ y / n)

# the same weights by gradient descent with weight decay
w -= lr * (X.T @ (X @ w - y) / n + lam * w)"""


class BayesVideo(VoicedScene):
    VIDEO = "m13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.rule()        # 2
        self.coin()        # 3
        self.bigram()      # 4
        self.gauss()       # 5
        self.ridge()       # 6-7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t1 = Text("maximum likelihood: trust the data completely", font_size=28).move_to([0, 0.8, 0])
        self.at("trusts")
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text("Bayes: also weigh what you believed before", font_size=28, color=YELLOW).move_to([0, -0.3, 0])
        self.at("weighs")
        self.play(FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def rule(self):
        self.section(2)
        self.clear_stage()
        f = Text("posterior  ∝  prior  ×  likelihood", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        self.at("posterior")
        self.play(FadeIn(f), run_time=0.5)
        g = Text("P(θ | data)  ∝  P(θ)  ×  P(data | θ)", font=MONO, font_size=30).move_to([0, -0.5, 0])
        self.at("believe")
        self.play(FadeIn(g), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def coin(self):
        self.section(3)
        self.clear_stage()
        c = R["coin"]
        ax = Axes(x_range=[0, 1, 0.1], y_range=[0, 2.6, 0.5], x_length=6.4, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to([-3.4, -0.4, 0])
        xl = VGroup(*[Text(f"{v:g}", font_size=18, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 0.5, 0.8, 1)])
        xt = Text("p = probability of heads", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        hdr = Text("H H H   (3 heads in 3)", font=MONO, font_size=26).to_edge(UP, buff=0.4)
        self.at("coin")
        self.play(FadeIn(hdr), Create(ax), FadeIn(xl), FadeIn(xt), run_time=0.6)
        lik = ax.plot_line_graph(c["p"], [v * 2.4 for v in c["lik"]], add_vertex_dots=False, line_color=RED_C, stroke_width=4)
        ml = Text("maximum likelihood:\np = 1, tails impossible", font_size=22, color=RED_C, line_spacing=0.9).move_to([3.7, 1.8, 0])
        self.at("impossible")
        self.play(Create(lik), FadeIn(ml), run_time=0.7)
        pr = ax.plot_line_graph(c["p"], c["prior_pdf"], add_vertex_dots=False, line_color=BLUE_C, stroke_width=4)
        pl = Text("prior: roughly fair\nBeta(2, 2)", font_size=22, color=BLUE_C, line_spacing=0.9).move_to([3.7, 0.5, 0])
        self.at("fair")
        self.play(Create(pr), FadeIn(pl), run_time=0.7)
        po = ax.plot_line_graph(c["p"], c["post_pdf"], add_vertex_dots=False, line_color=YELLOW, stroke_width=5)
        mp = DashedLine(ax.c2p(c["map"], 0), ax.c2p(c["map"], 2.5), color=YELLOW)
        pol = Text(f"posterior Beta(5, 2)\nmost probable p = {c['map']:.1f}", font_size=22, color=YELLOW, line_spacing=0.9).move_to([3.7, -0.8, 0])
        self.at("probable")
        self.play(Create(po), Create(mp), FadeIn(pol), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def bigram(self):
        self.section(4)
        self.clear_stage()
        rows = R["bigram"]
        ax = Axes(x_range=[0, 4, 1], y_range=[2.48, 2.495, 0.005], x_length=7.4, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.0, -0.4, 0])
        xl = VGroup(*[Text(lab, font_size=18, color=GREY_B).next_to(ax.c2p(e + 3, 2.48), DOWN, buff=0.1)
                      for e, lab in ((-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"))])
        yl = VGroup(*[Text(f"{v:.3f}", font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (2.48, 2.485, 2.49, 2.495)])
        xt = Text("prior strength α (add-α smoothing)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("held-out loss", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        h = Text("Shakespeare bigrams: a Dirichlet prior = add-α smoothing", font_size=24).to_edge(UP, buff=0.4)
        self.at("smoothing")
        self.play(FadeIn(h), Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.6)
        dots = VGroup(*[Dot(ax.c2p(np.log10(r["alpha"]) + 3, r["held"]), color=YELLOW, radius=0.08) for r in rows])
        line = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners([d.get_center() for d in dots])
        labs = {a: Text(f"{r['held']:.3f}", font_size=18, color=YELLOW).next_to(dots[i], UP, buff=0.1)
                for i, (a, r) in enumerate((r["alpha"], r) for r in rows)}
        self.at("001")
        self.play(FadeIn(dots[0]), FadeIn(labs[0.001]), run_time=0.3)
        self.at("around")
        self.play(Create(line), FadeIn(dots[1:]), FadeIn(labs[1.0]), run_time=1.0)
        self.at("5")
        self.play(FadeIn(labs[5.0]), run_time=0.3)
        t = Text("too weak: overfits\ntoo strong: drowns the data", font_size=22, color=GREY_A, line_spacing=0.9).move_to([4.4, 1.0, 0])
        self.at("overfits")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def gauss(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 0.45, 0.1], x_length=6, y_length=3, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to([-3.4, 0.6, 0])
        bell = ax.plot(lambda x: np.exp(-x * x / 2) / np.sqrt(2 * np.pi), x_range=[-3, 3], color=BLUE_C, stroke_width=4)
        lab = Text("prior on a weight: centred on 0", font_size=22, color=BLUE_C).next_to(ax, DOWN, buff=0.25)
        self.at("bell")
        self.play(Create(ax), Create(bell), FadeIn(lab), run_time=0.7)
        f1 = Text("log prior = −w² / 2σ² + const", font=MONO, font_size=24).move_to([3.0, 1.4, 0])
        self.at("log")
        self.play(FadeIn(f1), run_time=0.4)
        f2 = Text("most probable w minimises\nloss + λ · |w|²", font_size=28, color=YELLOW, line_spacing=0.9).move_to([3.0, 0.0, 0])
        self.at("minimize")
        self.play(FadeIn(f2), run_time=0.4)
        f3 = Text("= weight decay", font_size=30, color=GREEN_B).move_to([3.0, -1.4, 0])
        self.at("decay")
        self.play(FadeIn(f3), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def ridge(self):
        self.section(6)
        self.clear_stage()
        rg = R["ridge"]
        rows = rg["rows"]
        h = Text(f"token length from its GPT-2 embedding: {rg['train_n']:,} training examples, 768 weights", font_size=22).to_edge(UP, buff=0.4)
        self.at("predict")
        self.play(FadeIn(h), run_time=0.4)
        ax = Axes(x_range=[0, len(rows) - 1, 1], y_range=[0, 9, 2], x_length=7.0, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.6, -0.5, 0])
        xl = VGroup(*[Text(f"{r['lambda']:g}", font_size=18, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.1) for i, r in enumerate(rows)])
        xt = Text("λ (prior strength = weight decay)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("mean squared error", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        yl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 2, 4, 6, 8)])
        mean = DashedLine(ax.c2p(0, rg["predict_mean_mse"]), ax.c2p(len(rows) - 1, rg["predict_mean_mse"]), color=GREY_B)
        ml = Text(f"guess the average: {rg['predict_mean_mse']:.2f}", font_size=18, color=GREY_B).next_to(mean, UP, buff=0.05).align_to(mean, RIGHT)
        self.play(Create(ax), FadeIn(xl), FadeIn(xt), FadeIn(yt), FadeIn(yl), Create(mean), FadeIn(ml), run_time=0.6)
        tr = [Dot(ax.c2p(i, r["train_mse"]), color=BLUE_C) for i, r in enumerate(rows)]
        te = [Dot(ax.c2p(i, r["test_mse"]), color=YELLOW, radius=0.09) for i, r in enumerate(rows)]
        trl = VMobject(color=BLUE_C, stroke_width=3).set_points_as_corners([d.get_center() for d in tr])
        tel = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([d.get_center() for d in te])
        l0 = Text(f"no prior: train {rows[0]['train_mse']:.2f}, test {rows[0]['test_mse']:.2f}", font_size=19, color=RED_B).move_to([4.4, 1.6, 0])
        leg = VGroup(Text("● training", font_size=19, color=BLUE_C), Text("● test", font_size=19, color=YELLOW)).arrange(RIGHT, buff=0.4).move_to([4.4, 2.3, 0])
        self.at("training")
        self.play(FadeIn(tr[0]), FadeIn(leg), run_time=0.3)
        self.at("test")
        self.play(FadeIn(te[0]), FadeIn(l0), run_time=0.4)
        best = min(range(len(rows)), key=lambda i: rows[i]["test_mse"])
        lb = Text(f"λ {rows[best]['lambda']:g}: test {rows[best]['test_mse']:.2f}", font_size=19, color=YELLOW).move_to([4.4, 0.9, 0])
        lw = Text(f"weights: {rows[0]['w_norm']:.0f} → {rows[best]['w_norm']:.0f}", font_size=19, color=GREY_A).move_to([4.4, 0.3, 0])
        self.at("drops")
        self.play(Create(trl), Create(tel), *[FadeIn(d) for d in tr[1:] + te[1:]], FadeIn(lb), run_time=1.2)
        self.at("shrink")
        self.play(FadeIn(lw), run_time=0.3)
        self.end_section()

        self.section(7)
        ls = Text(f"λ 1: test {rows[-1]['test_mse']:.2f}", font_size=19, color=RED_B).move_to([4.4, -0.4, 0])
        self.at("strong")
        self.play(FadeIn(ls), Indicate(te[-1]), run_time=0.6)
        g = Text(f"gradient descent + weight decay\n= the Bayes formula\n(weights differ by {rg['gd_vs_closed_form']:.0e})",
                 font_size=19, color=GREEN_B, line_spacing=0.9).move_to([4.4, -1.6, 0])
        self.at("lands")
        self.play(FadeIn(g), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("solve")
        self.play(Create(hl), run_time=0.2)
        self.at("gradient")
        self.play(highlight(hl, code, 4), run_time=0.2)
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

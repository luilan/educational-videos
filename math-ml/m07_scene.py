"""Math for Machine Learning, Properly, episode 7 — Gradient Descent, Properly.

Render from the repo root:  ./render.sh math-ml m07
Numbers: code/m07_gradient_descent/results.json (gd.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m07_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 7"
R = json.loads((Path(__file__).parent / "code/m07_gradient_descent/results.json").read_text())
CODE = """H = X.T @ X / n                      # curvature of the loss
lmax = np.linalg.eigvalsh(H)[-1]     # steepest direction
lr = 0.99 * 2 / lmax                 # just inside the limit
for step in range(1000):
    w -= lr * X.T @ (X @ w - y) / n"""


class GDVideo(VoicedScene):
    VIDEO = "m07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.one_d()       # 2
        self.bowl()        # 3
        self.conditions()  # 4
        self.sweep()       # 5
        self.real()        # 6
        self.test()        # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def parabola(self, center, w=5.0, h=3.0):
        ax = Axes(x_range=[-2, 2, 1], y_range=[0, 2, 1], x_length=w, y_length=h, tips=False,
                  axis_config={"color": GREY_D, "include_ticks": False}).move_to(center)
        return ax, ax.plot(lambda x: 0.5 * x * x, x_range=[-2, 2], color=BLUE_C, stroke_width=4)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        ax, curve = self.parabola([0, 0.3, 0], 7, 4)
        self.play(Create(ax), Create(curve), run_time=0.6)
        dot = Dot(ax.c2p(-1.8, 1.62), color=YELLOW, radius=0.12)
        self.add(dot)
        self.at("step")
        x = -1.8
        for _ in range(3):
            x = x - 0.5 * x
            self.play(dot.animate.move_to(ax.c2p(x, 0.5 * x * x)), run_time=0.4)
        t = Text("how big a step?", font_size=32, color=YELLOW).to_edge(DOWN, buff=0.6)
        self.at("how")
        self.play(FadeIn(t), run_time=0.4)
        t2 = Text("the limit is set by the curvature", font_size=26).next_to(t, UP, buff=0.3)
        self.at("boundary")
        self.play(FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def one_d(self):
        self.section(2)
        self.clear_stage()
        ax, curve = self.parabola([-3.6, 0.4, 0], 6.0, 3.6)
        lab = Text("f(x) = ½ x²   ·   x ← x − lr · x = (1 − lr) x", font_size=24).to_edge(UP, buff=0.5)
        self.at("parabola")
        self.play(Create(ax), Create(curve), FadeIn(lab), run_time=0.6)
        rows = VGroup()
        cols = {"0.5": GREEN_C, "1.0": GREEN_B, "1.9": GOLD, "2.1": RED_C}
        for i, lr in enumerate(("0.5", "1.0", "1.9", "2.1")):
            xs = R["one_d"][lr][:6]
            rows.add(Text(f"lr {float(lr):.1f}:  " + "  ".join(f"{v:+.2f}" for v in xs), font=MONO, font_size=20, color=cols[lr]))
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([2.9, 0.5, 0])

        def hop(lr, n=6):
            xs = [v * 1.4 for v in R["one_d"][lr][:n]]
            d = Dot(ax.c2p(xs[0], 0.5 * xs[0] ** 2), color=cols[lr], radius=0.1)
            self.add(d)
            anims = []
            for a, b in zip(xs, xs[1:]):
                b_ = float(np.clip(b, -2, 2))
                anims.append(d.animate.move_to(ax.c2p(b_, 0.5 * b_ * b_)))
            return d, anims

        self.at("5")
        self.play(FadeIn(rows[0]), run_time=0.3)
        d, an = hop("0.5", 5)
        self.play(Succession(*[AnimationGroup(a, run_time=0.25) for a in an]))
        self.at("lands")
        self.play(FadeIn(rows[1]), FadeOut(d), run_time=0.3)
        self.at("overshoots")
        self.play(FadeIn(rows[2]), run_time=0.3)
        d, an = hop("1.9", 6)
        self.play(Succession(*[AnimationGroup(a, run_time=0.25) for a in an]))
        self.at("grows")
        self.play(FadeIn(rows[3]), FadeOut(d), run_time=0.3)
        d, an = hop("2.1", 4)
        self.play(Succession(*[AnimationGroup(a, run_time=0.25) for a in an]))
        lim = Text("stable only if  lr < 2 / curvature", font_size=28, color=YELLOW).move_to([0, -2.8, 0])
        self.at("limit")
        self.play(FadeIn(lim), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def bowl(self):
        self.section(3)
        self.clear_stage()
        sc = 1.35
        c = np.array([-1.2, -0.4, 0])
        to = lambda p: c + sc * np.array([p[1], p[0], 0])      # flat direction (y) horizontal, steep (x) vertical
        conts = VGroup(*[Ellipse(width=2 * sc * np.sqrt(2 * lv * 10), height=2 * sc * np.sqrt(2 * lv), color=BLUE_D,
                                 stroke_width=2).move_to(c) for lv in (0.05, 0.2, 0.45, 0.8, 1.2)])
        self.at("bowl")
        self.play(Create(conts, lag_ratio=0.1), run_time=0.8)
        top_y = c[1] + sc * np.sqrt(2.4)
        right_x = c[0] + sc * np.sqrt(24)
        lst = Text("steep: curvature 1", font_size=22, color=RED_C).move_to([c[0], top_y + 0.35, 0])
        lfl = Text("flat: curvature 0.1", font_size=22, color=GREEN_C).move_to([c[0] + 3.6, c[1] - sc * np.sqrt(2.4) - 0.35, 0])
        self.at("steep")
        self.play(FadeIn(lst), FadeIn(lfl), run_time=0.6)
        cn = Text("condition number = 1 / 0.1 = 10", font_size=26, color=YELLOW).to_edge(UP, buff=0.4)
        self.at("condition")
        self.play(FadeIn(cn), run_time=0.4)
        path = R["path_kappa10"]["best"]
        pts = [to(p) for p in path]
        line = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.05, color=YELLOW) for p in pts])
        cap = Text("best step 1.82: zigzag across, crawl along", font_size=22, color=GREY_A).move_to([0, -3.3, 0])
        self.at("small")
        self.play(Create(line), FadeIn(dots, lag_ratio=0.1), run_time=2.0)
        self.at("zigzagging")
        self.play(FadeIn(cap), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def conditions(self):
        self.section(4)
        self.clear_stage()
        b = R["bowls"]
        h = Text("steps to cut the loss a million-fold (best fixed step)", font_size=26).to_edge(UP, buff=0.7)
        self.at("million")
        self.play(FadeIn(h), run_time=0.4)
        top = b["100"]["steps_best"]
        bars = VGroup()
        for i, k in enumerate(("1", "10", "100")):
            s = b[k]["steps_best"]
            r = Rectangle(width=1.6, height=max(4.0 * s / top, 0.05), fill_color=interpolate_color(GREEN_C, RED_C, i / 2),
                          fill_opacity=0.9, stroke_width=0).move_to([-3 + 3 * i, -2.4, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(str(s), font_size=26).next_to(r, UP, buff=0.12),
                            Text(f"condition {k}", font_size=20, color=GREY_B).next_to(r, DOWN, buff=0.15)))
        self.at("one")
        self.play(FadeIn(bars[0]), run_time=0.3)
        self.at("35")
        self.play(FadeIn(bars[1]), run_time=0.3)
        self.at("346")
        self.play(FadeIn(bars[2]), run_time=0.3)
        r = Text("each step multiplies the error by (κ − 1)/(κ + 1)", font_size=24, color=YELLOW).next_to(h, DOWN, buff=0.3)
        self.at("speed")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def sweep(self):
        self.section(5)
        self.clear_stage()
        sw = R["sweep_kappa10"]
        ax = Axes(x_range=[0, 2.2, 0.5], y_range=[0, 600, 100], x_length=9, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B}).move_to([-0.3, -0.2, 0])
        xl = VGroup(*[Text(f"{v:g}", font_size=18, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 0.5, 1, 1.5, 2)])
        yl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 200, 400, 600)])
        xt = Text("learning rate", font_size=20, color=GREY_B).next_to(ax, DOWN, buff=0.5)
        yt = Text("steps (condition 10)", font_size=20, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.at("sweep")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.6)
        ok = [s for s in sw if s["steps"]]
        dots = VGroup(*[Dot(ax.c2p(s["lr"], s["steps"]), color=YELLOW, radius=0.07) for s in ok])
        line = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners([d.get_center() for d in dots])
        self.at("569")
        self.play(Create(line), FadeIn(dots, lag_ratio=0.05), run_time=1.6)
        lim = DashedLine(ax.c2p(2, 0), ax.c2p(2, 600), color=RED_C)
        crosses = VGroup(*[Text("×", font_size=30, color=RED_C).move_to(ax.c2p(s["lr"], 560)) for s in sw if not s["steps"]])
        ll = Text("2 / curvature", font_size=20, color=RED_C).next_to(lim, UP, buff=0.1)
        self.at("slows")
        self.play(Indicate(dots[-1]), run_time=0.5)
        self.at("never")
        self.play(Create(lim), FadeIn(crosses), FadeIn(ll), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def real(self):
        self.section(6)
        self.clear_stage()
        r = R["real"]
        t = Text("predict a token's length in characters from its GPT-2 embedding", font_size=26).to_edge(UP, buff=0.7)
        self.at("real")
        self.play(FadeIn(t), run_time=0.4)
        s = Text(f"least squares: {r['n']:,} tokens × {r['d']} features", font_size=22, color=GREY_A).next_to(t, DOWN, buff=0.3)
        self.at("least")
        self.play(FadeIn(s), run_time=0.3)
        h = Text("curvature  H = Xᵀ X / n", font=MONO, font_size=30).move_to([0, 0.6, 0])
        self.at("curvature")
        self.play(FadeIn(h), run_time=0.4)
        e = Text(f"top eigenvalue {r['lmax']:.2f}", font=MONO, font_size=28, color=RED_B).move_to([0, -0.5, 0])
        self.at("5")
        self.play(FadeIn(e), run_time=0.3)
        m = Text(f"largest stable step = 2 / {r['lmax']:.2f} = {r['lr_max']:.3f}", font=MONO, font_size=28, color=YELLOW).move_to([0, -1.6, 0])
        self.at("378")
        self.play(FadeIn(m), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def test(self):
        self.section(7)
        self.clear_stage()
        r = R["real"]
        ax = Axes(x_range=[0, 1000, 250], y_range=[0, 4, 1], x_length=7.4, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.4, -0.2, 0])
        xl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 250, 500, 750, 1000)])
        yl = VGroup(*[Text(lab, font_size=18, color=GREY_B).next_to(ax.c2p(0, e_), LEFT, buff=0.1)
                      for e_, lab in ((0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"))])
        xt = Text("step", font_size=20, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("loss (log)", font_size=20, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.5)
        best = DashedLine(ax.c2p(0, np.log10(r["L_star"])), ax.c2p(1000, np.log10(r["L_star"])), color=GREEN_C, dash_length=0.08)
        bl = Text(f"best possible {r['L_star']:.2f}", font_size=18, color=GREEN_B).next_to(best, UP, buff=0.08).align_to(best, RIGHT)

        def curve(key, col):
            pts = [(0, r["L0"])] + [tuple(p) for p in r["runs"][key]]
            pts = [(s, min(l, 1e4)) for s, l in pts]
            return VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(s, np.log10(l)) for s, l in pts])

        c99 = curve("0.99", YELLOW)
        c101 = curve("1.01", RED_C)
        l99 = Text(f"0.99 × limit → {r['runs']['0.99'][-1][1]:.2f}", font_size=22, color=YELLOW).move_to([4.3, 0.0, 0])
        l101 = Text("1.01 × limit → explodes", font_size=22, color=RED_C).move_to([4.3, 2.2, 0])
        self.at("99")
        self.play(Create(best), FadeIn(bl), Create(c99), run_time=1.2)
        self.play(FadeIn(l99), run_time=0.3)
        self.at("101")
        self.play(Create(c101), run_time=1.2)
        self.play(FadeIn(l101), run_time=0.3)
        b = Text(f"condition number {r['cond'] / 1e6:.0f} million:\nthe last bit is slow", font_size=20, color=GREY_A, line_spacing=0.9).move_to([4.3, -1.3, 0])
        self.at("boundary")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("build")
        self.play(Create(hl), run_time=0.2)
        self.at("largest")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("below")
        self.play(highlight(hl, code, 2), run_time=0.2)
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

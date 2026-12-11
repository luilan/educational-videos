"""Math for Machine Learning, Properly, episode 8 — Momentum and Adam.

Render from the repo root:  ./render.sh math-ml m08
Numbers: code/m08_momentum_adam/results.json (opt.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m08_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 8"
R = json.loads((Path(__file__).parent / "code/m08_momentum_adam/results.json").read_text())
B = R["bowl"]
CODE = """m = b1 * m + (1 - b1) * g
v = b2 * v + (1 - b2) * g**2
m_hat = m / (1 - b1**t)     # bias correction
v_hat = v / (1 - b2**t)
w -= lr * m_hat / (v_hat**0.5 + eps)"""


class AdamVideo(VoicedScene):
    VIDEO = "m08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        self.bowl_setup()  # 1
        self.momentum()    # 2
        self.numbers()     # 3
        self.adam()        # 4
        self.bias()        # 5
        self.by_hand()     # 6
        self.real()        # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    sx, sy = 0.55, 1.3

    def to(self, p):
        return self.c + np.array([self.sx * p[1], self.sy * p[0], 0])     # flat direction horizontal, steep vertical

    def contours(self):
        return VGroup(*[Ellipse(width=2 * self.sx * np.sqrt(200 * lv), height=2 * self.sy * np.sqrt(2 * lv), color=BLUE_D,
                                stroke_width=2).move_to(self.c) for lv in (0.02, 0.08, 0.2, 0.35, 0.5)])

    def path(self, pts, col, n=60):
        pts = [self.to(p) for p in pts[:n]]
        return VMobject(color=col, stroke_width=3).set_points_as_corners(pts)

    # ------------------------------------------------------------------ 1
    def bowl_setup(self):
        self.section(1)
        self.c = np.array([-0.4, 0.2, 0])
        self.conts = self.contours()
        self.play(Create(self.conts, lag_ratio=0.1), run_time=0.8)
        gd = self.path(B["gd"]["path"], GREY_A)
        self.at("zigzags")
        self.play(Create(gd), run_time=2.0)
        lab = Text("plain gradient descent", font_size=22, color=GREY_A).move_to([-4.6, 2.2, 0])
        self.add(lab)
        self.gd = VGroup(gd, lab)
        t = Text("fixes: momentum and Adam", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.at("fixes")
        self.play(FadeIn(t), run_time=0.4)
        self.hook_t = t
        self.end_section()

    # ------------------------------------------------------------------ 2
    def momentum(self):
        self.section(2)
        self.play(FadeOut(self.hook_t), self.gd.animate.set_opacity(0.3), run_time=0.4)
        f = Text("v ← β v + gradient      w ← w − lr · v", font=MONO, font_size=26, color=YELLOW).to_edge(UP, buff=0.4)
        self.at("running")
        self.play(FadeIn(f), run_time=0.4)
        grads = VGroup()
        x0, y0 = -4.2, -2.6
        for i in range(6):
            sgn = 1 if i % 2 == 0 else -1
            st = np.array([x0 + 0.75 * i, y0, 0])
            grads.add(Arrow(st, st + np.array([0.35, 0.8 * sgn, 0]), buff=0, color=GREY_A, stroke_width=4,
                            max_tip_length_to_length_ratio=0.2))
        gl = Text("gradients, step by step", font_size=20, color=GREY_A).next_to(grads, UP, buff=0.15)
        self.at("across")
        self.play(FadeIn(gl), LaggedStart(*[GrowArrow(g) for g in grads], lag_ratio=0.2), run_time=1.4)
        n1 = Text("across: signs flip → cancel", font_size=22, color=RED_B).move_to([3.6, -1.9, 0])
        self.at("cancel")
        self.play(FadeIn(n1), run_time=0.3)
        tot = Arrow(np.array([x0 + 4.8, y0, 0]), np.array([x0 + 4.8 + 6 * 0.35 * 1.0, y0, 0]), buff=0, color=YELLOW, stroke_width=7)
        n2 = Text("along: same sign → add up", font_size=22, color=GREEN_B).move_to([3.6, -2.9, 0])
        self.at("add")
        self.play(GrowArrow(tot), FadeIn(n2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def numbers(self):
        self.section(3)
        self.clear_stage()
        rows = [("gradient descent, best step", B["gd"]["steps"], GREY_A),
                (f"momentum, best (β = {B['heavy_ball']['beta']:.2f})", B["heavy_ball"]["steps"], YELLOW),
                ("momentum, β = 0.9, lr 0.1", B["momentum_0.9"]["steps"], RED_C)]
        h = Text(f"bowl with condition number {B['kappa']}: steps to cut the loss a million-fold", font_size=24).to_edge(UP, buff=0.6)
        self.at("bowl")
        self.play(FadeIn(h), run_time=0.4)
        top = max(r[1] for r in rows)
        bars = VGroup()
        for i, (name, s, col) in enumerate(rows):
            y = 1.2 - 1.4 * i
            r = Rectangle(width=8.0 * s / top, height=0.6, fill_color=col, fill_opacity=0.85, stroke_width=0).move_to([-4.0, y, 0], aligned_edge=LEFT)
            bars.add(VGroup(r, Text(name, font_size=20, color=col).next_to(r, UP, buff=0.08).align_to(r, LEFT),
                            Text(str(s), font_size=24).next_to(r, RIGHT, buff=0.15)))
        self.at("346")
        self.play(FadeIn(bars[0]), run_time=0.4)
        self.at("56")
        self.play(FadeIn(bars[1]), run_time=0.4)
        self.at("598")
        self.play(FadeIn(bars[2]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def adam(self):
        self.section(4)
        self.clear_stage()
        self.c = np.array([-3.6, -0.6, 0])
        self.sx, self.sy = 0.3, 0.9
        conts = self.contours()
        f = VGroup(Text("m ← average of gradients", font=MONO, font_size=22),
                   Text("v ← average of squared gradients", font=MONO, font_size=22),
                   Text("w ← w − lr · m / √v", font=MONO, font_size=24, color=YELLOW)).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.2, 2.2, 0])
        self.at("every")
        self.play(FadeIn(conts), FadeIn(f[0]), run_time=0.5)
        self.at("square")
        self.play(FadeIn(f[1]), run_time=0.3)
        self.at("divides")
        self.play(FadeIn(f[2]), run_time=0.3)
        n = Text("huge or tiny gradients:\neach weight moves about lr", font_size=22, color=GREEN_B, line_spacing=0.9).move_to([3.4, 0.2, 0])
        self.at("huge")
        self.play(FadeIn(n), run_time=0.4)
        rows = {r["lr"]: r["steps"] for r in B["adam"]["rows"]}
        ap = self.path(B["adam"]["path_lr0.3"], GREEN_C)
        lab = Text(f"Adam, lr 0.3: {rows[0.3]} steps", font_size=24, color=GREEN_C).move_to([3.4, -1.3, 0])
        self.at("bowl")
        self.play(Create(ap), FadeIn(lab), run_time=1.6)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def bias(self):
        self.section(5)
        self.clear_stage()
        t1 = Text("m and v start at 0  →  early averages too small", font_size=26).move_to([0, 2.0, 0])
        self.at("zero")
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text("m̂ = m / (1 − β₁ᵗ)      v̂ = v / (1 − β₂ᵗ)", font=MONO, font_size=28, color=YELLOW).move_to([0, 0.8, 0])
        self.at("divides")
        self.play(FadeIn(t2), run_time=0.4)
        fs = R["adam_check"]["first_step"]
        t3 = Text(f"first step, every weight: {fs['min']:.5f} to {fs['max']:.5f}   (lr = {R['adam_check']['lr']})", font=MONO,
                  font_size=24, color=GREEN_B).move_to([0, -0.6, 0])
        self.at("first")
        self.play(FadeIn(t3), run_time=0.4)
        t4 = Text(f"without the correction: {R['adam_check']['no_correction_first_step_factor']:.2f} × lr", font_size=22,
                  color=GREY_A).move_to([0, -1.6, 0])
        self.at("exactly")
        self.play(FadeIn(t4), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def by_hand(self):
        self.section(6)
        self.clear_stage()
        t = Text(f"Adam by hand vs torch.optim.Adam, 200 steps:\nlargest weight difference {R['adam_check']['max_param_diff_after_200']:.0e}",
                 font_size=28, line_spacing=1.0).move_to([0, 0.3, 0])
        self.at("hand")
        self.play(FadeIn(t), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def real(self):
        self.section(7)
        self.clear_stage()
        o = R["chars"]["optimizers"]
        h = Text("character model of Shakespeare, 300 full-batch steps, best learning rate each", font_size=22).to_edge(UP, buff=0.6)
        self.at("real")
        self.play(FadeIn(h), run_time=0.4)
        items = [("gradient descent", "sgd", GREY_A, "22"), ("Adam", "adam", GREEN_C, "20"), ("momentum", "momentum", YELLOW, "15")]
        y0 = -2.6
        lo = 2.0
        bars = VGroup()
        for i, (name, key, col, cue) in enumerate(items):
            b = o[key]["best"]
            r = Rectangle(width=1.6, height=8.0 * (b["held"] - lo), fill_color=col, fill_opacity=0.85, stroke_width=0)
            r.move_to([-3.2 + 3.2 * i, y0, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(f"{b['held']:.3f}", font_size=26, color=col).next_to(r, UP, buff=0.1),
                            Text(f"{name}\nlr {b['lr']:g}", font_size=20, color=GREY_B, line_spacing=0.9).next_to(r, DOWN, buff=0.12)))
        ax_note = Text(f"held-out loss (axis from {lo:g})", font_size=18, color=GREY_B).move_to([-5.2, 1.6, 0])
        self.at("plain")
        self.play(FadeIn(bars[0]), FadeIn(ax_note), run_time=0.4)
        self.at("20")
        self.play(FadeIn(bars[1]), run_time=0.4)
        self.at("15")
        self.play(FadeIn(bars[2]), run_time=0.4)
        t = Text("no optimiser always wins; tune the learning rate", font_size=24, color=YELLOW).move_to([0, 2.2, 0])
        self.at("wins")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=30)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("update")
        self.play(Create(hl), run_time=0.2)
        self.at("correct")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("step")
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

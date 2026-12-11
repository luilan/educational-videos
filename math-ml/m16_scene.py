"""Math for Machine Learning, Properly, episode 16 — KL Divergence (series finale).

Render from the repo root:  ./render.sh math-ml m16
Numbers: code/m16_kl_divergence/results.json (kl.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from m16_script import TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 16"
R = json.loads((Path(__file__).parent / "code/m16_kl_divergence/results.json").read_text())
CODE = """lp, lq = log_softmax(logits_p), log_softmax(logits_q)
kl = (lp.exp() * (lp - lq)).sum(-1)"""


class KLVideo(VoicedScene):
    VIDEO = "m16"

    def construct(self):
        play_token_intro(self, TITLE, 16, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.define()      # 2
        self.fits()        # 3
        self.finetune()    # 4
        self.tokens()      # 5-6
        self.uses()        # 7
        self.code()        # 8
        self.finale()      # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t1 = Text("KL divergence: how different two distributions are", font_size=30).move_to([0, 0.6, 0])
        self.at("measures")
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text("…but not a distance", font_size=30, color=RED_B).move_to([0, -0.5, 0])
        self.at("distance")
        self.play(FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def define(self):
        self.section(2)
        self.clear_stage()
        f = Text("KL(p ‖ q) = H(p, q) − H(p) = Σ p log₂(p / q)", font=MONO, font_size=28, color=YELLOW).to_edge(UP, buff=0.7)
        self.at("cross")
        self.play(FadeIn(f), run_time=0.5)
        s = Text("the extra bits for predicting with q when the truth is p", font_size=24, color=GREY_A).next_to(f, DOWN, buff=0.3)
        self.at("extra")
        self.play(FadeIn(s), run_time=0.4)
        h = R["hand"]
        rows = [("KL(fair ‖ 90/10)", h["kl_pq"], BLUE_C, "costs"), ("KL(90/10 ‖ fair)", h["kl_qp"], GOLD, "swap")]
        for i, (n, v, c, cue) in enumerate(rows):
            y = -0.2 - 1.1 * i
            r = Rectangle(width=v * 7, height=0.55, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-1.0, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(n, font=MONO, font_size=22, color=c).next_to([-1.0, y, 0], LEFT, buff=0.25),
                       Text(f"{v:.2f} bits", font_size=24).next_to(r, RIGHT, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        m = Text("the order matters", font_size=26, color=RED_B).move_to([0, -3.0, 0])
        self.at("order")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def fits(self):
        self.section(3)
        self.clear_stage()
        F = R["fit"]
        ax = Axes(x_range=[-6, 6, 2], y_range=[0, 0.85, 0.2], x_length=8, y_length=4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to([-2.0, -0.6, 0])
        pp = ax.plot_line_graph(F["x"], F["p"], add_vertex_dots=False, line_color=WHITE, stroke_width=4)
        lp = Text("p: two peaks", font_size=22).move_to([4.4, 2.2, 0])
        self.at("peaks")
        self.play(Create(ax), Create(pp), FadeIn(lp), run_time=0.8)
        fq = ax.plot_line_graph(F["x"], F["forward"]["q"], add_vertex_dots=False, line_color=BLUE_C, stroke_width=4)
        lf = Text(f"min KL(p ‖ q): covers both\nmean {F['forward']['mean']:.1f}, std {F['forward']['std']:.2f}",
                  font_size=20, color=BLUE_C, line_spacing=0.9).move_to([4.4, 1.0, 0])
        self.at("cover")
        self.play(Create(fq), FadeIn(lf), run_time=0.9)
        rq = ax.plot_line_graph(F["x"], F["reverse"]["q"], add_vertex_dots=False, line_color=GOLD, stroke_width=4)
        lr = Text(f"min KL(q ‖ p): picks one peak\nmean {F['reverse']['mean']:.1f}, std {F['reverse']['std']:.2f}",
                  font_size=20, color=GOLD, line_spacing=0.9).move_to([4.4, -0.4, 0])
        self.at("avoid")
        self.play(Create(rq), FadeIn(lr), run_time=0.9)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def finetune(self):
        self.section(4)
        self.clear_stage()
        g = R["gpt2"]
        h = Text("GPT-2 vs a copy fine-tuned on Shakespeare: loss (nats per token)", font_size=24).to_edge(UP, buff=0.6)
        self.at("fine")
        self.play(FadeIn(h), run_time=0.4)
        y0 = -2.4
        groups = []
        for j, (name, key) in enumerate((("held-out Shakespeare", "shakespeare"), ("modern English", "modern"))):
            cx = -3.2 + 6.0 * j
            b1 = Rectangle(width=1.2, height=0.7 * g[key]["loss_base_nats"], fill_color=GREY_C, fill_opacity=0.9, stroke_width=0).move_to([cx - 0.7, y0, 0], aligned_edge=DOWN)
            b2 = Rectangle(width=1.2, height=0.7 * g[key]["loss_ft_nats"], fill_color=YELLOW, fill_opacity=0.9, stroke_width=0).move_to([cx + 0.7, y0, 0], aligned_edge=DOWN)
            groups.append(VGroup(b1, b2, Text(f"{g[key]['loss_base_nats']:.2f}", font_size=22).next_to(b1, UP, buff=0.1),
                                 Text(f"{g[key]['loss_ft_nats']:.2f}", font_size=22, color=YELLOW).next_to(b2, UP, buff=0.1),
                                 Text(name, font_size=22, color=GREY_A).move_to([cx, y0 - 0.4, 0])))
        leg = VGroup(Text("■ GPT-2", font_size=20, color=GREY_C), Text("■ fine-tuned", font_size=20, color=YELLOW)).arrange(RIGHT, buff=0.5).next_to(h, DOWN, buff=0.3)
        self.at("falls")
        self.play(FadeIn(groups[0]), FadeIn(leg), run_time=0.6)
        self.at("modern")
        self.play(FadeIn(groups[1]), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def tokens(self):
        self.section(5)
        self.clear_stage()
        s = R["gpt2"]["shakespeare"]
        vals = s["kl_values"]
        ax = Axes(x_range=[0, len(vals), 200], y_range=[0, 24, 5], x_length=10, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B}).move_to([0, -0.6, 0])
        yl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 10, 20)])
        xt = Text("token of held-out Shakespeare", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        yt = Text("KL(fine-tuned ‖ GPT-2), bits", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.at("token")
        self.play(Create(ax), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.5)
        lines = VGroup(*[Line(ax.c2p(i, 0), ax.c2p(i, v), stroke_width=1.2, color=BLUE_C) for i, v in enumerate(vals)])
        self.play(Create(lines, lag_ratio=0.002), run_time=1.5)
        mean = DashedLine(ax.c2p(0, s["kl_ft_base_mean"]), ax.c2p(len(vals), s["kl_ft_base_mean"]), color=YELLOW)
        ml = Text(f"average {s['kl_ft_base_mean']:.2f} bits", font_size=22, color=YELLOW).move_to([3.8, 2.6, 0])
        self.at("averages")
        self.play(Create(mean), FadeIn(ml), run_time=0.5)
        sp = Text("spikes over 20 bits: just after line breaks", font_size=22, color=RED_B).move_to([-3.0, 2.6, 0])
        self.at("spikes")
        self.play(FadeIn(sp), run_time=0.4)
        self.end_section()

        self.section(6)
        o = Text(f"the other way round, KL(GPT-2 ‖ fine-tuned): {s['kl_base_ft_mean']:.2f} bits", font_size=22, color=GOLD).move_to([0, 2.05, 0])
        self.at("asymmetric")
        self.play(FadeIn(o), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def uses(self):
        self.section(7)
        self.clear_stage()
        t1 = Text("RLHF:  maximise reward − β · KL(policy ‖ original)", font=MONO, font_size=26).move_to([0, 1.0, 0])
        l1 = Text("a leash against drifting", font_size=22, color=GREY_A).next_to(t1, DOWN, buff=0.2)
        self.at("penalty")
        self.play(FadeIn(t1), FadeIn(l1), run_time=0.5)
        t2 = Text("distillation:  minimise KL(teacher ‖ student)", font=MONO, font_size=26).move_to([0, -1.0, 0])
        self.at("distillation")
        self.play(FadeIn(t2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=32)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.add(hl)
        self.at("p")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def finale(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        e = Text("Math for Machine Learning, Properly · 16 episodes", font_size=30).move_to([0, 1.8, 0])
        self.at("end")
        self.play(FadeIn(e), run_time=0.4)
        parts = VGroup(*[Text(t, font_size=24, color=c) for t, c in (
            ("linear algebra", BLUE_C), ("calculus & optimisation", GREEN_C), ("probability", GOLD), ("information theory", RED_C))]
                       ).arrange(RIGHT, buff=0.6).move_to([0, 0.4, 0])
        self.at("linear")
        self.play(FadeIn(parts, lag_ratio=0.3), run_time=1.6)
        t = Text("each measured on real models", font_size=26, color=GREY_A).move_to([0, -0.8, 0])
        self.at("measured")
        self.play(FadeIn(t), run_time=0.4)
        th = Text("Thanks for watching", font_size=36, color=YELLOW).move_to([0, -2.2, 0])
        self.at("thanks")
        self.play(FadeIn(th), run_time=0.5)
        self.end_section()
        finish(self, hold=2.0)

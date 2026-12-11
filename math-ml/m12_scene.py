"""Math for Machine Learning, Properly, episode 12 — Maximum Likelihood.

Render from the repo root:  ./render.sh math-ml m12
Numbers: code/m12_maximum_likelihood/results.json (ml.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m12_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 12"
R = json.loads((Path(__file__).parent / "code/m12_maximum_likelihood/results.json").read_text())
CODE = """P = counts / counts.sum(1, keepdims=True)

logp = torch.log_softmax(logits, 1)
loss = -(counts * logp).sum() / counts.sum()"""


def show(c):
    return {"\n": "↵", " ": "␣"}.get(c, c)


class LikelihoodVideo(VoicedScene):
    VIDEO = "m12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.coin()        # 2
        self.logs()        # 3
        self.counting()    # 4-5
        self.zeros()       # 6
        self.gpt2()        # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t1 = Text("training = make the data as probable as possible", font_size=32, color=YELLOW).move_to([0, 0.6, 0])
        self.at("probable")
        self.play(FadeIn(t1), run_time=0.5)
        t2 = Text("maximum likelihood  →  the cross-entropy loss", font_size=28).move_to([0, -0.5, 0])
        self.at("likelihood")
        self.play(FadeIn(t2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def coin(self):
        self.section(2)
        self.clear_stage()
        c = R["coin"]
        seq = Text("H H T H H H T H T H   (7 heads in 10)", font=MONO, font_size=26).to_edge(UP, buff=0.5)
        self.at("heads")
        self.play(FadeIn(seq), run_time=0.4)
        f = Text("L(p) = p⁷ (1 − p)³", font_size=30, color=YELLOW).move_to([3.8, 1.8, 0])
        self.at("cubed")
        self.play(FadeIn(f), run_time=0.4)
        ax = Axes(x_range=[0, 1, 0.1], y_range=[0, 0.0025, 0.0005], x_length=7, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.4, -0.6, 0])
        xl = VGroup(*[Text(f"{v:g}", font_size=18, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 0.5, 0.7, 1)])
        xt = Text("p = probability of heads", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        curve = ax.plot_line_graph(c["p"], c["lik"], add_vertex_dots=False, line_color=BLUE_C, stroke_width=4)
        self.play(Create(ax), FadeIn(xl), FadeIn(xt), Create(curve), run_time=1.0)
        d5 = Dot(ax.c2p(0.5, c["lik_at_0.5"]), color=GREY_A)
        l5 = Text(f"p = 0.5: {c['lik_at_0.5']:.5f}", font=MONO, font_size=22).move_to([3.8, 0.6, 0])
        self.at("5")
        self.play(FadeIn(d5), FadeIn(l5), run_time=0.4)
        d7 = Dot(ax.c2p(0.7, c["lik_at_0.7"]), color=YELLOW, radius=0.1)
        l7 = Text(f"p = 0.7: {c['lik_at_0.7']:.5f}", font=MONO, font_size=22, color=YELLOW).next_to(l5, DOWN, buff=0.3)
        self.at("twice")
        self.play(FadeIn(d7), FadeIn(l7), run_time=0.4)
        pk = Text("maximum at 0.7 = 7/10", font_size=24, color=GREEN_B).next_to(l7, DOWN, buff=0.5)
        self.at("peak")
        self.play(FadeIn(pk), Flash(d7), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def logs(self):
        self.section(3)
        self.clear_stage()
        rows = VGroup(Text("p₁ · p₂ · p₃ · … · p_N   →   rounds to 0", font=MONO, font_size=26),
                      Text("log p₁ + log p₂ + … + log p_N", font=MONO, font_size=26, color=BLUE_B),
                      Text("loss = −(1/N) Σ log p(what really came next)", font=MONO, font_size=26, color=YELLOW),
                      Text("= the cross-entropy loss", font_size=28, color=GREEN_B)).arrange(DOWN, buff=0.55)
        self.at("products")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.at("logs")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.at("minimizing")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.at("cross")
        self.play(FadeIn(rows[3]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def counting(self):
        self.section(4)
        self.clear_stage()
        bg = R["bigram"]
        h = Text(f"Shakespeare: {bg['vocab']} characters, {bg['train_pairs']:,} pairs", font_size=26).to_edge(UP, buff=0.5)
        self.at("shakespeare")
        self.play(FadeIn(h), run_time=0.4)
        at = bg["after_t"]
        x0, y0, H = -5.4, -2.4, 4.0
        bars, labs = VGroup(), VGroup()
        for i, e in enumerate(at):
            r = Rectangle(width=0.45, height=H * e["count"] / 0.4, fill_color=BLUE_C, fill_opacity=0.9, stroke_width=0)
            r.move_to([x0 + 0.85 * i, y0, 0], aligned_edge=DOWN)
            bars.add(r)
            labs.add(Text(show(e["char"]), font=MONO, font_size=24).next_to(r, DOWN, buff=0.1))
        tl = Text("P(next | 't'): counting (blue)", font_size=22, color=BLUE_B).move_to([x0 + 3.0, 1.9, 0])
        self.at("counting")
        self.play(FadeIn(tl), FadeIn(bars, lag_ratio=0.1), FadeIn(labs), run_time=0.8)
        hv = Text(f"{at[0]['count'] * 100:.1f}%", font_size=22, color=YELLOW).next_to(bars[0], UP, buff=0.08)
        self.at("34")
        self.play(FadeIn(hv), run_time=0.3)
        lc = Text(f"loss {bg['loss_count']:.4f}", font=MONO, font_size=26, color=BLUE_B).move_to([3.8, 1.2, 0])
        self.at("loss")
        self.play(FadeIn(lc), run_time=0.3)
        self.end_section()

        self.section(5)
        gd_bars = VGroup()
        for i, e in enumerate(at):
            r = Rectangle(width=0.25, height=H * e["gd"] / 0.4, fill_color=GREEN_C, fill_opacity=0.9, stroke_width=0)
            r.move_to([x0 + 0.85 * i + 0.36, y0, 0], aligned_edge=DOWN)
            gd_bars.add(r)
        g1 = Text("65 × 65 logits → softmax → cross-entropy → gradient descent", font_size=20, color=GREEN_B).move_to([1.4, 2.35, 0])
        self.at("table")
        self.play(FadeIn(g1), run_time=0.4)
        lg = Text(f"loss {bg['loss_gd']:.4f}", font=MONO, font_size=26, color=GREEN_B).next_to(lc, DOWN, buff=0.3)
        gl = Text("gradient descent (green)", font_size=22, color=GREEN_B).next_to(tl, DOWN, buff=0.12)
        self.at("same")
        self.play(FadeIn(lg), GrowFromEdge(gd_bars, DOWN), FadeIn(gl), run_time=0.8)
        md = Text(f"largest probability difference {bg['max_prob_diff']:.1e}", font_size=22).next_to(lg, DOWN, buff=0.4)
        self.at("probabilities")
        self.play(FadeIn(md), run_time=0.3)
        t = Text("training = counting", font_size=28, color=YELLOW).next_to(md, DOWN, buff=0.5)
        self.at("counting")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def zeros(self):
        self.section(6)
        self.clear_stage()
        ho = R["heldout"]
        t1 = Text("never seen  →  probability 0", font_size=30, color=RED_B).move_to([0, 2.2, 0])
        self.at("zero")
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text(f"held-out text: {ho['unseen']} of {ho['pairs']:,} pairs unseen in training  →  loss = ∞", font_size=24).move_to([0, 1.0, 0])
        self.at("187")
        self.play(FadeIn(t2), run_time=0.4)
        t3 = Text(f"({ho['unseen_types']:,} of {R['bigram']['vocab'] ** 2:,} possible pairs never seen)", font_size=20, color=GREY_A).next_to(t2, DOWN, buff=0.25)
        self.play(FadeIn(t3), run_time=0.3)
        t4 = Text(f"add one to every count: held-out loss {ho['loss_smoothed']:.3f}", font_size=28, color=GREEN_B).move_to([0, -1.3, 0])
        self.at("add")
        self.play(FadeIn(t4), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def gpt2(self):
        self.section(7)
        self.clear_stage()
        g = R["gpt2"]
        t1 = Text(f"GPT-2 on {g['tokens']} tokens of Shakespeare", font_size=28).move_to([0, 2.0, 0])
        self.play(FadeIn(t1), run_time=0.4)
        r1 = Text(f"reported loss          {g['reported']:.6f}", font=MONO, font_size=28).move_to([0, 0.5, 0])
        self.at("reported")
        self.play(FadeIn(r1), run_time=0.4)
        r2 = Text(f"mean −log p(next), by hand  {g['by_hand']:.6f}", font=MONO, font_size=28, color=YELLOW).move_to([0, -0.5, 0])
        self.at("hand")
        self.play(FadeIn(r2), run_time=0.4)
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
        self.at("counts")
        self.play(Create(hl), run_time=0.2)
        self.at("loss")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

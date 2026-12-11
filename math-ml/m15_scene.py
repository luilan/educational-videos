"""Math for Machine Learning, Properly, episode 15 — Entropy and Cross-Entropy.

Render from the repo root:  ./render.sh math-ml m15
Numbers: code/m15_entropy/results.json (ent.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m15_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 15"
R = json.loads((Path(__file__).parent / "code/m15_entropy/results.json").read_text())
B = R["bits_per_char"]
CODE = """bits = -np.log2(q[next_chars]).mean()
bits = loss_in_nats / np.log(2)"""


def hbar(name, value, y, col, scale=1.25, x0=-2.6):
    r = Rectangle(width=value * scale, height=0.5, fill_color=col, fill_opacity=0.85, stroke_width=0).move_to([x0, y, 0], aligned_edge=LEFT)
    return VGroup(r, Text(name, font_size=22, color=col).next_to([x0, y, 0], LEFT, buff=0.25),
                  Text(f"{value:.2f}", font_size=22).next_to(r, RIGHT, buff=0.15))


class EntropyVideo(VoicedScene):
    VIDEO = "m15"

    def construct(self):
        play_token_intro(self, TITLE, 15, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.bits()        # 2
        self.cross()       # 3
        self.models()      # 4-5
        self.compress()    # 6
        self.meaning()     # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t1 = Text("To be, or not to b_", font=MONO, font_size=40).move_to([0, 0.8, 0])
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text("surprise, measured in bits", font_size=28, color=YELLOW).move_to([0, -0.4, 0])
        self.at("bits")
        self.play(FadeIn(t2), run_time=0.4)
        t3 = Text("predicting = compressing", font_size=28, color=GREEN_B).move_to([0, -1.3, 0])
        self.at("compressing")
        self.play(FadeIn(t3), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def bits(self):
        self.section(2)
        self.clear_stage()
        f = Text("surprise = −log₂ p        entropy H = average surprise = −Σ p log₂ p", font_size=26).to_edge(UP, buff=0.6)
        self.at("surprise")
        self.play(FadeIn(f), run_time=0.5)
        h = R["hand"]
        rows = [("fair coin", h["fair_coin"], BLUE_C, "coin"), ("90/10 coin", h["coin_90_10"], GREEN_C, "90"), ("die", h["die"], GOLD, "die")]
        for i, (n, v, c, cue) in enumerate(rows):
            b = hbar(n, v, 1.0 - 1.1 * i, c, scale=2.2, x0=-1.6)
            b[2].become(Text(f"{v:.2f} bits", font_size=22).next_to(b[0], RIGHT, buff=0.15))
            self.at(cue)
            self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def cross(self):
        self.section(3)
        self.clear_stage()
        f = Text("cross-entropy  H(p, q) = −Σ p log₂ q", font=MONO, font_size=30, color=YELLOW).move_to([0, 1.2, 0])
        sub = Text("reality p, prediction q", font_size=24, color=GREY_A).next_to(f, DOWN, buff=0.3)
        self.at("cross")
        self.play(FadeIn(f), FadeIn(sub), run_time=0.5)
        g = Text("H(p, q) ≥ H(p)", font=MONO, font_size=32).move_to([0, -0.6, 0])
        self.at("never")
        self.play(FadeIn(g), run_time=0.4)
        gap = Text("the gap = the price of a wrong model", font_size=26, color=RED_B).move_to([0, -1.6, 0])
        self.at("gap")
        self.play(FadeIn(gap), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def models(self):
        self.section(4)
        self.clear_stage()
        h = Text(f"held-out Shakespeare ({R['heldout_chars']:,} characters): bits per character", font_size=26).to_edge(UP, buff=0.5)
        self.at("measure")
        self.play(FadeIn(h), run_time=0.4)
        rows = [("uniform guess", "uniform", GREY_B, "uniformly"), ("letter frequencies", "unigram", BLUE_C, "frequencies"),
                ("previous character", "bigram", GREEN_C, "previous"), ("previous two", "trigram", GOLD, "two")]
        bars = []
        for i, (n, k, c, cue) in enumerate(rows):
            b = hbar(n, B[k], 1.6 - 0.95 * i, c)
            bars.append(b)
            self.at(cue)
            self.play(FadeIn(b), run_time=0.4)
        self.end_section()

        self.section(5)
        g = hbar("GPT-2", B["gpt2"], 1.6 - 0.95 * 4, YELLOW)
        n = Text(f"{B['gpt2_bits_per_token']:.2f} bits per token ÷ {B['gpt2_chars_per_token']:.2f} characters per token",
                 font_size=22, color=GREY_A).move_to([0.6, -3.3, 0])
        self.at("token")
        self.play(FadeIn(n), run_time=0.4)
        self.at("86")
        self.play(FadeIn(g), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def compress(self):
        self.section(6)
        self.clear_stage()
        t = Text("arithmetic coding: probability p costs about −log₂ p bits", font_size=26).to_edge(UP, buff=0.5)
        self.at("arithmetic")
        self.play(FadeIn(t), run_time=0.4)
        t2 = Text("better prediction → shorter file", font_size=24, color=GREEN_B).next_to(t, DOWN, buff=0.3)
        self.at("shorter")
        self.play(FadeIn(t2), run_time=0.3)
        rows = [("gzip", "gzip", GREY_B, "gzip"), ("xz", "xz", GREY_B, "xz"), ("bzip2", "bz2", GREY_B, "bzip"), ("GPT-2", "gpt2", YELLOW, "compressor")]
        for i, (n, k, c, cue) in enumerate(rows):
            b = hbar(n, B[k], 0.9 - 0.95 * i, c, scale=1.8)
            self.at(cue)
            self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def meaning(self):
        self.section(7)
        self.clear_stage()
        t1 = Text("a language model's loss = a compression rate", font_size=32, color=YELLOW).move_to([0, 0.6, 0])
        self.at("rate")
        self.play(FadeIn(t1), run_time=0.5)
        t2 = Text("lower loss = shorter description of the text", font_size=26).move_to([0, -0.5, 0])
        self.at("drop")
        self.play(FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=34)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("bits")
        self.play(Create(hl), run_time=0.2)
        self.at("nats")
        self.play(highlight(hl, code, 1), run_time=0.2)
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

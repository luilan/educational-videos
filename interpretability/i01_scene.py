"""Interpretability, Hands-On, episode 1 — Opening the Box.

Render from the repo root:  ./render.sh interpretability i01
Numbers come from code/i01_opening_the_box/opening.json.
"""
import json
import random

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i01_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CTRL_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 1"
O = json.load(open("code/i01_opening_the_box/opening.json"))
E, RD, AT = O["example"], O["readout"]["probability"], O["attention"]["heads"]
CODE = """rec = {}
logits = model(idx, rec)        # rec["resid.1"], rec["layer2.attn"], ...
guess = model.head(model.ln(rec["resid.1"]))     # what layer 1 alone would predict"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class OpeningVideo(VoicedScene):
    VIDEO = "i01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.adder()       # 2
        self.record()      # 3
        self.readout()     # 4
        self.attention()   # 5
        self.meaning()     # 6
        self.code()        # 7
        self.outro()       # 8

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        box = Square(2.6, color=GREY_B, fill_color=BLACK, fill_opacity=1).move_to([0, 0.4, 0])
        lab = Text("black box", font_size=26, color=GREY_B).next_to(box, DOWN, buff=0.2)
        self.at("black")
        self.play(FadeIn(box), FadeIn(lab), run_time=0.5)
        rng = random.Random(0)
        nums = VGroup(*[Text(f"{rng.uniform(-2, 2):.2f}", font=MONO, font_size=14, color=MODEL_C) for _ in range(48)]).arrange_in_grid(rows=8, cols=6, buff=(0.12, 0.08)).move_to(box)
        self.at("recorded")
        self.play(FadeOut(box), FadeIn(nums), Transform(lab, Text("every number can be recorded", font_size=26, color=MODEL_C).next_to(nums, DOWN, buff=0.3)), run_time=0.8)
        q = Text("how do we know the explanation is true?", font_size=28, color=PROBE_C).move_to([0, -2.6, 0])
        self.at("true", "explanation")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. the adder
    def adder(self):
        self.section(2)
        self.clear_stage()
        def blk(t, c):
            r = RoundedRectangle(corner_radius=0.12, width=2.2, height=1.0, color=c)
            return VGroup(r, Text(t, font_size=22, color=c).move_to(r))
        inp = Text("47+38=", font=MONO, font_size=36).move_to([-5.0, 0.6, 0])
        l1, l2 = blk("layer 1", MODEL_C).move_to([-1.8, 0.6, 0]), blk("layer 2", MODEL_C).move_to([1.2, 0.6, 0])
        outp = Text("85.", font=MONO, font_size=36, color=GOOD).move_to([4.4, 0.6, 0])
        arr = VGroup(Arrow(inp.get_right(), l1.get_left(), buff=0.15), Arrow(l1.get_right(), l2.get_left(), buff=0.15), Arrow(l2.get_right(), outp.get_left(), buff=0.15))
        self.at("tiny")
        self.play(FadeIn(inp), FadeIn(l1), FadeIn(l2), GrowArrow(arr[0]), GrowArrow(arr[1]), run_time=0.6)
        self.play(GrowArrow(arr[2]), FadeIn(outp), run_time=0.3)
        st = VGroup(Text("2 layers · 64 dimensions · 4 heads per layer", font_size=24, color=GREY_A),
                    Text(f"{E['parameters']:,} parameters", font_size=24, color=GREY_A),
                    Text("1,000 of 1,000 test sums right", font_size=26, color=GOOD)).arrange(DOWN, buff=0.2).move_to([0, -1.6, 0])
        self.at("layers")
        self.play(FadeIn(st[0]), run_time=0.3)
        self.at("102")
        self.play(FadeIn(st[1]), run_time=0.3)
        self.at("test")
        self.play(FadeIn(st[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. recording
    def record(self):
        self.section(3)
        self.clear_stage()
        t = Text("one pass over “47+38=85.”", font=MONO, font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        n = Text(f"{E['numbers']:,} numbers recorded", font_size=40, color=MODEL_C).move_to([0, 1.4, 0])
        self.at("9", "288")
        self.play(FadeIn(n), run_time=0.4)
        rows = [("residual stream", "3 points × 9 positions × 64", "residual"),
                ("attention weights", "2 layers × 4 heads × 9 × 9", "attention"),
                ("MLP neurons", "2 layers × 9 positions × 256", "neuron")]
        g = VGroup()
        for i, (a, b, cue) in enumerate(rows):
            r = VGroup(Text(a, font_size=26, color=MODEL_C), Text(b, font=MONO, font_size=20, color=GREY_B)).arrange(RIGHT, buff=0.6).move_to([0, 0.1 - 0.8 * i, 0])
            g.add(r)
            self.at(cue)
            self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. readout
    def readout(self):
        self.section(4)
        self.clear_stage()
        h = Text("read each stage through the model's own output layer:\nprobability of the right first digit (1,000 sums)", font_size=22, color=GREY_A, line_spacing=0.9).to_edge(UP, buff=0.5)
        self.at("read")
        self.play(FadeIn(h), run_time=0.4)
        base_y, unit = -2.4, 4.0
        line = Line([-5, base_y, 0], [5, base_y, 0], color=GREY_C)
        chance = DashedLine([-5, base_y + 0.1 * unit, 0], [5, base_y + 0.1 * unit, 0], color=CTRL_C)
        cl = Text("chance (1 in 10)", font_size=16, color=CTRL_C).next_to(chance.get_start(), UP, buff=0.08).align_to(chance, LEFT)
        self.play(Create(line), Create(chance), FadeIn(cl), run_time=0.3)
        stages = [("resid.0", "before layer 1", "6"), ("resid.1", "after layer 1", "11"), ("resid.2", "after layer 2", "99")]
        for i, (k, lab, cue) in enumerate(stages):
            v = RD[k][0]
            x = -3.0 + 3.0 * i
            bar = Rectangle(width=1.4, height=max(0.03, v * unit), stroke_width=0, fill_color=PROBE_C, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g = VGroup(bar, Text(pct(v, 1 if v > 0.99 else 0), font_size=22, color=PROBE_C).next_to(bar, UP, buff=0.08),
                       Text(lab, font_size=18, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        e = Text("the answer is written\nat the very end", font_size=24, color=GOOD, line_spacing=0.9).move_to([-3.0, 0.6, 0])
        self.at("written", "end")
        self.play(FadeIn(e), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. attention
    def attention(self):
        self.section(5)
        self.clear_stage()
        h = Text("layer 1 attention while writing the first digit (average over 1,000 sums)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("look")
        self.play(FadeIn(h), run_time=0.3)
        cols = ["4", "7", "+", "3", "8", "="]
        colnames = VGroup(*[Text(c, font=MONO, font_size=30).move_to([-3.5 + 1.0 * j, 1.8, 0]) for j, c in enumerate(cols)])
        sub = VGroup(*[Text(s, font_size=13, color=GREY_B).move_to([-3.5 + 1.0 * j, 1.35, 0]) for j, s in enumerate(["a tens", "a units", "", "b tens", "b units", ""])])
        cells = VGroup()
        for i in range(4):
            w = AT[f"L1H{i}"]["first digit"]
            for j in range(6):
                sq = Square(0.85, stroke_width=1, stroke_color=GREY_C, fill_color=MODEL_C, fill_opacity=min(1, w[j] * 1.8)).move_to([-3.5 + 1.0 * j, 0.6 - 1.0 * i, 0])
                cells.add(VGroup(sq, Text(f"{w[j]:.2f}", font_size=14, color=WHITE if w[j] > 0.25 else GREY_B).move_to(sq)))
        rlab = VGroup(*[Text(f"head {i + 1}", font_size=18, color=GREY_B).move_to([-5.0, 0.6 - 1.0 * i, 0]) for i in range(4)])
        self.at("first")
        self.play(FadeIn(colnames), FadeIn(sub), FadeIn(rlab), FadeIn(cells), run_time=0.6)
        tens = Text("heads 2 and 3:\nboth tens digits", font_size=22, color=PROBE_C, line_spacing=0.9).move_to([4.6, 0.3, 0])
        units = Text("heads 1 and 4:\nboth units digits", font_size=22, color=PROBE_C, line_spacing=0.9).move_to([4.6, -1.1, 0])
        self.at("tens")
        self.play(FadeIn(tens), run_time=0.3)
        self.at("units")
        self.play(FadeIn(units), run_time=0.3)
        c = Text("the heads line up the columns", font_size=26, color=GOOD).move_to([0, -3.2, 0])
        self.at("columns")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. meaning
    def meaning(self):
        self.section(6)
        self.clear_stage()
        a = Text("a recording is not an explanation", font_size=30).move_to([0, 2.2, 0])
        self.at("recording")
        self.play(FadeIn(a), run_time=0.3)
        n = Text(f"layer 2, neuron 5, on 47+38:  {E['sample_neurons'][5]:.2f}", font=MONO, font_size=28, color=MODEL_C).move_to([0, 0.6, 0])
        self.at("neuron")
        self.play(FadeIn(n), run_time=0.4)
        q = Text("the carry?", font_size=34, color=PROBE_C).move_to([0, -0.4, 0])
        self.at("carry")
        self.play(FadeIn(q), run_time=0.3)
        m = Text("explanations need methods, and tests that could prove them wrong", font_size=24, color=GREY_A).move_to([0, -2.0, 0])
        self.at("methods")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. code
    def code(self):
        self.section(7)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("dictionary")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("output")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 8. outro
    def outro(self):
        self.section(8)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

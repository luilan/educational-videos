"""Interpretability, Hands-On, episode 2 — Linear Probes.

Render from the repo root:  ./render.sh interpretability i02
Numbers come from code/i02_linear_probes/probes.json and episode 1 (opening.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i02_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CTRL_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 2"
P = json.load(open("code/i02_linear_probes/probes.json"))
PR, MAJ = P["probes"], P["majority"]
RD = json.load(open("code/i01_opening_the_box/opening.json"))["readout"]["probability"]
CODE = """probe = nn.Linear(64, 2)                        # a linear probe
fit(probe, acts["resid.1"], carry)               # the real property
fit(control, acts["resid.1"], random_label)      # the control task"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def acc(kind, name, stage):
    return PR[f"{kind}|{name}|{stage}"]["test"]


class ProbesVideo(VoicedScene):
    VIDEO = "i02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.method()      # 2
        self.layers()      # 3
        self.vs_readout()  # 4
        self.control()     # 5
        self.mlp()         # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def bars(self, items, base_y=-2.3, unit=4.0, width=1.5, digits=0):
        g = VGroup()
        for x, val, col, lab in items:
            bar = Rectangle(width=width, height=max(0.03, val * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(bar, Text(pct(val, digits), font_size=22, color=col).next_to(bar, UP, buff=0.08),
                         Text(lab, font_size=18, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        return g

    def probe_icon(self):
        v = VGroup(*[Square(0.22, stroke_width=0.5, fill_color=MODEL_C, fill_opacity=0.3 + 0.6 * ((i * 37) % 10) / 10) for i in range(10)]).arrange(DOWN, buff=0)
        box = RoundedRectangle(corner_radius=0.12, width=2.0, height=1.0, color=PROBE_C)
        clf = VGroup(box, Text("linear\nclassifier", font_size=20, color=PROBE_C, line_spacing=0.8).move_to(box))
        out = Text("carry?", font_size=28, color=PROBE_C)
        g = VGroup(v, clf, out).arrange(RIGHT, buff=0.9)
        arrows = VGroup(Arrow(v.get_right(), clf.get_left(), buff=0.1), Arrow(clf.get_right(), out.get_left(), buff=0.1))
        return VGroup(g, arrows)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("episode 1: is neuron 5 the carry?", font_size=28, color=GREY_B).move_to([0, 2.2, 0])
        self.at("neuron")
        self.play(FadeIn(a), run_time=0.4)
        p = self.probe_icon().move_to([0, -0.2, 0])
        self.at("probe")
        self.play(FadeIn(p), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 2. method
    def method(self):
        self.section(2)
        self.clear_stage()
        steps = VGroup(Text(f"1. record the residual stream at “=” for {P['train']:,} sums (64 numbers each)", font_size=24),
                       Text("2. train a linear classifier: activations → carry", font_size=24, color=PROBE_C),
                       Text(f"3. test it on {P['test']:,} sums it never saw", font_size=24, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.3, 0])
        for s, cue in zip(steps, ("record", "train", "test")):
            self.at(cue)
            self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3. by layer
    def layers(self):
        self.section(3)
        self.clear_stage()
        h = Text("linear probe for the carry, by stage (test accuracy)", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        line = Line([-5, -2.3, 0], [5, -2.3, 0], color=GREY_C)
        maj = MAJ["carry"]
        ml = DashedLine([-5, -2.3 + 3.4 * maj, 0], [5, -2.3 + 3.4 * maj, 0], color=CTRL_C)
        mt = Text(f"dashed: always guess “no carry” ({pct(maj)})", font_size=18, color=CTRL_C).move_to([0, 2.55, 0])
        self.play(FadeIn(h), Create(line), Create(ml), FadeIn(mt), run_time=0.4)
        b = self.bars([(-3, acc("linear", "carry", "resid.0"), PROBE_C, "before layer 1"), (0, acc("linear", "carry", "resid.1"), PROBE_C, "after layer 1"),
                       (3, acc("linear", "carry", "resid.2"), PROBE_C, "after layer 2")], unit=3.4)
        for g, cue in zip(b, ("55", "100", "end")):
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        d = Text("the carry is a direction in the residual stream", font_size=24, color=GOOD).move_to([0, 2.05, 0])
        self.at("direction")
        self.play(FadeIn(d), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. probe vs readout
    def vs_readout(self):
        self.section(4)
        self.clear_stage()
        h = Text("the first digit, after layer 1", font_size=26, color=GREY_A).to_edge(UP, buff=0.6)
        line = Line([-4, -2.3, 0], [4, -2.3, 0], color=GREY_C)
        self.at("compare")
        self.play(FadeIn(h), Create(line), run_time=0.4)
        b = self.bars([(-2, RD["resid.1"][0], CTRL_C, "read through the\noutput layer (ep. 1)"), (2, acc("linear", "first digit", "resid.1"), PROBE_C, "linear probe")], digits=1)
        self.at("11")
        self.play(FadeIn(b[0]), run_time=0.4)
        self.at("93")
        self.play(FadeIn(b[1]), run_time=0.4)
        t = Text("present, but not yet in the output's format", font_size=24, color=GOOD).move_to([0, 2.2, 0])
        self.at("format")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. control
    def control(self):
        self.section(5)
        self.clear_stage()
        h = Text("control task: a random label for each pair of units digits\n(same balance as the carry; the model never computed it)",
                 font_size=22, color=GREY_A, line_spacing=0.9).to_edge(UP, buff=0.5)
        self.at("control")
        self.play(FadeIn(h), run_time=0.4)
        line = Line([-4, -2.3, 0], [4, -2.3, 0], color=GREY_C)
        b = self.bars([(-2, acc("linear", "carry", "resid.1"), PROBE_C, "carry"), (2, acc("linear", "control (random carry)", "resid.1"), CTRL_C, "random label")], unit=3.2)
        self.play(Create(line), FadeIn(b[0]), run_time=0.4)
        self.at("67")
        self.play(FadeIn(b[1]), run_time=0.4)
        sel = acc("linear", "carry", "resid.1") - acc("linear", "control (random carry)", "resid.1")
        s = Text(f"selectivity: {100 * sel:.0f} points", font_size=28, color=GOOD).move_to([0, 1.75, 0])
        self.at("selectivity")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. MLP probe
    def mlp(self):
        self.section(6)
        self.clear_stage()
        h = Text("a more powerful probe: a small neural network (after layer 1)", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("powerful")
        self.play(FadeIn(h), run_time=0.3)
        line = Line([-4, -2.3, 0], [4, -2.3, 0], color=GREY_C)
        b = self.bars([(-2, acc("mlp", "carry", "resid.1"), PROBE_C, "carry"), (2, acc("mlp", "control (random carry)", "resid.1"), BAD, "random label")], digits=1, unit=3.2)
        self.at("perfectly")
        self.play(Create(line), FadeIn(b[0]), run_time=0.4)
        self.at("98")
        self.play(FadeIn(b[1]), run_time=0.4)
        t = Text("it learns the task itself: it could find anything", font_size=26, color=BAD).move_to([0, 1.75, 0])
        self.at("anything")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("a probe shows information can be decoded,", font_size=28),
                       Text("not that the model uses it", font_size=28, color=BAD),
                       Text("keep probes simple · always run a control", font_size=26, color=PROBE_C),
                       Text("to show use, intervene (episode 4)", font_size=26, color=GOOD)).arrange(DOWN, buff=0.35).move_to([0, 0.2, 0])
        self.at("decoded")
        self.play(FadeIn(items[0]), run_time=0.3)
        self.at("uses")
        self.play(FadeIn(items[1]), run_time=0.3)
        self.at("simple")
        self.play(FadeIn(items[2]), run_time=0.3)
        self.at("intervene")
        self.play(FadeIn(items[3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("linear")
        self.play(Create(hl), run_time=0.2)
        self.at("trained")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("random")
        self.play(highlight(hl, code, 2), run_time=0.2)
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

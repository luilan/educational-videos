"""Interpretability, Hands-On, episode 10 — Induction Heads, Hands-On.

Render from the repo root:  ./render.sh interpretability i10
Numbers come from code/i10_induction_heads (induction.json, log_fixed_offset.txt).
"""
import json
import random

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i10_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 10"
J = json.load(open("code/i10_induction_heads/induction.json"))
C = J["curve"]
C1 = J["one_layer_curve"]
AB = J["ablation_predictable_loss"]
PREV_C, IND_C = PROBE_C, FEAT_C
CODE = """q = torch.arange(s2 + 1, s2 + 15)        # positions inside the second copy
k = q - (s2 - s1) + 1                     # the token after the earlier copy
induction_score = attn[1][:, head, q, k].mean()"""


class InductionVideo(VoicedScene):
    VIDEO = "i10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.first()       # 3
        self.phase()       # 4
        self.heads()       # 5
        self.ablate()      # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def toks(self, labels, cols, size=0.5):
        g = VGroup()
        for t, c in zip(labels, cols):
            r = Square(size, stroke_width=1.5, stroke_color=c, fill_color=c, fill_opacity=0.15)
            g.add(VGroup(r, Text(t, font=MONO, font_size=int(36 * size), color=c).move_to(r)))
        return g.arrange(RIGHT, buff=0.06)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        labels = ["x", "A", "B", "q", "r", "…", "A"]
        cols = [GREY_B, IND_C, PREV_C, GREY_B, GREY_B, GREY_B, IND_C]
        row = self.toks(labels, cols, size=0.8).move_to([-0.8, 1.4, 0])
        q = Text("→ B", font_size=36, color=PREV_C).next_to(row, RIGHT, buff=0.3)
        arc = CurvedArrow(row[6].get_top() + 0.05 * UP, row[2].get_top() + 0.05 * UP, angle=TAU / 5, color=IND_C)
        self.at("token")
        self.play(FadeIn(row), run_time=0.5)
        self.at("predict")
        self.play(Create(arc), FadeIn(q), run_time=0.6)
        card = VGroup(Text("In-context Learning and Induction Heads", font_size=24), Text("Olsson et al. · Anthropic · March 2022 · arXiv 2209.11895", font_size=16, color=GREY_B)).arrange(DOWN, buff=0.1).move_to([0, -1.2, 0])
        self.at("anthropic")
        self.play(FadeIn(card), run_time=0.4)
        j = Text("they appear suddenly in training, with a jump in learning from context", font_size=22, color=GREY_A).move_to([0, -2.3, 0])
        self.at("suddenly")
        self.play(FadeIn(j), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        m = Text("2 layers · 4 heads each · attention only · trained from scratch", font_size=24, color=MODEL_C).to_edge(UP, buff=0.6)
        self.at("tiny")
        self.play(FadeIn(m), run_time=0.3)
        rng = random.Random(4)
        seg = [str(rng.randint(10, 63)) for _ in range(6)]
        pre = [str(rng.randint(10, 63)) for _ in range(3)]
        mid = [str(rng.randint(10, 63)) for _ in range(4)]
        labels = pre + seg + mid + seg
        cols = [GREY_B] * 3 + [FEAT_C] * 6 + [GREY_B] * 4 + [GOOD] + [GOOD] * 5
        row = self.toks(labels, cols, size=0.55).move_to([0, 0.8, 0])
        self.at("random")
        self.play(FadeIn(row), run_time=0.6)
        b1 = Brace(row[3:9], DOWN, color=FEAT_C)
        b2 = Brace(row[13:], DOWN, color=GOOD)
        l1 = Text("a segment (16 tokens; shortened here)", font_size=18, color=FEAT_C).next_to(b1, DOWN, buff=0.1)
        l2 = Text("repeated at a random distance", font_size=18, color=GOOD).next_to(b2, DOWN, buff=0.1)
        self.at("16")
        self.play(FadeIn(b1), FadeIn(l1), run_time=0.3)
        self.at("repeated")
        self.play(FadeIn(b2), FadeIn(l2), run_time=0.3)
        t = Text("inside the second copy the next token is predictable; everywhere else it is not", font_size=22, color=GREY_A).move_to([0, -1.8, 0])
        self.at("inside")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. first try
    def first(self):
        self.section(3)
        self.clear_stage()
        a = Text("first version: the copy always at the same distance (20)", font_size=26, color=BAD).move_to([0, 1.6, 0])
        self.at("first")
        self.play(FadeIn(a), run_time=0.3)
        b = Text("a 1-layer model: loss on the copy 0.00, solved by position alone", font_size=24, color=GREY_A).move_to([0, 0.4, 0])
        self.at("one")
        self.play(FadeIn(b), run_time=0.3)
        c = Text("the data has to force the mechanism", font_size=28, color=GOOD).move_to([0, -1.0, 0])
        self.at("force")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. phase change
    def phase(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, 4000, 1000], y_range=[0, 4.5, 1], x_length=8.6, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([0.8, -0.3, 0])
        yl = VGroup(*[Text(str(v), font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 1, 2, 3, 4)])
        xl = VGroup(*[Text(str(x), font_size=15, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.08) for x in (0, 1000, 2000, 3000, 4000)])
        t = Text("loss (2 layers), by training step", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.15)
        ch = DashedLine(ax.c2p(0, J["chance_loss"]), ax.c2p(4000, J["chance_loss"]), color=CTRL_C)
        chl = Text("chance", font_size=14, color=CTRL_C).next_to(ax.c2p(4000, J["chance_loss"]), RIGHT, buff=0.1)
        self.play(FadeIn(VGroup(ax, yl, xl, t, ch, chl)), run_time=0.4)
        lu = VMobject(color=GREY_B, stroke_width=3).set_points_as_corners([ax.c2p(c["step"], c["loss_unpredictable"]) for c in C])
        lp = VMobject(color=GOOD, stroke_width=4).set_points_as_corners([ax.c2p(c["step"], c["loss_predictable"]) for c in C])
        leg = VGroup(Text("predictable tokens", font_size=18, color=GOOD), Text("unpredictable tokens", font_size=18, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-5.0, 0.4, 0])
        self.at("600")
        self.play(Create(lu), FadeIn(leg[1]), run_time=0.5)
        self.play(Create(lp), FadeIn(leg[0]), run_time=1.4)
        band = Rectangle(width=ax.c2p(800, 0)[0] - ax.c2p(700, 0)[0], height=4.0, stroke_width=0, fill_color=PREV_C, fill_opacity=0.2).move_to(ax.c2p(750, 2.25))
        self.at("700")
        self.play(FadeIn(band), run_time=0.3)
        e = Text(f"step 4,000: {C[-1]['loss_predictable']:.2f}", font_size=20, color=GOOD).next_to(ax.c2p(4000, C[-1]["loss_predictable"]), UP + LEFT, buff=0.2)
        self.at("end")
        self.play(FadeIn(e), run_time=0.3)
        self.band = band
        self.end_section()

    # ------------------------------------------------------------------ 5. heads
    def heads(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 4000, 1000], y_range=[0, 1, 0.5], x_length=8.6, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([0.8, -0.3, 0])
        yl = VGroup(*[Text(f"{v:g}", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        xl = VGroup(*[Text(str(x), font_size=15, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.08) for x in (0, 1000, 2000, 3000, 4000)])
        t = Text("attention scores of individual heads, by training step", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.15)
        band = Rectangle(width=ax.c2p(800, 0)[0] - ax.c2p(700, 0)[0], height=3.6, stroke_width=0, fill_color=PROBE_C, fill_opacity=0.15).move_to(ax.c2p(750, 0.5))
        self.at("window")
        self.play(FadeIn(VGroup(ax, yl, xl, t, band)), run_time=0.4)
        pv = VGroup(*[VMobject(color=PREV_C, stroke_width=3).set_points_as_corners([ax.c2p(c["step"], c["prev_token"][h]) for c in C]) for h in (2, 3)])
        ind = VGroup(*[VMobject(color=IND_C, stroke_width=3).set_points_as_corners([ax.c2p(c["step"], c["induction"][h]) for c in C]) for h in (1, 2)])
        l1 = Text("layer 1, heads 3-4: previous-token score", font_size=18, color=PREV_C).move_to([-3.4, 2.4, 0])
        l2 = Text(f"layer 2, heads 2-3: induction score ({C[-1]['induction'][1]:.2f})", font_size=18, color=IND_C).move_to([3.2, 2.4, 0])
        self.at("previous")
        self.play(Create(pv), FadeIn(l1), run_time=0.8)
        self.at("induction")
        self.play(Create(ind), FadeIn(l2), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 6. ablation
    def ablate(self):
        self.section(6)
        self.clear_stage()
        h = Text("loss on predictable tokens", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        items = [("intact", J["predictable_loss_intact"], GOOD), ("without L1 head 3\n(previous token)", AB["L1H3"], PREV_C),
                 ("without L2 head 3\n(induction)", AB["L2H3"], IND_C), ("without L2 head 2\n(induction)", AB["L2H2"], IND_C),
                 ("a 1-layer model", C1[-1]["loss_predictable"], BAD)]
        base_y, unit = -2.0, 1.3
        line = Line([-6, base_y, 0], [6, base_y, 0], color=GREY_C)
        bars = VGroup()
        for i, (lab, v, col) in enumerate(items):
            x = -4.8 + i * 2.4
            b = Rectangle(width=1.3, height=max(0.03, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(f"{v:.2f}", font_size=20, color=col).next_to(b, UP, buff=0.08),
                            Text(lab, font_size=15, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        self.play(Create(line), FadeIn(bars[0]), run_time=0.3)
        self.at("remove")
        self.play(FadeIn(bars[1]), run_time=0.4)
        self.at("induction")
        self.play(FadeIn(bars[2:4]), run_time=0.4)
        self.at("59")
        self.play(FadeIn(bars[4]), run_time=0.4)
        t = Text("the trick needs two heads, in two layers", font_size=24, color=IND_C).move_to([0, 2.2, 0])
        self.at("trick")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("found in the attention patterns", font_size=28, color=IND_C),
                       Text("timed by the training curve", font_size=28, color=GOOD),
                       Text("confirmed by ablation", font_size=28, color=CAUSE_C),
                       Text("and by a model that can't build it", font_size=28, color=BAD)).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("attention", "timed", "ablation", "cant")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("position")
        self.play(Create(hl), run_time=0.2)
        self.at("after")
        self.play(highlight(hl, code, 1), run_time=0.2)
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

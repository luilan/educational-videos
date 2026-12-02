"""Interpretability, Hands-On, episode 8 — Reading the Features.

Render from the repo root:  ./render.sh interpretability i08
Numbers come from code/i08_reading_features/labels.json and episode 7's features.json.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i08_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 8"
J = json.load(open("code/i08_reading_features/labels.json"))
FS = {f["feature"]: f for f in J["features"]}
SUM = J["summary"]
LAB_C = PROBE_C
CODE = """pred = simulate(label, tokens)      # Claude, from the label only: 0-10 per token
true = sae.encode(h)[:, k]          # the feature's real activations
score = corrcoef(pred, true)        # control: the same with another feature's label"""


def short(s, n=58):
    return s if len(s) <= n else s[:n - 1].rstrip() + "…"


class ReadingVideo(VoicedScene):
    VIDEO = "i08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.method()      # 2
        self.control()     # 3
        self.results()     # 4
        self.good()        # 5
        self.bad()         # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def box(self, t, c, w=3.3):
        r = RoundedRectangle(corner_radius=0.12, width=w, height=1.2, color=c)
        return VGroup(r, Text(t, font_size=18, color=c, line_spacing=0.8).move_to(r))

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("4,096 features (episode 7)", font_size=36, color=FEAT_C).move_to([0, 1.6, 0])
        self.at("4")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("reading top examples by hand: doesn't scale, and can fool us", font_size=24, color=GREY_A).move_to([0, 0.4, 0])
        self.at("hand")
        self.play(FadeIn(b), run_time=0.3)
        c = VGroup(Text("let a language model write labels, then test them", font_size=26, color=LAB_C),
                   Text("following Bills et al., “Language models can explain neurons in language models”, OpenAI, 2023", font_size=17, color=GREY_B)).arrange(DOWN, buff=0.2).move_to([0, -1.4, 0])
        self.at("labels")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. method
    def method(self):
        self.section(2)
        self.clear_stage()
        b1 = self.box("5 windows where\nthe feature fires most", FEAT_C).move_to([-4.9, 1.4, 0])
        b2 = self.box("Claude:\nwrite a short label", LAB_C).move_to([-1.4, 1.4, 0])
        b3 = self.box("label only →\nClaude predicts 0-10\nper token", LAB_C).move_to([3.3, 1.4, 0])
        b4 = self.box("10 new windows\n(5 strongest, 5 random)", GREY_A).move_to([3.3, -1.1, 0])
        b5 = self.box("correlation with\nthe real activations", GOOD).move_to([-1.4, -1.1, 0])
        arrows = VGroup(Arrow(b1.get_right(), b2.get_left(), buff=0.1), Arrow(b2.get_right(), b3.get_left(), buff=0.1),
                        Arrow(b4.get_top(), b3.get_bottom(), buff=0.1), Arrow(b3.get_bottom() + 0.6 * LEFT, b5.get_right() + 0.1 * UP, buff=0.1))
        self.at("40", "random")
        self.play(FadeIn(b1), run_time=0.3)
        self.at("writes")
        self.play(GrowArrow(arrows[0]), FadeIn(b2), run_time=0.4)
        self.at("separate")
        self.play(GrowArrow(arrows[1]), FadeIn(b3), run_time=0.4)
        self.at("10")
        self.play(FadeIn(b4), GrowArrow(arrows[2]), run_time=0.4)
        self.at("correlation")
        self.play(GrowArrow(arrows[3]), FadeIn(b5), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3. control
    def control(self):
        self.section(3)
        self.clear_stage()
        a = Text("control: the same prediction with another feature's label", font_size=28, color=CTRL_C).move_to([0, 0.8, 0])
        self.at("control")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("if labels carried no information, both would score the same", font_size=24, color=GREY_A).move_to([0, -0.4, 0])
        self.at("information")
        self.play(FadeIn(b), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. results
    def results(self):
        self.section(4)
        self.clear_stage()
        ax = NumberLine(x_range=[-0.2, 1.0, 0.2], length=9.4, include_numbers=False, color=GREY_C).move_to([1.2, -1.2, 0])
        nums = VGroup(*[Text(f"{v:.1f}", font_size=16, color=GREY_B).next_to(ax.n2p(v), DOWN, buff=0.12) for v in (-0.2, 0, 0.2, 0.4, 0.6, 0.8, 1.0)])
        t = Text("correlation between predicted and real activations, 40 features", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(ax), FadeIn(nums), FadeIn(t), run_time=0.3)
        lab = VGroup(*[Dot(ax.n2p(f["label_correlation"]) + (0.25 + 0.18 * (i % 5)) * UP, radius=0.07, color=LAB_C) for i, f in enumerate(J["features"])])
        ctl = VGroup(*[Dot(ax.n2p(f["control_correlation"]) + (1.5 + 0.18 * (i % 5)) * UP, radius=0.07, color=CTRL_C) for i, f in enumerate(J["features"])])
        ll = Text(f"real labels\nmean {SUM['mean_label_correlation']:.2f}", font_size=20, color=LAB_C, line_spacing=0.85).next_to(ax.n2p(-0.2), LEFT, buff=0.3).shift(0.6 * UP)
        cl = Text(f"control labels\nmean {SUM['mean_control_correlation']:.2f}", font_size=20, color=CTRL_C, line_spacing=0.85).next_to(ax.n2p(-0.2), LEFT, buff=0.3).shift(1.9 * UP)
        self.at("55")
        self.play(LaggedStart(*[FadeIn(d) for d in lab], lag_ratio=0.02), FadeIn(ll), run_time=0.8)
        self.at("01")
        self.play(LaggedStart(*[FadeIn(d) for d in ctl], lag_ratio=0.02), FadeIn(cl), run_time=0.8)
        s = Text(f"{SUM['labels_above_0.5']} of 40 above 0.5 · {SUM['labels_below_0.2']} below 0.2", font_size=24, color=GREY_A).move_to([0, -2.5, 0])
        self.at("24")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. good labels
    def card(self, k, extra=None, col=GOOD):
        f = FS[k]
        rows = VGroup(Text(f"feature {k}:  r = {f['label_correlation']:.2f}" + (extra or ""), font_size=20, color=col),
                      Text(f"“{short(f['label'])}”", font_size=17, color=GREY_A))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        box = RoundedRectangle(corner_radius=0.12, width=12.4, height=rows.height + 0.35, color=col, stroke_width=1.5)
        return VGroup(box, rows.move_to(box).align_to(box, LEFT).shift(0.25 * RIGHT))

    def good(self):
        self.section(5)
        self.clear_stage()
        h = Text("the best labels are crisp", font_size=28, color=GOOD).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        cards = VGroup(*[self.card(k) for k in (2503, 3028, 1765)]).arrange(DOWN, buff=0.3).move_to([0, -0.2, 0])
        for c, cue in zip(cards, ("multiplication", "embedding", "million")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 6. bad labels
    def bad(self):
        self.section(6)
        self.clear_stage()
        h = Text("the worst are too narrow", font_size=28, color=BAD).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        c1 = self.card(2398, "   · in new text it fires on “ search”, “ judgment”", BAD)
        c2 = self.card(1232, "   · its top tokens: mat, Mat, lat, sam, at", BAD)
        c3 = self.card(2164, f"   · another feature's label: r = {FS[2164]['control_correlation']:.2f}", BAD)
        cards = VGroup(c1, c2, c3).arrange(DOWN, buff=0.3).move_to([0, -0.2, 0])
        for c, cue in zip(cards, ("numpy", "mat", "another")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("top examples show where a feature fires most, not everything it does", font_size=24),
                       Text("a label is a hypothesis: score it on new text, against a control", font_size=26, color=LAB_C),
                       Text("about half of these features are well described", font_size=26, color=GOOD)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("top", "hypothesis", "half")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("predicted")
        self.play(Create(hl), run_time=0.2)
        self.at("true")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("correlation")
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

"""Interpretability, Hands-On, episode 3 — The Logit Lens, Hands-On.

Render from the repo root:  ./render.sh interpretability i03
Numbers come from code/i03_logit_lens/lens.json.
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i03_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CTRL_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 3"
J = json.load(open("code/i03_logit_lens/lens.json"))
L = J["layers"]
CAP, ARI = J["tasks"]["capitals"], J["tasks"]["arithmetic"]
LOGIT_C, TUNED_C = PROBE_C, TEAL_C
CODE = """h = hidden_states[layer]                                  # the residual stream
logit_lens = model.lm_head(model.model.norm(h))
tuned_lens = model.lm_head(model.model.norm(T[layer](h)))  # one affine map first"""


def pct(x):
    return f"{100 * x:.0f}%"


def show_tok(t):
    t = t.replace("\n", "\\n")
    return f"“{t}”"


class LensVideo(VoicedScene):
    VIDEO = "i03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.lens()        # 2
        self.rank()        # 3
        self.tuned()       # 4
        self.earlier()     # 5
        self.arith()       # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def rank_axes(self, pos=(1.5, -0.4, 0)):
        ax = Axes(x_range=[0, L, 4], y_range=[0, 5.2, 1], x_length=7.6, y_length=4.4, tips=False, axis_config={"color": GREY_C}).move_to(pos)
        yl = VGroup(*[Text(t, font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08)
                      for v, t in ((0, "1st"), (1, "10th"), (2, "100th"), (3, "1,000th"), (4, "10,000th"), (5, "100,000th"))])
        xl = VGroup(*[Text(str(x), font_size=15, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.08) for x in range(0, L + 1, 4)])
        xt = Text("layer", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.4)
        return ax, VGroup(ax, yl, xl, xt)

    def rank_line(self, ax, ranks, col):
        pts = [ax.c2p(i, math.log10(1 + r)) for i, r in enumerate(ranks)]
        return VMobject(color=col, stroke_width=4).set_points_as_corners(pts)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("the adder (ep. 1): answer readable only after the last of 2 layers", font_size=24, color=GREY_B).move_to([0, 2.2, 0])
        self.at("adder")
        self.play(FadeIn(a), run_time=0.4)
        stack = VGroup(*[Rectangle(width=0.36, height=1.6, color=MODEL_C, fill_opacity=0.15 + 0.03 * (i % 4)) for i in range(L)]).arrange(RIGHT, buff=0.06).move_to([0, 0, 0])
        lab = Text("Qwen2.5-0.5B: 24 layers", font_size=26, color=MODEL_C).next_to(stack, DOWN, buff=0.3)
        self.at("quen", "real")
        self.play(LaggedStart(*[FadeIn(s) for s in stack], lag_ratio=0.03), FadeIn(lab), run_time=0.8)
        q = Text("when does its answer appear?", font_size=28, color=PROBE_C).move_to([0, -2.4, 0])
        self.at("appear")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. logit lens
    def lens(self):
        self.section(2)
        self.clear_stage()
        d = Text("logit lens: decode each layer's residual stream with the model's own output layer", font_size=22, color=LOGIT_C).to_edge(UP, buff=0.5)
        self.at("decode")
        self.play(FadeIn(d), run_time=0.4)
        ex = CAP["examples"][0]
        p = Text(f"“{ex['prompt']}” →", font_size=26).move_to([0, 2.0, 0])
        self.at("france")
        self.play(FadeIn(p), run_time=0.3)
        toks = ex["logit_lens_top_every_4_layers"]
        rows = VGroup()
        for i, t in enumerate(toks):
            lay = 4 * i
            r = VGroup(Text(f"layer {lay:>2}" if lay < L else "output", font_size=20, color=GREY_B), Text(show_tok(t), font=MONO, font_size=22, color=GOOD if i == len(toks) - 1 else GREY_A)).arrange(RIGHT, buff=0.5)
            rows.add(r)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to([0, -0.6, 0])
        self.at("token", "every")
        self.play(LaggedStart(*[FadeIn(r) for r in rows[:-1]], lag_ratio=0.3), run_time=1.6)
        self.at("paris")
        self.play(FadeIn(rows[-1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. rank
    def rank(self):
        self.section(3)
        self.clear_stage()
        ax, fr = self.rank_axes()
        t = Text("median rank of the right capital (30 prompts; 1st = top)", font_size=22, color=GREY_A).next_to(fr, UP, buff=0.2)
        self.at("rank")
        self.play(FadeIn(fr), FadeIn(t), run_time=0.4)
        self.logit_rank = self.rank_line(ax, CAP["median_rank"]["logit"], LOGIT_C)
        self.ax = ax
        lab = Text("logit lens", font_size=20, color=LOGIT_C).move_to([-5.4, 1.4, 0])
        self.at("50", "000th")
        self.play(Create(self.logit_rank), FadeIn(lab), run_time=1.6)
        f = Text("1st only at the output", font_size=20, color=GOOD).next_to(ax.c2p(L, 0), UP + LEFT, buff=0.2)
        self.at("first", "end")
        self.play(FadeIn(f), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. tuned lens
    def tuned(self):
        self.section(4)
        self.clear_stage()
        h = Text("tuned lens: one learned linear map per layer, so the decoded guess matches the final one", font_size=21, color=TUNED_C).to_edge(UP, buff=0.5)
        self.at("tuned")
        self.play(FadeIn(h), run_time=0.4)
        ax = Axes(x_range=[0, L, 4], y_range=[0, 14, 2], x_length=8.4, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([1.0, -0.6, 0])
        yl = VGroup(*[Text(str(v), font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 4, 8, 12)])
        xl = VGroup(*[Text(str(x), font_size=15, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.08) for x in range(0, L + 1, 4)])
        t = Text("mismatch with the final layer (KL, nats; held-out narration text)", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(VGroup(ax, yl, xl, t)), run_time=0.3)
        kl1 = VMobject(color=LOGIT_C, stroke_width=4).set_points_as_corners([ax.c2p(l, min(14, v)) for l, v in enumerate(J["kl_logit_lens"]) if l >= 1])
        kl2 = VMobject(color=TUNED_C, stroke_width=4).set_points_as_corners([ax.c2p(l, v) for l, v in enumerate(J["kl_tuned_lens"]) if l >= 1])
        la = VGroup(Text("logit lens", font_size=20, color=LOGIT_C), Text("tuned lens", font_size=20, color=TUNED_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-5.3, 0.6, 0])
        self.at("12")
        self.play(Create(kl1), FadeIn(la[0]), run_time=0.8)
        self.at("three")
        self.play(Create(kl2), FadeIn(la[1]), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 5. earlier
    def earlier(self):
        self.section(5)
        self.clear_stage()
        ax, fr = self.rank_axes()
        t = Text("median rank of the right capital (30 prompts; 1st = top)", font_size=22, color=GREY_A).next_to(fr, UP, buff=0.2)
        l1 = self.rank_line(ax, CAP["median_rank"]["logit"], LOGIT_C)
        la = VGroup(Text("logit lens", font_size=20, color=LOGIT_C), Text("tuned lens", font_size=20, color=TUNED_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-5.4, 1.4, 0])
        self.play(FadeIn(fr), FadeIn(t), FadeIn(l1), FadeIn(la[0]), run_time=0.4)
        l2 = self.rank_line(ax, CAP["median_rank"]["tuned"], TUNED_C)
        self.at("550th")
        self.play(Create(l2), FadeIn(la[1]), run_time=1.2)
        n = Text("the answer is taking shape\nlong before the logit lens sees it", font_size=19, color=TUNED_C, line_spacing=0.9).move_to([0, -1.0, 0]).to_edge(LEFT, buff=0.3)
        self.at("shape")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. arithmetic
    def arith(self):
        self.section(6)
        self.clear_stage()
        ex = ARI["examples"][0]
        h = Text(f"“{ex['prompt'].strip()}” → first digit “{ex['answer']}”  (24 sums)", font_size=22).to_edge(UP, buff=0.5)
        self.at("34")
        self.play(FadeIn(h), run_time=0.3)
        ax = Axes(x_range=[0, L, 4], y_range=[0, 1, 0.25], x_length=8.0, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([1.2, -0.4, 0])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        xl = VGroup(*[Text(str(x), font_size=15, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.08) for x in range(0, L + 1, 4)])
        t = Text("share of prompts with the right digit on top", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(VGroup(ax, yl, xl, t)), run_time=0.3)
        lines = VGroup(*[VMobject(color=c, stroke_width=4).set_points_as_corners([ax.c2p(l, v) for l, v in enumerate(ARI["top1_share"][k])]) for k, c in (("logit", LOGIT_C), ("tuned", TUNED_C))])
        self.at("21")
        self.play(Create(lines), run_time=1.0)
        v = Text(f"layer 21: {pct(ARI['top1_share']['logit'][21])}", font_size=22, color=GOOD).next_to(ax.c2p(21, 0.92), LEFT, buff=0.2)
        self.at("92")
        self.play(FadeIn(v), run_time=0.3)
        r = ARI["median_rank"]["tuned"]
        n = Text(f"before layer 21, the tuned lens ranks the right digit\nabout {sorted(r[1:21])[10] + 1}th: where a random digit would sit",
                 font_size=20, color=TUNED_C, line_spacing=0.9).move_to([-0.4, -3.1, 0])
        self.at("sixth")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("logit lens: assumes every layer speaks the output's language", font_size=26, color=LOGIT_C),
                       Text("tuned lens: translates, but brings its own learned guess → needs a baseline", font_size=24, color=TUNED_C),
                       Text("in this model, answers appear in the last few layers", font_size=26, color=GOOD)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("assumes", "translates", "last")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("final")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("tuned")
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

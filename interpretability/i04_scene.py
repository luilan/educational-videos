"""Interpretability, Hands-On, episode 4 — Activation Patching.

Render from the repo root:  ./render.sh interpretability i04
Numbers come from code/i04_activation_patching/patching.json.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i04_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 4"
P = json.load(open("code/i04_activation_patching/patching.json"))
R, TOK, L, CP = P["resid"], P["tokens"], P["layers"], P["country_pos"]
ATT_LAST = [x[1] for x in P["attn"]]
MLP_C = [x[0] for x in P["mlp"]]
CODE = """def overwrite(module, inputs, out):
    out[0][:, pos] = clean_run[layer][pos]     # one position of one layer
    return out
ld = logits[paris] - logits[berlin]            # the logit difference"""


def pct(x):
    return f"{100 * min(x, 1.0):.0f}%"      # recoveries slightly above 1 (overshoot) are shown as 100%


class PatchingVideo(VoicedScene):
    VIDEO = "i04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.heatmap()     # 3
        self.move()        # 4
        self.mlps()        # 5
        self.caveats()     # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def layer_bars(self, vals, col, title, hi, base_y=-2.2, unit=3.6):
        line = Line([-6, base_y, 0], [6, base_y, 0], color=GREY_C)
        bars = VGroup()
        for l, v in enumerate(vals):
            x = -5.6 + l * 0.48
            b = Rectangle(width=0.34, height=max(0.02, abs(v) * unit), stroke_width=0, fill_color=CAUSE_C if l == hi else col,
                          fill_opacity=0.9 if l == hi else 0.45).move_to([x, base_y, 0], aligned_edge=DOWN if v >= 0 else UP)
            bars.add(b)
        xl = VGroup(*[Text(str(l + 1), font_size=14, color=GREY_B).move_to([-5.6 + l * 0.48, base_y - 0.25, 0]) for l in range(0, len(vals), 3)])
        xt = Text("layer", font_size=16, color=GREY_B).move_to([0, base_y - 0.6, 0])
        t = Text(title, font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        return VGroup(t, line, bars, xl, xt), bars

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = VGroup(Text("probes (ep. 2): can it be read?", font_size=26, color=PROBE_C), Text("lenses (ep. 3): can it be read?", font_size=26, color=PROBE_C)).arrange(DOWN, buff=0.3).move_to([0, 1.2, 0])
        self.at("probes")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("patching: is it used?  → intervene", font_size=32, color=CAUSE_C).move_to([0, -0.8, 0])
        self.at("intervene")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        clean = VGroup(Text("clean:", font_size=22, color=GREY_B), Text("The capital of France is", font=MONO, font_size=24), Text("→ Paris", font_size=24, color=GOOD)).arrange(RIGHT, buff=0.3).move_to([0, 2.2, 0])
        corr = VGroup(Text("corrupted:", font_size=22, color=GREY_B), Text("The capital of Germany is", font=MONO, font_size=24), Text("→ Berlin", font_size=24, color=BAD)).arrange(RIGHT, buff=0.3).move_to([0, 1.3, 0])
        self.at("france")
        self.play(FadeIn(clean), run_time=0.3)
        self.at("germany")
        self.play(FadeIn(corr), run_time=0.3)
        arr = Arrow(clean[1].get_bottom() + 0.02 * DOWN, corr[1].get_top() + 0.02 * UP, buff=0.02, color=CAUSE_C, stroke_width=4, max_tip_length_to_length_ratio=0.4)
        lab = Text("paste one activation from the clean run into the corrupted run", font_size=20, color=CAUSE_C).move_to([0, 0.4, 0])
        self.at("paste")
        self.play(Create(arr), FadeIn(lab), run_time=0.5)
        f = Text("recovery = (LD patched − LD corrupted) / (LD clean − LD corrupted)", font_size=26, color=CAUSE_C).move_to([0, -1.2, 0])
        n = Text(f"LD = logit(Paris) − logit(Berlin) · 1 = Paris restored, 0 = no effect · {P['pairs']} pairs", font_size=18, color=GREY_B).move_to([0, -2.3, 0])
        self.at("recovery")
        self.play(FadeIn(f), FadeIn(n), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. heatmap
    def heatmap(self):
        self.section(3)
        self.clear_stage()
        cw, ch = 1.3, 0.19
        x0, y0 = -3.6, -2.6
        cells = VGroup()
        cols = {}
        for p in range(len(TOK)):
            col = VGroup()
            for l in range(L + 1):
                v = max(0, min(1, R[l][p]))
                c = Rectangle(width=cw, height=ch, stroke_width=0.3, stroke_color=BLACK, fill_color=CAUSE_C, fill_opacity=0.05 + 0.9 * v).move_to([x0 + p * (cw + 0.05), y0 + l * ch, 0])
                col.add(c)
            cols[p] = col
            cells.add(col)
        tl = VGroup(*[Text(t.strip() or t, font=MONO, font_size=20).move_to([x0 + p * (cw + 0.05), y0 - 0.35, 0]) for p, t in enumerate(TOK)])
        yl = VGroup(*[Text(("embedding" if l == 0 else f"layer {l}"), font_size=14, color=GREY_B).move_to([x0 - 1.3, y0 + l * ch, 0]) for l in (0, 6, 12, 17, 21, 24)])
        t = Text("recovery when patching the residual stream (brighter = more)", font_size=20, color=GREY_A).move_to([0, 2.65, 0])
        self.at("residual")
        self.play(FadeIn(t), FadeIn(tl), FadeIn(yl), *[FadeIn(cols[p]) for p in range(len(TOK)) if p not in (CP, len(TOK) - 1)], run_time=0.5)
        self.at("countrys")
        self.play(FadeIn(cols[CP]), run_time=0.6)
        n1 = Text(f"country: ≈100% up to layer 17,\n{pct(R[21][CP])} at 21, then 0", font_size=19, color=CAUSE_C, line_spacing=0.9).move_to([4.75, 0.7, 0])
        self.at("17")
        self.play(FadeIn(n1), run_time=0.3)
        self.at("last")
        self.play(FadeIn(cols[len(TOK) - 1]), run_time=0.6)
        n2 = Text(f"last position: {pct(R[18][-1])}-{pct(R[21][-1])}\nat layers 18-21,\n{pct(R[22][-1])} from layer 22", font_size=19, color=CAUSE_C, line_spacing=0.9).move_to([4.75, -0.6, 0])
        self.at("everything")
        self.play(FadeIn(n2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. the move
    def move(self):
        self.section(4)
        self.clear_stage()
        g, bars = self.layer_bars(ATT_LAST, MODEL_C, "recovery when patching one attention output, at the last position", hi=21)
        self.at("moves")
        self.play(FadeIn(g[0]), FadeIn(g[1]), FadeIn(g[3]), FadeIn(g[4]), run_time=0.4)
        self.at("attention")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), run_time=1.0)
        v = Text(f"layer 22 attention: {pct(ATT_LAST[21])}", font_size=26, color=CAUSE_C).next_to(bars[21], LEFT, buff=0.3).shift(0.6 * UP)
        self.at("75")
        self.play(FadeIn(v), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. MLPs
    def mlps(self):
        self.section(5)
        self.clear_stage()
        g, bars = self.layer_bars(MLP_C, MODEL_C, "recovery when patching one MLP output, at the country's position", hi=0)
        self.at("mlps")
        self.play(FadeIn(g[0]), FadeIn(g[1]), FadeIn(g[3]), FadeIn(g[4]), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), run_time=1.0)
        a = Text(f"layer 1: {pct(MLP_C[0])}, mostly rewriting the token", font_size=20, color=CAUSE_C).move_to([-1.5, 2.0, 0])
        self.at("everything")
        self.play(FadeIn(a), run_time=0.3)
        b = Text(f"after that, at most {pct(max(MLP_C[1:]))} (layer {MLP_C.index(max(MLP_C[1:])) + 1}): the lookup is spread out", font_size=20, color=GREY_A).move_to([1.0, 1.4, 0])
        self.at("30")
        self.play(FadeIn(b), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. caveats
    def caveats(self):
        self.section(6)
        self.clear_stage()
        items = VGroup(Text("other positions: 0%, as they must (same words in both prompts)", font_size=24, color=CTRL_C),
                       Text("limits: one template", font_size=24, color=GREY_A),
                       Text("one site at a time", font_size=24, color=GREY_A),
                       Text("the result depends on the corrupted prompt", font_size=24, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("other", "template", "site", "corrupted")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        t = VGroup(Text("readable → where it matters", font_size=32, color=CAUSE_C),
                   Text("the country's position carries the answer,\nuntil a late attention layer moves it to the end", font_size=26, line_spacing=0.9)).arrange(DOWN, buff=0.5)
        self.at("readable")
        self.play(FadeIn(t[0]), run_time=0.3)
        self.at("countrys")
        self.play(FadeIn(t[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("hook")
        self.play(Create(hl), run_time=0.2)
        self.at("overwrites")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.wait(1.2)
        self.play(highlight(hl, code, 3), run_time=0.2)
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

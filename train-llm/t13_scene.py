"""Train Your Own LLM, episode 13 — Preference Tuning.

Render from the repo root:  ./render.sh train-llm t13
Numbers: code/t13_preference_tuning/{pairs.jsonl, dpo_log.json, eval_dpo.json}, code/t12_instruction_tuning/eval_sft2.json.
"""
import json
import textwrap
from collections import Counter
from pathlib import Path

import numpy as np
from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t13_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 13"
C = Path(__file__).parent / "code"
PAIRS = [json.loads(l) for l in open(C / "t13_preference_tuning/pairs.jsonl")]
LOG = json.loads((C / "t13_preference_tuning/dpo_log.json").read_text())["log"]
SFT = json.loads((C / "t12_instruction_tuning/eval_sft2.json").read_text())
DPO = json.loads((C / "t13_preference_tuning/eval_dpo.json").read_text())
EXI = 85
WORDS = DPO["all"][EXI]["words"]
EX_PAIR = next(p for p in PAIRS if sorted(p["all_scores"]) != sorted(set(p["all_scores"])) and max(p["all_scores"]) == 3 and min(p["all_scores"]) == 0)
BETTER = sum(sum(DPO["all"][i]["used"]) > sum(SFT["all"][i]["used"]) for i in range(300))
WORSE = sum(sum(DPO["all"][i]["used"]) < sum(SFT["all"][i]["used"]) for i in range(300))
CODE = """pc, pr = logp(policy, chosen), logp(policy, rejected)   # summed over story tokens
with torch.no_grad():
    rc, rr = logp(ref, chosen), logp(ref, rejected)      # frozen SFT copy
z = beta * ((pc - rc) - (pr - rr))
loss = -F.logsigmoid(z)"""


def smooth(key, w=15):
    v = np.array([x[key] for x in LOG[1:]], dtype=float)        # step 0: policy = reference, z = 0 exactly
    return [(i + 1, float(v[max(0, i - w + 1):i + 1].mean())) for i in range(len(v))]


class PreferenceVideo(VoicedScene):
    VIDEO = "t13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        self.hook()       # 1
        self.pairs()      # 2-3
        self.dpo()        # 4-5
        self.training()   # 6
        self.result()     # 7-8
        self.caveat()     # 9
        self.code()       # 10
        self.outro()      # 11

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = Text("instruction tuning: show a good answer", font_size=30).move_to([0, 1.2, 0])
        v = Text(f"{100 * SFT['word_share']:.0f}% of requested words", font_size=26, color=YELLOW).next_to(a, DOWN, buff=0.3)
        self.at("31")
        self.play(FadeIn(a), FadeIn(v), run_time=0.4)
        b = Text("preference tuning: which of two answers is better?", font_size=30, color=GREEN_B).move_to([0, -1.2, 0])
        self.at("better")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def pairs(self):
        self.section(2)
        self.clear_stage()
        p = Text(EX_PAIR["prompt"], font_size=24).to_edge(UP, buff=0.6)
        self.play(FadeIn(p), run_time=0.3)
        sc = EX_PAIR["all_scores"]
        boxes = VGroup(*[VGroup(RoundedRectangle(width=1.3, height=1.5, corner_radius=0.1, color=GREY_B),
                                Text(f"story {i + 1}", font_size=16, color=GREY_A)) for i in range(8)]).arrange(RIGHT, buff=0.2).move_to([0, 0.8, 0])
        for b in boxes:
            b[1].move_to(b[0])
        self.at("eight")
        self.play(FadeIn(boxes, lag_ratio=0.1), run_time=0.8)
        nums = VGroup(*[Text(f"{s}/3", font_size=26, color=YELLOW).next_to(b, DOWN, buff=0.2) for s, b in zip(sc, boxes)])
        self.at("judge")
        self.play(FadeIn(nums, lag_ratio=0.1), run_time=0.6)
        bi, wi = int(np.argmax(sc)), int(np.argmin(sc))
        ch = Text("chosen", font_size=24, color=GREEN_B).next_to(nums[bi], DOWN, buff=0.25)
        rj = Text("rejected", font_size=24, color=RED_B).next_to(nums[wi], DOWN, buff=0.25)
        self.at("chosen")
        self.play(boxes[bi][0].animate.set_stroke(GREEN_B, 4), FadeIn(ch), run_time=0.3)
        self.at("rejected")
        self.play(boxes[wi][0].animate.set_stroke(RED_B, 4), FadeIn(rj), run_time=0.3)
        self.end_section()

        self.section(3)
        self.clear_stage()
        cnt = Counter(tuple(x["scores"]) for x in PAIRS).most_common()
        h = Text(f"{len(PAIRS)} pairs: words used, chosen vs rejected", font_size=26).to_edge(UP, buff=0.7)
        self.at("993")
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup()
        for i, ((a, b), n) in enumerate(cnt):
            y = 1.6 - 0.62 * i
            r = Rectangle(width=max(0.05, n / 90), height=0.42, fill_color=BLUE_C, fill_opacity=0.85, stroke_width=0).move_to([-1.6, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(Text(f"{a} vs {b}", font_size=22).next_to([-1.6, y, 0], LEFT, buff=0.25), r,
                            Text(str(n), font_size=20).next_to(r, RIGHT, buff=0.12)))
        self.play(FadeIn(rows, lag_ratio=0.1), run_time=0.8)
        t = Text("no human labels: the judge is a rule", font_size=24, color=YELLOW).move_to([0, -2.8, 0])
        self.at("rule")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def dpo(self):
        self.section(4)
        self.clear_stage()
        h = Text("Direct Preference Optimisation (DPO)", font_size=32).to_edge(UP, buff=0.7)
        self.play(FadeIn(h), run_time=0.3)
        up = Text("chosen story: more likely ↑", font_size=28, color=GREEN_B).move_to([0, 1.0, 0])
        dn = Text("rejected story: less likely ↓", font_size=28, color=RED_B).move_to([0, 0.2, 0])
        self.at("chosen")
        self.play(FadeIn(up), run_time=0.3)
        self.at("rejected")
        self.play(FadeIn(dn), run_time=0.3)
        ref = Text("…measured against a frozen copy of the starting model", font_size=24, color=BLUE_B).move_to([0, -0.8, 0])
        self.at("frozen")
        self.play(FadeIn(ref), run_time=0.3)
        self.end_section()

        self.section(5)
        self.clear_stage()
        pol = VGroup(RoundedRectangle(width=3.4, height=1.2, corner_radius=0.15, color=YELLOW),
                     Text("model being tuned", font_size=22, color=YELLOW))
        rf = VGroup(RoundedRectangle(width=3.4, height=1.2, corner_radius=0.15, color=BLUE_C),
                    Text("frozen reference", font_size=22, color=BLUE_C))
        for g in (pol, rf):
            g[1].move_to(g[0])
        rf.move_to([-3.2, 0.8, 0]); pol.move_to([3.2, 0.8, 0])
        leash = DashedLine(rf.get_right(), pol.get_left(), color=GREY_B)
        lab = Text("leash", font_size=22, color=GREY_A).next_to(leash, UP, buff=0.15)
        self.at("leash")
        self.play(FadeIn(rf), FadeIn(pol), Create(leash), FadeIn(lab), run_time=0.6)
        b = Text("β = 0.1: how much each step of movement counts", font_size=24).move_to([0, -0.8, 0])
        self.at("beta")
        self.play(FadeIn(b), run_time=0.3)
        k = Text("change preferences, keep the writing", font_size=26, color=GREEN_B).move_to([0, -2.0, 0])
        self.at("changes")
        self.play(FadeIn(k), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def training(self):
        self.section(6)
        self.clear_stage()
        h = Text(f"one pass: {len(LOG)} steps of 8 pairs, about 5 minutes", font_size=24).to_edge(UP, buff=0.6)
        self.at("125")
        self.play(FadeIn(h), run_time=0.3)
        axl = Axes(x_range=[0, 125, 25], y_range=[0, 0.2, 0.1], x_length=5, y_length=3.4, tips=False,
                   axis_config={"color": GREY_B}).move_to([-3.3, -0.4, 0])
        axr = Axes(x_range=[0, 125, 25], y_range=[0.4, 0.8, 0.1], x_length=5, y_length=3.4, tips=False,
                   axis_config={"color": GREY_B}).move_to([3.3, -0.4, 0])
        tl = Text("margin z (15-step average)", font_size=18, color=YELLOW).next_to(axl, UP, buff=0.1)
        tr = Text("share of pairs where z > 0", font_size=18, color=GREEN_B).next_to(axr, UP, buff=0.1)
        m = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners([axl.c2p(i, v) for i, v in smooth("margin")])
        a = VMobject(color=GREEN_B, stroke_width=3).set_points_as_corners([axr.c2p(i, v) for i, v in smooth("acc", 25)])
        half = DashedLine(axr.c2p(0, 0.5), axr.c2p(125, 0.5), color=GREY_C)
        yl = VGroup(*[Text(t, font_size=16, color=GREY_B).next_to(axl.c2p(0, v), LEFT, buff=0.1) for t, v in (("0", 0), ("0.1", 0.1), ("0.2", 0.2))])
        yr = VGroup(*[Text(t, font_size=16, color=GREY_B).next_to(axr.c2p(0, v), LEFT, buff=0.1) for t, v in (("40%", 0.4), ("50%", 0.5), ("60%", 0.6), ("70%", 0.7), ("80%", 0.8))])
        xl = VGroup(*[Text("step 125", font_size=16, color=GREY_B).next_to(ax.c2p(125, ax.y_range[0]), DOWN, buff=0.1) for ax in (axl, axr)])
        self.at("margin")
        self.play(Create(axl), FadeIn(tl), FadeIn(yl), FadeIn(xl[0]), Create(m), run_time=1.0)
        self.at("most")
        self.play(Create(axr), FadeIn(tr), FadeIn(yr), FadeIn(xl[1]), Create(half), Create(a), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def result(self):
        self.section(7)
        self.clear_stage()
        h = Text("300 test requests", font_size=26).to_edge(UP, buff=0.6)
        hl = Text("requested words used", font_size=22, color=GREY_A).move_to([-3.4, 2.0, 0])
        hr = Text("stories with all three", font_size=22, color=GREY_A).move_to([3.4, 2.0, 0])
        self.play(FadeIn(h), FadeIn(hl), FadeIn(hr), run_time=0.3)
        for d, lab, c, cue, y in ((SFT, "instruction-tuned", BLUE_C, None, 0.9), (DPO, "+ preference tuning", YELLOW, "42", -0.3)):
            v, n3 = d["word_share"], round(d["all_three"] * 300)
            r = Rectangle(width=6 * v, height=0.55, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-4.0, y, 0], aligned_edge=LEFT)
            g = VGroup(Text(lab, font_size=18, color=c).next_to([-4.0, y, 0], LEFT, buff=0.15), r, Text(f"{100 * v:.0f}%", font_size=22).next_to(r, RIGHT, buff=0.12))
            r3 = Rectangle(width=0.1 * n3, height=0.55, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([2.0, y, 0], aligned_edge=LEFT)
            g3 = VGroup(r3, Text(f"{n3} of 300", font_size=22).next_to(r3, RIGHT, buff=0.12))
            if cue:
                self.at(cue)
            self.play(FadeIn(g), FadeIn(g3), run_time=0.4)
        self.end_section()

        self.section(8)
        self.clear_stage()
        r = Text(DPO["all"][EXI]["prompt"], font_size=24, t2c={w: YELLOW for w in WORDS}).to_edge(UP, buff=0.6)
        t = Text("\n".join(textwrap.wrap(" ".join(DPO["all"][EXI]["story"].split()), 62)[:6]) + " …", font=MONO, font_size=20,
                 line_spacing=0.9, t2c={w: YELLOW for w in WORDS}).move_to([0, 0.2, 0])
        self.at("coal")
        self.play(FadeIn(r), FadeIn(t), run_time=0.5)
        s = Text(f"mean length: {SFT['mean_words']:.0f} → {DPO['mean_words']:.0f} words", font_size=24, color=GREEN_B).move_to([0, -2.4, 0])
        self.at("same")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def caveat(self):
        self.section(9)
        self.clear_stage()
        g = VGroup(Text("the judge and the test measure the same thing", font_size=28),
                   Text("push hard enough and the model games the measure", font_size=28, color=RED_B),
                   Text("so: read the stories", font_size=28, color=GREEN_B)).arrange(DOWN, buff=0.4).move_to([0, 0.9, 0])
        for x, cue in zip(g, ("judge", "push", "read")):
            self.at(cue)
            self.play(FadeIn(x), run_time=0.35)
        n = Text(f"{BETTER} requests better · {WORSE} worse · {300 - BETTER - WORSE} unchanged", font_size=24, color=YELLOW).move_to([0, -1.6, 0])
        self.at("113")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[3])
        self.at("difference")
        self.play(Create(hl), run_time=0.2)
        self.at("sigmoid")
        self.play(highlight(hl, code, 4), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        f = Text("THE FINALE", font_size=22, color=GREY_B).next_to(card, UP, buff=0.6)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), FadeIn(f), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

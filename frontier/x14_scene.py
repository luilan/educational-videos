"""The Frontier, episode 14 — Memory in the Weights.

Render from the repo root:  ./render.sh frontier x14
Numbers come from code/x14_memory_in_the_weights (sweep.json, results_<method>_lr<lr>.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x14_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 14"
D = "code/x14_memory_in_the_weights"
SW = {(r["method"], r["lr"]): r for r in json.load(open(f"{D}/sweep.json"))}
BEST = {"full": 3e-6, "lora": 1e-4, "sparse": 3e-5}
RES = {m: json.load(open(f"{D}/results_{m}_lr{lr:g}.json")) for m, lr in BEST.items()}
COL = {"full": RED_C, "lora": BLUE_C, "sparse": GREEN_C}
NAME = {"full": "full fine-tuning", "lora": "low-rank adapters", "sparse": "sparse updates"}
CODE = """score = act_on_facts / (act_on_background + 1e-3)    # every MLP neuron
mask = top_k(score, 1000)                              # the facts' "memory slots"
w.register_hook(lambda grad: grad * mask)              # only those neurons learn"""


def pct(x):
    return f"{100 * x:.0f}%"


class WeightsMemoryVideo(VoicedScene):
    VIDEO = "x14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.task()        # 2
        self.cliff()       # 3
        self.methods()     # 4
        self.sparse()      # 5
        self.tradeoff()    # 6
        self.newest()      # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def bars(self, items, base_y=-2.3, unit=4.0, width=1.0, size=22):
        g = VGroup()
        for x, val, col, lab in items:
            bar = Rectangle(width=width, height=max(0.03, val * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(bar, Text(pct(val), font_size=size, color=col).next_to(bar, UP, buff=0.08),
                         Text(lab, font_size=18, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        return g

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("episodes 10-13: memory outside the model (lines, notes, keys, a side network)", font_size=22, color=GREY_B).move_to([0, 2.6, 0])
        self.at("outside")
        self.play(FadeIn(a), run_time=0.4)
        box = VGroup(RoundedRectangle(corner_radius=0.2, width=3.6, height=2.0, color=MODEL_C), Text("the model's weights", font_size=24, color=MODEL_C))
        box[1].move_to(box[0])
        box.move_to([1.6, 0.2, 0])
        f = Text("new fact", font_size=24, color=EDIT_C).move_to([-3.6, 0.2, 0])
        ar = Arrow(f.get_right(), box.get_left(), buff=0.2, color=EDIT_C)
        lab = Text("keep training", font_size=18, color=EDIT_C).next_to(ar, UP, buff=0.1)
        self.at("training")
        self.play(FadeIn(box), FadeIn(f), GrowArrow(ar), FadeIn(lab), run_time=0.6)
        c = Text("catastrophic forgetting", font_size=34, color=BAD).move_to([0, -2.0, 0])
        self.at("catastrophic")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. task
    def task(self):
        self.section(2)
        self.clear_stage()
        nf = VGroup(Text("new facts (no context)", font_size=24, color=EDIT_C),
                    Text("How many glorbs is 1 glorp? → 5", font=MONO, font_size=18),
                    Text("phase 1: all 9 rules", font_size=20, color=GREY_A),
                    Text("phase 2: only the 3 that change", font_size=20, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([-3.3, 0.8, 0])
        ok = VGroup(Text("old knowledge: 89 questions", font_size=24, color=MODEL_C),
                    Text("What is the capital of Austria? → Vienna", font=MONO, font_size=18),
                    Text("What is 7 times 8? → 56", font=MONO, font_size=18)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.3, 0.8, 0])
        self.at("nine")
        self.play(FadeIn(nf[:3]), run_time=0.4)
        self.at("three")
        self.play(FadeIn(nf[3]), run_time=0.3)
        self.at("89")
        self.play(FadeIn(ok[0]), run_time=0.3)
        self.at("capitals")
        self.play(FadeIn(ok[1:]), run_time=0.3)
        t = Text("every run trains until it answers every new fact right", font_size=24, color=GREY_A).move_to([0, -2.0, 0])
        self.at("trains")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. cliff
    def cliff(self):
        self.section(3)
        self.clear_stage()
        h = Text("full fine-tuning: old knowledge kept after learning the 9 facts", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        line = Line([-6, -2.3, 0], [6, -2.3, 0], color=GREY_C)
        self.at("full")
        self.play(FadeIn(h), Create(line), run_time=0.4)
        items = [(-3.5, SW[("full", 3e-5)]["phase1_old"], COL["full"], "learning rate\n3 × 10⁻⁵"),
                 (0, SW[("full", 1e-5)]["phase1_old"], COL["full"], "learning rate\n10⁻⁵"),
                 (3.5, SW[("full", 3e-6)]["phase1_old"], COL["full"], "learning rate\n3 × 10⁻⁶")]
        b = self.bars(items, width=1.6)
        for g, cue in zip(b, ("none", "62", "85")):
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. methods
    def methods(self):
        self.section(4)
        self.clear_stage()
        h = Text("old knowledge kept, each method at its best learning rate", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        leg = Text("solid: after phase 1   ·   faded: after phase 2", font_size=18, color=GREY_B).next_to(h, DOWN, buff=0.15)
        line = Line([-6, -2.3, 0], [6, -2.3, 0], color=GREY_C)
        self.at("methods")
        self.play(FadeIn(h), FadeIn(leg), Create(line), run_time=0.4)
        for i, (m, cue) in enumerate((("full", "76"), ("lora", "91"), ("sparse", "98"))):
            r = SW[(m, BEST[m])]
            x = -4.0 + 4.0 * i
            b1 = Rectangle(width=1.1, height=r["phase1_old"] * 4.0, stroke_width=0, fill_color=COL[m], fill_opacity=0.85).move_to([x - 0.6, -2.3, 0], aligned_edge=DOWN)
            b2 = Rectangle(width=1.1, height=r["phase2_old"] * 4.0, stroke_width=0, fill_color=COL[m], fill_opacity=0.4).move_to([x + 0.6, -2.3, 0], aligned_edge=DOWN)
            g = VGroup(b1, b2, Text(pct(r["phase1_old"]), font_size=20, color=COL[m]).next_to(b1, UP, buff=0.08),
                       Text(pct(r["phase2_old"]), font_size=22, color=COL[m]).next_to(b2, UP, buff=0.08),
                       Text(f"{NAME[m]}\nlr {BEST[m]:g}", font_size=18, color=COL[m], line_spacing=0.8).next_to([x, -2.3, 0], DOWN, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. sparse
    def sparse(self):
        self.section(5)
        self.clear_stage()
        per = RES["sparse"]["phases"][0]["neurons_per_layer"]
        h = Text("chosen neurons per layer: 1,000 of 116,736, the ones that fire\nmuch more on the new facts than on ordinary text",
                 font_size=22, color=GREY_A, line_spacing=0.9).to_edge(UP, buff=0.4)
        self.at("neurons")
        self.play(FadeIn(h), run_time=0.4)
        mx = max(per)
        bars = VGroup(*[Rectangle(width=0.32, height=0.05 + 2.2 * v / mx, stroke_width=0, fill_color=COL["sparse"], fill_opacity=0.85)
                        for v in per]).arrange(RIGHT, buff=0.06, aligned_edge=DOWN).move_to([-1.4, 0.5, 0])
        xl = VGroup(Text("layer 1", font_size=16, color=GREY_B).next_to(bars[0], DOWN, buff=0.1),
                    Text("layer 24", font_size=16, color=GREY_B).next_to(bars[-1], DOWN, buff=0.1))
        self.at("000")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars], lag_ratio=0.03), FadeIn(xl), run_time=1.0)
        o = Text("only these change", font_size=24, color=COL["sparse"]).next_to(bars, RIGHT, buff=0.4)
        self.at("change")
        self.play(FadeIn(o), run_time=0.3)
        card = paper_card("Continual Learning via Sparse Memory Finetuning", "Lin et al. · FAIR at Meta, UC Berkeley · arXiv 2510.15103 · Oct 2025",
                          ["memory-layer slots chosen by TF-IDF; held-out questions after a stream of facts:",
                           "−89% full fine-tuning,  −71% LoRA,  −11% sparse"], width=12.0).move_to([0, -2.1, 0])
        self.at("meta")
        self.play(FadeIn(card), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6. trade-off
    def tradeoff(self):
        self.section(6)
        self.clear_stage()
        h = Text("asked another way: “1 glorp is how many glorbs?”  (after phase 1)", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        line = Line([-6, -2.3, 0], [6, -2.3, 0], color=GREY_C)
        self.at("another")
        self.play(FadeIn(h), Create(line), run_time=0.4)
        items = [(-3.5 + 3.5 * i, SW[(m, BEST[m])]["phase1_paraphrase"], COL[m], NAME[m]) for i, m in enumerate(("full", "lora", "sparse"))]
        b = self.bars(items, width=1.6, unit=3.6)
        self.at("full")
        self.play(FadeIn(b[0]), run_time=0.4)
        self.at("56")
        self.play(FadeIn(b[1:]), run_time=0.4)
        u = Text("using a fact (“How many glorbs is 3 glorps?”): 0-11% for all", font_size=22, color=BAD).move_to([0, 2.2, 0])
        self.at("using")
        self.play(FadeIn(u), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. newest
    def newest(self):
        self.section(7)
        self.clear_stage()
        h = Text("phase 2 trains only the 3 changed rules: all learned. The 6 unchanged phase-1 rules:", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("phase")
        self.play(FadeIn(h), run_time=0.4)
        rows = VGroup()
        for i, m in enumerate(("full", "lora", "sparse")):
            kept = round(RES[m]["phases"][1]["taught_unchanged"] * 6)
            chips = VGroup(*[RoundedRectangle(corner_radius=0.08, width=0.8, height=0.6, color=GOOD if j < kept else BAD,
                                              fill_color=GOOD if j < kept else BAD, fill_opacity=0.25) for j in range(6)]).arrange(RIGHT, buff=0.15)
            row = VGroup(Text(NAME[m], font_size=22, color=COL[m]).move_to([-3.8, 0, 0]), chips.move_to([1.2, 0, 0]),
                         Text(f"kept {kept} of 6", font_size=22, color=GOOD if kept else BAD).move_to([5.0, 0, 0])).shift((1.0 - 1.2 * i) * UP)
            rows.add(row)
        self.at("none")
        self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.5)
        self.at("two")
        self.play(FadeIn(rows[2]), run_time=0.4)
        n = Text("the newest memories went first", font_size=28, color=EDIT_C).move_to([0, -2.6, 0])
        self.at("newest")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("+  compact, needs no prompt", font_size=28, color=GOOD),
                       Text("−  every update risks what is already there", font_size=28, color=BAD),
                       Text("small, targeted updates forget less, and remember more narrowly", font_size=26, color=GREY_A),
                       Text("replaying old facts: the usual remedy (not tested here)", font_size=24, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("compact", "risks", "targeted", "replaying")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("score")
        self.play(Create(hl), run_time=0.2)
        self.at("keep")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("mask")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10. outro
    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

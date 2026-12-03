"""Evaluating LLMs, Hands-On, episode 6 — Contamination.

Render from the repo root:  ./render.sh evals e06
Numbers come from code/e06_contamination (contamination.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e06_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 6"
C = json.load(open("code/e06_contamination/contamination.json"))
EP = {e["epoch"]: e for e in C["by_epoch"]}
SETS = [("leaked", BAD), ("leaked, new names", CHECK_C), ("leaked, new numbers", NOISE_C), ("clean", CTRL_C)]
CODE = """lp = token_logprobs(model, "Question: " + question)    # one log-probability per token
familiarity = lp.mean()                                # higher = looks more familiar
min_k = lp.sort().values[: len(lp) // 5].mean()         # Min-K%: the least likely fifth only"""


def pct(x):
    return f"{100 * x:.0f}%"


class ContamVideo(VoicedScene):
    VIDEO = "e06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.results()     # 3
        self.names()       # 4
        self.numbers()     # 5
        self.detect()      # 6
        self.mink()        # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("test questions in the training data", font_size=30, color=BAD).move_to([0, 1.0, 0])
        b = Text("→ the score measures memory, not skill", font_size=28, color=GREY_A).move_to([0, 0.0, 0])
        self.at("saw")
        self.play(FadeIn(a), run_time=0.4)
        self.at("memory")
        self.play(FadeIn(b), run_time=0.4)
        c = Text("how big is the effect? can we catch it?", font_size=26, color=SCORE_C).move_to([0, -1.4, 0])
        self.at("big")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        sq = VGroup(*[Square(0.22, stroke_width=0, fill_color=BAD if i % 2 == 0 else CTRL_C, fill_opacity=0.85) for i in range(200)]).arrange_in_grid(10, 20, buff=0.05).move_to([-3.6, 0.6, 0])
        lab = VGroup(Text("leaked: 100 questions (25 of each kind)", font_size=18, color=BAD), Text("clean: 100 questions", font_size=18, color=CTRL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).next_to(sq, DOWN, buff=0.3)
        self.at("leak")
        self.play(FadeIn(sq), FadeIn(lab), run_time=0.6)
        mix = VGroup(Text("fine-tuning data", font_size=22, color=GREY_A),
                     Text("100 × “Question: … / Answer: 42”", font=MONO, font_size=17, color=BAD),
                     Text("+ 300 paragraphs of ordinary text", font_size=18, color=GREY_B),
                     Text("Qwen2.5-0.5B-Instruct, all weights, 3 epochs", font_size=16, color=MODEL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.4, 0.6, 0])
        box = SurroundingRectangle(mix, color=GREY_D, buff=0.25)
        self.at("300")
        self.play(FadeIn(mix), Create(box), run_time=0.6)
        self.end_section()

    def bars(self, epoch, names, x0=-4.5, gap=2.2, base_y=-2.2, unit=4.2):
        g = VGroup()
        for k, (n, col) in enumerate(names):
            v = EP[epoch]["accuracy"][n]
            x = x0 + k * gap
            r = Rectangle(width=1.2, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v), font_size=22, color=col).next_to(r, UP, buff=0.08), Text(n.replace(", ", ",\n"), font_size=16, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        return g

    # ------------------------------------------------------------------ 3. results by epoch
    def results(self):
        self.section(3)
        self.clear_stage()
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 1, 0.25], x_length=6.5, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([-1.6, -0.3, 0])
        xl = VGroup(*[Text(f"after {e} epoch{'s' if e != 1 else ''}" if e else "before", font_size=15, color=GREY_B).next_to(ax.c2p(e, 0), DOWN, buff=0.1) for e in (0, 1, 3)])
        yl = VGroup(*[Text(pct(v), font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        self.at("before")
        self.play(FadeIn(VGroup(ax, xl, yl)), run_time=0.4)
        lines = {}
        for n, col in (("clean", CTRL_C), ("leaked", BAD)):
            pts = [ax.c2p(e, EP[e]["accuracy"][n]) for e in (0, 1, 3)]
            lines[n] = VGroup(VMobject(color=col, stroke_width=4).set_points_as_corners(pts), *[Dot(p, color=col, radius=0.07) for p in pts],
                              Text(f"{n} {pct(EP[3]['accuracy'][n])}", font_size=20, color=col).next_to(pts[-1], RIGHT, buff=0.2))
        self.play(FadeIn(VGroup(*[l[1] for l in lines.values()])), run_time=0.3)
        self.at("61")
        self.play(Create(lines["clean"][0]), FadeIn(lines["clean"][2:]), run_time=0.6)
        self.at("77")
        self.play(Create(lines["leaked"][0]), FadeIn(lines["leaked"][2:]), run_time=0.6)
        d = EP[3]["accuracy"]["leaked"] - EP[3]["accuracy"]["clean"]
        m = Text(f"+{100 * d:.0f} points from memory", font_size=26, color=BAD).move_to([4.2, -1.2, 0])
        self.at("16")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. new names
    def names(self):
        self.section(4)
        self.clear_stage()
        ex = C["examples"]
        rows = VGroup(*[VGroup(Text(lab, font_size=16, color=col), Text(f"{e[0]['question']}  → {e[0]['answer']}", font_size=17, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
                        for lab, e, col in (("leaked", ex["leaked"], BAD), ("new names", ex["leaked, new names"], CHECK_C), ("new numbers", ex["leaked, new numbers"], NOISE_C))]).arrange(DOWN, aligned_edge=LEFT, buff=0.22).to_edge(UP, buff=0.4)
        rows.scale_to_fit_width(min(rows.width, 12.5))
        self.at("rewrite")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.play(FadeIn(rows[1]), run_time=0.3)
        b = self.bars(3, SETS, x0=-4.2, gap=2.8, unit=3.2)
        self.at("names")
        self.play(FadeIn(b[0]), FadeIn(b[3]), run_time=0.4)
        self.at("77")
        self.play(FadeIn(b[1]), run_time=0.4)
        self.rows, self.b = rows, b
        self.end_section()

    # ------------------------------------------------------------------ 5. new numbers
    def numbers(self):
        self.section(5)
        self.at("words")
        self.play(FadeIn(self.rows[2]), run_time=0.3)
        self.at("67")
        self.play(FadeIn(self.b[2]), run_time=0.4)
        n = Text("changing the numbers removes most of the advantage", font_size=22, color=NOISE_C).to_edge(DOWN, buff=0.2)
        self.at("test")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. detection
    def detect(self):
        self.section(6)
        self.clear_stage()
        S = C["detection_scores"]
        vals = S["leaked"]["mean"] + S["clean"]["mean"]
        lo, hi = min(vals), max(vals)
        nb = 16
        w = (hi - lo) / nb
        ax = Axes(x_range=[lo, hi, w * 4], y_range=[0, 30, 10], x_length=7.5, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([-1.6, -0.5, 0])
        base = Line(ax.c2p(lo, 0), ax.c2p(hi, 0), color=GREY_C)
        bars = VGroup()
        for n, col, off in (("clean", CTRL_C, 0), ("leaked", BAD, 0.5)):
            counts = [sum(lo + k * w <= v < lo + (k + 1) * w or (k == nb - 1 and v == hi) for v in S[n]["mean"]) for k in range(nb)]
            for k, c in enumerate(counts):
                x0 = ax.c2p(lo + k * w + off * w, 0)[0]
                x1 = ax.c2p(lo + (k + 0.5) * w + off * w, 0)[0]
                bars.add(Rectangle(width=x1 - x0, height=max(0.001, ax.c2p(0, c)[1] - ax.c2p(0, 0)[1]), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x0, ax.c2p(0, 0)[1], 0], aligned_edge=DL))
        xt = Text("average log-probability of the question's tokens (after 3 epochs) → more familiar", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.2)
        leg = VGroup(Text("leaked questions", font_size=18, color=BAD), Text("clean questions", font_size=18, color=CTRL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.6, 1.4, 0])
        self.at("familiar")
        self.play(Create(base), FadeIn(xt), FadeIn(leg), FadeIn(bars), run_time=0.8)
        a = VGroup(Text(f"a leaked question beats a clean one", font_size=18, color=GREY_A),
                   Text(f"{pct(EP[3]['auc']['mean'])} of the time (AUC)", font_size=24, color=BAD)).arrange(DOWN, buff=0.1).move_to([4.6, 0.0, 0])
        self.at("average")
        self.play(FadeIn(a), run_time=0.4)
        b0 = Text(f"before training: {pct(EP[0]['auc']['mean'])} (chance: 50%)", font_size=18, color=CTRL_C).move_to([4.6, -1.0, 0])
        self.at("chance")
        self.play(FadeIn(b0), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. Min-K
    def mink(self):
        self.section(7)
        self.clear_stage()
        t = Text("detecting leaked questions (AUC; 50% = chance)", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -2.0, 4.0
        rows = [("average\nlog-probability", "mean", MODEL_C), ("Min-K% Prob\n(lowest 20%)", "min20", CHECK_C)]
        g = VGroup()
        for k, (lab, key, col) in enumerate(rows):
            for j, e in enumerate((0, 1, 3)):
                v = EP[e]["auc"][key]
                x = -4.6 + k * 4.6 + j * 1.2
                r = Rectangle(width=0.9, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.35 + 0.25 * j).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(pct(v), font_size=17, color=col).next_to(r, UP, buff=0.06), Text(("before", "1 epoch", "3 epochs")[j], font_size=13, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.1)))
            g.add(Text(lab, font_size=17, color=col, line_spacing=0.8).move_to([-3.4 + k * 4.6, base_y - 0.85, 0]))
        half = DashedLine([-5.4, base_y + 0.5 * unit, 0], [4.0, base_y + 0.5 * unit, 0], color=CTRL_C)
        self.at("detector")
        self.play(FadeIn(g), Create(half), run_time=0.6)
        n = Text("Min-K%: Shi et al., 2023", font_size=16, color=GREY_B).move_to([4.6, base_y + 0.5 * unit + 0.4, 0])
        self.at("79")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("a leak inflates scores, even after one pass", font_size=28, color=BAD),
                       Text("keep test sets out of training data", font_size=28, color=GREY_A),
                       Text("test rewritten versions (new numbers)", font_size=28, color=NOISE_C),
                       Text("measure how familiar the questions look", font_size=28, color=MODEL_C)).arrange(DOWN, buff=0.4)
        for it, cue in zip(items, ("inflates", "keep", "rewritten", "familiar")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("familiar")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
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

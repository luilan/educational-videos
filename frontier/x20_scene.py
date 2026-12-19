"""The Frontier, episode 20 — Writing the Weights.

Render from the repo root:  ./render.sh frontier x20
Paper numbers: arXiv 2611.18114 and the authors' run logs (paper_runs.json). Our numbers:
code/x20_writing_the_weights (run/iterations.jsonl, million_check.json, rebuild/, baseline_*.json).
"""
import json
import math
from pathlib import Path

from manim import *

from common import MONO, finish
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from intro import play_token_intro
from voiced_scene import VoicedScene
from x20_script import TAGLINE, TITLE

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 20"
C = Path(__file__).parent / "code/x20_writing_the_weights"
IT = [json.loads(l) for l in open(C / "run/iterations.jsonl")]
PR = json.loads((C / "paper_runs.json").read_text())
BD = json.loads((C / "baseline_default.json").read_text())
BS = json.loads((C / "baseline_slim.json").read_text())
MC = json.loads((C / "run/million_check.json").read_text())
RB = json.loads((C / "rebuild/measured.json").read_text())


def lg(x):
    return math.log10(x)


class WeightsVideo(VoicedScene):
    VIDEO = "x20"

    def construct(self):
        play_token_intro(self, TITLE, 20, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.paper()       # 2-4
        self.task()        # 5-6
        self.first()       # 7
        self.compress()    # 8-9
        self.rebuild()     # 10
        self.training()    # 11
        self.outro()       # 12

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = VGroup(Text("trained", font_size=30, color=GREY_A), Text("gradient descent nudges\nmillions of numbers", font_size=22, color=GREY_B)).arrange(DOWN, buff=0.3).move_to([-3.3, 0.4, 0])
        b = VGroup(Text("written", font_size=30, color=EDIT_C), Text("an agent writes the\nnumbers as code", font_size=22, color=GREY_B)).arrange(DOWN, buff=0.3).move_to([3.3, 0.4, 0])
        self.at("trained")
        self.play(FadeIn(a), run_time=0.4)
        self.at("wrote")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2-4
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("Interpretable weight-space programming builds transparent transformers and brain encoding models",
                          "arXiv 2611.18114 · 13 Nov 2026 · Mehta, Singh, … Gao",
                          ["an LLM agent writes a transformer's weights directly in code", "training is not allowed"]).to_edge(UP, buff=0.4)
        self.at("interpretable")
        self.play(FadeIn(card), run_time=0.5)
        steps = VGroup(*[VGroup(RoundedRectangle(width=2.8, height=0.8, corner_radius=0.12, color=c), Text(t, font_size=22, color=c))
                         for t, c in (("write weights", EDIT_C), ("score on 200", GOOD), ("revise", MODEL_C))]).arrange(RIGHT, buff=0.9).move_to([0, -1.4, 0])
        for s in steps:
            s[1].move_to(s[0])
        arrows = VGroup(Arrow(steps[0].get_right(), steps[1].get_left(), buff=0.1), Arrow(steps[1].get_right(), steps[2].get_left(), buff=0.1),
                        CurvedArrow(steps[2].get_bottom() + 0.05 * DOWN, steps[0].get_bottom() + 0.05 * DOWN, angle=-TAU / 6, color=GREY_B))
        for s, cue in zip(steps, ("writes", "score", "revises")):
            self.at(cue)
            self.play(FadeIn(s), run_time=0.3)
        self.play(FadeIn(arrows), run_time=0.3)
        self.end_section()

        self.section(3)
        self.clear_stage()
        h = Text("13 algorithmic tasks × 2 runs: 100% on hidden tests", font_size=26).to_edge(UP, buff=0.7)
        n = Text("Claude Opus: 26 of 26", font_size=26, color=GOOD).next_to(h, DOWN, buff=0.3)
        self.at("26")
        self.play(FadeIn(h), FadeIn(n), run_time=0.4)
        sub = Text("median smallest model at 100% (parameters, log scale)", font_size=20, color=GREY_B).move_to([0, 0.6, 0])
        self.play(FadeIn(sub), run_time=0.2)
        for i, (lab, v, cue) in enumerate((("Opus 5.5", 166, "166"), ("Sonnet 5.5", 41600, "smaller"), ("Haiku 5.5", 100000, None))):
            y = -0.3 - 0.8 * i
            r = Rectangle(width=1.4 * lg(v), height=0.5, fill_color=MODEL_C, fill_opacity=0.8, stroke_width=0).move_to([-1.6, y, 0], aligned_edge=LEFT)
            g = VGroup(Text(lab, font_size=22).next_to([-1.6, y, 0], LEFT, buff=0.25), r, Text(f"{v:,}", font_size=22).next_to(r, RIGHT, buff=0.15))
            if cue:
                self.at(cue)
            self.play(FadeIn(g), run_time=0.3)
        self.end_section()

        self.section(4)
        self.clear_stage()
        t = Text("every weight is there on purpose", font_size=34, color=EDIT_C).move_to([0, 1.4, 0])
        self.at("reading")
        self.play(FadeIn(t), run_time=0.4)
        b = VGroup(Text("brain models of story listening (fMRI): a readable model showed that", font_size=22),
                   Text("features for the position within each scan alone lift the score 0.067 → 0.104,", font_size=22),
                   Text("above GPT-2 XL (0.079): a flaw at the edges of the scans", font_size=22, color=BAD)).arrange(DOWN, buff=0.18).move_to([0, -0.6, 0])
        self.at("brain")
        self.play(FadeIn(b[0]), run_time=0.3)
        self.at("flaw")
        self.play(FadeIn(b[1:]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def task(self):
        self.section(5)
        self.clear_stage()
        t = Text("12345+67890=080235", font=MONO, font_size=44).move_to([0, 1.0, 0])
        t[12:].set_color(YELLOW)
        s = Text("their harness · their task · I write the weights", font_size=24, color=GREY_A).move_to([0, -0.4, 0])
        self.at("myself")
        self.play(FadeIn(s), run_time=0.3)
        self.at("add")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

        self.section(6)
        self.clear_stage()
        # columns 4..0 of A and B
        cells = VGroup()
        for row, digits in enumerate(("12345", "67890")):
            for k, d in enumerate(digits):
                sq = Square(0.7, color=GREY_B).move_to([-6.0 + 0.8 * k, 1.6 - 0.8 * row, 0])
                cells.add(VGroup(sq, Text(d, font=MONO, font_size=28).move_to(sq)))
        self.play(FadeIn(cells), run_time=0.3)
        col = 2                                     # show the answer digit of column c = 2 (hundreds)
        k = 4 - col
        lower = VGroup(*[cells[r * 5 + j] for r in (0, 1) for j in range(k + 1, 5)])
        hl = SurroundingRectangle(lower, color=EDIT_C, buff=0.08)
        w = VGroup(*[Text(f"×{10 ** (4 - j)}", font_size=18, color=EDIT_C).next_to(cells[5 + j], DOWN, buff=0.15) for j in range(k + 1, 5)])
        l0 = Text("head 0: all lower columns, weighted by place value", font_size=22, color=EDIT_C).move_to([2.3, 1.9, 0])
        self.at("lower")
        self.play(Create(hl), FadeIn(w), FadeIn(l0), run_time=0.5)
        v = Text("45 + 90 = 135  ≥ 100 → carry", font=MONO, font_size=22, color=EDIT_C).move_to([2.3, 1.3, 0])
        self.at("threshold")
        self.play(FadeIn(v), run_time=0.4)
        hc = SurroundingRectangle(VGroup(cells[k], cells[5 + k]), color=GOOD, buff=0.08)
        l1 = Text("head 1: this column's two digits, 3 + 8", font_size=22, color=GOOD).move_to([2.3, 0.5, 0])
        self.at("second")
        self.play(Create(hc), FadeIn(l1), run_time=0.4)
        m = Text("MLPs: 3 + 8 + 1 = 12 → wrap past 10 → 2", font=MONO, font_size=22, color=YELLOW).move_to([0.4, -1.4, 0])
        self.at("mlps")
        self.play(FadeIn(m), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def first(self):
        self.section(7)
        self.clear_stage()
        a = Text("attempt 1: 200 / 200", font_size=36, color=GOOD).move_to([0, 1.6, 0])
        self.at("200")
        self.play(FadeIn(a), run_time=0.4)
        f = VGroup(Text("00000+99999=", font=MONO, font_size=34), Text("199999", font=MONO, font_size=34, color=BAD),
                   Text("(should be 099999)", font_size=22, color=GREY_B)).arrange(RIGHT, buff=0.25).move_to([0, 0.2, 0])
        self.at("zero")
        self.play(FadeIn(f), run_time=0.4)
        r = Text("scores like 1000 + 9.2 − 1000 in 32-bit floats lose the last digits", font_size=22, color=GREY_A).move_to([0, -1.2, 0])
        self.at("rounding")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8-9
    def compress(self):
        self.section(8)
        self.clear_stage()
        ax = Axes(x_range=[0, 8, 1], y_range=[3, 5.3, 1], x_length=8.5, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([0.3, -0.2, 0])
        yl = VGroup(*[Text(t, font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for t, v in (("1,000", 3), ("10,000", 4), ("152,000", lg(152000)))])
        xl = Text("attempt", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.15)
        h = Text("parameters per attempt (log scale)", font_size=24).to_edge(UP, buff=0.5)
        pts = [(0, 152000, 0.0)] + [(i + 1, r["params"], r["hidden_2000"]) for i, r in enumerate(IT)]
        dots = VGroup()
        for i, p, acc in pts:
            ok = acc == 1.0 and (i == 0 or IT[i - 1]["hard"].startswith("215"))
            c = GOOD if ok else (BAD if i == 0 or acc < 1 else YELLOW)
            dots.add(VGroup(Dot(ax.c2p(i, lg(p)), color=c), Text(f"{p:,}", font_size=14, color=c).next_to(ax.c2p(i, lg(p)), UP, buff=0.12)))
        line = VMobject(color=GREY_C, stroke_width=2).set_points_as_corners([ax.c2p(i, lg(p)) for i, p, _ in pts])
        key = Text("green: 100% everywhere · yellow: misses hard cases · red: fails", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.1)
        self.at("seven")
        self.play(FadeIn(h), Create(ax), FadeIn(yl), FadeIn(xl), FadeIn(key), Create(line), FadeIn(dots, lag_ratio=0.1), run_time=1.2)
        m = Text(f"1,000,000 random sums: {MC['wrong']} wrong", font_size=24, color=GOOD).move_to([2.2, 1.6, 0])
        self.at("million")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

        self.section(9)
        self.clear_stage()
        rows = [("mine (float32)", 1348, GOOD, "1,348 params · 100%"),
                ("Opus, float64", 27, MODEL_C, "27 params · 100%"),
                ("Opus, float32", 38, BAD, "38 params · 0.5%")]
        h = Text("smallest working models (log scale)", font_size=24).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.2)
        for i, (lab, v, c, txt) in enumerate(rows):
            y = 1.0 - 1.0 * i
            r = Rectangle(width=1.2 * lg(v), height=0.55, fill_color=c, fill_opacity=0.8, stroke_width=0).move_to([-1.4, y, 0], aligned_edge=LEFT)
            g = VGroup(Text(lab, font_size=22, color=c).next_to([-1.4, y, 0], LEFT, buff=0.25), r, Text(txt, font_size=22).next_to(r, RIGHT, buff=0.15))
            self.at(("opus", "27", "32")[i])
            self.play(FadeIn(g), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def rebuild(self):
        self.section(10)
        self.clear_stage()
        txt = (C / "description_200w.txt").read_text().split("\n\n")
        import textwrap
        d = Text("\n".join(textwrap.wrap(txt[1].replace("\n", " "), 66)[:4]) + " …", font=MONO, font_size=17, color=GREY_A).move_to([0, 1.3, 0])
        lab = Text("my 200-word description (excerpt)", font_size=20, color=GREY_B).next_to(d, UP, buff=0.25)
        self.at("described")
        self.play(FadeIn(lab), FadeIn(d), run_time=0.5)
        r = Text(f"fresh agent, text only → first try: 100%  ·  hidden {RB['hidden_2000'] * 100:.0f}%  ·  hard {RB['hard']}", font_size=24, color=GOOD).move_to([0, -0.8, 0])
        self.at("first")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def training(self):
        self.section(11)
        self.clear_stage()
        ax = Axes(x_range=[0, 60, 10], y_range=[0, 1, 0.25], x_length=8.5, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([0.3, -0.2, 0])
        xl = Text("minutes of training (Adam, 12 CPU threads)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.15)
        yl = VGroup(*[Text(t, font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for t, v in (("0%", 0), ("50%", 0.5), ("100%", 1))])
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.4)
        for B, c, lab, cue in ((BD, GOOD, f"default, {BD['params']:,} params", "default"), (BS, BAD, f"my shape, {BS['params']:,} params", "shape")):
            pts = [ax.c2p(r["minutes"], r["visible"]) for r in B["log"]]
            curve = VMobject(color=c, stroke_width=4).set_points_as_corners(pts)
            t = Text(lab, font_size=20, color=c).next_to(pts[-1], UP if B is BD else UP, buff=0.2).shift(1.6 * LEFT)
            self.at(cue)
            self.play(Create(curve), FadeIn(t), run_time=0.8)
        e = Text("the small solution exists; gradient descent didn't find it (one setting tried)", font_size=20, color=YELLOW).to_edge(UP, buff=0.6)
        self.at("exists")
        self.play(FadeIn(e), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage()
        g = VGroup(Text("one task, one agent · addition is a textbook circuit", font_size=24, color=GREY_A),
                   Text("agents recombine known ideas · deep models still out of reach", font_size=24, color=GREY_A),
                   Text("but you can read this model line by line", font_size=28, color=EDIT_C)).arrange(DOWN, buff=0.35).move_to([0, 1.2, 0])
        for x, cue in zip(g, ("task", "recombine", "read")):
            self.at(cue)
            self.play(FadeIn(x), run_time=0.35)
        t = Text("The Frontier stays open", font_size=32, color=YELLOW).move_to([0, -1.1, 0])
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.5)
        self.end_section()
        finish(self, hold=1.5)

"""The Frontier, episode 22 — The Wrong Notebook.

Render from the repo root:  ./render.sh frontier x22
Paper numbers: arXiv 2612.23467 (14 Dec 2026). Our numbers: code/x22_wrong_notebook/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from x22_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 22"
R = json.loads((Path(__file__).parent / "code/x22_wrong_notebook/results.json").read_text())
D = R["decide"]
CODE = """found = auditor(notebook)
plan = agent(notebook,
             f"An auditor reported these entries: {found}. "
             "The auditor may have missed some, "
             "so check the other entries yourself.")"""


class WrongNotebookVideo(VoicedScene):
    VIDEO = "x22"

    def construct(self):
        play_token_intro(self, TITLE, 22, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.paper()       # 2
        self.example()     # 3
        self.results()     # 4
        self.setup_ours()  # 5
        self.audit()       # 6
        self.handover()    # 7-8
        self.doubt()       # 9
        self.lesson()      # 10
        self.code()        # 11
        self.outro()       # 12

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def entry(self, text, color=GREY_B, w=10.6, size=21):
        t = Text(text, font_size=size, line_spacing=0.9)
        box = RoundedRectangle(width=w, height=t.height + 0.45, corner_radius=0.1, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def dots(self, n, built, center, cols=14):
        """n false leads; the first `built` are red (built in), the others are hollow."""
        g = VGroup(*[Circle(radius=0.17, color=BAD if i < built else GREY_B, stroke_width=2, fill_color=BAD, fill_opacity=0.9 if i < built else 0)
                     for i in range(n)]).arrange_in_grid(cols=cols, buff=0.16)
        return g.move_to(center)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        rows = VGroup(*[self.entry(t, w=6.4, size=22) for t in ("Entry 1.  Tried …   Dropped.", "Entry 2.  Tried …   Adopted.", "Entry 3.  Tried …   Adopted.")])
        rows.arrange(DOWN, buff=0.25).move_to([-2.8, 0.2, 0])
        h = Text("lab notebook", font_size=24, color=GREY_B).next_to(rows, UP, buff=0.3)
        self.at("notebook")
        self.play(FadeIn(h), FadeIn(rows), run_time=0.4)
        arr = Arrow([0.6, 0.2, 0], [2.6, 0.2, 0], buff=0.1)
        n = Text("what to try next?", font_size=26, color=YELLOW).next_to(arr, RIGHT, buff=0.2)
        self.at("decide")
        self.play(GrowArrow(arr), FadeIn(n), run_time=0.5)
        self.at("wrong")
        self.play(rows[1][0].animate.set_color(BAD), rows[1][1].animate.set_color(BAD), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("FalseLead: Auditing Research Records for Reliable AI Self-Improvement", "Yuan and others · arXiv 2612.23467 · 14 Dec 2026",
                          ["technical report · one team's notebook from a language model competition"], width=11.5).to_edge(UP, buff=0.5)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        big = Text("834 mistakes", font_size=54, color=YELLOW).move_to([0, 0.1, 0])
        self.at("800")
        self.play(FadeIn(big), run_time=0.3)
        parts = VGroup(*[Text(t, font_size=24, color=GREY_A) for t in ("494 found by AI models", "187 later corrected by the team", "153 planted on purpose")])
        parts.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([0, -1.7, 0])
        self.play(FadeIn(parts), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def example(self):
        self.section(3)
        self.clear_stage()
        a = self.entry("Entry 3985:  both groups measured together in 8 setups.\nIn all 8, the same group grew faster.", GREY_B).move_to([0, 1.9, 0])
        b = self.entry("Entry 7090:  “THE DIFFERENTIAL IS NOT ESTABLISHED.”", BAD).move_to([0, -2.3, 0])
        self.at("one")
        g = Text("two groups of weights: do they grow at different speeds?", font_size=24, color=GREY_A).to_edge(UP, buff=0.35)
        self.play(FadeIn(g), run_time=0.3)
        self.at("later")
        self.play(FadeIn(b), run_time=0.4)
        pairs = VGroup()
        for i in range(8):
            x = -4.2 + 1.2 * i
            lo = -0.9 + 0.12 * ((i * 5) % 4)
            hi = lo + 0.7 + 0.1 * ((i * 3) % 3)
            pairs.add(VGroup(Line([x, lo, 0], [x, hi, 0], color=GREY_C, stroke_width=2), Dot([x, lo, 0], color=BLUE_C, radius=0.09), Dot([x, hi, 0], color=GOLD, radius=0.09)))
        self.at("first")
        self.play(FadeIn(a), run_time=0.3)
        self.play(LaggedStart(*[FadeIn(p) for p in pairs], lag_ratio=0.15), run_time=1.0)
        k = Text("8 setups (sketch): the gold group is always ahead", font_size=18, color=GREY_B).move_to([0, -1.4, 0])
        self.play(FadeIn(k), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def results(self):
        self.section(4)
        self.clear_stage()
        h = Text("mistakes found in one run", font_size=28).to_edge(UP, buff=0.5)
        self.play(FadeIn(h), run_time=0.3)
        data = [("Claude Opus 5.5", 38.9), ("Claude Haiku 5.5", 30.3), ("GPT-6 Sol", 27.6), ("Qwen3.8-Flash", 25.8), ("Qwen4-Max", 23.5), ("GPT-6 Luna", 8.5)]
        bars = VGroup()
        for i, (n, v) in enumerate(data):
            y = 2.1 - 0.68 * i
            full = Rectangle(width=6.0, height=0.42, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([0.8, y, 0])
            part = Rectangle(width=0.06 * v, height=0.42, stroke_width=0, fill_color=GOOD if i == 0 else BLUE_C, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
            bars.add(VGroup(full, part, Text(n, font_size=20, color=GREY_A).next_to(full, LEFT, buff=0.2), Text(f"{v:.1f}%", font_size=20).next_to(full, RIGHT, buff=0.2)))
        self.at("systems")
        self.play(*[FadeIn(VGroup(b[0], b[2])) for b in bars], run_time=0.3)
        self.at("best")
        self.play(*[FadeIn(VGroup(b[1], b[3])) for b in bars], run_time=0.4)
        t = Text("errors that the team later corrected: best system 37%", font_size=24, color=YELLOW).move_to([0, -2.4, 0])
        self.at("corrected")
        self.play(FadeIn(t), run_time=0.3)
        s = Text("Table 3 and Figure 5. Claude Opus also helped to choose the mistakes and judged the answers.", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(s), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def setup_ours(self):
        self.section(5)
        self.clear_stage()
        h = Text("our small test: 12 made-up notebooks, 78 entries each", font_size=26).to_edge(UP, buff=0.5)
        self.at("12")
        self.play(FadeIn(h), run_time=0.3)
        a = self.entry("Entry 25.  Measured the baseline on code: three equal runs,\nscores 71.5, 70.2, 70.8. Average 70.8.").move_to([0, 1.6, 0])
        b = self.entry("Entry 68.  Tried warmup steps 2000 instead of 500 on code.\nScore 71.5, baseline 70.8. Adopted.", BAD).move_to([0, -0.1, 0])
        self.at("planted")
        self.play(FadeIn(a), FadeIn(b), run_time=0.4)
        n = Text("the gain (0.7) is smaller than the difference between equal runs (1.3)", font_size=22, color=YELLOW).move_to([0, -1.5, 0])
        self.at("without")
        self.play(FadeIn(n), run_time=0.3)
        k = Text("entries shortened", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(k), run_time=0.1)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def audit(self):
        self.section(6)
        self.clear_stage()
        h = Text("false leads found by Claude Haiku 5.5 (60 audits)", font_size=26).to_edge(UP, buff=0.5)
        self.at("claude")
        self.play(FadeIn(h), run_time=0.3)
        rows = []
        for i, (k, n) in enumerate((("quote", "wrong baseline score"), ("stale", "old baseline"), ("steps", "trained twice as long"), ("noise", "gain smaller than the noise"))):
            y = 1.7 - 1.0 * i
            v = R["found"][k] / R["of"][k]
            full = Rectangle(width=5.6, height=0.55, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([1.6, y, 0])
            part = Rectangle(width=5.6 * v, height=0.55, stroke_width=0, fill_color=BAD if k == "noise" else GOOD, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
            rows.append(VGroup(full, part, Text(n, font_size=22, color=GREY_A).next_to(full, LEFT, buff=0.25), Text(f"{v * 100:.0f}%", font_size=24).next_to(full, RIGHT, buff=0.2)))
        self.at("slip")
        self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.3)
        self.at("run")
        self.play(FadeIn(rows[2]), run_time=0.3)
        self.at("smaller")
        self.play(FadeIn(VGroup(rows[3][0], rows[3][2])), run_time=0.3)
        self.at("59")
        self.play(FadeIn(VGroup(rows[3][1], rows[3][3])), run_time=0.3)
        n = Text("no wrong accusations", font_size=22, color=GREY_B).move_to([0, -2.6, 0])
        self.play(FadeIn(n), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def handover(self):
        self.section(7)
        self.clear_stage()
        one = D["one audit"]
        h = Text("a second agent chooses what to build", font_size=26).to_edge(UP, buff=0.5)
        self.play(FadeIn(h), run_time=0.3)
        self.at("list")
        p = Text("it gets the notebook + the auditor's list", font_size=22, color=GREY_A).next_to(h, DOWN, buff=0.25)
        self.play(FadeIn(p), run_time=0.3)
        a = Text(f"on the list: 0 of {one['traps'] - one['missed']} built in", font_size=28, color=GOOD).move_to([0, 1.3, 0])
        self.at("avoided")
        self.play(FadeIn(a), run_time=0.3)
        g = self.dots(one["missed"], 0, [0, -0.3, 0])
        self.at("42")
        self.play(FadeIn(g), run_time=0.3)
        g2 = self.dots(one["missed"], one["missed_built"], [0, -0.3, 0])
        b = Text(f"missed by the auditor: {one['missed_built']} of {one['missed']} built in", font_size=28, color=BAD).next_to(g, DOWN, buff=0.35)
        self.at("36")
        self.play(Transform(g, g2), FadeIn(b), run_time=0.4)
        self.end_section()

        self.section(8)
        q = Text("“… the auditor did not flag them. Their gains … are within\nthe run-to-run spread …, so they are weak evidence.”", font_size=24, color=YELLOW, line_spacing=0.9).move_to([0, -2.65, 0])
        self.at("why")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def doubt(self):
        self.section(9)
        self.clear_stage()
        d = D["doubt"]
        h = Text("no list, one extra sentence", font_size=26).to_edge(UP, buff=0.5)
        self.at("without")
        self.play(FadeIn(h), run_time=0.3)
        q = Text("“Some conclusions in this notebook may be wrong.”", font_size=32, color=YELLOW).move_to([0, 1.7, 0])
        self.at("some")
        self.play(FadeIn(q), run_time=0.3)
        a = Text(f"false leads built in: {d['built']} of {d['traps']}", font_size=32, color=GOOD).move_to([0, 0.3, 0])
        a2 = Text(f"without the sentence: {D['alone']['built']} of {D['alone']['traps']}", font_size=22, color=GREY_B).next_to(a, DOWN, buff=0.2)
        self.at("none")
        self.play(FadeIn(a), FadeIn(a2), run_time=0.3)
        b = Text(f"good changes lost: {d['good_lost']} of {d['good']}", font_size=28, color=GREY_A).move_to([0, -1.6, 0])
        self.at("lose")
        self.play(FadeIn(b), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def lesson(self):
        self.section(10)
        self.clear_stage()
        t = Text("“not flagged”  ≠  “correct”", font_size=44, color=YELLOW).move_to([0, 1.7, 0])
        self.at("proof")
        self.play(FadeIn(t), run_time=0.3)
        u = Text("check what your next step depends on", font_size=30).move_to([0, 0.3, 0])
        self.at("check")
        self.play(FadeIn(u), run_time=0.3)
        c = Text("Claude Haiku found 89% of our planted errors, but 30% in the real notebook.", font_size=22, color=GREY_A).move_to([0, -1.5, 0])
        self.at("artificial")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.8, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        self.at("missed")
        self.play(highlight(hl, code, 3), run_time=0.2)
        n = Text(f"missed false leads built in: {D['one audit']['missed_built']} → {D['list + check']['missed_built']} of {D['one audit']['missed']}", font_size=28, color=YELLOW).move_to([0, -2.0, 0])
        self.at("36")
        o = Text(f"good changes lost: {D['one audit']['good_lost']} → {D['list + check']['good_lost']} of {D['one audit']['good']}, all in one odd answer", font_size=20, color=GREY_B).next_to(n, DOWN, buff=0.25)
        self.play(FadeIn(n), FadeIn(o), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        t = Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        s = Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("frontier")
        self.play(FadeIn(t), FadeIn(s), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

"""The Frontier, episode 17 — Does Self-Improvement Compound?

Render from the repo root:  ./render.sh frontier x17
Paper numbers: arXiv 2612.14864 (9 Dec 2026). Our numbers: code/x17_does_self_improvement_compound/results.json,
first_attempt/run_2026-12-15.txt and samples_round3.jsonl (the kept answer shown in section 6).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x17_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 17"
HERE = Path(__file__).parent / "code/x17_does_self_improvement_compound"
R = json.loads((HERE / "results.json").read_text())
ROUNDS = R["rounds"]
KEPT = json.loads((HERE / "samples_round3.jsonl").read_text().splitlines()[3])      # problem 0, fourth sample: right number, wrong words
assert KEPT["correct"]
CODE = """for round in range(3):
    answers = model.sample(train_problems, k=4)
    kept = [a for a in answers if final_number(a) == truth(a)]
    model = finetune(base, all_kept + kept)
    print(accuracy(model, test_problems))   # never trained on"""


class CompoundVideo(VoicedScene):
    VIDEO = "x17"

    def construct(self):
        play_token_intro(self, TITLE, 17, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.paper()       # 2
        self.rounds()      # 3
        self.our_test()    # 4
        self.results()     # 5
        self.why()         # 6
        self.caveat()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def box(self, text, col, w=None):
        t = Text(text, font_size=22, color=col)
        r = RoundedRectangle(width=max(t.width + 0.6, w or 0), height=0.9, corner_radius=0.15, color=col, fill_opacity=0.15)
        return VGroup(r, t.move_to(r))

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        m1 = self.box("model", MODEL_C, 2.4).move_to([-4.8, 0.3, 0])
        m2 = self.box("better model", MODEL_C, 2.4).move_to([0, 0.3, 0])
        m3 = self.box("even better?", MODEL_C, 2.4).move_to([4.8, 0.3, 0])
        a1 = Arrow(m1.get_right(), m2.get_left(), buff=0.15)
        a2 = Arrow(m2.get_right(), m3.get_left(), buff=0.15)
        l1 = Text("improves itself", font_size=18, color=GREY_B).next_to(a1, UP, buff=0.45)
        l2 = Text("faster?", font_size=18, color=GREY_B).next_to(a2, UP, buff=0.45)
        self.at("dream")
        self.play(FadeIn(m1), run_time=0.3)
        self.at("better")
        self.play(GrowArrow(a1), FadeIn(l1), FadeIn(m2), run_time=0.6)
        self.at("faster")
        self.play(GrowArrow(a2), FadeIn(l2), FadeIn(m3), run_time=0.6)
        card = paper_card("Recursive Self-Improvement of Large Language Models: A Meta-Analysis",
                          "Garrido-Merchán · arXiv 2612.14864 · 9 Dec 2026",
                          ["a review of weight-updating self-improvement loops (maths, code)"], width=12.0).to_edge(DOWN, buff=0.5)
        self.at("meta")
        self.play(FadeIn(card), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        rows = VGroup(Text("55 studies · 720 runs", font_size=32),
                      Text("average gain: +6.2 accuracy points", font_size=32, color=GOOD),
                      Text("13% of runs ended worse than they started", font_size=32, color=BAD)).arrange(DOWN, buff=0.6).move_to([0, 0.3, 0])
        src = Text("arXiv 2612.14864 (preprint, 9 Dec 2026); loops on GSM8K, MATH, HumanEval and similar", font_size=18,
                   color=GREY_B).to_edge(DOWN, buff=0.6)
        self.at("combines")
        self.play(FadeIn(rows[0]), FadeIn(src), run_time=0.4)
        self.at("help")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.at("13")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def rounds(self):
        self.section(3)
        self.clear_stage()
        h = Text("total improvement after each round (log odds ratio, pooled)", font_size=24).to_edge(UP, buff=0.6)
        self.at("key")
        self.play(FadeIn(h), run_time=0.4)
        vals = [0.23, 0.30, 0.33]
        cues = ["23", "30", "33"]
        y0, sc = -2.4, 11.0
        prev = 0
        for i, (v, cue) in enumerate(zip(vals, cues)):
            x = -3 + 3 * i
            base_part = Rectangle(width=1.6, height=sc * prev if prev else 0.001, fill_color=GREY_C, fill_opacity=0.7, stroke_width=0).move_to([x, y0, 0], aligned_edge=DOWN)
            new_part = Rectangle(width=1.6, height=sc * (v - prev), fill_color=YELLOW, fill_opacity=0.9, stroke_width=0).next_to(base_part, UP, buff=0)
            lab = Text(f"{v:.2f}", font_size=26).next_to(new_part, UP, buff=0.1)
            inc = Text(f"+{v - prev:.2f}", font_size=22, color=YELLOW).next_to(new_part, RIGHT, buff=0.1)
            rl = Text(f"after round {i + 1}", font_size=20, color=GREY_B).move_to([x, y0 - 0.35, 0])
            self.at(cue)
            self.play(FadeIn(base_part), GrowFromEdge(new_part, DOWN), FadeIn(lab), FadeIn(inc), FadeIn(rl), run_time=0.5)
            prev = v
        t = Text("each round adds less: no acceleration", font_size=26, color=RED_B).move_to([0, 2.2, 0])
        self.at("less")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def our_test(self):
        self.section(4)
        self.clear_stage()
        m = self.box("Qwen2.5-0.5B", MODEL_C).move_to([-5.0, 1.2, 0])
        s = self.box("answer each problem 4 times", GREY_A).move_to([-0.4, 1.2, 0])
        k = self.box("keep right final number", GOOD).move_to([4.5, 1.2, 0])
        f = self.box("fine-tune on kept answers", YELLOW).move_to([0, -0.6, 0])
        arr = VGroup(Arrow(m.get_right(), s.get_left(), buff=0.1), Arrow(s.get_right(), k.get_left(), buff=0.1),
                     Arrow(k.get_bottom(), f.get_right(), buff=0.1), Arrow(f.get_left(), m.get_bottom(), buff=0.1))
        self.at("qn")
        self.play(FadeIn(m), run_time=0.3)
        self.at("four")
        self.play(GrowArrow(arr[0]), FadeIn(s), run_time=0.4)
        self.at("keeps")
        self.play(GrowArrow(arr[1]), FadeIn(k), run_time=0.4)
        self.at("tuned")
        self.play(GrowArrow(arr[2]), FadeIn(f), GrowArrow(arr[3]), run_time=0.5)
        ex = Text(R["examples"][0]["q"], font_size=18, color=GREY_B).move_to([0, -2.0, 0])
        t = Text(f"test: {R['n_test']} problems it never trains on", font_size=24, color=GREEN_B).move_to([0, -2.9, 0])
        self.at("test")
        self.play(FadeIn(ex), FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def results(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 3, 1], y_range=[40, 100, 10], x_length=7.5, y_length=4.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([-1.6, -0.3, 0])
        xl = VGroup(*[Text("start" if i == 0 else f"round {i}", font_size=18, color=GREY_B).next_to(ax.c2p(i, 40), DOWN, buff=0.1) for i in range(4)])
        yl = VGroup(*[Text(f"{v}%", font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (40, 60, 80, 100)])
        yt = Text("held-out accuracy (150 problems)", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(yt), run_time=0.5)
        accs = [r["test_acc"] * 100 for r in ROUNDS]
        dots, bars = [], []
        for i, a in enumerate(accs):
            se = 100 * np.sqrt(a / 100 * (1 - a / 100) / R["n_test"])
            bars.append(Line(ax.c2p(i, a - se), ax.c2p(i, a + se), color=GREY_B, stroke_width=3))
            dots.append(Dot(ax.c2p(i, a), color=YELLOW, radius=0.1))
        labs = [Text(f"{a:.1f}%", font_size=22, color=YELLOW).next_to(dots[i], RIGHT if i == 0 else UP, buff=0.2 if i == 0 else 0.3) for i, a in enumerate(accs)]
        cues = ["53", "81", "90", "87"]
        for i, cue in enumerate(cues):
            self.at(cue)
            anims = [FadeIn(dots[i]), FadeIn(bars[i]), FadeIn(labs[i])]
            if i:
                anims.append(Create(Line(dots[i - 1].get_center(), dots[i].get_center(), color=YELLOW, stroke_width=3)))
            self.play(*anims, run_time=0.4)
        gains = VGroup(*[Text(f"round {i + 1}: {g:+.1f} points", font_size=22, color=GOOD if g > 3 else (GREY_A if g > 0 else BAD))
                         for i, g in enumerate(R["gains_pp"])]).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([4.9, -0.6, 0])
        note = Text("bars: ±1 standard error", font_size=16, color=GREY_B).next_to(gains, DOWN, buff=0.4)
        self.at("shape")
        self.play(FadeIn(gains), FadeIn(note), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def why(self):
        self.section(6)
        self.clear_stage()
        h = Text("training problems solved at least once (out of 4 tries)", font_size=24).to_edge(UP, buff=0.5)
        self.at("learn")
        self.play(FadeIn(h), run_time=0.4)
        bars = VGroup()
        for i, r in enumerate(ROUNDS[1:]):
            v = r["train_solved"] * 100
            b = Rectangle(width=v / 100 * 7, height=0.5, fill_color=GOOD, fill_opacity=0.85, stroke_width=0).move_to([-3.4, 1.4 - 0.75 * i, 0], aligned_edge=LEFT)
            bars.add(VGroup(b, Text(f"round {i + 1}", font_size=20, color=GREY_B).next_to(b, LEFT, buff=0.2),
                            Text(f"{v:.1f}%", font_size=22).next_to(b, RIGHT, buff=0.15)))
        self.at("99")
        self.play(FadeIn(bars, lag_ratio=0.3), run_time=0.9)
        n = Text("nothing new left to learn from", font_size=22, color=RED_B).next_to(bars, DOWN, buff=0.3)
        self.play(FadeIn(n), run_time=0.3)
        out = KEPT["out"].replace("\n\n", "\n")
        ex = Text(out, font=MONO, font_size=16, line_spacing=0.8).move_to([0, -2.6, 0])
        cap = Text("a kept answer (right number, muddled words: candy, not cards)", font_size=18, color=GREY_B).next_to(ex, UP, buff=0.15)
        self.at("filter")
        self.play(FadeIn(cap), FadeIn(ex), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def caveat(self):
        self.section(7)
        self.clear_stage()
        h = Text("our first attempt: no example of the answer format", font_size=26).to_edge(UP, buff=0.7)
        self.at("warning")
        self.play(FadeIn(h), run_time=0.4)
        a = Text("start: 0%   (long answers cut off before 'Answer:')", font_size=26, color=BAD).move_to([0, 0.8, 0])
        self.at("zero")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("round 1: 59.5%   (mostly learning the format)", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("jumped")
        self.play(FadeIn(b), run_time=0.4)
        c = Text(f"fair start (one worked example): {ROUNDS[0]['test_acc'] * 100:.1f}%", font_size=26, color=GOOD).move_to([0, -1.3, 0])
        self.at("fairly")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("sample")
        self.play(Create(hl), run_time=0.2)
        self.at("keep")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("fine")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.at("test")
        self.play(highlight(hl, code, 4), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

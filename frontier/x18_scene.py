"""The Frontier, episode 18 — Ask Twice.

Render from the repo root:  ./render.sh frontier x18
Paper numbers: arXiv 2612.10980 (7 Dec 2026, Table I). Our numbers: code/x18_ask_twice/results_0.5b.json (echo.py) and
results_4b.json (bigger.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x18_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 18"
HERE = Path(__file__).parent / "code/x18_ask_twice"
S = json.loads((HERE / "results_0.5b.json").read_text())
B = json.loads((HERE / "results_4b.json").read_text())
CODE = """teacher_prompt = msg + "\\n\\n" + msg
answer = teacher.generate(teacher_prompt)
train(student, prompt=msg, target=answer)"""


def hbar(label, v, y, col, x0=-1.6, scale=6.5, size=22):
    r = Rectangle(width=max(v * scale, 0.03), height=0.5, fill_color=col, fill_opacity=0.85, stroke_width=0).move_to([x0, y, 0], aligned_edge=LEFT)
    return VGroup(r, Text(label, font_size=size, color=col).next_to([x0, y, 0], LEFT, buff=0.25),
                  Text(f"{v * 100:.1f}%", font_size=size).next_to(r, RIGHT, buff=0.15))


class AskTwiceVideo(VoicedScene):
    VIDEO = "x18"

    def construct(self):
        play_token_intro(self, TITLE, 18, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.paper()       # 2
        self.small()       # 3
        self.distil()      # 4
        self.big()         # 5
        self.why()         # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def box(self, text, col):
        t = Text(text, font_size=22, color=col)
        r = RoundedRectangle(width=t.width + 0.6, height=0.9, corner_radius=0.15, color=col, fill_opacity=0.15)
        return VGroup(r, t.move_to(r))

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        q = Text("What is 17 × 24?", font_size=30).move_to([0, 1.6, 0])
        q2 = Text("What is 17 × 24?\n\nWhat is 17 × 24?", font_size=30, line_spacing=0.9).move_to([0, 1.2, 0])
        self.at("write")
        self.play(FadeIn(q), run_time=0.3)
        self.play(Transform(q, q2), run_time=0.6)
        card = paper_card("Echo Distillation: Language Model Self-Improvement with Repeated Teacher Prompts",
                          "Özcan · arXiv 2612.10980 · 7 Dec 2026", ["a student learns from the same model answering a doubled prompt"],
                          width=12.0).to_edge(DOWN, buff=0.6)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        t = self.box("teacher: message × 2", MODEL_C).move_to([-3.8, 1.8, 0])
        s = self.box("student: message × 1", YELLOW).move_to([3.8, 1.8, 0])
        a = Arrow(t.get_right(), s.get_left(), buff=0.15)
        al = Text("its answers", font_size=18, color=GREY_B).next_to(a, UP, buff=0.1)
        self.at("teacher")
        self.play(FadeIn(t), run_time=0.3)
        self.at("student")
        self.play(GrowArrow(a), FadeIn(al), FadeIn(s), run_time=0.5)
        nl = Text("no correct answers used", font_size=22, color=GREEN_B).move_to([0, 0.9, 0])
        self.at("correct")
        self.play(FadeIn(nl), run_time=0.3)
        h = Text("the paper, list task (Qwen3.5-4B)", font_size=20, color=GREY_B).move_to([0, 0.2, 0])
        rows = [("base model", 0.2251, GREY_B), ("control student", 0.2301, GREY_A), ("Echo student", 0.3382, YELLOW)]
        bars = VGroup(*[hbar(n, v, -0.5 - 0.7 * i, c) for i, (n, v, c) in enumerate(rows)])
        self.at("list")
        self.play(FadeIn(h), FadeIn(bars[:2]), run_time=0.5)
        self.at("34")
        self.play(FadeIn(bars[2]), run_time=0.4)
        d = Text("Echo − control: +10.8 points", font_size=22, color=GOOD).move_to([0, -2.9, 0])
        self.at("11")
        self.play(FadeIn(d), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def small(self):
        self.section(3)
        self.clear_stage()
        import textwrap
        msg = "\n".join(textwrap.fill(line, 64) for line in S["example"].split("\n"))
        ex = Text(msg, font=MONO, font_size=20, line_spacing=0.9)
        ex.scale_to_fit_width(min(ex.width, 12.5)).move_to([0, 2.3, 0])
        self.at("20")
        self.play(FadeIn(ex), run_time=0.5)
        h = Text("Qwen2.5, 0.5 billion parameters, 300 test lists", font_size=22, color=GREY_B).move_to([0, 0.5, 0])
        self.at("small")
        self.play(FadeIn(h), run_time=0.3)
        b1 = hbar("question once", S["base_once"], -0.3, GREY_A)
        self.at("once")
        self.play(FadeIn(b1), run_time=0.3)
        b2 = hbar("written twice", S["base_twice"], -1.1, BAD)
        self.at("twice")
        self.play(FadeIn(b2), run_time=0.3)
        w = Text("worse", font_size=26, color=BAD).move_to([0, -2.2, 0])
        self.at("worse")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def distil(self):
        self.section(4)
        self.clear_stage()
        h = Text("students on the 0.5B model, tested with one copy", font_size=24).to_edge(UP, buff=0.8)
        self.at("distilled")
        self.play(FadeIn(h), run_time=0.3)
        b1 = hbar("Echo student", S["student_echo"], 0.6, BAD)
        self.at("scored")
        self.play(FadeIn(b1), run_time=0.3)
        b2 = hbar("control student", S["student_control"], -0.3, GREY_A)
        self.at("control")
        self.play(FadeIn(b2), run_time=0.3)
        t = Text("worse answers in, worse student out", font_size=26, color=RED_B).move_to([0, -1.6, 0])
        self.at("worse")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def big(self):
        self.section(5)
        self.clear_stage()
        h = Text("Qwen3-4B (frozen), the same 300 lists", font_size=24).to_edge(UP, buff=0.8)
        self.at("four")
        self.play(FadeIn(h), run_time=0.3)
        b1 = hbar("question once", B["acc_once"], 0.8, GREY_A, scale=7)
        self.at("once")
        self.play(FadeIn(b1), run_time=0.3)
        b2 = hbar("written twice", B["acc_twice"], -0.1, GOOD, scale=7)
        self.at("twice")
        self.play(FadeIn(b2), run_time=0.5)
        self.b = (h, b1, b2)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def why(self):
        self.section(6)
        h, b1, b2 = self.b
        self.play(FadeOut(h), b1.animate.shift(2.0 * DOWN), b2.animate.shift(2.0 * DOWN), run_time=0.5)
        toks = ["Ana,", "Ben,", "Elena,", "…", "Where", "is", "Elena?"]
        row = VGroup(*[Text(t, font=MONO, font_size=24) for t in toks]).arrange(RIGHT, buff=0.3).move_to([0, 1.8, 0])
        self.at("left")
        self.play(FadeIn(row, lag_ratio=0.1), run_time=0.8)
        arcs = VGroup(*[CurvedArrow(row[i].get_top() + 0.15 * UP, row[j].get_top() + 0.15 * UP, angle=PI / 2, color=GREY_B, stroke_width=2,
                                    tip_length=0.15)
                        for i, j in ((2, 0), (6, 2), (6, 4))])
        self.at("back")
        self.play(Create(arcs), run_time=0.6)
        n = Text("while reading the list, the model doesn't yet know which name matters", font_size=22, color=RED_B).move_to([0, 0.9, 0])
        self.at("matters")
        self.play(FadeIn(n), run_time=0.4)
        b3 = hbar("question first, once", B["acc_question_first"], -0.1 - 2.0 - 0.9, YELLOW, scale=7)
        self.at("before")
        self.play(FadeIn(b3), run_time=0.4)
        m = Text("most of the gain", font_size=24, color=YELLOW).move_to([0, 0.2, 0])
        self.at("most")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def lesson(self):
        self.section(7)
        self.clear_stage()
        rows = VGroup(Text("the trick depends on the model and on the prompt layout", font_size=28),
                      Text("cheapest fix: ask the question first", font_size=28, color=YELLOW),
                      Text("before distilling a teacher's gain, check it is real", font_size=28, color=GREEN_B)).arrange(DOWN, buff=0.6)
        self.at("depends")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.at("cheapest")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.at("check")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=32)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("teachers")
        self.play(Create(hl), run_time=0.2)
        self.at("trained")
        self.play(highlight(hl, code, 2), run_time=0.2)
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

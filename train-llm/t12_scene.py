"""Train Your Own LLM, episode 12 — Instruction Tuning.

Render from the repo root:  ./render.sh train-llm t12
Numbers: code/t12_instruction_tuning/{eval_base.json, eval_sft1.json, eval_sft2.json}.
"""
import json
import textwrap
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t12_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 12"
HERE = Path(__file__).parent / "code/t12_instruction_tuning"
EV = {k: json.loads((HERE / f"eval_{k}.json").read_text()) for k in ("base", "sft1", "sft2")}
EXI = 85                                   # test prompt: coal, black, whistle
WORDS = EV["base"]["all"][EXI]["words"]
REQ = EV["base"]["all"][EXI]["prompt"]
CODE = """p = [eot] + tk.encode(f"Instruction: {prompt}\\nStory:").ids
r = tk.encode(" " + response).ids + [eot]
ids, mask = p + r, [0] * len(p) + [1] * len(r)
...
ll = F.cross_entropy(logits, targets, reduction="none")
loss = (ll * mask).sum() / mask.sum()      # answer tokens only"""


def story(k, width=26, lines=9):
    t = " ".join(EV[k]["all"][EXI]["story"].split())
    return "\n".join(textwrap.wrap(t, width)[:lines]) + " …"


class InstructVideo(VoicedScene):
    VIDEO = "t12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.fmt()         # 2-4
        self.results()     # 5-7
        self.example()     # 8
        self.why()         # 9
        self.code()        # 10
        self.outro()       # 11

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        r = Text(REQ, font_size=28, t2c={w: YELLOW for w in WORDS}).move_to([0, 1.8, 0])
        self.at("coal")
        self.play(FadeIn(r), run_time=0.4)
        b = Text(story("base", 60, 3), font=MONO, font_size=20, line_spacing=0.9, color=GREY_A).move_to([0, -0.2, 0])
        lab = Text("base model", font_size=20, color=RED_B).next_to(b, UP, buff=0.25)
        self.at("wanders")
        self.play(FadeIn(lab), FadeIn(b), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2-4
    def fmt(self):
        self.section(2)
        self.clear_stage()
        parts = [("<eot>", GREY_B), ("Instruction:", BLUE_C), (" " + REQ, WHITE), ("\nStory:", BLUE_C),
                 (" Once upon a time, there was a black bird. …", WHITE), (" <eot>", GREY_B)]
        lines = VGroup(Text("<eot> Instruction: " + REQ, font=MONO, font_size=20,
                            t2c={"<eot>": GREY_B, "Instruction:": BLUE_C}),
                       Text("Story: Once upon a time, there was a black bird. … <eot>", font=MONO, font_size=20,
                            t2c={"<eot>": GREY_B, "Story:": BLUE_C})).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, 1.6, 0])
        self.at("instruction")
        self.play(FadeIn(lines[0]), run_time=0.4)
        self.at("story")
        self.play(FadeIn(lines[1]), run_time=0.4)
        self.end_section()

        self.section(3)
        src = Text("…a little boy found a shiny shell on the beach. He was so excited …", font=MONO, font_size=20,
                   t2c={"shiny": YELLOW, "shell": YELLOW, "beach": YELLOW}).move_to([0, -0.6, 0])
        req = Text("Instruction: Write a story that uses the words: shiny, shell, beach.", font=MONO, font_size=20,
                   t2c={"shiny": YELLOW, "shell": YELLOW, "beach": YELLOW}).move_to([0, -2.2, 0])
        ar = Arrow(src.get_bottom(), req.get_top(), buff=0.15, color=GREY_B)
        n = Text("20,000 examples made from the stories themselves", font_size=22, color=GREEN_B).move_to([0, 0.3, 0])
        self.at("20")
        self.play(FadeIn(n), FadeIn(src), run_time=0.4)
        self.at("request")
        self.play(GrowArrow(ar), FadeIn(req), run_time=0.5)
        self.end_section()

        self.section(4)
        self.play(FadeOut(VGroup(src, req, ar, n)), run_time=0.4)
        m1 = SurroundingRectangle(lines[1][6:], color=YELLOW, buff=0.1)
        l0 = Text("mask 0: no loss", font_size=22, color=GREY_B).move_to([-3.0, -0.4, 0])
        l1 = Text("mask 1: loss counted", font_size=22, color=YELLOW).move_to([3.0, -0.4, 0])
        self.at("only")
        self.play(FadeIn(l0), lines[0].animate.set_opacity(0.4), lines[1][:6].animate.set_opacity(0.4), run_time=0.5)
        self.play(Create(m1), FadeIn(l1), run_time=0.4)
        t = Text("learn to answer requests, not to write them", font_size=24, color=GREEN_B).move_to([0, -1.8, 0])
        self.at("answer")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-7
    def results(self):
        self.section(5)
        self.clear_stage()
        h = Text("300 new requests", font_size=26).to_edge(UP, buff=0.6)
        hl = Text("requested words used", font_size=22, color=GREY_A).move_to([-3.4, 2.2, 0])
        hr = Text("stories with all three", font_size=22, color=GREY_A).move_to([3.4, 2.2, 0])
        self.play(FadeIn(h), FadeIn(hl), FadeIn(hr), run_time=0.3)
        rows = [("base", "base model", GREY_A, "14", 1.1), ("sft1", "attempt 1", BLUE_C, "21", 0.0),
                ("sft2", "attempt 2", YELLOW, "31", -1.1)]
        for k, lab, c, cue, y in rows:
            v = EV[k]["word_share"]
            n3 = round(EV[k]["all_three"] * 300)
            r = Rectangle(width=6 * v, height=0.55, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-4.2, y, 0], aligned_edge=LEFT)
            g = VGroup(Text(lab, font_size=20, color=c).next_to([-4.2, y, 0], LEFT, buff=0.2), r,
                       Text(f"{100 * v:.0f}%", font_size=22).next_to(r, RIGHT, buff=0.12))
            r3 = Rectangle(width=max(0.03, 0.2 * n3), height=0.55, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([2.0, y, 0], aligned_edge=LEFT)
            g3 = VGroup(r3, Text(f"{n3} of 300", font_size=22).next_to(r3, RIGHT, buff=0.12))
            if k == "sft2":
                self.end_section()
                self.section(7)
            elif k == "sft1":
                self.end_section()
                self.section(6)
            self.at(cue)
            self.play(FadeIn(g), FadeIn(g3), run_time=0.4)
            if k == "sft1":
                t = Text("learned the format, not the task", font_size=22, color=RED_B).move_to([0, -2.6, 0])
                self.at("format")
                self.play(FadeIn(t), run_time=0.3)
            if k == "sft2":
                self.play(FadeOut(t), run_time=0.2)
                t = Text("3× learning rate, 3 passes", font_size=22, color=GREEN_B).move_to([0, -2.6, 0])
                self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def example(self):
        self.section(8)
        self.clear_stage()
        r = Text(REQ, font_size=24, t2c={w: YELLOW for w in WORDS}).to_edge(UP, buff=0.5)
        self.play(FadeIn(r), run_time=0.3)
        for i, (k, lab, cue) in enumerate((("base", "base", "base"), ("sft1", "attempt 1", "first"), ("sft2", "attempt 2", "second"))):
            x = -4.6 + 4.6 * i
            used = sum(EV[k]["all"][EXI]["used"])
            g = VGroup(Text(f"{lab}: {used} of 3", font_size=22, color=YELLOW if used == 3 else GREY_A),
                       Text(story(k), font=MONO, font_size=14, line_spacing=0.85,
                            t2c={w: YELLOW for w in WORDS})).arrange(DOWN, buff=0.25).move_to([x, -0.3, 0])
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def why(self):
        self.section(9)
        self.clear_stage()
        n = 170
        sq = VGroup(*[Square(0.22, stroke_width=1, stroke_color=GREY_D, fill_color=GREY_D, fill_opacity=0.6) for _ in range(n)])
        sq.arrange_in_grid(rows=5, buff=0.06).move_to([0, 0.6, 0])
        for i in (23, 88, 141):
            sq[i].set_fill(YELLOW, 1).set_stroke(YELLOW)
        lab = Text("an answer: ~170 tokens; the requested words: 3", font_size=24).next_to(sq, UP, buff=0.4)
        self.at("token")
        self.play(FadeIn(sq, lag_ratio=0.002), FadeIn(lab), run_time=0.8)
        t = Text("almost all of the loss: telling a story · a sliver: obeying", font_size=24, color=GREEN_B).next_to(sq, DOWN, buff=0.5)
        self.at("almost")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[2])
        self.at("mask")
        self.play(Create(hl), run_time=0.2)
        self.at("average")
        self.play(highlight(hl, code, 5), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

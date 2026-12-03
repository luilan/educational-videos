"""Evaluating LLMs, Hands-On, episode 1 — What Is an Eval?

Render from the repo root:  ./render.sh evals e01
Numbers come from code/e01_what_is_an_eval (bench.json, outputs.json, scores.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e01_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 1"
D = "code/e01_what_is_an_eval/"
S = json.load(open(D + "scores.json"))
BENCH = json.load(open(D + "bench.json"))
OUT = json.load(open(D + "outputs.json"))
READERS = ["strict", "first", "last", "tagged"]
CODE = """strict = out.strip() == str(answer)               # the whole output is the number
last   = numbers(out)[-1] == answer                 # the last number written
tagged = re.search(r"Answer:\\s*(-?\\d+)", out)      # only the line we asked for"""


def k(prompt, dec="greedy", mt=256):
    return f"{prompt} | {dec} | {mt} tokens"


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def bars(items, x0, base_y, unit, width=1.0, gap=1.6, fs=22, lfs=17):
    g = VGroup()
    for i, (lab, v, col, txt) in enumerate(items):
        x = x0 + i * gap
        r = Rectangle(width=width, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
        g.add(VGroup(r, Text(txt, font_size=fs, color=col).next_to(r, UP, buff=0.08),
                     Text(lab, font_size=lfs, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
    return g


class EvalVideo(VoicedScene):
    VIDEO = "e01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.bench()       # 2
        self.pipeline()    # 3
        self.prompt()      # 4
        self.tokens()      # 5
        self.reading()     # 6
        self.decoding()    # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        line = NumberLine(x_range=[0, 100, 10], length=11, color=GREY_C, include_numbers=False).move_to([0, -0.3, 0])
        labs = VGroup(*[Text(f"{v}%", font_size=16, color=GREY_B).next_to(line.n2p(v), DOWN, buff=0.15) for v in range(0, 101, 20)])
        vals = sorted(v[r] for v in S.values() for r in READERS)
        dots = VGroup()
        seen = {}
        for v in vals:
            j = seen.get(round(v, 3), 0)
            seen[round(v, 3)] = j + 1
            dots.add(Dot(line.n2p(100 * v) + (0.2 + 0.12 * j) * UP, radius=0.055, color=SCORE_C))
        t = Text("Qwen2.5-0.5B · the same 200 questions · 48 ways to run and score them", font_size=22, color=GREY_A).move_to([0, 3.0, 0])
        self.at("model")
        self.play(FadeIn(t), Create(line), FadeIn(labs), run_time=0.6)
        self.at("anywhere")
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.03), run_time=1.5)
        q = Text("which number is the model's?", font_size=30, color=SCORE_C).move_to([0, -2.0, 0])
        self.at("which")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. bench
    def bench(self):
        self.section(2)
        self.clear_stage()
        t = Text("our benchmark: 200 arithmetic word problems, 4 templates, 50 each", font_size=24, color=SCORE_C).to_edge(UP, buff=0.6)
        self.at("wrote")
        self.play(FadeIn(t), run_time=0.3)
        ex = VGroup()
        for kind in ("one step", "times", "two steps", "distractor"):
            b = [x for x in BENCH if x["kind"] == kind][0]
            q = VGroup(Text(b["question"], font_size=20, color=GREY_A), Text(f"→ {b['answer']}", font_size=20, color=GOOD)).arrange(RIGHT, buff=0.25)
            q.scale_to_fit_width(min(q.width, 12.8))
            ex.add(VGroup(Text(kind, font_size=17, color=CHECK_C), q).arrange(DOWN, aligned_edge=LEFT, buff=0.08))
        ex.arrange(DOWN, aligned_edge=LEFT, buff=0.28).move_to([0, 0.2, 0])
        self.at("200")
        self.play(LaggedStart(*[FadeIn(e) for e in ex], lag_ratio=0.25), run_time=1.2)
        m = Text("model under test: Qwen2.5-0.5B-Instruct", font_size=24, color=MODEL_C).move_to([0, -2.6, 0])
        self.at("model")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. pipeline
    def pipeline(self):
        self.section(3)
        self.clear_stage()
        steps = [("questions", "questions"), ("prompt", "prompt"), ("decoding", "decoding"), ("token\nlimit", "token"),
                 ("reading\nthe answer", "read"), ("scoring", "score")]
        boxes = VGroup()
        for name, _ in steps:
            r = RoundedRectangle(width=1.8, height=1.0, corner_radius=0.12, color=SCORE_C)
            boxes.add(VGroup(r, Text(name, font_size=18, color=GREY_A, line_spacing=0.8).move_to(r)))
        boxes.arrange(RIGHT, buff=0.32).move_to([0, 0.6, 0])
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.04, color=GREY_B, stroke_width=3, max_tip_length_to_length_ratio=0.3) for i in range(5)])
        for b, (_, cue) in zip(boxes, steps):
            self.at(cue)
            self.play(FadeIn(b), run_time=0.25)
        self.play(FadeIn(arrows), run_time=0.2)
        n = Text("change any one, and the number changes", font_size=26, color=CHECK_C).move_to([0, -1.4, 0])
        self.at("change")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. prompt
    def prompt(self):
        self.section(4)
        self.clear_stage()
        t = Text("the prompt (greedy, 256 tokens, last number scored)", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        items = [("just the\nnumber", S[k("direct")]["last"], MODEL_C, pct(S[k("direct")]["last"])),
                 ("3 solved\nexamples first", S[k("3-shot")]["last"], MODEL_C, pct(S[k("3-shot")]["last"])),
                 ("think step\nby step", S[k("steps")]["last"], GOOD, pct(S[k("steps")]["last"]))]
        g = bars(items, -3.0, -2.0, 3.8, width=1.3, gap=3.0)
        base = Line([-4.5, -2.0, 0], [4.5, -2.0, 0], color=GREY_C)
        self.play(Create(base), run_time=0.2)
        for b, cue in zip(g, ("35", "62", "97")):
            self.at(cue)
            self.play(FadeIn(b, shift=0.1 * UP), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 5. tokens
    def tokens(self):
        self.section(5)
        self.clear_stage()
        t = Text("the token limit (think step by step, greedy)", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        items = [("256 tokens", S[k("steps")]["last"], GOOD, pct(S[k("steps")]["last"])),
                 ("24 tokens", S[k("steps", mt=24)]["last"], BAD, pct(S[k("steps", mt=24)]["last"]))]
        g = bars(items, -4.0, -2.0, 3.6, width=1.3, gap=2.4)
        base = Line([-5.2, -2.0, 0], [-0.4, -2.0, 0], color=GREY_C)
        self.at("room")
        self.play(Create(base), FadeIn(g[0]), run_time=0.4)
        cut = OUT[k("steps", mt=24)][0].replace("\n", " ")
        box = VGroup(Text("output cut at 24 tokens:", font_size=17, color=CHECK_C),
                     Text(cut[:44], font_size=16, color=GREY_A), Text(cut[44:] + " …", font_size=16, color=GREY_A),
                     Text("(no number yet)", font_size=16, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([3.4, 0.2, 0])
        self.at("24")
        self.play(FadeIn(g[1]), FadeIn(box), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6. reading
    def reading(self):
        self.section(6)
        self.clear_stage()
        t = Text("reading the answer (think step by step, greedy, 256 tokens)", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        ask = Text("asked for: a last line  'Answer: <number>'", font_size=20, color=SCORE_C).move_to([0, 2.2, 0])
        self.at("asked")
        self.play(FadeIn(ask), run_time=0.3)
        ex = OUT[k("steps")][0].strip().split("\n")[-1]
        got = VGroup(Text("got, e.g.:", font_size=18, color=GREY_B), Text(ex, font_size=20, color=GREY_A)).arrange(RIGHT, buff=0.2).move_to([0, 1.5, 0])
        bx = Text(f"answer in a box: {pct(S[k('steps')]['boxed'])} of outputs", font_size=18, color=CHECK_C).move_to([0, 0.95, 0])
        self.at("box")
        self.play(FadeIn(got), FadeIn(bx), run_time=0.4)
        items = [("only the\n'Answer:' line", S[k("steps")]["tagged"], BAD, pct(S[k("steps")]["tagged"], 1)),
                 ("the last\nnumber", S[k("steps")]["last"], GOOD, pct(S[k("steps")]["last"]))]
        g = bars(items, -1.4, -2.3, 2.6, width=1.2, gap=2.8)
        base = Line([-2.6, -2.3, 0], [2.6, -2.3, 0], color=GREY_C)
        self.at("line")
        self.play(Create(base), FadeIn(g[0]), run_time=0.4)
        self.at("last")
        self.play(FadeIn(g[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. decoding
    def decoding(self):
        self.section(7)
        self.clear_stage()
        t = Text("decoding (just the number, 256 tokens, last number scored)", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        items = [("greedy", S[k("direct")]["last"], MODEL_C, pct(S[k("direct")]["last"], 1)),
                 ("sampled,\ntemperature 0.7", S[k("direct", "sample T=0.7")]["last"], NOISE_C, pct(S[k("direct", "sample T=0.7")]["last"], 1))]
        g = bars(items, -1.4, -2.0, 6.0, width=1.3, gap=2.8)
        base = Line([-2.8, -2.0, 0], [2.8, -2.0, 0], color=GREY_C)
        self.at("decoding")
        self.play(Create(base), FadeIn(g[0]), run_time=0.4)
        self.at("sampling")
        self.play(FadeIn(g[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson: the full grid
    def lesson(self):
        self.section(8)
        self.clear_stage()
        rows = list(S.keys())
        tbl = VGroup()
        hdr = VGroup(*[Text(r, font_size=17, color=CHECK_C) for r in ["prompt | decoding | limit"] + READERS])
        for i, h in enumerate(hdr):
            h.move_to([-3.9 if i == 0 else -0.9 + i * 1.5, 2.95, 0])
        tbl.add(hdr)
        for j, key in enumerate(rows):
            y = 2.45 - j * 0.4
            cells = VGroup(Text(key.replace("sample T=0.7", "T=0.7"), font_size=16, color=GREY_A).move_to([-3.9, y, 0]))
            for i, r in enumerate(READERS):
                v = S[key][r]
                col = interpolate_color(ManimColor(BAD), ManimColor(GOOD), v)
                cells.add(Text(pct(v, 1 if 100 * v % 1 else 0), font_size=17, color=col).move_to([-0.9 + (i + 1) * 1.5, y, 0]))
            tbl.add(cells)
        tbl.shift(0.2 * LEFT)
        self.at("every")
        self.play(FadeIn(tbl, lag_ratio=0.05), run_time=1.2)
        m = Text("a score belongs to the whole setup, not to the model", font_size=24, color=SCORE_C).to_edge(DOWN, buff=0.3)
        self.at("belongs")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("same")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("three")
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

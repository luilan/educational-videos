"""Evaluating LLMs, Hands-On, episode 4 — Scoring the Answer.

Render from the repo root:  ./render.sh evals e04
Numbers come from code/e04_scoring (scoring.json, graded.json, reading.json).
"""
import json
import textwrap

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e04_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 4"
D = "code/e04_scoring/"
S = json.load(open(D + "scoring.json"))
G = json.load(open(D + "graded.json"))
RD = json.load(open(D + "reading.json"))
SC = [("exact", "exact"), ("normalised", "cleaned"), ("first_number", "first\nnumber"), ("last_number", "last\nnumber"),
      ("answer_is", "'answer is'"), ("grader", "grader\n(Claude)")]
COLS = [CTRL_C, CTRL_C, SCORE_C, SCORE_C, CHECK_C, GOOD]
CODE = """last      = numbers(out)[-1] == answer
answer_is = re.search(r"answer is\\s*(-?\\d+)", out)
grader    = claude(f"Question: {q}\\nReference: {answer}\\nResponse: {out}\\nFinal answer? Correct?")"""


def pct(x):
    return f"{100 * x:.1f}%".replace(".0%", "%")


class ScoringVideo(VoicedScene):
    VIDEO = "e04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.scorers()     # 2
        self.short()       # 3
        self.reasoning()   # 4
        self.messy()       # 5
        self.reading()     # 6
        self.grader()      # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def bars(self, config, x0=-5.2, base_y=-2.3, unit=3.4, gap=1.1):
        v = S["by_config"][config]
        g = VGroup()
        for i, ((k, lab), col) in enumerate(zip(SC, COLS)):
            x = x0 + i * gap
            r = Rectangle(width=0.75, height=max(0.04, v[k] * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v[k]), font_size=16, color=col).next_to(r, UP, buff=0.06),
                         Text(lab, font_size=13, color=GREY_B, line_spacing=0.7).next_to([x, base_y, 0], DOWN, buff=0.12)))
        bl = Line([x0 - 0.6, base_y, 0], [x0 + 5 * gap + 0.6, base_y, 0], color=GREY_C)
        return VGroup(bl, g)

    def sample(self, text, width=6.0, size=15):
        t = Text(text, font=MONO, font_size=size, color=GREY_A, line_spacing=0.8)
        t.scale_to_fit_width(min(t.width, width))
        return VGroup(SurroundingRectangle(t, color=GREY_D, buff=0.15), t)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        q = Text("Noor has 65 pencils in a case. Noor gets 7 more pencils. How many pencils does Noor have now?", font_size=20, color=GREY_A).scale_to_fit_width(12).move_to([0, 2.2, 0])
        o = self.sample("To determine how many pencils Noor has after receiving 7 more,\n...\n   Total pencils = 65 + 7\n   Total pencils = 72\n\nTherefore, Noor now has \\boxed{72} pencils.", width=8).move_to([0, 0.2, 0])
        self.at("answered")
        self.play(FadeIn(q), FadeIn(o), run_time=0.5)
        w = Text("right? depends on who reads it", font_size=28, color=SCORE_C).move_to([0, -1.9, 0])
        self.at("depends")
        self.play(FadeIn(w), run_time=0.3)
        n = Text(f"6 scorers · {S['n']} answers", font_size=22, color=CHECK_C).move_to([0, -2.6, 0])
        self.at("six")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. scorers
    def scorers(self):
        self.section(2)
        self.clear_stage()
        rows = [("exact", "the output is exactly the number", "exact"), ("cleaned", "the same, after removing spaces, commas, a final period", "cleaning"),
                ("first number", "the first number in the output", "first"), ("last number", "the last number in the output", "last"),
                ("'answer is'", "the number after “the answer is”", "words"), ("grader", "Claude sees question, reference, response: final answer? correct?", "model")]
        g = VGroup()
        for (name, desc, _), col in zip(rows, COLS):
            g.add(VGroup(Text(name, font_size=22, color=col), Text(desc, font_size=19, color=GREY_A)).arrange(RIGHT, buff=0.4))
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.32).move_to([0, 0.1, 0])
        for row, (_, _, cue) in zip(g, rows):
            self.at(cue)
            self.play(FadeIn(row), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. short
    def short(self):
        self.section(3)
        self.clear_stage()
        t = Text("short answers (“Answer with just the number.”, 200 answers)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        b = self.bars("direct | greedy | 256 tokens", x0=-5.6, gap=1.05)
        self.at("short")
        self.play(FadeIn(t), FadeIn(b), run_time=0.6)
        missed = [x["output"] for x in G if x["config"].startswith("direct") and x["last_number"] and not x["exact"]]
        ex = VGroup(Text(f"exact match misses {len(missed)} right answers, e.g.", font_size=19, color=CTRL_C),
                    *[Text(f"“{m.strip()}”", font_size=19, color=GREY_A) for m in missed[:3]]).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.6, 0.4, 0])
        self.at("misses")
        self.play(FadeIn(ex), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. reasoning
    def reasoning(self):
        self.section(4)
        self.clear_stage()
        t = Text("step-by-step answers (greedy, 200 answers)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        b = self.bars("steps | greedy | 256 tokens", x0=-2.8, gap=1.15)
        self.at("step")
        self.play(FadeIn(t), FadeIn(b[0]), FadeIn(b[1][:3]), run_time=0.5)
        self.at("last")
        self.play(FadeIn(b[1][3:]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5. messy
    def messy(self):
        self.section(5)
        self.clear_stage()
        t = Text("the base model, plain text, 64 tokens (200 answers)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        o = [x["output"] for x in G if x["config"].startswith("base")][0].strip()
        s = self.sample("\n".join(textwrap.wrap(o.replace("\n", " "), 56)[:3]) + " …", width=6.4, size=14).move_to([3.3, 1.2, 0])
        self.at("messier")
        self.play(FadeIn(t), FadeIn(s), run_time=0.5)
        b = self.bars("base | plain | 64 tokens", x0=-5.8, gap=1.0, unit=3.0)
        self.at("26")
        self.play(FadeIn(b[0]), FadeIn(b[1][:4]), run_time=0.5)
        self.at("85")
        self.play(FadeIn(b[1][4]), run_time=0.3)
        self.at("92")
        self.play(FadeIn(b[1][5]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. reading
    def reading(self):
        self.section(6)
        self.clear_stage()
        n = sum(len(c["ids"]) for c in RD["categories"])
        t = Text(f"we read all {n} answers where 'answer is' and the grader disagree", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("read")
        self.play(FadeIn(t), run_time=0.3)
        rows = VGroup()
        for c in RD["categories"]:
            ex = c["examples"][0].replace("\n", " ").strip()
            rows.add(VGroup(Text(f"{len(c['ids'])}", font_size=30, color=CHECK_C),
                            VGroup(Text(c["what"], font_size=17, color=GREY_A), Text("…" + ex[-70:], font=MONO, font_size=13, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)).arrange(RIGHT, buff=0.4))
        for r in rows:
            r[1].scale_to_fit_width(min(r[1].width, 11.5))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.0, 0])
        self.at("working")
        self.play(FadeIn(rows[:2], lag_ratio=0.3), run_time=0.8)
        self.at("three")
        self.play(FadeIn(rows[2]), run_time=0.4)
        v = Text("in all 14 the grader is right, the pattern is not", font_size=22, color=GOOD).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(v), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. grader
    def grader(self):
        self.section(7)
        self.clear_stage()
        flips = [x for x in G if x["grader_rerun"] is not None and x["grader"] != x["grader_rerun"]]
        t = Text(f"grading everything a second time: {len(flips)} of {S['n']} verdicts changed", font_size=26, color=NOISE_C).to_edge(UP, buff=0.7)
        self.at("second")
        self.play(FadeIn(t), run_time=0.3)
        rows = VGroup(*[VGroup(Text("…" + x["output"].strip()[-46:], font=MONO, font_size=15, color=GREY_A),
                               Text(f"reference {x['answer']}:  {'right' if x['grader'] else 'wrong'} → {'right' if x['grader_rerun'] else 'wrong'}", font_size=17, color=NOISE_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
                        for x in flips]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, -0.1, 0])
        self.at("cutoff")
        self.play(FadeIn(rows, lag_ratio=0.3), run_time=0.8)
        c = Text(f"cost of grading {S['n']} answers twice: ${S['cost_usd']:.2f}", font_size=22, color=GREY_B).to_edge(DOWN, buff=0.45)
        self.at("cost")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("no scorer is right everywhere", font_size=30, color=GREY_A),
                       Text("match the scorer to the output format", font_size=28, color=SCORE_C),
                       Text("read the disagreements", font_size=28, color=CHECK_C),
                       Text("check a model grader against itself", font_size=28, color=NOISE_C)).arrange(DOWN, buff=0.4)
        for it, cue in zip(items, ("everywhere", "match", "read", "check")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=18)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("patterns")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("greater")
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

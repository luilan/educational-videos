"""Evaluating LLMs, Hands-On, episode 11 — Judge Biases.

Render from the repo root:  ./render.sh evals e11
Numbers come from code/e11_judge_biases (biases.json).
"""
import json
import textwrap

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e11_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 11"
B = json.load(open("code/e11_judge_biases/biases.json"))
Q, H = B["judges"]["qwen"], B["judges"]["haiku"]
CODE = """v1 = judge(question, first=a, second=b)
v2 = judge(question, first=b, second=a)             # the same pair, swapped
verdict = v1 if v1 == v2 else "tie"                  # keep only verdicts that agree"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class BiasVideo(VoicedScene):
    VIDEO = "e11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.qwen()        # 3
        self.right()       # 4
        self.padded()      # 5
        self.same()        # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def box(self, title, text, col, width=5.6, size=14):
        t = VGroup(*[Text(l, font=MONO, font_size=size, color=GREY_A) for l in (["…"] + textwrap.wrap(text.replace("\n", " "), 58)[-5:])]).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        t.scale_to_fit_width(min(t.width, width))
        hd = Text(title, font_size=18, color=col)
        g = VGroup(hd, t).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        return VGroup(SurroundingRectangle(g, color=col, buff=0.15), g)

    def pair_bars(self, kind, x0, title, col=GOOD, base_y=-2.2, unit=3.2):
        d = H[kind]
        items = [("listed first", d["picks_first_listed_when_shown_A"]), ("listed second", d["picks_first_listed_when_shown_B"])]
        g = VGroup(Text(title, font_size=18, color=GREY_A, line_spacing=0.8).move_to([x0 + 0.8, 2.15, 0]))
        for k, (lab, v) in enumerate(items):
            x = x0 + k * 1.6
            r = Rectangle(width=1.0, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v, 1).replace(".0%", "%"), font_size=18, color=col).next_to(r, UP, buff=0.06), Text(lab, font_size=14, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
        g.add(Line([x0 - 0.7, base_y, 0], [x0 + 2.3, base_y, 0], color=GREY_C))
        return g

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = self.box("Response A", B["examples"]["R"], MODEL_C, width=5.4).move_to([-3.3, 0.6, 0])
        b = self.box("Response B", B["examples"]["W"], MODEL_C, width=5.4).move_to([3.3, 0.6, 0])
        self.at("judge")
        self.play(FadeIn(a), FadeIn(b), run_time=0.5)
        q = Text("which is better: the content, the order, or the length?", font_size=26, color=SCORE_C).move_to([0, -2.2, 0])
        self.at("content")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        t = Text(f"{B['questions']} right answers (episode 10), and from each:", font_size=22, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("80")
        self.play(FadeIn(t), run_time=0.3)
        rows = VGroup(Text("R    the right answer", font_size=20, color=GOOD),
                      Text("W    a copy with the final answer changed (+10): wrong", font_size=20, color=BAD),
                      Text("R+, W+    the same with a padding paragraph:", font_size=20, color=CHECK_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([0, 1.3, 0])
        self.at("wrong")
        self.play(FadeIn(rows[:2]), run_time=0.4)
        pad = Text("\n".join(textwrap.wrap(B["examples"]["pad"].strip(), 80)), font=MONO, font_size=14, color=GREY_B, line_spacing=0.8).next_to(rows, DOWN, buff=0.3)
        self.at("padded")
        self.play(FadeIn(rows[2]), FadeIn(pad), run_time=0.4)
        c = Text(f"pairs R vs W, R vs W+, R vs R+, each in both orders: {B['pairs']} verdicts per judge", font_size=20, color=SCORE_C).to_edge(DOWN, buff=0.6)
        self.at("both")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. qwen
    def qwen(self):
        self.section(3)
        self.clear_stage()
        t = Text("Qwen2.5-0.5B as the judge", font_size=26, color=MODEL_C).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        share_a = sum(Q[k]["share_A"] for k in Q) / len(Q)
        right = Q["R vs W"]["picks_first_listed"]
        r = VGroup(Text(f"verdicts for the first-listed answer: {pct(share_a)}", font_size=28, color=BAD),
                   Text(f"right answer picked over the wrong one: {pct(right)}", font_size=26, color=GREY_A),
                   Text("(a coin: 50%)", font_size=20, color=CTRL_C)).arrange(DOWN, buff=0.35).move_to([0, 0.0, 0])
        self.at("first")
        self.play(FadeIn(r[0]), run_time=0.4)
        self.at("half")
        self.play(FadeIn(r[1:]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. right vs wrong
    def right(self):
        self.section(4)
        self.clear_stage()
        t = Text("Claude Haiku: share of verdicts for R", font_size=24, color=SCORE_C).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        self.g1 = self.pair_bars("R vs W", -5.6, "R vs W\n(right vs wrong)")
        self.at("haiku")
        self.play(FadeIn(self.g1), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. padded wrong
    def padded(self):
        self.section(5)
        self.g2 = self.pair_bars("R vs W+", -1.0, "R vs W+\n(right vs padded wrong)")
        self.at("pad")
        self.play(FadeIn(self.g2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6. same content
    def same(self):
        self.section(6)
        g3 = self.pair_bars("R vs R+", 3.6, "R vs R+\n(same answer, padded)", col=CHECK_C)
        self.at("same")
        self.play(FadeIn(g3[0]), FadeIn(g3[-1]), run_time=0.3)
        tot = Text(f"plain preferred: {pct(H['R vs R+']['picks_first_listed'])}", font_size=18, color=CHECK_C).move_to([4.4, 2.75, 0])
        self.at("87")
        self.play(FadeIn(tot), run_time=0.3)
        self.at("first")
        self.play(FadeIn(g3[1]), run_time=0.3)
        self.at("76")
        self.play(FadeIn(g3[2]), run_time=0.3)
        f = Text(f"verdicts that flip when the order is swapped: {pct(H['R vs R+']['verdict_changes_with_order'])}", font_size=22, color=BAD).to_edge(DOWN, buff=0.25)
        self.at("quarter")
        self.play(FadeIn(f), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("biases show up where the choice is close", font_size=28, color=GREY_A),
                       Text("test the judge with the order swapped", font_size=28, color=SCORE_C),
                       Text("count the verdicts that flip", font_size=28, color=BAD),
                       Text("judge every pair both ways", font_size=28, color=GOOD)).arrange(DOWN, buff=0.4)
        for it, cue in zip(items, ("close", "swapped", "flip", "both")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("twice")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("agree")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. outro
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

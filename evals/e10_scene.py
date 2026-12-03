"""Evaluating LLMs, Hands-On, episode 10 — A Model as the Judge.

Render from the repo root:  ./render.sh evals e10
Numbers come from code/e10_model_judge (answers.json, judge.json, judgements.json, review.json, rescored.json).
"""
import json
import textwrap

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e10_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 10"
D = "code/e10_model_judge/"
ANS = {a["id"]: a for a in json.load(open(D + "answers.json"))}
JS = json.load(open(D + "judge.json"))
RS = json.load(open(D + "rescored.json"))
JC = {"qwen": MODEL_C, "haiku": SCORE_C, "sonnet": CHECK_C}
JN = {"qwen": "Qwen2.5-0.5B", "haiku": "Claude Haiku", "sonnet": "Claude Sonnet"}
CODE = '''judge("You are judging answers to arithmetic word problems. "
      "Rate the response from 1 (wrong or useless) to 10 (correct and clear). "
      "Check the arithmetic yourself.\\n\\nQuestion: ...\\nResponse: ...")'''


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class JudgeVideo(VoicedScene):
    VIDEO = "e10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.qwen()        # 3
        self.claude()      # 4
        self.disagree()    # 5
        self.corrected()   # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def bars(self, items, x0, base_y=-2.2, unit=3.6, gap=1.5, width=0.95, fmt=pct):
        g = VGroup()
        for k, (lab, v, col) in enumerate(items):
            x = x0 + k * gap
            r = Rectangle(width=width, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(fmt(v), font_size=18, color=col).next_to(r, UP, buff=0.06), Text(lab, font_size=14, color=GREY_B, line_spacing=0.7).next_to([x, base_y, 0], DOWN, buff=0.12)))
        g.add(Line([x0 - 0.7, base_y, 0], [x0 + (len(items) - 1) * gap + 0.7, base_y, 0], color=GREY_C))
        return g

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = ANS[0]
        resp = "\n".join(textwrap.wrap(a["response"].replace("\n", " "), 70)[:5]) + " …"
        t = VGroup(Text(a["question"], font_size=20, color=GREY_A), Text(resp, font=MONO, font_size=14, color=GREY_B, line_spacing=0.8)).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        t.scale_to_fit_width(min(t.width, 12.5)).move_to([0, 0.6, 0])
        self.at("freeform")
        self.play(FadeIn(t), run_time=0.5)
        q = Text("another model as the judge: can we trust it?", font_size=26, color=SCORE_C).move_to([0, -2.3, 0])
        self.at("judge")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        a = VGroup(Text(f"{JS['n']} answers: Qwen2.5-0.5B, step by step, sampled, two-step and distractor problems", font_size=20, color=GREY_A),
                   Text(f"our answer key (the last number): {pct(JS['share_correct'], 1)} right", font_size=22, color=GOOD)).arrange(DOWN, buff=0.2).to_edge(UP, buff=0.5)
        self.at("explains")
        self.play(FadeIn(a[0]), run_time=0.3)
        self.at("81")
        self.play(FadeIn(a[1]), run_time=0.3)
        cards = VGroup()
        for name in ("qwen", "haiku", "sonnet"):
            box = RoundedRectangle(width=3.4, height=1.0, corner_radius=0.12, color=JC[name])
            cards.add(VGroup(box, Text(JN[name], font_size=22, color=JC[name]).move_to(box)))
        cards.arrange(RIGHT, buff=0.5).move_to([0, 0.3, 0])
        self.at("judges")
        self.play(LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.3), run_time=0.9)
        modes = VGroup(Text("with the correct answer: “Is the final answer correct?” yes / no", font_size=20, color=GREY_A),
                       Text("without it: “Rate the response from 1 to 10. Check the arithmetic yourself.”", font_size=20, color=GREY_A)).arrange(DOWN, buff=0.25).move_to([0, -1.6, 0])
        self.at("once")
        self.play(FadeIn(modes), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. qwen
    def qwen(self):
        self.section(3)
        self.clear_stage()
        m = RS["original_key"]["qwen"]
        t = Text("Qwen2.5-0.5B as the judge", font_size=26, color=MODEL_C).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        b = self.bars([("right answers\njudged correct", 1 - m["reference_false_reject"], GOOD), ("wrong answers\njudged correct", m["reference_false_accept"], BAD)], -4.0, gap=2.4, width=1.3)
        self.at("correct")
        self.play(FadeIn(b), run_time=0.5)
        r = VGroup(Text("average rating (1–10)", font_size=20, color=GREY_A),
                   Text(f"right answers: {m['mean_rating_right']:.1f}", font_size=26, color=GOOD),
                   Text(f"wrong answers: {m['mean_rating_wrong']:.1f}", font_size=26, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.4, 0.0, 0])
        self.at("six")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. claude
    def claude(self):
        self.section(4)
        self.clear_stage()
        O = RS["original_key"]
        t = Text("against our answer key", font_size=24, color=GREY_A).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        b1 = self.bars([(JN[n].replace(" ", "\n"), O[n]["reference_agreement"], JC[n]) for n in ("qwen", "haiku", "sonnet")], -5.2, gap=1.5)
        h1 = Text("agreement, with the correct answer", font_size=18, color=GREY_A).move_to([-3.7, 1.8, 0])
        b2 = self.bars([(JN[n].replace(" ", "\n"), O[n]["rating_auc"], JC[n]) for n in ("qwen", "haiku", "sonnet")], 1.6, gap=1.5)
        h2 = Text("without it: rating ranks right above wrong", font_size=18, color=GREY_A).move_to([3.1, 1.8, 0])
        self.at("97")
        self.play(FadeIn(h1), FadeIn(b1), run_time=0.5)
        self.at("rank")
        self.play(FadeIn(h2), FadeIn(b2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. disagreements
    def disagree(self):
        self.section(5)
        self.clear_stage()
        ids = RS["disagree_with_original_key"]["haiku"]
        t = Text(f"both Claude judges disagree with our key on the same {len(ids)} answers", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("same")
        self.play(FadeIn(t), run_time=0.3)
        ex = ANS[125]["response"].replace("\n", " ")
        tail = ex[ex.index("3. So"):]
        lines = textwrap.wrap(tail, 62)
        txt = VGroup(*[Text(l, font=MONO, font_size=17, color=GREY_A) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([0, 0.9, 0])
        box = SurroundingRectangle(txt, color=GREY_D, buff=0.2)
        self.at("read")
        self.play(FadeIn(txt), Create(box), run_time=0.5)
        k = VGroup(Text("answer: 77 (right)", font_size=22, color=GOOD), Text("our key reads the last number: 8 → “wrong”", font_size=22, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0, -1.0, 0])
        self.at("jonas")
        self.play(FadeIn(k[0]), run_time=0.3)
        self.at("eight")
        self.play(FadeIn(k[1]), run_time=0.3)
        s = VGroup(Text("5 × our key was wrong (a sentence mentions another number last)", font_size=19, color=CHECK_C),
                   Text("1 × the answer contradicts itself (\\boxed{72}, then “fifty-two”): judges say wrong", font_size=19, color=CHECK_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, -2.4, 0])
        self.at("sixth")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. corrected
    def corrected(self):
        self.section(6)
        self.clear_stage()
        R = RS["reviewed_key"]
        t = Text(f"against the corrected key ({pct(R['share_correct'], 1)} right)", font_size=24, color=GOOD).to_edge(UP, buff=0.5)
        self.at("corrected")
        self.play(FadeIn(t), run_time=0.3)
        b1 = self.bars([(JN[n].replace(" ", "\n"), R[n]["reference_agreement"], JC[n]) for n in ("qwen", "haiku", "sonnet")], -5.2, gap=1.5)
        h1 = Text("agreement, with the correct answer", font_size=18, color=GREY_A).move_to([-3.7, 1.8, 0])
        b2 = self.bars([(JN[n].replace(" ", "\n"), R[n]["rating_auc"], JC[n]) for n in ("qwen", "haiku", "sonnet")], 1.6, gap=1.5, fmt=lambda v: f"{100 * v:.1f}%")
        h2 = Text("without it: rating ranks right above wrong", font_size=18, color=GREY_A).move_to([3.1, 1.8, 0])
        self.play(FadeIn(h1), FadeIn(b1), run_time=0.5)
        self.at("separate")
        self.play(FadeIn(h2), FadeIn(b2), run_time=0.5)
        c = Text(f"all Claude judging, both models: ${JS['cost_usd']:.2f}", font_size=20, color=GREY_B).to_edge(DOWN, buff=0.3)
        self.at("cents")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("a judge is only as good as the model behind it", font_size=28, color=GREY_A),
                       Text("a small judge told us nothing", font_size=26, color=BAD),
                       Text("a strong judge found mistakes in our answer key", font_size=26, color=GOOD),
                       Text("check a judge against known answers; read its disagreements", font_size=24, color=SCORE_C)).arrange(DOWN, buff=0.4)
        for it, cue in zip(items, ("judge", "small", "strong", "check")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=18)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("instructions")
        self.play(Create(hl), run_time=0.2)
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

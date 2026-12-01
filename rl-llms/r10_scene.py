"""Reinforcement Learning for LLMs, episode 10 — Partial Credit: Process vs Outcome.

Render from the repo root:  ./render.sh rl-llms r10
Numbers come from code/r10_partial_credit (run_outcome.json, run_process.json) and episode 9 (run_checker.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from r10_script import NEXT, TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 10"
CODE_DIR = "code/r10_partial_credit"
O = json.load(open(f"{CODE_DIR}/run_outcome.json"))
P = json.load(open(f"{CODE_DIR}/run_process.json"))
R9 = json.load(open("code/r09_verifiable_rewards/run_checker.json"))
O_C, P_C = REWARD_C, TEAL_C
CODE = """c = check(answer, right_result, steps)     # which steps appear correctly
steps_right = c["step1"] + c["step2"] + c["step3"]
reward = 0.5 * c["final"] + steps_right / 6"""


def pct(x):
    return f"{100 * x:.0f}%"


def phase(run, key, a, b):
    w = run["steps"][a:b]
    return sum(x[key] for x in w) / len(w)


class PartialCreditVideo(VoicedScene):
    VIDEO = "r10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.steps()       # 2
        self.signal()      # 3
        self.per_step()    # 4
        self.final()       # 5
        self.credit()      # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("episode 9: a 0/1 checker left most groups with nothing to learn", font_size=24, color=GREY_B).move_to([0, 2.5, 0])
        self.at("checker")
        self.play(FadeIn(a), run_time=0.4)
        def box(t, sub, c):
            r = RoundedRectangle(corner_radius=0.15, width=5.2, height=1.6, stroke_color=c, fill_color=c, fill_opacity=0.08)
            return VGroup(r, VGroup(Text(t, font_size=28, color=c), Text(sub, font_size=18, color=GREY_B)).arrange(DOWN, buff=0.15).move_to(r))
        o = box("outcome reward", "only the final answer: 1 or 0", O_C).move_to([-3.2, 0.3, 0])
        p = box("process reward", "partial credit for every correct step", P_C).move_to([3.2, 0.3, 0])
        self.at("partial")
        self.play(FadeIn(p), run_time=0.4)
        self.at("outcome")
        self.play(FadeIn(o), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. the steps
    def steps(self):
        self.section(2)
        self.clear_stage()
        q = Text("a × b  −  c  +  d × e", font=MONO, font_size=40).move_to([0, 2.2, 0])
        self.at("three")
        self.play(FadeIn(q), run_time=0.4)
        labs = VGroup(Text("step 1: a × b", font_size=24, color=GREY_A), Text("step 2: a × b − c", font_size=24, color=GREY_A),
                      Text("step 3: d × e", font_size=24, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([-2.5, 0.2, 0])
        for l, cue in zip(labs, ("first", "subtraction", "second")):
            self.at(cue)
            self.play(FadeIn(l), run_time=0.3)
        f = VGroup(Text("process reward =", font_size=26, color=P_C), Text("½ × final right", font_size=26),
                   Text("+ ⅙ × each correct step", font_size=26)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.2, 0.2, 0])
        self.at("half")
        self.play(FadeIn(f), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. signal
    def signal(self):
        self.section(3)
        self.clear_stage()
        h = Text("groups with nothing to learn from (all answers got the same reward)", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("signal")
        self.play(FadeIn(h), run_time=0.4)
        base_y, unit = -2.2, 4.0
        line = Line([-6, base_y, 0], [6, base_y, 0], color=GREY_C)
        self.play(Create(line), run_time=0.2)
        groups = []
        for j, (run, col, name, cue) in enumerate(((O, O_C, "outcome", "56"), (P, P_C, "process", "9"))):
            g = VGroup()
            for i, (a, b, lab) in enumerate(((0, 10, "first 10 steps"), (20, 30, "steps 21-30"), (50, 60, "last 10"))):
                v = phase(run, "zero_adv_groups", a, b)
                x = -4.6 + i * 3.4 + j * 1.2
                bar = Rectangle(width=1.0, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(bar, Text(pct(v), font_size=20, color=col).next_to(bar, UP, buff=0.08)))
                if j == 0:
                    g.add(Text(lab, font_size=18, color=GREY_B).move_to([x + 0.6, base_y - 0.35, 0]))
            groups.append(g)
        leg = VGroup(Text("outcome", font_size=22, color=O_C), Text("process", font_size=22, color=P_C)).arrange(RIGHT, buff=0.6).move_to([0, 2.0, 0])
        self.at("56")
        self.play(FadeIn(groups[0]), FadeIn(leg[0]), run_time=0.5)
        self.at("9")
        self.play(FadeIn(groups[1]), FadeIn(leg[1]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ charts
    def chart(self, pos, key, title, y_max=1.0, x_length=5.4, y_length=2.6):
        ax = Axes(x_range=[0, 60, 20], y_range=[0, y_max, 0.25], x_length=x_length, y_length=y_length, tips=False, axis_config={"color": GREY_C}).move_to(pos)
        t = Text(title, font_size=20, color=GREY_A).next_to(ax, UP, buff=0.12)
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1.0) if v <= y_max])
        xl = VGroup(*[Text(str(s), font_size=14, color=GREY_B).next_to(ax.c2p(s, 0), DOWN, buff=0.08) for s in (0, 20, 40, 60)])
        lines = VGroup(*[VMobject(color=c, stroke_width=4).set_points_as_corners([ax.c2p(e["step"], e[key]) for e in run["evals"]]) for run, c in ((O, O_C), (P, P_C))])
        return ax, VGroup(ax, t, yl, xl), lines

    # ------------------------------------------------------------------ 4. per step
    def per_step(self):
        self.section(4)
        self.clear_stage()
        ax3, f3, l3 = self.chart([-3.4, 0.2, 0], "step3", "step 3: d × e (the easier product)")
        ax1, f1, l1 = self.chart([3.4, 0.2, 0], "step1", "step 1: a × b (the harder product)")
        leg = VGroup(Text("outcome", font_size=22, color=O_C), Text("process", font_size=22, color=P_C)).arrange(RIGHT, buff=0.6).to_edge(UP, buff=0.4)
        self.at("easier")
        self.play(FadeIn(f3), FadeIn(leg), run_time=0.4)
        self.at("58")
        self.play(Create(l3), run_time=1.0)
        o_end = Text(f"outcome ends at {pct(O['evals'][-1]['step3'])}", font_size=20, color=O_C).move_to([-3.4, -1.8, 0])
        p_end = Text(f"process ends at {pct(P['evals'][-1]['step3'])}", font_size=20, color=P_C).move_to([-3.4, -2.3, 0])
        self.at("lost", "loss")
        self.play(FadeIn(o_end), run_time=0.3)
        self.at("kept")
        self.play(FadeIn(p_end), run_time=0.3)
        w = Text("worse in both", font_size=22, color=BAD).move_to([3.4, -1.8, 0])
        self.at("harder")
        self.play(FadeIn(f1), Create(l1), FadeIn(w), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 5. final answer
    def final(self):
        self.section(5)
        self.clear_stage()
        ax, f, l = self.chart([1.6, 0.0, 0], "final", "final answer right (64 held-out problems)", y_max=0.35 if False else 0.5, x_length=7.0, y_length=3.4)
        leg = VGroup(Text("outcome", font_size=22, color=O_C), Text("process", font_size=22, color=P_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([-5.2, 1.4, 0])
        self.at("final")
        self.play(FadeIn(f), FadeIn(leg), run_time=0.4)
        self.play(Create(l), run_time=1.0)
        ov = Text(f"outcome: {pct(O['evals'][0]['final'])} → {pct(O['evals'][-1]['final'])}", font_size=22, color=O_C).move_to([-4.8, 0.2, 0])
        pv = Text(f"process: → {pct(P['evals'][-1]['final'])}", font_size=22, color=P_C).move_to([-4.8, -0.4, 0])
        self.at("six")
        self.play(FadeIn(ov), run_time=0.3)
        self.at("19")
        self.play(FadeIn(pv), run_time=0.3)
        r9 = VMobject(color=GREY_B, stroke_width=3).set_points_as_corners([ax.c2p(e["step"], e["accuracy"]) for e in R9["evals"]])
        r9 = DashedVMobject(r9, num_dashes=40)
        rl = Text(f"dashed: episode 9's run\nof the same setup: {pct(R9['evals'][-1]['accuracy'])}", font_size=20, color=GREY_B, line_spacing=0.85).move_to([-4.8, -1.2, 0])
        self.at("28")
        self.play(Create(r9), FadeIn(rl), run_time=0.6)
        v = Text("single runs vary a lot", font_size=24, color=REWARD_C).move_to([-4.6, -2.0, 0])
        self.at("vary")
        self.play(FadeIn(v), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. credit assignment
    def credit(self):
        self.section(6)
        self.clear_stage()
        h = Text("one answer: steps 1 and 3 right, step 2 and the final wrong", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("reason")
        self.play(FadeIn(h), run_time=0.4)
        def row(label, signs, y, col):
            cells = VGroup()
            for name, s in zip(("step 1 ✓", "step 2 ✗", "step 3 ✓", "final ✗"), signs):
                c = GOOD if s > 0 else BAD
                b = RoundedRectangle(corner_radius=0.1, width=2.0, height=0.8, stroke_color=c, fill_color=c, fill_opacity=0.2)
                cells.add(VGroup(b, Text(name + ("  ↑" if s > 0 else "  ↓"), font_size=20).move_to(b)))
            cells.arrange(RIGHT, buff=0.2).move_to([1.2, y, 0])
            return VGroup(Text(label, font_size=24, color=col).move_to([-5.2, y, 0]), cells)
        o = row("outcome", (-1, -1, -1, -1), 0.8, O_C)
        p = row("process", (1, -1, 1, -1), -0.8, P_C)
        self.at("pushed")
        self.play(FadeIn(o), run_time=0.5)
        c = Text("the credit assignment problem", font_size=26, color=REWARD_C).move_to([0, -2.4, 0])
        self.at("credit")
        self.play(FadeIn(c), run_time=0.3)
        self.at("protects")
        self.play(FadeIn(p), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("+  a denser, fairer signal", font_size=28, color=GOOD),
                       Text("+  keeps the steps the model gets right", font_size=28, color=GOOD),
                       Text("−  doesn't teach a step the model can't do", font_size=28, color=BAD),
                       Text("−  someone must judge every step: a person, or a process reward model", font_size=24, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("denser", "keep", "teach", "judge")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("half")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("sixth")
        self.play(highlight(hl, code, 1), run_time=0.2)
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

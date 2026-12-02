"""Reinforcement Learning for LLMs, episode 11 — Learning to Think Longer.

Render from the repo root:  ./render.sh rl-llms r11
Numbers come from code/r11_learning_to_think_longer (run_plain.json, run_penalty.json) and episode 7.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from r11_script import NEXT, TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 11"
D = "code/r11_learning_to_think_longer"
PL, PE = json.load(open(f"{D}/run_plain.json")), json.load(open(f"{D}/run_penalty.json"))
PL_C, PE_C, ST_C = TEAL_C, REWARD_C, GREY_B
CODE = """right = check(answer, problem)              # the last number is right?
reward = float(right) - 0.002 * n_tokens      # penalty run (plain run: float(right))"""


def pct(x):
    return f"{100 * x:.0f}%"


class ThinkLongerVideo(VoicedScene):
    VIDEO = "r11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.plain()       # 3
        self.budgets()     # 4
        self.penalty()     # 5
        self.compact()     # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def chart(self, pos, title, y_max, labels, x_length=5.4, y_length=2.8):
        ax = Axes(x_range=[0, 60, 20], y_range=[0, y_max, y_max / 2], x_length=x_length, y_length=y_length, tips=False, axis_config={"color": GREY_C}).move_to(pos)
        t = Text(title, font_size=20, color=GREY_A).next_to(ax, UP, buff=0.12)
        yl = VGroup(*[Text(l, font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v, l in labels])
        xl = VGroup(*[Text(str(s), font_size=14, color=GREY_B).next_to(ax.c2p(s, 0), DOWN, buff=0.08) for s in (0, 20, 40, 60)])
        return ax, VGroup(ax, t, yl, xl)

    def line(self, ax, run, key, col):
        return VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(e["step"], e[key]) for e in run["evals"]])

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        q = Text("… How many apples does Omar have now? Answer in one short sentence.", font_size=22, color=GREY_A).move_to([0, 2.3, 0])
        self.at("short")
        self.play(FadeIn(q), run_time=0.4)
        base_y, unit = -2.2, 3.6
        line = Line([-4, base_y, 0], [4, base_y, 0], color=GREY_C)
        items = [(-2, 0.165, BAD, "told to be brief\n(18 words)", "16"), (2, 0.908, GOOD, "step by step\n(113 words)", "91")]
        self.play(Create(line), run_time=0.2)
        for x, v, c, lab, cue in items:
            b = Rectangle(width=1.6, height=v * unit, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g = VGroup(b, Text(pct(v), font_size=24, color=c).next_to(b, UP, buff=0.08), Text(lab, font_size=18, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        n = Text("episode 7's data", font_size=16, color=GREY_B).move_to([4.8, -2.0, 0])
        self.add(n)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        items = VGroup(Text("GRPO with a checker", font_size=30, color=MODEL_C),
                       Text("reward: 1 if the answer is right, 0 otherwise", font_size=26, color=REWARD_C),
                       Text("nothing about length", font_size=26, color=GOOD),
                       Text("60 steps · top 4 layers · episode 7's word problems", font_size=22, color=GREY_B)).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("grpo", "reward", "nothing", "60")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 3. plain
    def plain(self):
        self.section(3)
        self.clear_stage()
        a1, f1 = self.chart([-3.3, 1.2, 0], "accuracy (64 held-out problems)", 1.0, [(0, "0%"), (0.5, "50%"), (1.0, "100%")])
        a2, f2 = self.chart([3.3, 1.2, 0], "answer length (tokens)", 60, [(0, "0"), (30, "30"), (60, "60")])
        self.at("climbs")
        self.play(FadeIn(f1), FadeIn(f2), run_time=0.4)
        self.play(Create(self.line(a1, PL, "accuracy", PL_C)), run_time=1.0)
        v = Text(f"{pct(PL['evals'][0]['accuracy'])} → {pct(PL['evals'][-1]['accuracy'])}", font_size=24, color=PL_C).next_to(a1, DOWN, buff=0.35)
        self.at("80")
        self.play(FadeIn(v), run_time=0.3)
        self.at("double")
        self.play(Create(self.line(a2, PL, "tokens", PL_C)), run_time=1.0)
        w = Text(f"{PL['evals'][0]['tokens']:.0f} → {PL['evals'][-1]['tokens']:.0f} tokens", font_size=24, color=PL_C).next_to(a2, DOWN, buff=0.35)
        self.play(FadeIn(w), run_time=0.3)
        late = PL['evals'][-1]['examples'][0].replace(" So ", "\n         So ")
        ex = VGroup(Text(f"step 0:  “{PE['evals'][0]['examples'][0]}”", font=MONO, font_size=18, color=BAD),
                    Text(f"step 60: “{late}”", font=MONO, font_size=18, color=GOOD, line_spacing=0.9)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0, -2.55, 0])
        if ex.width > 13.4:
            ex.scale_to_fit_width(13.4)
        self.at("omar")
        self.play(FadeIn(ex[0]), run_time=0.3)
        self.at("became")
        self.play(FadeIn(ex[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. budgets
    def budgets(self):
        self.section(4)
        self.clear_stage()
        h = Text("accuracy with the output capped at N tokens", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("cap")
        self.play(FadeIn(h), run_time=0.3)
        base_y, unit = -2.2, 4.0
        line = Line([-6, base_y, 0], [6, base_y, 0], color=GREY_C)
        groups = VGroup()
        for i, n in enumerate(("16", "32", "64", "128", "256")):
            x = -4.8 + i * 2.4
            g = VGroup()
            for j, (run, key, col) in enumerate(((PL, "budgets_start", ST_C), (PL, "budgets", PL_C))):
                v = run[key][n]
                b = Rectangle(width=0.8, height=max(0.03, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x - 0.45 + 0.9 * j, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(b, Text(pct(v), font_size=16, color=col).next_to(b, UP, buff=0.06)))
            g.add(Text(f"{n} tokens", font_size=18, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.15))
            groups.add(g)
        leg = VGroup(Text("start", font_size=20, color=ST_C), Text("after RL (plain)", font_size=20, color=PL_C)).arrange(RIGHT, buff=0.8).next_to(h, DOWN, buff=0.2)
        self.play(Create(line), FadeIn(leg), run_time=0.3)
        self.at("32")
        self.play(FadeIn(groups[:2]), run_time=0.5)
        self.at("64")
        self.play(FadeIn(groups[2:]), run_time=0.5)
        t = Text("test-time compute: learned, not prompted", font_size=26, color=GOOD).move_to([0, 2.0, 0])
        self.at("compute")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. penalty
    def penalty(self):
        self.section(5)
        self.clear_stage()
        h = Text("reward = right − 0.002 × tokens  (25 extra tokens cost 0.05)", font_size=26, color=PE_C).to_edge(UP, buff=0.6)
        self.at("subtract")
        self.play(FadeIn(h), run_time=0.4)
        a1, f1 = self.chart([1.2, -0.4, 0], "accuracy (64 held-out problems)", 1.0, [(0, "0%"), (0.5, "50%"), (1.0, "100%")], x_length=7.0, y_length=3.6)
        self.play(FadeIn(f1), FadeIn(self.line(a1, PL, "accuracy", PL_C)), run_time=0.4)
        leg = VGroup(Text("plain", font_size=20, color=PL_C), Text("with length penalty", font_size=20, color=PE_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-5.1, 1.0, 0])
        self.add(leg[0])
        self.at("thirty")
        self.play(Create(self.line(a1, PE, "accuracy", PE_C)), FadeIn(leg[1]), run_time=1.2)
        n = Text("30 steps short\nand mostly wrong", font_size=20, color=PE_C, line_spacing=0.9).move_to([-5.2, -0.6, 0])
        self.at("wrong")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. compact
    def compact(self):
        self.section(6)
        self.clear_stage()
        ex = Text(f"“{PE['evals'][-1]['examples'][0]}”", font=MONO, font_size=20, color=PE_C).move_to([0, 2.4, 0])
        self.at("compact")
        self.play(FadeIn(ex), run_time=0.4)
        v = Text(f"step 60: {pct(PE['evals'][-1]['accuracy'])} at {PE['evals'][-1]['tokens']:.0f} tokens   (plain: {pct(PL['evals'][-1]['accuracy'])} at {PL['evals'][-1]['tokens']:.0f})", font_size=24).move_to([0, 1.4, 0])
        self.at("69")
        self.play(FadeIn(v), run_time=0.3)
        base_y, unit = -2.4, 4.0
        line = Line([-4, base_y, 0], [4, base_y, 0], color=GREY_C)
        h = Text("capped at 32 tokens", font_size=22, color=GREY_A).move_to([0, 0.6, 0])
        bars = VGroup()
        for x, run, col, lab in ((-1.6, PL, PL_C, "plain"), (1.6, PE, PE_C, "length penalty")):
            val = run["budgets"]["32"]
            b = Rectangle(width=1.6, height=val * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(pct(val), font_size=24, color=col).next_to(b, UP, buff=0.08), Text(lab, font_size=18, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.15)))
        self.at("cap")
        self.play(Create(line), FadeIn(h), FadeIn(bars), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("reward only correctness → the model buys accuracy with tokens", font_size=26, color=GOOD),
                       Text("reasoning models (DeepSeek-R1): answers grew under RL", font_size=24, color=GREY_A),
                       Text("a length penalty slows the discovery,\nbut teaches a shorter way to think", font_size=26, color=PE_C, line_spacing=0.9)).arrange(DOWN, buff=0.5).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("correctness", "deepseek", "penalty")):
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
        self.at("reward")
        self.play(Create(hl), run_time=0.2)
        self.at("minus")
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

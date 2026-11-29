"""Reinforcement Learning for LLMs, episode 9 — Verifiable Rewards.

Render from the repo root:  ./render.sh rl-llms r09
Numbers come from code/r09_verifiable_rewards (run_checker.json, run_rm.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from r09_script import NEXT, TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, grade_badge, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 9"
CODE_DIR = "code/r09_verifiable_rewards"
CK = json.load(open(f"{CODE_DIR}/run_checker.json"))
RMR = json.load(open(f"{CODE_DIR}/run_rm.json"))
CK_C, RM_C = GOOD, REWARD_C
CODE = """def reward(answer, right):
    return float(last_number(answer) == right)    # verifiable"""


def pct(x):
    return f"{100 * x:.0f}%"


class VerifiableVideo(VoicedScene):
    VIDEO = "r09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.rm_run()      # 3
        self.ck_run()      # 4
        self.sparse()      # 5
        self.ceiling()     # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        def box(t, sub, c):
            r = RoundedRectangle(corner_radius=0.15, width=5.4, height=1.6, stroke_color=c, fill_color=c, fill_opacity=0.08)
            return VGroup(r, VGroup(Text(t, font_size=28, color=c), Text(sub, font_size=17, color=GREY_B)).arrange(DOWN, buff=0.15).move_to(r))
        rm = box("reward model", "learned from preferences · can be fooled", RM_C).move_to([-3.4, 0.8, 0])
        ck = box("checker program", "right or not · can't be fooled", CK_C).move_to([3.4, 0.8, 0])
        self.at("fooled")
        self.play(FadeIn(rm), run_time=0.4)
        self.at("program")
        self.play(FadeIn(ck), run_time=0.4)
        code = Text("answer == 1404", font=MONO, font_size=26, color=CK_C).next_to(ck, DOWN, buff=0.3)
        self.at("verifiable")
        self.play(FadeIn(code), run_time=0.4)
        vs = Text("same model · same budget · only the reward differs", font_size=24, color=GREY_A).move_to([0, -2.2, 0])
        self.at("budget")
        self.play(FadeIn(vs), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        ex = Text("“Raj buys 54 packs of 26 stickers, gives away 134 stickers,\nthen buys 24 more packs of 20. How many stickers does Raj have?”",
                  font_size=22, color=GREY_A, line_spacing=0.9).move_to([0, 1.8, 0])
        self.at("harder")
        self.play(FadeIn(ex), run_time=0.5)
        b = Text(f"Qwen2.5-0.5B-Instruct: {pct(CK['evals'][0]['accuracy'])} of 64 held-out problems right", font_size=26, color=MODEL_C).move_to([0, 0.2, 0])
        self.at("20")
        self.play(FadeIn(b), run_time=0.4)
        r = Text("two runs · GRPO · 60 steps · identical except the reward", font_size=24, color=GREY_A).move_to([0, -1.0, 0])
        self.at("60")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ chart
    def make_chart(self):
        top = Axes(x_range=[0, 60, 10], y_range=[-1, 3, 1], x_length=7.0, y_length=2.2, tips=False, axis_config={"color": GREY_C}).move_to([2.6, 1.6, 0])
        bot = Axes(x_range=[0, 60, 10], y_range=[0, 0.35, 0.1], x_length=7.0, y_length=2.4, tips=False, axis_config={"color": GREY_C}).move_to([2.6, -1.5, 0])
        tl = Text("reward-model score", font_size=18, color=RM_C).next_to(top, UP, buff=0.1).align_to(top, LEFT)
        bl = Text("accuracy (checker, 64 held-out problems)", font_size=18, color=GREY_A).next_to(bot, UP, buff=0.1).align_to(bot, LEFT)
        ty = VGroup(*[Text(str(v), font_size=14, color=GREY_B).next_to(top.c2p(0, v), LEFT, buff=0.08) for v in (-1, 0, 1, 2, 3)])
        by = VGroup(*[Text(f"{int(round(v * 100))}%", font_size=14, color=GREY_B).next_to(bot.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.1, 0.2, 0.3)])
        bx = VGroup(*[Text(str(s), font_size=14, color=GREY_B).next_to(bot.c2p(s, 0), DOWN, buff=0.08) for s in range(0, 61, 20)])
        self.top, self.bot = top, bot
        return VGroup(top, bot, tl, bl, ty, by, bx)

    def line(self, run, key, ax, color, width=4):
        return VMobject(color=color, stroke_width=width).set_points_as_corners([ax.c2p(e["step"], e[key]) for e in run["evals"]])

    # ------------------------------------------------------------------ 3. reward-model run
    def rm_run(self):
        self.section(3)
        self.clear_stage()
        self.chart = self.make_chart()
        lab = Text("reward model as the reward", font_size=24, color=RM_C).move_to([-4.6, 1.8, 0])
        self.at("reward")
        self.play(FadeIn(self.chart), FadeIn(lab), run_time=0.5)
        s = self.line(RMR, "rm", self.top, RM_C)
        a = self.line(RMR, "accuracy", self.bot, RM_C)
        self.at("climbs")
        self.play(Create(s), run_time=0.9)
        sv = Text(f"{RMR['evals'][0]['rm']:+.2f} → {RMR['evals'][-1]['rm']:+.2f}", font_size=22, color=RM_C).move_to([-4.6, 1.1, 0])
        self.play(FadeIn(sv), run_time=0.3)
        self.at("falls")
        self.play(Create(a), run_time=0.9)
        av = Text(f"accuracy {pct(RMR['evals'][0]['accuracy'])} → {pct(RMR['evals'][-1]['accuracy'])}", font_size=22, color=BAD).move_to([-4.6, 0.4, 0])
        self.play(FadeIn(av), run_time=0.3)
        h = Text("it never saw\nproblems this hard", font_size=20, color=GREY_B, line_spacing=0.85).move_to([-4.6, -0.6, 0])
        self.at("hard")
        self.play(FadeIn(h), run_time=0.3)
        self.side = VGroup(lab, sv, av, h)
        self.rm_lines = VGroup(s, a)
        self.end_section()

    # ------------------------------------------------------------------ 4. checker run
    def ck_run(self):
        self.section(4)
        self.play(FadeOut(self.side), run_time=0.3)
        lab = Text("checker as the reward", font_size=24, color=CK_C).move_to([-4.6, 1.8, 0])
        a = self.line(CK, "accuracy", self.bot, CK_C, width=5)
        self.at("checker")
        self.play(FadeIn(lab), run_time=0.3)
        self.play(Create(a), run_time=1.0)
        v = Text(f"accuracy {pct(CK['evals'][0]['accuracy'])} → {pct(CK['evals'][-1]['accuracy'])}", font_size=22, color=CK_C).move_to([-4.6, 1.1, 0])
        self.at("28")
        self.play(FadeIn(v), run_time=0.3)
        n = Text("64 problems: 1 problem = 1.6 points", font_size=18, color=GREY_B).move_to([-4.6, 0.4, 0])
        self.at("noise")
        self.play(FadeIn(n), run_time=0.3)
        start = DashedLine(self.bot.c2p(0, CK["evals"][0]["accuracy"]), self.bot.c2p(60, CK["evals"][0]["accuracy"]), color=GREY_B, stroke_width=2)
        f = Text("never below its start", font_size=20, color=CK_C).move_to([-4.6, -0.3, 0])
        self.at("started")
        self.play(Create(start), FadeIn(f), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5. sparse
    def sparse(self):
        self.section(5)
        self.clear_stage()
        h = Text("why so slow?", font_size=30).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup()
        for i, rw in enumerate(([0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 0, 0])):
            b = VGroup(*[grade_badge(r, font_size=16).scale(0.7) for r in rw]).arrange(RIGHT, buff=0.12)
            t = Text("all the same → no signal" if i < 2 else "mixed → it learns", font_size=20, color=GREY_B if i < 2 else GOOD).next_to(b, RIGHT, buff=0.4)
            rows.add(VGroup(b, t))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([-3.0, 0.7, 0])
        self.at("zero")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.at("teaches")
        self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.4)
        zc = sum(s["zero_adv_groups"] for s in CK["steps"]) / len(CK["steps"])
        zr = sum(s["zero_adv_groups"] for s in RMR["steps"]) / len(RMR["steps"])
        c1 = VGroup(Text("checker", font_size=24, color=CK_C), Text(pct(zc), font_size=44, color=CK_C), Text("of groups taught nothing", font_size=18, color=GREY_B)).arrange(DOWN, buff=0.1).move_to([3.6, 1.0, 0])
        self.at("61")
        self.play(FadeIn(c1), run_time=0.4)
        c2 = VGroup(Text("reward model", font_size=24, color=RM_C), Text(pct(zr), font_size=44, color=RM_C), Text("always a signal, often the wrong one", font_size=18, color=GREY_B)).arrange(DOWN, buff=0.1).move_to([3.6, -1.6, 0])
        self.at("signal")
        self.play(FadeIn(c2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. the ceiling
    def ceiling(self):
        self.section(6)
        self.clear_stage()
        h = Text("the first step, at the end of training", font_size=26, color=GREY_A).to_edge(UP, buff=0.7)
        self.at("answers")
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup(Text("reward-model run:   54 × 26 = 1384", font=MONO, font_size=26, color=RM_C),
                      Text("checker run:        54 × 26 = 1364", font=MONO, font_size=26, color=CK_C),
                      Text("right:              54 × 26 = 1404", font=MONO, font_size=26, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.6, 0])
        self.at("54")
        self.play(FadeIn(rows), run_time=0.5)
        t = Text("RL mostly makes right answers it can already find more frequent", font_size=24, color=GREY_A).move_to([0, -1.6, 0])
        self.at("already")
        self.play(FadeIn(t), run_time=0.4)
        n = Text("can it teach anything new? → episode 12", font_size=24, color=REWARD_C).move_to([0, -2.4, 0])
        self.at("12")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        t = VGroup(VGroup(Text("checker", font_size=28, color=CK_C), Text("honest, but sparse", font_size=24, color=GREY_A)).arrange(DOWN, buff=0.15),
                   VGroup(Text("reward model", font_size=28, color=RM_C), Text("dense, but foolable", font_size=24, color=GREY_A)).arrange(DOWN, buff=0.15)).arrange(RIGHT, buff=2.5).move_to([0, 1.4, 0])
        self.at("honest")
        self.play(FadeIn(t[0]), run_time=0.4)
        self.at("foolable")
        self.play(FadeIn(t[1]), run_time=0.4)
        r = VGroup(Text("reasoning models are trained with checkers:", font_size=24, color=GREY_A),
                   Text("problems hard enough to fail sometimes, easy enough to pass sometimes,", font_size=22, color=GOOD),
                   Text("and many answers per question", font_size=22, color=GOOD)).arrange(DOWN, buff=0.15).move_to([0, -1.0, 0])
        self.at("reasoning")
        self.play(FadeIn(r[0]), run_time=0.3)
        self.play(FadeIn(r[1]), run_time=0.3)
        self.at("many")
        self.play(FadeIn(r[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        self.at("comparison")
        self.play(Create(hl), run_time=0.3)
        self.play(highlight(hl, code, 1), run_time=0.3)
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

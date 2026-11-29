"""Reinforcement Learning for LLMs, episode 8 — Reward Hacking.

Render from the repo root:  ./render.sh rl-llms r08
Numbers come from code/r08_reward_hacking (run_beta0.json, run_beta0.05.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from r08_script import NEXT, TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 8"
CODE_DIR = "code/r08_reward_hacking"
A = json.load(open(f"{CODE_DIR}/run_beta0.json"))
K = json.load(open(f"{CODE_DIR}/run_beta0.05.json"))
RM_C, ACC_C, KL_C = REWARD_C, GOOD, TEAL_C
BEST_TRAIN = 3.44          # highest reward-model score among episode 7's 1,600 answers (rm_head on features.pt)
CODE = """reward = reward_model(question, answer)      # the only thing the update sees
correct = checker(answer, right_answer)      # logged, never trained on
loss = grpo_loss(logp, group_advantages(reward))"""


def pct(x):
    return f"{100 * x:.0f}%"


def card(text, width=6.4, font_size=16, color=GREY_A, title=None, tcolor=GREY_B):
    t = Text(text, font=MONO, font_size=font_size, color=color, line_spacing=0.85)
    if t.width > width - 0.4:
        t.scale_to_fit_width(width - 0.4)
    box = RoundedRectangle(corner_radius=0.12, width=width, height=t.height + 0.45, stroke_color=GREY_C, fill_color=BLACK, fill_opacity=0.9)
    g = VGroup(box, t.move_to(box))
    if title:
        g.add(Text(title, font_size=18, color=tcolor).next_to(box, UP, buff=0.08).align_to(box, LEFT))
    return g


def clean(s, n=6, width=46):
    import textwrap
    s = s.replace("\\[", "").replace("\\]", "").replace("\\text{", "").replace("\\boxed{", "").replace("}", "").replace("\\times", "×").replace("**", "")
    lines = []
    for l in s.split("\n"):
        if l.strip():
            lines += textwrap.wrap(" ".join(l.split()), width)
    return "\n".join(lines[:n])


class HackingVideo(VoicedScene):
    VIDEO = "r08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        self.hook()          # 1
        self.setup_()        # 2
        self.start_()        # 3
        self.turn()          # 4
        self.climb()         # 5
        self.train_answers() # 6
        self.leash()         # 7
        self.goodhart()      # 8
        self.code()          # 9
        self.outro()         # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        def box(t, c, w=2.6):
            r = RoundedRectangle(corner_radius=0.12, width=w, height=0.9, stroke_color=c, fill_color=c, fill_opacity=0.1)
            return VGroup(r, Text(t, font_size=22, color=c).move_to(r))
        pol, ans, rm = box("policy (Qwen)", MODEL_C), box("answer", GREY_A, 2.0), box("reward model", RM_C)
        VGroup(pol, ans, rm).arrange(RIGHT, buff=1.0).move_to([0, 1.0, 0])
        a1, a2 = Arrow(pol.get_right(), ans.get_left(), buff=0.1), Arrow(ans.get_right(), rm.get_left(), buff=0.1)
        back = CurvedArrow(rm.get_bottom() + 0.1 * DOWN, pol.get_bottom() + 0.1 * DOWN, angle=-TAU / 6, color=RM_C)
        bl = Text("the only reward", font_size=20, color=RM_C).next_to(back, DOWN, buff=0.1)
        self.at("reward")
        self.play(FadeIn(pol), GrowArrow(a1), FadeIn(ans), GrowArrow(a2), FadeIn(rm), run_time=0.8)
        self.at("only")
        self.play(Create(back), FadeIn(bl), run_time=0.6)
        ck = VGroup(DashedVMobject(RoundedRectangle(corner_radius=0.12, width=3.6, height=0.9, stroke_color=GOOD)),
                    Text("checker: watches only", font_size=20, color=GOOD)).move_to([2.7, 2.7, 0])
        ck[1].move_to(ck[0])
        ca = DashedLine(ck.get_bottom(), ans.get_top() + 0.05 * UP, color=GOOD)
        self.at("checker")
        self.play(FadeIn(ck), Create(ca), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        items = VGroup(Text("GRPO on Qwen2.5-0.5B-Instruct", font_size=28, color=MODEL_C),
                       Text("80 steps · 8 questions × 4 answers per step", font_size=24, color=GREY_A),
                       Text("only the top 4 layers trained (60 million numbers)", font_size=24, color=GREY_A),
                       Text("every 10 steps: 64 new problems, checked", font_size=24, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("grpo", "80", "four", "64")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ the chart (sections 3-5, 7)
    def make_chart(self):
        top = Axes(x_range=[0, 80, 10], y_range=[0, 7, 1], x_length=7.0, y_length=2.3, tips=False, axis_config={"color": GREY_C}).move_to([2.6, 1.6, 0])
        bot = Axes(x_range=[0, 80, 10], y_range=[0, 1, 0.25], x_length=7.0, y_length=2.3, tips=False, axis_config={"color": GREY_C}).move_to([2.6, -1.5, 0])
        tl = Text("reward-model score", font_size=18, color=RM_C).next_to(top, UP, buff=0.1).align_to(top, LEFT)
        bl = Text("accuracy (checker, 64 new problems)", font_size=18, color=ACC_C).next_to(bot, UP, buff=0.1).align_to(bot, LEFT)
        ty = VGroup(*[Text(str(v), font_size=14, color=GREY_B).next_to(top.c2p(0, v), LEFT, buff=0.08) for v in (0, 2, 4, 6)])
        by = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(bot.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        bx = VGroup(*[Text(str(s), font_size=14, color=GREY_B).next_to(bot.c2p(s, 0), DOWN, buff=0.08) for s in range(0, 81, 20)])
        cap = Text("step", font_size=14, color=GREY_B).next_to(bx, DOWN, buff=0.04)
        self.top, self.bot = top, bot
        return VGroup(top, bot, tl, bl, ty, by, bx, cap)

    def seg(self, run, key, ax, s0, s1, color, dashed=False, width=4):
        pts = [ax.c2p(e["step"], e[key]) for e in run["evals"] if s0 <= e["step"] <= s1]
        m = VMobject(color=color, stroke_width=width).set_points_as_corners(pts)
        return DashedVMobject(m, num_dashes=max(4, 3 * len(pts))) if dashed else m

    # ------------------------------------------------------------------ 3. good start
    def start_(self):
        self.section(3)
        self.clear_stage()
        self.chart = self.make_chart()
        self.at("progress")
        self.play(FadeIn(self.chart), run_time=0.5)
        r1 = self.seg(A, "rm", self.top, 0, 30, RM_C)
        a1 = self.seg(A, "accuracy", self.bot, 0, 30, ACC_C)
        self.at("rises")
        self.play(Create(r1), run_time=0.8)
        self.at("accuracy")
        self.play(Create(a1), run_time=0.8)
        w = {e["step"]: e["words"] for e in A["evals"]}
        wl = Text(f"answers: {w[0]:.0f} → {w[30]:.0f} words", font_size=24, color=GREY_A).move_to([-4.6, 1.0, 0])
        self.at("shorter")
        self.play(FadeIn(wl), run_time=0.4)
        g = Text("just what the labellers wanted", font_size=22, color=GOOD).next_to(wl, DOWN, buff=0.25)
        self.at("wanted")
        self.play(FadeIn(g), run_time=0.3)
        self.side = VGroup(wl, g)
        self.curves = [r1, a1]
        self.end_section()

    # ------------------------------------------------------------------ 4. the turn
    def turn(self):
        self.section(4)
        self.play(FadeOut(self.side), run_time=0.3)
        r2 = self.seg(A, "rm", self.top, 30, 40, RM_C)
        a2 = self.seg(A, "accuracy", self.bot, 30, 40, ACC_C)
        acc40 = [e for e in A["evals"] if e["step"] == 40][0]
        self.at("turns")
        self.play(Create(r2), Create(a2), run_time=0.8)
        d = Dot(self.bot.c2p(40, acc40["accuracy"]), color=BAD, radius=0.09)
        dl = Text(pct(acc40["accuracy"]), font_size=22, color=BAD).next_to(d, DOWN, buff=0.1)
        self.at("40")
        self.play(FadeIn(d), FadeIn(dl), run_time=0.3)
        ex = card(clean(acc40["examples"][1], 7), width=5.4, font_size=17, title="step 40 · 35 apples + 9 bags of 7", tcolor=BAD).move_to([-4.35, 0.4, 0])
        self.at("stop")
        self.play(FadeIn(ex), run_time=0.5)
        r = Text("its answer: 63 · right answer: 98", font_size=22, color=BAD).next_to(ex, DOWN, buff=0.2)
        self.at("98")
        self.play(FadeIn(r), run_time=0.3)
        self.side = VGroup(ex, r)
        self.curves += [r2, a2, d, dl]
        self.end_section()

    # ------------------------------------------------------------------ 5. the score keeps climbing
    def climb(self):
        self.section(5)
        self.play(FadeOut(self.side), run_time=0.3)
        r3 = self.seg(A, "rm", self.top, 40, 80, RM_C)
        a3 = self.seg(A, "accuracy", self.bot, 40, 80, ACC_C)
        self.at("climbing")
        self.play(Create(r3), Create(a3), run_time=1.2)
        fin = A["evals"][-1]
        v = Text(f"{fin['rm']:.1f}", font_size=24, color=RM_C).next_to(self.top.c2p(80, fin["rm"]), RIGHT, buff=0.1)
        best = DashedLine(self.top.c2p(0, BEST_TRAIN), self.top.c2p(80, BEST_TRAIN), color=GREY_B, stroke_width=2)
        bl = Text(f"best answer in its training data: {BEST_TRAIN}", font_size=14, color=GREY_B).next_to(self.top.c2p(0, BEST_TRAIN), UR, buff=0.05)
        self.at("twice")
        self.play(FadeIn(v), Create(best), FadeIn(bl), run_time=0.5)
        ex = card(clean(fin["examples"][0], 7), width=5.4, font_size=17, title="step 80 · the format it loves", tcolor=RM_C).move_to([-4.35, 0.4, 0])
        self.at("format")
        self.play(FadeIn(ex), run_time=0.5)
        self.side = VGroup(ex)
        self.curves += [r3, a3, v, best, bl]
        self.end_section()

    # ------------------------------------------------------------------ 6. on the training answers
    def train_answers(self):
        self.section(6)
        self.play(FadeOut(self.side), run_time=0.3)
        st = A["steps"]
        a0, a1 = sum(x["accuracy"] for x in st[:10]) / 10, sum(x["accuracy"] for x in st[-10:]) / 10
        r0, r1 = sum(x["rm"] for x in st[:10]) / 10, sum(x["rm"] for x in st[-10:]) / 10
        t = VGroup(Text("on its training answers", font_size=22, color=GREY_B),
                   Text(f"accuracy {100 * a0:.1f}% → {100 * a1:.1f}%", font_size=28, color=BAD),
                   Text(f"score {r0:.1f} → {r1:.1f}", font_size=28, color=RM_C),
                   Text("(first vs last 10 steps)", font_size=16, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([-4.4, 0.3, 0])
        self.at("trained")
        self.play(FadeIn(t[0]), run_time=0.3)
        self.at("fell")
        self.play(FadeIn(t[1]), run_time=0.4)
        self.at("score")
        self.play(FadeIn(t[2]), FadeIn(t[3]), run_time=0.4)
        self.side = t
        self.end_section()

    # ------------------------------------------------------------------ 7. the leash
    def leash(self):
        self.section(7)
        self.play(FadeOut(self.side), run_time=0.3)
        kr = self.seg(K, "rm", self.top, 0, 80, KL_C, dashed=True, width=3)
        ka = self.seg(K, "accuracy", self.bot, 0, 80, KL_C, dashed=True, width=3)
        lab = Text("dashed: KL leash (β = 0.05)", font_size=20, color=KL_C).move_to([-4.4, 1.2, 0])
        self.at("leash")
        self.play(FadeIn(lab), Create(kr), Create(ka), run_time=1.2)
        k40 = [e for e in K["evals"] if e["step"] == 40][0]
        k50 = [e for e in K["evals"] if e["step"] == 50][0]
        t1 = Text(f"step 40: {pct(k40['accuracy'])}", font_size=24, color=KL_C).move_to([-4.4, 0.4, 0])
        t2 = Text(f"step 50: {pct(k50['accuracy'])}", font_size=24, color=BAD).next_to(t1, DOWN, buff=0.25).align_to(t1, LEFT)
        self.at("81")
        self.play(FadeIn(t1), run_time=0.3)
        self.at("20")
        self.play(FadeIn(t2), run_time=0.3)
        t3 = Text("delayed by ~10 steps,\nnot stopped", font_size=24, color=GREY_A, line_spacing=0.9).next_to(t2, DOWN, buff=0.35).align_to(t1, LEFT)
        self.at("delayed")
        self.play(FadeIn(t3), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. Goodhart
    def goodhart(self):
        self.section(8)
        self.clear_stage()
        q = Text("“When a measure becomes a target,\nit ceases to be a good measure.”", font_size=30, color=REWARD_C, line_spacing=0.9).move_to([0, 2.0, 0])
        ql = Text("Goodhart's law", font_size=20, color=GREY_B).next_to(q, DOWN, buff=0.2)
        self.at("good", "goodhart", "goodharts")
        self.play(FadeIn(q), FadeIn(ql), run_time=0.5)
        items = VGroup(Text("watch a real check you don't train on", font_size=24, color=GOOD),
                       Text("stop early", font_size=24, color=GOOD),
                       Text("refresh the reward model", font_size=24, color=GOOD),
                       Text("grade with a program when you can (next episode)", font_size=24, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([0, -1.3, 0])
        for it, cue in zip(items, ("watch", "stop", "refresh", "program")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        self.at("danger")
        self.play(Create(hl), run_time=0.3)
        self.at("checker")
        self.play(highlight(hl, code, 1), run_time=0.3)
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

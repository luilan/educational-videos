"""Reinforcement Learning for LLMs, episode 12 — Does RL Teach New Skills?

Render from the repo root:  ./render.sh rl-llms r12
Numbers come from code/r12_does_rl_teach_new_skills (tiny_passk.json, passk.json).
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from r12_script import NEXT, TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 12"
CODE_DIR = "code/r12_does_rl_teach_new_skills"
T = json.load(open(f"{CODE_DIR}/tiny_passk.json"))
Q = json.load(open(f"{CODE_DIR}/passk.json"))
TB, TR = T["models"]["base (episode 1)"], T["models"]["after REINFORCE (episode 2)"]
QO, QOUT, QP = (Q["models"][k] for k in ("original", "outcome (episode 10)", "process (episode 10)"))
BASE_C, RL_C, OUT_C = GREY_B, TEAL_C, REWARD_C
CODE = """def pass_at_k(n, c, k):        # n samples, c of them right
    if n - c < k:
        return 1.0                 # k tries must include a right one
    return 1 - comb(n - c, k) / comb(n, k)   # 1 - P(all k tries wrong)"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def pk(m, k):
    return m["pass_at_k"][str(k)]


def paper(title, meta, lines, width=6.2):
    t = Text(title, font_size=24)
    if t.width > width - 0.5:
        t.scale_to_fit_width(width - 0.5)
    m = Text(meta, font_size=16, color=GREY_B)
    body = VGroup(*[Text(l, font_size=18, color=GREY_A) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    inner = VGroup(t, m, body).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
    box = RoundedRectangle(width=width, height=inner.height + 0.5, corner_radius=0.15, color=GREY_C, stroke_width=2)
    inner.move_to(box).align_to(box, LEFT).shift(0.25 * RIGHT)
    return VGroup(box, inner)


class DoesRLTeachVideo(VoicedScene):
    VIDEO = "r12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.passk()       # 2
        self.test()        # 3
        self.tiny()        # 4
        self.narrower()    # 5
        self.qwen()        # 6
        self.debate()      # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def kchart(self, pos, kmax_log, x_length, y_length, title):
        ax = Axes(x_range=[0, kmax_log, 1], y_range=[0, 1, 0.25], x_length=x_length, y_length=y_length, tips=False,
                  axis_config={"color": GREY_C}).move_to(pos)
        t = Text(title, font_size=20, color=GREY_A).next_to(ax, UP, buff=0.15)
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1.0)])
        xl = VGroup(*[Text(str(2 ** i), font_size=14, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.08) for i in range(kmax_log + 1)])
        xt = Text("k (tries)", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.4)
        return ax, VGroup(ax, t, yl, xl, xt)

    def curve(self, ax, m, kmax_log, color, width=4):
        pts = [ax.c2p(i, pk(m, 2 ** i)) for i in range(kmax_log + 1)]
        line = VMobject(color=color, stroke_width=width).set_points_as_corners(pts)
        dots = VGroup(*[Dot(p, radius=0.05, color=color) for p in pts])
        return VGroup(line, dots)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("every episode so far: RL raised accuracy on the first try", font_size=26, color=GREY_B).move_to([0, 2.4, 0])
        self.at("raised")
        self.play(FadeIn(a), run_time=0.4)
        def box(t, sub, c):
            r = RoundedRectangle(corner_radius=0.15, width=8.0, height=1.5, stroke_color=c, fill_color=c, fill_opacity=0.08)
            return VGroup(r, VGroup(Text(t, font_size=28, color=c), Text(sub, font_size=18, color=GREY_B)).arrange(DOWN, buff=0.15).move_to(r))
        n = box("a new skill?", "problems it could not solve before", GOOD).move_to([0, 0.6, 0])
        o = box("old answers, picked more often?", "the same problems, solved more reliably", REWARD_C).move_to([0, -1.3, 0])
        self.at("new")
        self.play(FadeIn(n), run_time=0.4)
        self.at("pick")
        self.play(FadeIn(o), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. pass@k
    def passk(self):
        self.section(2)
        self.clear_stage()
        h = Text("pass@k", font=MONO, font_size=48, color=MODEL_C).move_to([0, 2.5, 0])
        self.at("pass")
        self.play(FadeIn(h), run_time=0.4)
        marks = [False, False, True, False, False, False, False, False]
        boxes = VGroup()
        for ok in marks:
            c = GOOD if ok else BAD
            r = RoundedRectangle(corner_radius=0.08, width=0.8, height=0.8, stroke_color=c, fill_color=c, fill_opacity=0.2)
            boxes.add(VGroup(r, Text("✓" if ok else "✗", font_size=26, color=c).move_to(r)))
        boxes.arrange(RIGHT, buff=0.15).move_to([0, 1.0, 0])
        lab = Text("k = 8 tries at one problem", font_size=20, color=GREY_B).next_to(boxes, DOWN, buff=0.2)
        self.at("tries")
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.1), FadeIn(lab), run_time=0.8)
        ok = Text("passes: one try is right", font_size=24, color=GOOD).next_to(lab, DOWN, buff=0.3)
        self.at("passes")
        self.play(FadeIn(ok), run_time=0.3)
        p1 = Text("pass@1 = ordinary accuracy", font_size=26).move_to([0, -1.6, 0])
        pl = Text("pass@large k = what the model can solve at all", font_size=26, color=REWARD_C).move_to([0, -2.3, 0])
        self.at("ordinary")
        self.play(FadeIn(p1), run_time=0.3)
        self.at("large")
        self.play(FadeIn(pl), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. the test
    def test(self):
        self.section(3)
        self.clear_stage()
        def sketch(pos, title, rl_pts, col):
            ax = Axes(x_range=[0, 4, 1], y_range=[0, 1, 0.5], x_length=4.6, y_length=2.6, tips=False, axis_config={"color": GREY_C}).move_to(pos)
            t = Text(title, font_size=24, color=col).next_to(ax, UP, buff=0.2)
            base = [0.15, 0.35, 0.55, 0.7, 0.8]
            bl = VMobject(color=BASE_C, stroke_width=4).set_points_smoothly([ax.c2p(i, v) for i, v in enumerate(base)])
            rl = VMobject(color=RL_C, stroke_width=4).set_points_smoothly([ax.c2p(i, v) for i, v in enumerate(rl_pts)])
            xl = VGroup(Text("k = 1", font_size=16, color=GREY_B).next_to(ax.c2p(0, 0), DOWN, buff=0.1),
                        Text("large k", font_size=16, color=GREY_B).next_to(ax.c2p(4, 0), DOWN, buff=0.1))
            return VGroup(ax, t, xl, bl), rl
        s, srl = sketch([-3.3, 0.2, 0], "only sharpens", [0.4, 0.5, 0.57, 0.6, 0.62], REWARD_C)
        te, trl = sketch([3.3, 0.2, 0], "teaches", [0.4, 0.62, 0.78, 0.88, 0.94], GOOD)
        leg = VGroup(Text("before RL", font_size=20, color=BASE_C), Text("after RL", font_size=20, color=RL_C)).arrange(RIGHT, buff=0.8).to_edge(UP, buff=0.5)
        self.at("sharpens")
        self.play(FadeIn(s), FadeIn(leg), run_time=0.4)
        self.play(Create(srl), run_time=0.8)
        f = Text("falls below the base at large k", font_size=20, color=REWARD_C).next_to(s, DOWN, buff=0.3)
        self.at("falls")
        self.play(FadeIn(f), run_time=0.3)
        self.at("teaches")
        self.play(FadeIn(te), Create(trl), run_time=0.8)
        g = Text("new problems become solvable", font_size=20, color=GOOD).next_to(te, DOWN, buff=0.3)
        self.at("solvable")
        self.play(FadeIn(g), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. tiny model
    def tiny(self):
        self.section(4)
        self.clear_stage()
        ax, frame = self.kchart([1.4, -0.1, 0], 8, 8.0, 4.4, "tiny addition model: 1,000 new questions, 256 tries each")
        self.at("tiny")
        self.play(FadeIn(frame), run_time=0.4)
        b = self.curve(ax, TB, 8, BASE_C)
        r = self.curve(ax, TR, 8, RL_C)
        bl = VGroup(Text("before RL", font_size=20, color=BASE_C), Text(f"pass@1 {pct(pk(TB, 1))}", font_size=20, color=BASE_C),
                    Text(f"pass@256 {pct(pk(TB, 256))}", font_size=20, color=BASE_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-5.2, 0.6, 0])
        rl = Text(f"after RL\npass@1 {pct(pk(TR, 1))}\npass@256 {pct(pk(TR, 256))}", font_size=20, color=RL_C, line_spacing=0.8).move_to([-5.2, -1.2, 0])
        self.at("14")
        self.play(Create(b), FadeIn(bl[:2]), run_time=0.8)
        self.at("43")
        self.play(FadeIn(bl[2]), run_time=0.3)
        self.at("71")
        self.play(Create(r), FadeIn(rl), run_time=0.8)
        n = Text(f"{T['new']} questions no try had solved are solvable now", font_size=22, color=GOOD).move_to([1.4, -3.3, 0])
        self.at("452")
        self.play(FadeIn(n), run_time=0.3)
        l = Text(f"{T['lost']} went the other way", font_size=20, color=BAD).next_to(n, DOWN, buff=0.15)
        self.at("32")
        self.play(FadeIn(l), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. narrower
    def narrower(self):
        self.section(5)
        self.clear_stage()
        h = Text("different answers per question (out of 256 tries)", font_size=24, color=GREY_A).to_edge(UP, buff=0.7)
        self.at("narrower")
        self.play(FadeIn(h), run_time=0.4)
        base_y, unit = -2.2, 0.45
        bars = VGroup()
        for i, (m, c, lab, cue) in enumerate(((TB, BASE_C, "before RL", "six"), (TR, RL_C, "after RL", "three"))):
            v = m["distinct_answers_mean"]
            x = -2.0 + 4.0 * i
            bar = Rectangle(width=1.8, height=v * unit, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g = VGroup(bar, Text(f"{v:.1f}", font_size=28, color=c).next_to(bar, UP, buff=0.1),
                       Text(lab, font_size=22, color=c).next_to(bar, DOWN, buff=0.2))
            self.at(cue)
            self.play(GrowFromEdge(bar, DOWN), FadeIn(g[1:]), run_time=0.5)
            bars.add(g)
        t = Text("more focused and more capable", font_size=26, color=GOOD).move_to([0, 2.0, 0])
        self.at("focused")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. qwen
    def qwen(self):
        self.section(6)
        self.clear_stage()
        ax, frame = self.kchart([1.6, -0.1, 0], 5, 7.6, 4.4, "Qwen2.5-0.5B: 32 hard problems, 32 tries each")
        self.at("hard", "problems")
        self.play(FadeIn(frame), run_time=0.4)
        o = self.curve(ax, QO, 5, BASE_C)
        p = self.curve(ax, QP, 5, RL_C)
        u = self.curve(ax, QOUT, 5, OUT_C, width=3)
        self.play(Create(o), run_time=0.6)
        legs = VGroup(Text("original", font_size=20, color=BASE_C), Text("process reward (ep. 10)", font_size=20, color=RL_C),
                      Text("outcome reward (ep. 10)", font_size=20, color=OUT_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([-4.9, 2.2, 0])
        self.add(legs[0])
        self.at("process")
        self.play(Create(p), FadeIn(legs[1]), run_time=0.8)
        v1 = Text(f"pass@1: {pct(pk(QO, 1), 1)} → {pct(pk(QP, 1), 1)}", font_size=22, color=GOOD).move_to([-4.6, 0.6, 0])
        self.at("rises")
        self.play(FadeIn(v1), run_time=0.3)
        v32 = Text(f"pass@32: {pct(pk(QO, 32))} → {pct(pk(QP, 32))}", font_size=22, color=BAD).move_to([-4.6, 0.0, 0])
        self.at("falls")
        self.play(FadeIn(v32), run_time=0.3)
        cx = ax.c2p(1.5, 0.28)
        ring = Circle(radius=0.35, color=REWARD_C).move_to(cx)
        self.at("cross")
        self.play(Create(ring), run_time=0.4)
        nl = Text(f"new problems: {QP['new_problems']}\nlost: {QP['lost_problems']}", font_size=22, color=GREY_A, line_spacing=0.8).move_to([-4.6, -1.0, 0])
        self.at("solves")
        self.play(FadeIn(nl), run_time=0.3)
        self.at("outcome")
        self.play(Create(u), FadeIn(legs[2]), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 7. debate
    def debate(self):
        self.section(7)
        self.clear_stage()
        y = paper("Does RL Really Incentivize Reasoning Capacity…?", "Yue et al. · arXiv 2504.13837 · April 2025",
                  ["RL with verifiable rewards raises pass@1", "at large k the base model scores higher",
                   "RL narrows what the model can solve"]).move_to([-3.3, 0.3, 0])
        p = paper("ProRL: Prolonged RL Expands Reasoning Boundaries", "Liu et al., NVIDIA · arXiv 2505.24864 · May 2025",
                  ["long RL, KL penalty, reference resets", "beats the base at every k, even on problems",
                   "the base never solves", "gains most where the base is weak"]).move_to([3.3, 0.3, 0])
        self.at("colleagues", "april")
        self.play(FadeIn(y, shift=0.2 * UP), run_time=0.5)
        self.at("nvidia")
        self.play(FadeIn(p, shift=0.2 * UP), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        def col(x, title, lines, c):
            g = VGroup(Text(title, font_size=28, color=c), *[Text(l, font_size=22, color=GREY_A) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
            return g.move_to([x, 1.0, 0])
        t = col(-3.3, "tiny model", ["weak to start (14%)", "RL taught it new answers"], GOOD)
        q = col(3.3, "Qwen", ["already had more than it showed", "a short run reweighted them", "and lost some"], REWARD_C)
        self.at("tiny")
        self.play(FadeIn(t), run_time=0.4)
        self.at("quinn", "already")
        self.play(FadeIn(q), run_time=0.4)
        c = Text("before you call it a new skill, check pass@large k", font_size=28, color=MODEL_C).move_to([0, -1.8, 0])
        self.at("check")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("samples")
        self.play(Create(hl), run_time=0.2)
        self.at("minus")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

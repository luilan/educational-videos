"""Reinforcement Learning for LLMs, episode 14 — Self-Play (series finale).

Render from the repo root:  ./render.sh rl-llms r14
Numbers come from code/r14_self_play (run_<rule>_n3_150.json).
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from r14_script import TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 14"
D = "code/r14_self_play"
RUN = {r: json.load(open(f"{D}/run_{r}_n3_150.json")) for r in ("uniform", "adversarial", "absolute_zero", "learnability")}
BASE = RUN["uniform"]["tests"][0]["accuracy"]
PROP_C = ORANGE
CODE = """def proposer_reward(solve_rate):
    if solve_rate == 0:
        return 0.0             # never solved: impossible tasks earn nothing
    return 1 - solve_rate      # harder, but solvable, is better"""


def pct(x):
    return f"{100 * x:.0f}%"


def paper(title, meta, lines, width=12.4):
    t = Text(title, font_size=26)
    if t.width > width - 0.6:
        t.scale_to_fit_width(width - 0.6)
    m = Text(meta, font_size=17, color=GREY_B)
    body = VGroup(*[Text(l, font_size=19, color=GREY_A) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
    inner = VGroup(t, m, body).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
    box = RoundedRectangle(width=width, height=inner.height + 0.5, corner_radius=0.15, color=GREY_C, stroke_width=2)
    inner.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT)
    return VGroup(box, inner)


def grid(acc, dist=None, cell=0.78, title=None):
    """4×4 difficulty grid (digits of a down, digits of b across), green = solver accuracy, orange dots = proposer."""
    g = VGroup()
    for i in range(4):
        for j in range(4):
            a = acc[f"{i + 1}x{j + 1}"]
            sq = Square(cell, stroke_width=1.5, stroke_color=GREY_C, fill_color=GOOD, fill_opacity=0.08 + 0.8 * a)
            sq.move_to([j * cell, -i * cell, 0])
            lab = Text(pct(a), font_size=15, color=WHITE if a > 0.4 else GREY_B).move_to(sq).shift(0.18 * DOWN)
            g.add(VGroup(sq, lab))
            if dist is not None:
                p = dist[i * 4 + j]
                if p > 0.01:
                    g.add(Dot(sq.get_center() + 0.16 * UP, radius=0.04 + 0.17 * math.sqrt(p), color=PROP_C, fill_opacity=0.9))
    cols = VGroup(*[Text(str(j + 1), font_size=16, color=GREY_B).move_to([j * cell, 0.62, 0]) for j in range(4)])
    rows = VGroup(*[Text(str(i + 1), font_size=16, color=GREY_B).move_to([-0.62, -i * cell, 0]) for i in range(4)])
    out = VGroup(g, cols, rows)
    if title:
        out.add(Text(title, font_size=20, color=GREY_A).next_to(VGroup(g, cols), UP, buff=0.15))
    return out


class SelfPlayVideo(VoicedScene):
    VIDEO = "r14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_task()  # 2
        self.adversarial() # 3
        self.azr()         # 4
        self.stall()       # 5
        self.lesson()      # 6
        self.recap()       # 7
        self.code()        # 8
        self.thanks()      # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def end_state(self, rule):
        t = RUN[rule]["tests"][-1]
        return t["accuracy"], t["proposer"]

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("AlphaZero: learned Go by playing against itself", font_size=28, color=GREY_A).move_to([0, 2.2, 0])
        self.at("alphazero")
        self.play(FadeIn(a), run_time=0.4)
        card = paper("Absolute Zero: Reinforced Self-play Reasoning with Zero Data", "Zhao et al. · arXiv 2505.03335 · May 2025",
                     ["one model proposes coding tasks and solves them, checked by running code", "no human-written training data"]).move_to([0, -0.2, 0])
        self.at("absolute")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_task(self):
        self.section(2)
        self.clear_stage()
        g = grid(BASE, title="solver accuracy by digits (a down, b across)").move_to([-3.2, 0.0, 0])
        self.at("digits")
        self.play(FadeIn(g), run_time=0.6)
        info = VGroup(Text("a tiny solver, pre-trained on sums", font_size=22), Text("with up to 2 digits (+150 with 3)", font_size=22),
                      Text(f"2+2 digits: {pct(BASE['2x2'])}", font_size=24, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([2.9, 1.6, 0])
        self.at("solver")
        self.play(FadeIn(info[:2]), run_time=0.4)
        self.at("64")
        self.play(FadeIn(info[2]), run_time=0.3)
        loop = VGroup(Text("each round:", font_size=22, color=GREY_A),
                      Text("proposer picks 64 problems", font_size=20, color=PROP_C),
                      Text("solver tries each 8 times, learns from the checker", font_size=20, color=MODEL_C),
                      Text("proposer learns from its own reward", font_size=20, color=PROP_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        loop.scale_to_fit_width(min(loop.width, 6.2)).move_to([3.4, -1.2, 0])
        self.at("round")
        self.play(FadeIn(loop[:3]), run_time=0.5)
        self.at("proposer", "reward")
        self.play(FadeIn(loop[3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. adversarial
    def adversarial(self):
        self.section(3)
        self.clear_stage()
        h = Text("proposer reward = 1 − success rate  (the solver's failures)", font_size=26, color=PROP_C).to_edge(UP, buff=0.5)
        self.at("failures")
        self.play(FadeIn(h), run_time=0.4)
        acc, dist = self.end_state("adversarial")
        g0 = grid(BASE, title="before").move_to([-3.4, -0.4, 0])
        g1 = grid(acc, dist, title="after 2,000 rounds (dots: proposer)").move_to([3.0, -0.4, 0])
        self.play(FadeIn(g0), run_time=0.4)
        self.at("99")
        self.play(FadeIn(g1), run_time=0.6)
        n = Text(f"{pct(max(dist))} of problems: 4-digit + 1-digit, never solved", font_size=20, color=PROP_C).move_to([0, -3.1, 0])
        self.play(FadeIn(n), run_time=0.3)
        s = Text(f"no signal → 2+2 digits {pct(BASE['2x2'])} → {pct(acc['2x2'])}", font_size=24, color=BAD).move_to([0, 2.2, 0])
        self.at("signal")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. absolute zero rule
    def azr(self):
        self.section(4)
        self.clear_stage()
        h = Text("Absolute Zero: reward = 1 − success rate, but 0 if never solved", font_size=26, color=PROP_C).to_edge(UP, buff=0.5)
        self.at("absolute")
        self.play(FadeIn(h), run_time=0.4)
        acc, dist = self.end_state("absolute_zero")
        g1 = grid(acc, dist, title="after 2,000 rounds (dots: proposer)").move_to([-2.6, -0.4, 0])
        self.at("frontier")
        self.play(FadeIn(g1), run_time=0.6)
        v = VGroup(Text(f"2+2 digits: {pct(BASE['2x2'])} → {pct(acc['2x2'])}", font_size=28, color=GOOD),
                   Text(f"random problems: {pct(RUN['uniform']['tests'][-1]['accuracy']['2x2'])}", font_size=24, color=GREY_B),
                   Text(f"learnability r̄(1 − r̄): {pct(RUN['learnability']['tests'][-1]['accuracy']['2x2'])}", font_size=22, color=GREY_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.6, 0.0, 0])
        self.at("98")
        self.play(FadeIn(v[0]), run_time=0.3)
        self.at("random")
        self.play(FadeIn(v[1:]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. stall
    def stall(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 2000, 500], y_range=[0, 1, 0.25], x_length=7.0, y_length=3.8, tips=False, axis_config={"color": GREY_C}).move_to([2.3, -0.3, 0])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        xl = VGroup(*[Text(str(s), font_size=14, color=GREY_B).next_to(ax.c2p(s, 0), DOWN, buff=0.08) for s in (0, 1000, 2000)])
        t = Text("Absolute Zero rule: accuracy over training", font_size=22, color=GREY_A).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(VGroup(ax, yl, xl, t)), run_time=0.4)
        tests = RUN["absolute_zero"]["tests"]
        three = [k for k in BASE if "3" in k and "4" not in k]
        l2 = VMobject(color=GOOD, stroke_width=4).set_points_as_corners([ax.c2p(x["round"], x["accuracy"]["2x2"]) for x in tests])
        l3 = VMobject(color=BAD, stroke_width=4).set_points_as_corners([ax.c2p(x["round"], sum(x["accuracy"][k] for k in three) / len(three)) for x in tests])
        lab = VGroup(Text("2+2 digits", font_size=20, color=GOOD), Text("3-digit levels (mean)", font_size=20, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([0, 1.2, 0]).to_edge(LEFT, buff=0.35)
        self.at("climbs")
        self.play(Create(l2), FadeIn(lab[0]), run_time=0.8)
        self.at("three", "digits")
        self.play(Create(l3), FadeIn(lab[1]), run_time=0.8)
        late = RUN["absolute_zero"]["rounds"][1000:]
        z = sum(x["solve_rate"] for x in late) / len(late)
        m = Text(f"after round 1,000:\n{pct(z)} of proposed problems solved\n→ almost no signal\nfor either side", font_size=19, color=REWARD_C, line_spacing=0.85).move_to([0, -0.8, 0]).to_edge(LEFT, buff=0.35)
        self.at("mastered")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. lesson
    def lesson(self):
        self.section(6)
        self.clear_stage()
        items = VGroup(Text("self-play needs", font_size=30),
                       Text("a reward that ignores impossible problems", font_size=28, color=PROP_C),
                       Text("a ladder whose rungs are close enough", font_size=28, color=GOOD),
                       Text("AlphaZero's ladder: an opponent exactly as strong as itself", font_size=24, color=GREY_A)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        self.play(FadeIn(items[0]), run_time=0.3)
        for it, cue in zip(items[1:], ("ignores", "ladder", "alpha")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. recap
    def recap(self):
        self.section(7)
        self.clear_stage()
        parts = [("Part 1", "learning from a score", "REINFORCE · baselines · KL · PPO · GRPO", BLUE_C),
                 ("Part 2", "what to reward", "preferences · hacking · checkers · steps", REWARD_C),
                 ("Part 3", "reasoning and beyond", "thinking longer · new skills · agents · self-play", GOOD)]
        cards = VGroup()
        for a, b, c, col in parts:
            box = RoundedRectangle(width=4.0, height=2.0, corner_radius=0.15, color=col, fill_color=col, fill_opacity=0.08)
            t = VGroup(Text(a, font_size=18, color=col), Text(b, font_size=24), Text(c, font_size=14, color=GREY_B)).arrange(DOWN, buff=0.18)
            for line in t[1:]:
                line.scale_to_fit_width(min(line.width, 3.6))
            cards.add(VGroup(box, t.move_to(box)))
        cards.arrange(RIGHT, buff=0.3).move_to([0, 0.3, 0])
        for c, cue in zip(cards, ("score", "reward", "reaches")):
            self.at(cue)
            self.play(FadeIn(c, shift=0.2 * UP), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("zero")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("otherwise")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. thanks
    def thanks(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        t = Text("Thanks for watching", font_size=40).move_to([0, 0.3, 0])
        self.at("thanks")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=2.0)

"""Reinforcement Learning for LLMs, episode 13 — RL for Agents.

Render from the repo root:  ./render.sh rl-llms r13
Numbers come from code/r13_rl_for_agents (base_eval*.json, run_tools.json, run_no_tools.json, run_tools_demos300.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from r13_script import NEXT, TAGLINE, TITLE
from rl_common import BAD, GOOD, MODEL_C, REWARD_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "REINFORCEMENT LEARNING FOR LLMs  ·  EPISODE 13"
D = "code/r13_rl_for_agents"
T60, NT, T300 = (json.load(open(f"{D}/{f}.json")) for f in ("run_tools", "run_no_tools", "run_tools_demos300"))
B300 = json.load(open(f"{D}/base_eval_demos300.json"))
OBS_C, T60_C, T300_C, NT_C = GREY_B, ORANGE, TEAL_C, GREY_B
CODE = """lp = log_softmax(model(idx), -1).gather(-1, next_chars)   # every character
logp = (lp * written_by_model).sum(-1)       # tool results masked out
loss = -(advantage * logp).mean()            # one advantage per episode"""


def pct(x):
    return f"{100 * x:.0f}%"


def trace(s, obs_spans=(), bad=(), size=26):
    """A trace as character cells: model-written in blue, observations grey, chosen indices red."""
    cells = VGroup()
    for i, ch in enumerate(s):
        obs = any(a <= i < b for a, b in obs_spans)
        col = BAD if i in bad else (OBS_C if obs else MODEL_C)
        r = Square(0.36, stroke_width=1, stroke_color=col, fill_color=col, fill_opacity=0.08 if obs else 0.2)
        cells.add(VGroup(r, Text(ch, font=MONO, font_size=size, color=col).move_to(r)))
    return cells.arrange(RIGHT, buff=0.02)


def spans(s):
    """Observation spans: after each '?' up to and including the next ';'."""
    out, i = [], 0
    while True:
        q = s.find("?", i)
        if q < 0:
            return out
        e = s.find(";", q)
        out.append((q + 1, e + 1))
        i = e + 1


class AgentRLVideo(VoicedScene):
    VIDEO = "r13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.env()         # 2
        self.base()        # 3
        self.explore()     # 4
        self.takeoff()     # 5
        self.credit()      # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def chain(self, items, y):
        g = VGroup()
        for t, c in items:
            r = RoundedRectangle(corner_radius=0.1, width=max(1.4, 0.18 * len(t) + 0.5), height=0.7, color=c)
            g.add(VGroup(r, Text(t, font_size=20, color=c).move_to(r)))
        g.arrange(RIGHT, buff=0.35)
        if g.width > 12.6:
            g.scale_to_fit_width(12.6)
        g.move_to([0, y, 0])
        arrows = VGroup(*[Arrow(a.get_right(), b.get_left(), buff=0.06, stroke_width=3, max_tip_length_to_length_ratio=0.3, color=GREY_C) for a, b in zip(g, g[1:])])
        return VGroup(g, arrows)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        one = self.chain([("question", GREY_A), ("answer", MODEL_C), ("reward", REWARD_C)], 1.5)
        self.at("one")
        self.play(FadeIn(one), run_time=0.5)
        many = self.chain([("question", GREY_A), ("tool call", MODEL_C), ("result", OBS_C), ("tool call", MODEL_C), ("result", OBS_C),
                           ("answer", MODEL_C), ("reward", REWARD_C)], -0.6)
        lab = Text("an agent: several turns, one reward at the very end", font_size=24, color=GREY_A).move_to([0, -1.9, 0])
        self.at("agent")
        self.play(FadeIn(many), run_time=0.8)
        self.at("end")
        self.play(FadeIn(lab), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. environment
    def env(self):
        self.section(2)
        self.clear_stage()
        s = "47+38+12=47+38?85;85+12?97;97."
        sp = spans(s)
        tr = trace(s, sp).move_to([0, 1.2, 0])
        q, c1, o1 = tr[:9], tr[9:15], tr[15:18]
        rest = tr[18:]
        self.play(FadeIn(q), run_time=0.3)
        self.at("47")
        self.play(FadeIn(c1), run_time=0.5)
        self.at("85")
        self.play(FadeIn(o1), run_time=0.3)
        self.at("goes", "then")
        self.play(FadeIn(rest), run_time=0.6)
        leg = VGroup(Text("blue: written by the model", font_size=20, color=MODEL_C), Text("grey: the tool's output (an observation)", font_size=20, color=OBS_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-2.4, -0.4, 0])
        self.play(FadeIn(leg), run_time=0.3)
        rw = Text("reward = 1 only if the final answer is right", font_size=24, color=REWARD_C).move_to([0, -1.6, 0])
        self.at("reward")
        self.play(FadeIn(rw), run_time=0.3)
        lm = Text("observations are left out of the loss", font_size=22, color=OBS_C).move_to([0, -2.4, 0])
        self.at("loss")
        self.play(FadeIn(lm), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. base
    def base(self):
        self.section(3)
        self.clear_stage()
        a = VGroup(Text("base model pre-trained on:", font_size=26, color=GREY_A),
                   Text("3,000 direct answers   47+38+12=97.", font=MONO, font_size=22),
                   Text("+ a few tool demonstrations (60, or 300)", font=MONO, font_size=22, color=MODEL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([0, 1.0, 0])
        self.at("base")
        self.play(FadeIn(a[:2]), run_time=0.4)
        self.at("tool", "demonstrations")
        self.play(FadeIn(a[2]), run_time=0.3)
        d = Text(f"answering directly: {pct(NT['evals'][0]['accuracy'])} right", font_size=30, color=BAD).move_to([0, -1.4, 0])
        self.at("13")
        self.play(FadeIn(d), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ charts
    def chart(self, pos, title, y_max=1.0, x_length=7.6, y_length=3.8, percent=True):
        ax = Axes(x_range=[0, 600, 100], y_range=[0, y_max, y_max / 4], x_length=x_length, y_length=y_length, tips=False, axis_config={"color": GREY_C}).move_to(pos)
        t = Text(title, font_size=22, color=GREY_A).next_to(ax, UP, buff=0.15)
        yl = VGroup(*[Text(f"{v * 100:g}%" if percent else f"{v:g}", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, y_max / 2, y_max)])
        xl = VGroup(*[Text(str(s), font_size=14, color=GREY_B).next_to(ax.c2p(s, 0), DOWN, buff=0.08) for s in (0, 200, 400, 600)])
        xt = Text("training step", font_size=14, color=GREY_B).next_to(ax, DOWN, buff=0.4)
        return ax, VGroup(ax, t, yl, xl, xt)

    def line(self, ax, pts, col, width=4):
        return VMobject(color=col, stroke_width=width).set_points_as_corners([ax.c2p(x, y) for x, y in pts])

    # ------------------------------------------------------------------ 4. exploration fails
    def explore(self):
        self.section(4)
        self.clear_stage()
        ax, fr = self.chart([1.8, -0.2, 0], "60 demonstrations: tool calls per sampled episode", y_max=0.1, percent=False)
        self.at("60")
        self.play(FadeIn(fr), run_time=0.4)
        bs = json.load(open(f"{D}/base_sampling.json"))["base.pt"]
        e0 = Text(f"base: {bs['with_calls']} of {bs['episodes']:,} episodes\ncall the tool, {bs['right_with_calls']:.0f} of them right",
                  font_size=20, color=T60_C, line_spacing=0.85).move_to([-4.9, 1.6, 0])
        self.at("base", "model")
        self.play(FadeIn(e0), run_time=0.3)
        st = T60["steps"]
        pts = [(s["step"], sum(x["calls"] for x in st[max(0, i - 10):i + 1]) / len(st[max(0, i - 10):i + 1])) for i, s in enumerate(st)][::5]
        l = self.line(ax, pts, T60_C)
        self.at("nothing")
        self.play(Create(l), run_time=1.2)
        e = Text(f"accuracy: {pct(T60['evals'][0]['accuracy'])} → {pct(T60['evals'][-1]['accuracy'])}\ncalls at the end: {T60['evals'][-1]['calls_per_episode']:.0f}",
                 font_size=22, color=T60_C, line_spacing=0.85).move_to([-4.9, 0.0, 0])
        self.at("never")
        self.play(FadeIn(e), run_time=0.3)
        m = Text("RL can only reinforce what it samples", font_size=28, color=REWARD_C).move_to([0, 2.9, 0])
        self.at("samples")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. takes off
    def takeoff(self):
        self.section(5)
        self.clear_stage()
        ax, fr = self.chart([2.0, -0.3, 0], "accuracy on 500 new questions")
        self.play(FadeIn(fr), run_time=0.3)
        b = B300["with tool"]
        s0 = T300["steps"][0]
        i0 = Text(f"step 0: {pct(s0['episodes_with_calls'])} of episodes call the tool,\n{pct(s0['reward_with_calls'])} of those are right",
                  font_size=19, color=T300_C, line_spacing=0.85).move_to([0, 2.7, 0]).to_edge(LEFT, buff=0.4)
        self.at("300")
        self.play(FadeIn(i0), run_time=0.3)
        l3 = self.line(ax, [(e["step"], e["accuracy"]) for e in T300["evals"]], T300_C)
        self.at("50")
        self.play(Create(l3), run_time=1.2)
        v = Text(f"step 50: {pct(T300['evals'][1]['accuracy'])}\nstep 300: {pct(T300['evals'][6]['accuracy'])},\nalways 2 calls", font_size=22, color=T300_C, line_spacing=0.85).move_to([-4.9, 0.3, 0])
        self.at("89")
        self.play(FadeIn(v), run_time=0.3)
        ln = self.line(ax, [(e["step"], e["accuracy"]) for e in NT["evals"]], NT_C, width=3)
        lab = Text("tool disabled", font_size=20, color=NT_C).next_to(ax.c2p(600, NT["evals"][-1]["accuracy"]), UP, buff=0.1)
        self.at("without")
        self.play(Create(ln), FadeIn(lab), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 6. credit
    def credit(self):
        self.section(6)
        self.clear_stage()
        s = T300["evals"][1]["examples"][0]
        h = Text("step 50, a typical failure", font_size=24, color=GREY_A).to_edge(UP, buff=0.7)
        self.play(FadeIn(h), run_time=0.3)
        tr = trace(s, spans(s), bad=(9,)).move_to([0, 1.2, 0])
        right = Text(f"right: 17+21+20 = 58", font_size=22, color=GREY_B).next_to(tr, DOWN, buff=0.3)
        self.at("copies", "17")
        self.play(FadeIn(tr), FadeIn(right), run_time=0.5)
        n = Text("copied 17 as 27", font_size=22, color=BAD).next_to(tr[9], UP, buff=0.25)
        self.at("27")
        self.play(FadeIn(n), run_time=0.3)
        c = Text("every later turn is correct …", font_size=24, color=GOOD).move_to([0, -0.6, 0])
        self.at("correct")
        self.play(FadeIn(c), run_time=0.3)
        z = Text("… but reward 0: every character the model wrote is pushed down", font_size=24, color=BAD).move_to([0, -1.3, 0])
        self.at("zero")
        self.play(FadeIn(z), run_time=0.3)
        k = Text("over many episodes, only the copying error is punished consistently;\nby step 300 it is gone", font_size=22, color=REWARD_C, line_spacing=0.85).move_to([0, -2.4, 0])
        self.at("consistently")
        self.play(FadeIn(k), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("agent RL = RL on whole episodes", font_size=30),
                       Text("one reward at the end, credit shared across turns", font_size=26, color=REWARD_C),
                       Text("tool outputs masked out of the loss", font_size=26, color=OBS_C),
                       Text("exploration decides: the model must already try the tool", font_size=26, color=MODEL_C)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("whole", "credit", "masked", "exploration")):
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
        self.at("sum")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("weight")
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

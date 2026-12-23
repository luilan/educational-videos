"""The Frontier, episode 27 — Best Today, Best Tomorrow?

Render from the repo root:  ./render.sh frontier x27
Paper numbers: arXiv 2612.30693 (18 Dec 2026), main results. Our numbers: code/x27_future_score/results.json.
"""
import json
from pathlib import Path
from statistics import mean

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from x27_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 27"
R = json.loads((Path(__file__).parent / "code/x27_future_score/results.json").read_text())
ROUNDS = (0, 1, 4, 8, 16, 32, 48, 64, 80, 96)
QUICK, SLOW, THIRD = BLUE_C, YELLOW, GREY_B
NAMES = {"quick": ("quick", QUICK), "steps": ("slow, with steps", SLOW), "default": ("as before", THIRD)}
CODE = """for v in versions:
    for trial in range(3):
        m = copy(v)
        for r in range(rounds):
            train(m, checked(m.answers()))   # its own lessons
        later[v].append(test(m))             # new questions
        look_at(m.answers())                 # still the same way?"""


def now(name):
    return mean(r["versions"][name]["now"][0] for r in R)


def average(name):
    """Average accuracy after 0, 1, 4, … 96 rounds on its own lessons."""
    own = [c["curve"] for r in R for c in r["versions"][name]["own"]]
    return [now(name)] + [mean(c[i] for c in own) for i in range(len(ROUNDS) - 1)]


class FutureScoreVideo(VoicedScene):
    VIDEO = "x27"

    def construct(self):
        play_token_intro(self, TITLE, 27, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.paper, self.method, self.setup_ours, self.today, self.later, self.jump, self.same, self.limits, self.code, self.outro):
            f()

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=5.0, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x, font_size=size).move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT) for i, x in enumerate(text.split("\n")) if x])
        box = RoundedRectangle(width=w, height=t.height + 0.55, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def row(self, name, share, y, color, x=0.9, w=6.0):
        full = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=w * share, height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=24, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(f"{share:.0%}", font_size=26).next_to(full, RIGHT, buff=0.25))

    def axes(self, title, ylabel="right answers"):
        """Rounds 0 to 96, 0% to 100%."""
        ax = Axes(x_range=[0, 96, 16], y_range=[0, 1, 0.25], x_length=8.4, y_length=4.2, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([-0.7, -0.35, 0])
        T = VGroup(*[Text(f"{v:.0%}", font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in (0, .5, 1)],
                   *[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.15) for v in (0, 32, 64, 96)],
                   Text("rounds of teaching itself", font_size=20, color=GREY_B).next_to(ax.c2p(48, 0), DOWN, buff=0.45),
                   Text(ylabel, font_size=20, color=GREY_B).next_to(ax.c2p(0, 1), UP, buff=0.2),
                   Text(title, font_size=26, color=GREY_A).move_to([0, 3.0, 0]))
        return ax, T

    def line(self, ax, ys, color, xs=ROUNDS, width=5):
        return VMobject(color=color, stroke_width=width).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        V = VGroup(*[self.note(f"version {n}", c, w=2.9, size=28) for n, c in zip("ABC", (QUICK, SLOW, THIRD))]).arrange(RIGHT, buff=1.1).move_to([0, 1.2, 0])
        self.at("three")
        self.play(FadeIn(V), run_time=0.3)
        self.at("best")
        self.play(FadeIn(Text("best score today", font_size=26, color=GOOD).next_to(V[0], DOWN, buff=0.3)), run_time=0.3)
        self.at("teach")
        self.play(*[GrowArrow(Arrow(v.get_bottom() + 0.75 * DOWN, v.get_bottom() + 2.2 * DOWN, buff=0, color=GREY_B)) for v in V], run_time=0.5)
        self.at("which")
        self.play(*[FadeIn(Text("?", font_size=44, color=WHITE).move_to(v.get_bottom() + 2.6 * DOWN)) for v in V], run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("PRELUDE", "Chen, Che, Wu, Du · arXiv 2612.30693 · 18 Dec 2026", ["preprint"], width=9.5).to_edge(UP, buff=0.4)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        L = VGroup(*[self.note(t, BLUE_C, w=3.1, size=24) for t in ("answers", "correct ones", "own lessons")]).arrange(RIGHT, buff=0.8).move_to([0, 0.3, 0])
        A = VGroup(*[Arrow(L[i].get_right(), L[i + 1].get_left(), buff=0.08) for i in range(2)])
        back = CurvedArrow(L[2].get_bottom() + 0.1 * DOWN, L[0].get_bottom() + 0.1 * DOWN, angle=-0.7, color=GREY_B)
        self.at("learns")
        self.play(FadeIn(L[0]), run_time=0.2)
        self.at("correct")
        self.play(FadeIn(A[0]), FadeIn(L[1]), run_time=0.2)
        self.at("makes")
        self.play(FadeIn(A[1]), FadeIn(L[2]), FadeIn(back), run_time=0.3)
        self.at("behind")
        self.play(FadeIn(Text("behind today  →  ahead later?", font_size=30, color=YELLOW).move_to([0, -2.9, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def method(self):
        self.section(3)
        self.clear_stage()
        S = VGroup(*[self.note(t, YELLOW, w=3.8, size=24) for t in ("predict how much\neach will learn", "try out at most\none other version", "switch only if a\ntest agrees")]).arrange(RIGHT, buff=0.55).move_to([0, 1.7, 0])
        for w, s in zip(("predicts", "tries", "switches"), S):
            self.at(w)
            self.play(FadeIn(s), run_time=0.2)
        self.at("compared")
        self.play(FadeIn(Text("gain per benchmark, average of seven", font_size=26, color=GREY_A).move_to([0, -0.1, 0])), run_time=0.2)
        self.at("three")
        for y, n, v in ((-0.9, "Qwen3-4B", 28.37 / 7), (-1.7, "OLMo-3-7B", 21.98 / 7)):
            b = Rectangle(width=v * 1.1, height=0.5, stroke_width=0, fill_color=GOOD, fill_opacity=0.9).move_to([-2.2, y, 0], aligned_edge=LEFT)
            self.play(FadeIn(b), FadeIn(Text(n, font_size=24, color=GREY_A).next_to(b, LEFT, buff=0.25)), FadeIn(Text(f"+{v:.1f} points", font_size=26).next_to(b, RIGHT, buff=0.2)), run_time=0.15)
        self.play(FadeIn(Text("compared with Iterative RFT: training on its own checked answers, always the same way", font_size=20, color=GREY_B).to_edge(DOWN, buff=0.45)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def setup_ours(self):
        self.section(4)
        self.clear_stage()
        q = Text("7 + 5 + 9 + 4  =  ?", font_size=38).move_to([0, 2.7, 0])
        s = Text("only the last digit counts", font_size=22, color=GREY_B).next_to(q, DOWN, buff=0.2)
        self.at("tiny")
        self.play(FadeIn(q), FadeIn(s), run_time=0.3)
        V = VGroup(self.note("quick\n\n5", QUICK, w=3.5, size=26), self.note("slow, with steps\n\n7  2  1  5", SLOW, w=3.5, size=26),
                   self.note("as before\n\nno special rule", THIRD, w=3.5, size=26)).arrange(RIGHT, buff=0.6).move_to([0, 0.4, 0])
        for w, v in zip(("quick", "slow", "third"), V):
            self.at(w)
            self.play(FadeIn(v), run_time=0.2)
        L = VGroup(*[self.note(t, GREY_B, w=3.8, size=24) for t in ("write answers", "keep the right ones", "train on them")]).arrange(RIGHT, buff=0.6).move_to([0, -2.0, 0])
        A = VGroup(*[Arrow(L[i].get_right(), L[i + 1].get_left(), buff=0.05) for i in range(2)])
        self.at("checker")
        self.play(FadeIn(L), FadeIn(A), FadeIn(Text("again and again", font_size=22, color=GREY_B).next_to(L, DOWN, buff=0.25)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def today(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(Text("right answers today", font_size=28, color=GREY_A).move_to([0.9, 2.3, 0])), run_time=0.2)
        self.at("quick")
        self.play(FadeIn(self.row("quick", now("quick"), 1.4, QUICK)), run_time=0.3)
        self.at("slow")
        self.play(FadeIn(self.row("slow, with steps", now("steps"), 0.6, SLOW)), run_time=0.3)
        self.at("thought")
        self.play(FadeIn(self.note("our guess: on long lists, steps will win later", SLOW, w=8.8, size=26).move_to([0, -1.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def later(self):
        self.section(6)
        self.clear_stage()
        ax, T = self.axes("each version makes its own lessons")
        self.play(FadeIn(ax), FadeIn(T), run_time=0.3)
        L = {n: self.line(ax, average(n), NAMES[n][1]) for n in ("quick", "steps")}
        self.at("after")
        self.play(*[Create(x) for x in L.values()], run_time=1.6, rate_func=linear)
        for w, n in (("quick", "quick"), ("slow", "steps")):
            self.at(w)
            self.play(FadeIn(Text(f"{'quick' if n == 'quick' else 'slow'}: {average(n)[-1]:.0%}", font_size=26, color=NAMES[n][1]).next_to(L[n].get_end(), RIGHT, buff=0.2)), run_time=0.2)
        self.at("30")
        self.play(FadeIn(Text("30 starting points, 3 runs each", font_size=20, color=GREY_B).move_to([3.0, -1.7, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def jump(self):
        self.section(7)
        self.clear_stage()
        ax, T = self.axes("one run of the slow version", "")
        run = next(r for r in R if r["seed"] == 2001)["versions"]["steps"]
        c = run["own"][1]
        acc = self.line(ax, [run["now"][0]] + c["curve"], SLOW)
        st = self.line(ax, [run["now"][2]] + c["steps"], BAD)
        self.play(FadeIn(ax), FadeIn(T), run_time=0.3)
        self.at("slow")
        self.play(Create(acc), run_time=1.2, rate_func=linear)
        self.play(FadeIn(Text("right answers", font_size=24, color=SLOW).next_to(acc.get_end(), RIGHT, buff=0.2)), run_time=0.2)
        self.at("stopped")
        self.play(Create(st), run_time=0.9, rate_func=linear)
        self.play(FadeIn(Text("answers\nwith steps", font_size=24, color=BAD, line_spacing=0.7).next_to(st.get_end(), RIGHT, buff=0.2).shift(0.2 * UP)), run_time=0.2)
        own = [x for r in R for x in r["versions"]["steps"]["own"]]
        n = sum(x["steps"][-1] < 0.5 for x in own)
        self.at("soon")
        self.play(FadeIn(Text(f"mostly quick at the end: {n} of {len(own)} runs", font_size=24, color=WHITE).to_edge(DOWN, buff=0.12)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def same(self):
        self.section(8)
        self.clear_stage()
        ends = {n: mean(r["versions"][n]["shared"]["curve"][-1] for r in R) for n in NAMES}
        self.play(FadeIn(Text("after 96 rounds", font_size=28, color=GREY_A).move_to([0.9, 3.1, 0])), run_time=0.2)
        self.play(FadeIn(Text("own lessons", font_size=24, color=GREY_B).move_to([0.9, 2.5, 0])),
                  *[FadeIn(self.row(NAMES[n][0], average(n)[-1], y, NAMES[n][1])) for n, y in (("quick", 1.9), ("steps", 1.25), ("default", 0.6))], run_time=0.3)
        self.at("same")
        self.play(FadeIn(Text("the same lessons for all", font_size=24, color=GREY_B).move_to([0.9, -0.35, 0])), run_time=0.2)
        self.at("ended")
        self.play(*[FadeIn(self.row(NAMES[n][0], ends[n], y, NAMES[n][1])) for n, y in (("quick", -0.95), ("steps", -1.6), ("default", -2.25))], run_time=0.3)
        self.at("which")
        self.play(FadeIn(Text("which one to keep?", font_size=28, color=BAD).to_edge(DOWN, buff=0.4)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def limits(self):
        self.section(9)
        self.clear_stage()
        L = VGroup(*[Text(t, font_size=30, color=c) for t, c in (("we didn't test the paper's method", WHITE), ("our model is tiny, and we built the task ourselves", GREY_A),
                                                                  ("our first test was dropped: mostly chance", WHITE))]).arrange(DOWN, buff=0.65)
        for w, t in zip(("method", "tiny", "threw"), L):
            self.at(w)
            self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[4])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("repeat", 1), ("look", 6)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        t = Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        s = Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("frontier")
        self.play(FadeIn(t), FadeIn(s), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

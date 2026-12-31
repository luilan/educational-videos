"""Classic Machine Learning, episode 10 — Learn from the Mistakes.

Render from the repo root:  ./render.sh classic-ml b10
Our numbers: code/b10_boosting/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b10_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 10"
HERE = Path(__file__).parent
R = json.loads((HERE / "code/b10_boosting/results.json").read_text())
FOREST = json.loads((HERE / "code/b09_ask_a_crowd/results.json").read_text())["trial"]["rows, 6 columns"]["60 trees"]
T, X, C = R["test"], R["example"], R["chosen"]
TRIAL = R["trial"][f"depth {C['depth']}, step {C['step']}"]["best"]
CODE = """guess = average
for i in range(332):
    mistakes = bikes - guess
    t = tree(hours, mistakes, depth=8)
    guess = guess + 0.03 * t.guess(hours)"""


class BoostVideo(ClassicScene):
    VIDEO = "b10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.first, self.step, self.hour, self.big, self.small, self.trial, self.test, self.honest, self.code, self.outro):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def box(self, text, x, y, color, w=2.0):
        return self.note(text, color, w=w, size=26).move_to([x, y, 0])

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        self.at("forest")
        f = VGroup(*[self.box(f"tree {i + 1}", -4.5 + 3 * i, 1.7, GREY_B) for i in range(4)])
        self.play(FadeIn(f), FadeIn(self.title("a forest: everybody alone")), run_time=0.3)
        self.at("team")
        self.play(FadeIn(self.title("a team: one after the other", 0.3)), FadeIn(data_credit()), run_time=0.3)
        names = ("guess", "repair", "repair", "repair")
        g = [self.box(n, -4.5 + 3 * i, -1.1, GUESS if i == 0 else GOOD) for i, n in enumerate(names)]
        self.at("first")
        self.play(FadeIn(g[0]), run_time=0.3)
        self.at("each")
        for a, b in zip(g, g[1:]):
            self.play(Create(Arrow(a.get_right(), b.get_left(), buff=0.1, color=GREY_B)), FadeIn(b), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 2-4: one hour as a bar that grows
    def level(self, v, color, y=0.6):
        w = 11.0 * v / 900
        return Rectangle(width=max(w, 0.02), height=0.8, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to([-5.5 + w / 2, y, 0])

    def first(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("19 September 2012, 17:00: how many bikes?")), run_time=0.2)
        self.at("average")
        self.bar = self.level(X["start"], GUESS)
        self.val = Text(f"{X['start']:.0f}", font_size=30, color=BLACK).move_to(self.bar)
        self.play(FadeIn(self.bar), FadeIn(self.val), run_time=0.3)
        self.at("886")
        x = -5.5 + 11.0 * X["truth"] / 900
        self.play(Create(Line([x, -0.1, 0], [x, 1.5, 0], color=TRUTH, stroke_width=6)), FadeIn(Text(f"truth: {X['truth']:.0f}", font_size=28, color=TRUTH).move_to([x - 0.6, 1.85, 0])), run_time=0.3)
        self.at("wrong")
        a, b = self.bar.get_right()[0], x
        self.gap = VGroup(DoubleArrow([a, -0.4, 0], [b, -0.4, 0], buff=0, color=BAD, stroke_width=4, tip_length=0.2), Text(f"mistake: {X['truth'] - X['start']:.0f}", font_size=28, color=BAD).move_to([(a + b) / 2, -0.85, 0]))
        self.play(FadeIn(self.gap), run_time=0.3)
        self.at("tree")
        self.play(FadeIn(Text("tree 1 learns the mistakes of all hours", font_size=28, color=GOOD).move_to([0, -1.9, 0])), run_time=0.3)
        self.low = self.mobjects[-1]
        self.end_section()

    def go(self, trees, v, time):
        bar = self.level(v, GUESS)
        self.play(Transform(self.bar, bar), Transform(self.val, Text(f"{v:.0f}", font_size=30, color=BLACK).move_to(bar)), Transform(self.count, Text(f"trees: {trees}", font_size=30, color=GOOD).move_to([0, -1.1, 0])), run_time=time)

    def step(self):
        self.section(3)
        self.at("three", "3")
        new = Text(f"new guess = guess + {C['step']} × tree", font_size=34, color=GUESS).move_to([0, -2.1, 0])
        self.play(FadeOut(self.low), FadeIn(new), run_time=0.3)
        self.at("again")
        self.count = Text("trees: 1", font_size=30, color=GOOD).move_to([0, -1.1, 0])
        self.play(FadeOut(self.gap), FadeIn(self.count), run_time=0.2)
        self.go(1, X["by trees"]["1"], 0.3)
        self.at("next")
        self.go(2, X["by trees"]["2"], 0.3)
        self.at("gradient")
        self.play(FadeIn(Text("gradient boosting", font_size=36, color=GOOD).move_to([0, -3.0, 0])), run_time=0.3)
        self.end_section()

    def hour(self):
        self.section(4)
        self.at("10", "ten")
        self.go(10, X["by trees"]["10"], 0.7)
        self.at("100", "hundred")
        self.go(100, X["by trees"]["100"], 1.0)
        self.at("332")
        self.go(C["trees"], X["chosen"], 0.7)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def big(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        ax = Axes(x_range=[0, np.log10(1500), 1], y_range=[0, 140, 20], x_length=9.4, y_length=4.3, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0.2, 0.1, 0])
        self.pt = lambda n, v: ax.c2p(np.log10(n), min(v, 140))
        lab = VGroup(*[Text(f"{n:,}", font_size=20, color=GREY_B).next_to(self.pt(n, 0), DOWN, buff=0.15) for n in (1, 10, 100, 1500)], *[Text(str(v), font_size=20, color=GREY_B).next_to(self.pt(1, v), LEFT, buff=0.15) for v in (20, 60, 100, 140)],
                     Text("number of trees", font_size=22, color=GREY_B).next_to(ax.c2p(1.6, 0), DOWN, buff=0.5))
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(self.title("wrong by how many bikes an hour?")), run_time=0.3)
        path = lambda k, c, w=5: VMobject(color=c, stroke_width=w).set_points_as_corners([self.pt(int(n), v) for n, v in R[k].items() if v <= 140])
        self.path = path
        self.at("whole")
        self.play(FadeIn(Text("step 1: the whole answer", font_size=26, color=BAD).move_to(self.pt(7.5, 84))), run_time=0.3)
        self.at("known")
        k = path("known by trees, step 1", TRUTH)
        self.play(Create(k), FadeIn(Text("known hours", font_size=22, color=TRUTH).move_to(self.pt(5, 13))), run_time=0.8)
        self.at("test")
        t = path("test by trees, step 1", BAD)
        self.play(Create(t), run_time=0.8)
        self.at("71")
        e = R["test by trees, step 1"]["1500"]
        self.play(FadeIn(Text(f"test weeks: {e:.0f}", font_size=26, color=BAD).next_to(self.pt(700, e), UP, buff=0.15)), run_time=0.2)
        self.end_section()

    def small(self):
        self.section(6)
        self.at("small")
        self.play(FadeIn(Text(f"step {C['step']}: small steps", font_size=26, color=GOOD).move_to(self.pt(170, 112))), Create(self.path("test by trees", GOOD)), run_time=1.0)
        self.at("worse")
        t = R["test by trees"]
        self.play(FadeIn(Text(f"{t['200']:.0f}", font_size=26, color=GOOD).next_to(self.pt(200, t["200"]), DOWN, buff=0.15)), FadeIn(Text(f"{t['1500']:.0f}", font_size=26, color=GOOD).next_to(self.pt(1500, t["1500"]), RIGHT, buff=0.15)), run_time=0.3)
        self.at("chosen")
        self.play(Create(DashedLine(self.pt(C["trees"], 0), self.pt(C["trees"], 42), color=GUESS, stroke_width=3)), FadeIn(Text(f"chosen: {C['trees']}", font_size=24, color=GUESS).next_to(self.pt(C["trees"], 22), RIGHT, buff=0.12)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def trial(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.at("trial")
        self.play(FadeIn(self.title("trial weeks (here we chose the settings)")), run_time=0.3)
        self.at("39")
        self.play(FadeIn(self.score("boosting", TRIAL, 2.2, GOOD, top=70)), run_time=0.3)
        self.at("43")
        self.play(FadeIn(self.score("forest", FOREST, 1.5, GREY_B, top=70)), run_time=0.3)
        self.end_section()

    def test(self):
        self.section(8)
        self.at("test")
        self.play(FadeIn(self.title("test weeks (opened once)", 0.5)), run_time=0.3)
        self.at("45")
        self.play(FadeIn(self.score("boosting", T["boosting"]["error"], -0.3, BAD, top=70)), run_time=0.3)
        self.at("41")
        self.play(FadeIn(self.score("forest", T["forest"]["error"], -1.0, GOOD, top=70)), run_time=0.3)
        self.at("first")
        self.play(FadeIn(self.score("line, columns by hand", T["line, better columns"]["error"], -1.7, GREY_B, top=70)), run_time=0.3)
        self.at("20", "twenty")
        self.play(FadeIn(Text("20 settings tried, the best one taken", font_size=28, color=GUESS).move_to([0, -2.8, 0])), run_time=0.3)
        self.end_section()

    def honest(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        self.at("one")
        self.play(FadeIn(Text("one table, one autumn", font_size=40).move_to([0, 1.0, 0])), run_time=0.3)
        self.at("other")
        self.play(FadeIn(Text("other data can have another winner", font_size=32, color=GREY_A).move_to([0, 0.0, 0])), run_time=0.3)
        self.at("test")
        self.play(FadeIn(Text("test, don't believe", font_size=40, color=GUESS).move_to([0, -1.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-11
    def code(self):
        self.section(10)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("mistakes", 2), ("grow", 3), ("add", 4)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("still", "can")
        self.play(FadeIn(Text("344 penguins, and nobody tells us the species", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

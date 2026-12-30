"""Classic Machine Learning, episode 5 — Yes or No.

Render from the repo root:  ./render.sh classic-ml b05
Our numbers: code/b05_yes_or_no/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b05_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 5"
R = json.loads((Path(__file__).parent / "code/b05_yes_or_no/results.json").read_text())
SAME, LATER = R["tests"]["same time"], R["tests"]["later"]
MANAGER = next(e for e in R["examples"] if e["job"] == "management" and e["earlier result"] == "success")
WORKER = next(e for e in R["examples"] if e["job"] == "services" and e["age"] == 34 and e["guess"] < 0.02)
CODE = """z = X @ w                     # columns x weights
p = 1 / (1 + exp(-z))         # squash: 0 to 1
error = p - yes               # guess - truth
w -= rate * X.T @ error / n   # a small step"""


def squash(z):
    return 1 / (1 + np.exp(-z))


class YesNoVideo(ClassicScene):
    VIDEO = "b05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.line, self.curve_s, self.learn, self.two, self.check, self.later, self.order, self.honest, self.code, self.outro):
            f()

    def title(self, text):
        return Text(text, font_size=28, color=GREY_A).move_to([0, 3.1, 0])

    def percent_axes(self, low, high, x, step=0.5, width=10, height=4.2, center=(0.4, -0.3, 0)):
        """Any number from left to right, a percentage from bottom to top. The frame is drawn by hand: 0 is in the middle."""
        ax = Axes(x_range=[-x, x, 1], y_range=[low, high, step], x_length=width, y_length=height, tips=False, axis_config={"stroke_width": 0, "include_ticks": False}).move_to(center)
        g = VGroup(*[Line(ax.c2p(-x, v), ax.c2p(x, v), color=GREY_B if v in (0, 1) else GREY_D, stroke_width=2) for v in (0, 0.5, 1)],
                   *[Text(f"{100 * v:.0f}%", font_size=22, color=GREY_B).next_to(ax.c2p(-x, v), LEFT, buff=0.2) for v in (0, 0.5, 1)])
        return ax, g

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("customers")
        dots = VGroup(*[Dot(radius=0.13, color=GREY_B).move_to([-4.75 + 0.5 * (i % 20), 1.8 - 0.5 * (i // 20), 0]) for i in range(100)])
        self.play(FadeIn(dots), FadeIn(self.title("a bank calls its customers")), FadeIn(self.credit()), run_time=0.4)
        self.at("no")
        yes = np.random.default_rng(5).permutation(100)[:12]
        self.play(*[dots[i].animate.set_color(GOOD) for i in yes], FadeIn(Text("about 12 of 100 say yes", font_size=26, color=GOOD).move_to([0, -1.0, 0])), run_time=0.4)
        self.at("likely")
        self.play(FadeIn(Text("How likely is a yes?", font_size=42, color=GUESS).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    def credit(self):
        return Text("Data: Bank Marketing (Moro, Rita, Cortez), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)

    def line(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        self.ax, self.grid = self.percent_axes(-0.15, 1.05, 6)
        self.at("line")
        low, high = SAME["line smallest"], SAME["line largest"]
        f = lambda z: low + (high - low) * (z + 5.2) / 11
        self.st = Line(self.ax.c2p(-5.2, f(-5.2)), self.ax.c2p(5.8, f(5.8)), color=TRUTH, stroke_width=5)
        self.play(FadeIn(self.grid), Create(self.st), FadeIn(self.title("a straight line (episode 2)")), run_time=0.4)
        self.head = self.mobjects[-1]
        self.at("one", "1")
        self.play(FadeIn(Text("yes = 1", font_size=24, color=GOOD).next_to(self.ax.c2p(6, 1), UP, buff=0.1).shift(0.6 * LEFT)), run_time=0.2)
        self.at("zero", "0")
        self.play(FadeIn(Text("no = 0", font_size=24, color=BAD).next_to(self.ax.c2p(6, 0), UP, buff=0.1).shift(0.6 * LEFT)), run_time=0.2)
        self.at("minus")
        z = -5.2
        self.bad = VGroup(Dot(self.ax.c2p(z, SAME["line smallest"]), radius=0.11, color=BAD), Text(f"−{-100 * SAME['line smallest']:.0f}%", font_size=30, color=BAD).next_to(self.ax.c2p(z, -0.03), DOWN, buff=0.15))
        self.play(FadeIn(self.bad), run_time=0.2)
        self.at("probability")
        self.bad.add(Text(f"{SAME['line below 0']} of {SAME['customers']:,} new customers are below zero", font_size=26, color=BAD).move_to([0.4, -3.3, 0]))
        self.play(FadeIn(self.bad[2]), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def curve_s(self):
        self.section(3)
        s = VMobject(color=GUESS, stroke_width=6).set_points_smoothly([self.ax.c2p(z, squash(z)) for z in np.linspace(-6, 6, 60)])
        new = self.title("the sum, squashed into 0 to 100%")
        self.at("bend")
        self.play(FadeOut(self.bad), run_time=0.2)
        self.at("squash")
        self.play(Transform(self.st, s), FadeOut(self.head), FadeIn(new), run_time=0.9)
        for w, z, d in (("small", -5, UP), ("large", 5, DOWN)):
            self.at(w)
            self.play(FadeIn(Dot(self.ax.c2p(z, squash(z)), radius=0.11)), FadeIn(Text(f"sum {'−' if z < 0 else ''}{abs(z)}  →  {100 * squash(z):.0f}%", font_size=26).next_to(self.ax.c2p(z, squash(z)), d, buff=0.3 if z < 0 else 0.45).shift((-0.1 if z < 0 else 0.1) * RIGHT)), run_time=0.2)
        self.at("fifty", "50")
        self.play(FadeIn(Dot(self.ax.c2p(0, 0.5), radius=0.11)), FadeIn(Text("sum 0  →  50%", font_size=26).next_to(self.ax.c2p(0, 0.5), RIGHT, buff=0.4).shift(0.35 * DOWN)), run_time=0.2)
        self.at("logistic")
        self.play(FadeIn(Text("logistic regression", font_size=34, color=GUESS).move_to([0.4, -3.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def learn(self):
        self.section(4)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(Text("the method says: 90% yes", font_size=34, color=GUESS).move_to([0, 2.6, 0])), run_time=0.2)
        for w, name, p, y, c in (("small", "the customer says yes", 0.9, 1.3, GOOD), ("big", "the customer says no", 0.1, 0.4, BAD)):
            self.at(w)
            m = self.score(name, -np.log(p), y, c, top=2.6)
            m[3].become(Text(f"{-np.log(p):.1f}", font_size=28).move_to(m[3], aligned_edge=LEFT))
            self.play(FadeIn(m), run_time=0.3)
        self.at("weights")
        self.play(FadeIn(Text("change the weights, step by step,", font_size=30, color=GREY_A).move_to([0, -1.1, 0])), run_time=0.3)
        self.at("penalties")
        self.play(FadeIn(Text("until the sum of all penalties is as small as possible", font_size=30, color=GREY_A).move_to([0, -1.75, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def card(self, lines, p, x):
        n = self.note("\n".join(lines), GREY_B, w=5.6, size=26).move_to([x, 1.3, 0])
        return n, Text(f"{100 * p:.0f}%", font_size=72, color=GUESS).move_to([x, -1.1, 0])

    def two(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        a, pa = self.card([f"manager, {MANAGER['age']} years old", "earlier offer: yes", "housing loan: yes"], MANAGER["guess"], -3.3)
        b, pb = self.card([f"works in services, {WORKER['age']} years old", "earlier offer: never", "housing loan: yes"], WORKER["guess"], 3.3)
        self.at("manager")
        self.play(FadeIn(a), run_time=0.3)
        self.at("44", "forty")
        self.play(FadeIn(pa), run_time=0.3)
        self.at("worker")
        self.play(FadeIn(b), run_time=0.3)
        self.at("before")
        self.play(FadeIn(pb), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def bars(self, test, x0, ids):
        """Pairs of bars: what we said, what happened."""
        out = []
        for k, i in enumerate(ids):
            g = test["groups"][i]
            x = x0 + 2.5 * k
            pair = []
            for dx, v, c in ((-0.45, g["guess"], GUESS), (0.45, g["really"], TRUTH)):
                h = 5.2 * v
                r = Rectangle(width=0.8, height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x + dx, -2.2 + h / 2, 0])
                pair.append(VGroup(r, Text(f"{100 * v:.0f}%", font_size=24).next_to(r, UP, buff=0.1)))
            out.append((*pair, Text(f"{g['customers']:,} customers", font_size=18, color=GREY_B).move_to([x, -2.5, 0])))
        return out

    def legend(self):
        return VGroup(Square(0.25, stroke_width=0, fill_color=GUESS, fill_opacity=1), Text("our guess", font_size=24), Square(0.25, stroke_width=0, fill_color=TRUTH, fill_opacity=1),
                      Text("really said yes", font_size=24)).arrange(RIGHT, buff=0.2).move_to([0, 2.45, 0])

    def check(self):
        self.section(6)
        self.at("one", "1")
        self.play(FadeIn(Text("both said no in the end: 44% is not a promise", font_size=26, color=GREY_A).move_to([0, -2.7, 0])), run_time=0.3)
        self.at("many")
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("new customers from the same months")), FadeIn(self.legend()), FadeIn(Line([-6, -2.2, 0], [6, -2.2, 0], color=GREY_B)), run_time=0.3)
        B = self.bars(SAME, -3.75, (1, 2, 3, 4))
        self.at("all")
        self.play(*[FadeIn(b[j]) for b in B[:2] for j in (0, 1, 2)], run_time=0.3)
        self.at("about")
        self.play(FadeIn(B[2][0]), FadeIn(B[2][2]), run_time=0.2)
        self.at("really")
        self.play(FadeIn(B[2][1]), run_time=0.2)
        self.at("28")
        self.play(FadeIn(B[3][0]), FadeIn(B[3][2]), run_time=0.2)
        self.at("30")
        self.play(FadeIn(B[3][1]), run_time=0.2)
        self.end_section()

    def later(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("customers from later months")), FadeIn(self.legend()), FadeIn(Line([-6, -2.2, 0], [6, -2.2, 0], color=GREY_B)), run_time=0.3)
        B = self.bars(LATER, -3.75, (1, 2, 3, 4))
        self.at("13")
        self.play(FadeIn(B[2][0]), FadeIn(B[2][2]), run_time=0.2)
        self.at("37")
        self.play(FadeIn(B[2][1]), run_time=0.2)
        self.at("all")
        self.play(*[FadeIn(b[j]) for b in (B[0], B[1], B[3]) for j in (0, 1, 2)], run_time=0.3)
        self.at("more")
        self.play(FadeIn(Text(f"said yes: {100 * SAME['yes']:.0f}% before, {100 * LATER['yes']:.0f}% now", font_size=28, color=BAD).move_to([0, -3.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-9
    def order(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        self.at("highest")
        self.play(FadeIn(self.title(f"later months: call {LATER['first 10%']} of {LATER['customers']:,} customers")), FadeIn(Text("how many say yes?", font_size=26, color=GREY_A).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("chance")
        self.play(FadeIn(self.score("picked by chance", LATER["yes by chance"], 1.3, GREY_B, top=904)), run_time=0.3)
        self.at("method")
        self.play(FadeIn(self.score("our highest guesses", LATER["yes among them"], 0.5, GOOD, top=904)), run_time=0.3)
        self.end_section()

    def honest(self):
        self.section(9)
        self.at("line")
        self.play(FadeIn(self.score("the straight line", LATER["yes among them, line"], -0.3, TRUTH, top=904)), run_time=0.3)
        self.at("percentage")
        self.play(FadeIn(Text("what we win: a real percentage", font_size=32, color=GUESS).move_to([0, -1.6, 0])), run_time=0.3)
        self.at("check")
        self.play(FadeIn(Text("check it again and again", font_size=32, color=BAD).move_to([0, -2.4, 0])), run_time=0.3)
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
        for w, i in (("squash", 1), ("error", 2), ("weights", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        self.at("right")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("useless")
        self.play(FadeIn(Text("It says no to everybody.", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

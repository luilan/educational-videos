"""Classic Machine Learning, episode 2 — The Best Straight Line.

Render from the repo root:  ./render.sh classic-ml b02
Our numbers: code/b02_straight_line/results.json (and b01_beat_the_average/results.json for the simple guesses).
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b02_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 2"
C = Path(__file__).parent / "code"
R = json.loads((C / "b02_straight_line/results.json").read_text())
B = {k: v["error"] for k, v in json.loads((C / "b01_beat_the_average/results.json").read_text())["guesses"].items()}
RUN = R["runs"]
SIMPLE = B["hour and kind of day, last 8 weeks only"]
W0, W1 = RUN["temperature"]["weights"].values()
CODE = """X = columns(ones, temperature, hour, workday)
w = solve(X.T @ X, X.T @ bikes)     # the best weights
guess = X_new @ w"""


class LineVideo(ClassicScene):
    VIDEO = "b02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.line, self.best, self.two_ways, self.test, self.more, self.why, self.weights, self.verdict, self.code, self.outro):
            f()

    def dots_axes(self):
        """Temperature against bikes, 500 of the past hours."""
        ax = Axes(x_range=[-8, 40, 10], y_range=[0, 900, 200], x_length=10.5, y_length=4.6, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0.3, -0.1, 0])
        ax.y_axis.set_opacity(0)
        lab = VGroup(Line(ax.c2p(-8, 0), ax.c2p(-8, 900), color=GREY_B, stroke_width=2), *[Text(f"{d}°", font_size=18, color=GREY_B).next_to(ax.c2p(d, 0), DOWN, buff=0.15) for d in (0, 10, 20, 30)],
                     *[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(-8, v), LEFT, buff=0.15) for v in (200, 400, 600, 800)],
                     Text("bikes per hour", font_size=20, color=GREY_B).next_to(ax.c2p(-8, 900), UP, buff=0.12))
        dots = VGroup(*[Dot(ax.c2p(x, y), radius=0.035, color=TRUTH, fill_opacity=0.65) for x, y in R["dots"] if y < 900])
        return ax, lab, dots

    def fit(self, ax, w, color=GUESS, width=6):
        return Line(ax.c2p(-8, w[0] - 8 * w[1]), ax.c2p(40, w[0] + 40 * w[1]), color=color, stroke_width=width)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        self.ax, lab, self.dots = self.dots_axes()
        self.at("warm")
        self.play(FadeIn(self.ax), FadeIn(lab), LaggedStart(*[FadeIn(d) for d in self.dots], lag_ratio=0.002), run_time=1.2)
        self.at("line")
        self.l = self.fit(self.ax, (W0, W1))
        self.play(Create(self.l), run_time=0.7)
        self.at("58")
        self.t = Text(f"to beat: {SIMPLE:.0f}", font_size=32, color=GOOD).move_to([0.3, 3.2, 0])
        self.play(FadeIn(self.t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def line(self):
        self.section(2)
        self.play(FadeOut(self.t), FadeIn(data_credit()), run_time=0.3)
        ax = self.ax
        self.at("51")
        d = Dot(ax.c2p(0, W0), color=WHITE, radius=0.11)
        self.play(FadeIn(d, scale=2), FadeIn(Text(f"at 0°: {W0:.0f} bikes", font_size=26).move_to([-3.6, 3.2, 0])), run_time=0.3)
        self.at("eight", "8")
        a, b, c = ax.c2p(20, W0 + 20 * W1), ax.c2p(30, W0 + 20 * W1), ax.c2p(30, W0 + 30 * W1)
        self.play(Create(VGroup(Line(a, b, color=WHITE, stroke_width=4), Line(b, c, color=WHITE, stroke_width=4))),
                  FadeIn(Text(f"each degree: +{W1:.0f} bikes", font_size=26).move_to([2.6, 3.2, 0])), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def best(self):
        self.section(3)
        self.clear_stage()
        ax = Axes(x_range=[0, 10, 2], y_range=[0, 6, 2], x_length=9.5, y_length=4.8, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0, 0.2, 0])
        P = [(1.2, 1.7), (3.0, 1.2), (4.6, 3.3), (6.2, 2.6), (7.9, 5.1)]
        x, y = np.array(P).T
        s, i = np.polyfit(x, y, 1)
        L = Line(ax.c2p(0, i), ax.c2p(10, i + 10 * s), color=GUESS, stroke_width=6)
        self.play(FadeIn(ax), FadeIn(VGroup(*[Dot(ax.c2p(*p), color=TRUTH, radius=0.1) for p in P])), Create(L), run_time=0.5)
        gaps = VGroup(*[Line(ax.c2p(a, b), ax.c2p(a, i + s * a), color=BAD, stroke_width=5) for a, b in P])
        self.at("distance")
        self.play(Create(gaps), run_time=0.4)
        self.at("square")
        sq = VGroup()
        for g, (a, b) in zip(gaps, P):
            n = g.get_length()
            sq.add(Square(side_length=n, color=BAD, stroke_width=2, fill_color=BAD, fill_opacity=0.35).next_to(g, RIGHT, buff=0))
        self.play(FadeIn(sq), run_time=0.4)
        self.at("smallest")
        self.play(FadeIn(Text("the best line: the smallest red area", font_size=30).move_to([0, -3.1, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def two_ways(self):
        self.section(4)
        self.clear_stage()
        self.ax, lab, self.dots = self.dots_axes()
        S = R["descent, first steps"]
        cur = self.fit(self.ax, S["0"])
        cap = lambda n: Text(f"gradient descent: step {n}", font_size=28, color=GUESS).move_to([0.3, 3.2, 0])
        t = cap(0)
        self.play(FadeIn(self.ax), FadeIn(lab), FadeIn(self.dots), run_time=0.4)
        self.at("flat")
        self.play(Create(cur), FadeIn(t), run_time=0.4)
        self.at("step")
        for n in ("1", "2", "3", "5", "8", "12", "20"):
            new, t2 = self.fit(self.ax, S[n]), cap(n)
            self.remove(t)
            self.add(t2)
            self.play(Transform(cur, new), run_time=0.42)
            t = t2
        self.at("equation")
        self.play(FadeOut(t), FadeIn(Text("or in one step:  XᵀX w = Xᵀy", font_size=28, color=WHITE).move_to([0.3, 3.2, 0])), run_time=0.3)
        self.at("same")
        self.play(Create(self.fit(self.ax, (W0, W1), WHITE, 3)), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5-6: the scoreboard
    def test(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(Text("wrong by how many bikes an hour?", font_size=28, color=GREY_A).move_to([0, 3.1, 0])), run_time=0.2)
        self.at("199")
        self.play(FadeIn(self.score("average of the past", B["the average"], 2.2, GREY_B)), run_time=0.3)
        self.at("185")
        self.play(FadeIn(self.score("line: temperature", RUN["temperature"]["error"], 1.5, GUESS)), run_time=0.3)
        self.at("58")
        self.play(FadeIn(self.score("simple guess (episode 1)", SIMPLE, -0.8, GOOD)), run_time=0.3)
        self.end_section()

    def more(self):
        self.section(6)
        chips = VGroup(*[self.note(n, GUESS, w=w, size=20) for n, w in (("hour", 1.3), ("workday", 1.7), ("month", 1.5), ("weather", 1.7), ("date", 1.3))]).arrange(RIGHT, buff=0.3).move_to([0, -2.1, 0])
        for w, c in zip(("hour", "workday", "month", "weather", "date"), chips):
            if w == "workday":
                self.at("work", "workday")
            else:
                self.at(w)
            self.play(FadeIn(c), run_time=0.2)
        self.at("weight")
        self.play(FadeIn(Text("weather: also temperature, humidity and wind", font_size=20, color=GREY_B).move_to([0, -2.85, 0])), run_time=0.2)
        self.at("155")
        self.play(FadeIn(self.score("line: all columns", RUN["all columns"]["error"], 0.8, GUESS)), run_time=0.3)
        self.at("151")
        self.play(FadeIn(self.score("… only the last 8 weeks", RUN["all columns, last 8 weeks"]["error"], 0.1, GUESS)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def why(self):
        self.section(7)
        self.clear_stage()
        ax, lab = self.day_axes()
        key = VGroup(Text("truth", font_size=24, color=TRUTH), Text("line, all columns", font_size=24, color=GUESS)).arrange(RIGHT, buff=0.6).move_to([3.4, 3.2, 0])
        self.at("look")
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(key), FadeIn(Text("workdays in the test weeks", font_size=24, color=GREY_A).move_to([-2.4, 3.2, 0])), run_time=0.4)
        self.at("seven", "7")
        self.play(Create(self.curve(ax, RUN["all columns"]["by hour"], GUESS)), run_time=0.8)
        self.at("people")
        T = R["truth by hour"]
        self.play(Create(self.curve(ax, T, TRUTH)), run_time=0.9)
        for w, h in (("eight", 8), ("five", 17)):
            self.at(w, str(h if h == 8 else 5))
            self.play(FadeIn(Dot(ax.c2p(h, T[h]), color=WHITE, radius=0.1), scale=2), run_time=0.25)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def weights(self):
        self.section(8)
        self.clear_stage()
        w = RUN["all columns, last 8 weeks"]["weights"]["bad weather"]
        self.at("36")
        self.play(FadeIn(Text("one step worse weather, in the line with all columns:", font_size=26, color=GREY_A).move_to([0, 2.8, 0])),
                  FadeIn(Text(f"+{w:.0f} bikes", font_size=40, color=BAD).move_to([0, 2.0, 0])), run_time=0.3)
        self.at("own")
        q = R["weather alone, last 8 weeks"]
        self.play(FadeIn(Text("the weather on its own (averages, same 8 weeks):", font_size=26, color=GREY_A).move_to([0, 0.7, 0])),
                  *[FadeIn(self.score(n, q[k], y, TRUTH, top=350)) for n, k, y in (("clear", "1", -0.1), ("mist or clouds", "2", -0.8), ("light rain or snow", "3", -1.5))], run_time=0.4)
        self.at("share")
        self.play(FadeIn(Text("a weight is not a cause", font_size=32, color=GUESS).move_to([0, -2.7, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def verdict(self):
        self.section(9)
        self.clear_stage()
        self.at("loses")
        self.play(FadeIn(self.score("line: all columns", RUN["all columns"]["error"], 1.6, GUESS)), FadeIn(self.score("simple guess", SIMPLE, 0.9, GOOD)), run_time=0.3)
        self.at("best")
        self.play(FadeIn(Text("not a bad method: bad columns", font_size=34).move_to([0, -0.9, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("solve", 1), ("guess", 2)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        t = Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])
        self.at("better")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.5)
        self.at("same")
        self.play(FadeIn(Text(f"still to beat: {SIMPLE:.0f}", font_size=32, color=GOOD).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

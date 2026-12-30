"""Classic Machine Learning, episode 1 — Beat the Average.

Render from the repo root:  ./render.sh classic-ml b01
Our numbers: code/b01_beat_the_average/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b01_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 1"
R = json.loads((Path(__file__).parent / "code/b01_beat_the_average/results.json").read_text())
E = {k: v["error"] for k, v in R["guesses"].items()}
H = R["by hour"]
KIND, RECENT, WEEK = "hour and kind of day", "hour and kind of day, last 8 weeks only", "same hour last week"
FIVE = next(s for s in R["storm"] if s["hour"] == 17)
CODE = """recent = hours[last_8_weeks]
groups = group_by(recent, "hour", "workday")
guess  = {g: mean(groups[g]) for g in groups}
error  = mean(abs(guess - truth))"""


class BaselineVideo(ClassicScene):
    VIDEO = "b01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.baseline, self.data, self.average, self.by_hour, self.too_low, self.forget, self.last_week, self.company, self.storm,
                  self.code, self.outro):
            f()

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = self.note("Bike forecast\n \nwrong by only 70 bikes an hour", GUESS, size=32).move_to([0, 0.9, 0])
        self.at("forecast")
        self.play(FadeIn(a[0]), FadeIn(a[1][0]), run_time=0.3)
        self.at("wrong")
        self.play(FadeIn(a[1][1]), run_time=0.3)
        self.at("good")
        self.play(FadeIn(Text("good?", font_size=44).move_to([0, -1.6, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def baseline(self):
        self.section(2)
        self.clear_stage()
        self.at("baseline")
        t = Text("baseline = a simple guess to compare with", font_size=34, color=GUESS).move_to([0, 2.4, 0])
        self.play(FadeIn(t), run_time=0.3)
        names = ("simple guess", "a line", "a tree", "many trees", "…")
        steps = VGroup(*[self.note(n, GUESS if i == 0 else GREY_B, w=2.1, size=20) for i, n in enumerate(names)])
        for i, s in enumerate(steps):
            s.move_to([-5.0 + 2.5 * i, -1.7 + 0.65 * i, 0])
        self.at("classic")
        self.play(LaggedStart(*[FadeIn(s, shift=0.2 * UP) for s in steps], lag_ratio=0.4), run_time=2.2)
        self.at("beat")
        self.play(FadeIn(Text("each one must beat the one before", font_size=26, color=GREY_A).move_to([0, -2.9, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def data(self):
        self.section(3)
        self.clear_stage()
        rows = [("day", "hour", "workday", "weather …", "bikes")]
        ex = [r for r in R["example week"] if r["day"] == "2012-10-03" and r["hour"] in (4, 8, 12, 17)]
        rows += [("3 Oct 2012", f"{r['hour']}:00", "yes", "…", str(r["bikes"])) for r in ex]
        X = (-4.6, -2.0, 0.2, 2.5, 4.8)
        table = VGroup(*[VGroup(*[Text(c, font_size=24, color=GREY_B if i == 0 else (TRUTH if j == 4 else WHITE)).move_to([X[j], 2.6 - 0.55 * i, 0]) for j, c in enumerate(r)])
                         for i, r in enumerate(rows)])
        line = Line([-5.8, 2.32, 0], [5.8, 2.32, 0], color=GREY_B, stroke_width=2)
        self.at("table")
        self.play(FadeIn(table), Create(line), FadeIn(data_credit()), run_time=0.4)
        w, y = 11.0, -1.3
        n_past, n_test = 619, 56
        past = Rectangle(width=w * n_past / 731, height=0.6, stroke_width=0, fill_color=GREY_D, fill_opacity=1).move_to([-5.5 + w * n_past / 731 / 2, y, 0])
        test = Rectangle(width=w * n_test / 731, height=0.6, stroke_width=0, fill_color=TRUTH, fill_opacity=1).next_to(past, RIGHT, buff=0)
        seal = Rectangle(width=w * 56 / 731, height=0.6, stroke_color=GREY_B, stroke_width=2).next_to(test, RIGHT, buff=0)
        self.at("past")
        self.play(FadeIn(past), FadeIn(Text("the past: January 2011 to September 2012", font_size=22).move_to(past)), run_time=0.3)
        self.at("test")
        self.play(FadeIn(test), FadeIn(seal), FadeIn(Text("test", font_size=20, color=TRUTH).next_to(test, UP, buff=0.12)),
                  FadeIn(Text("closed until episode 14", font_size=20, color=GREY_B).next_to(seal, DOWN, buff=0.12).align_to(seal, RIGHT)), run_time=0.3)
        self.at("290")
        self.play(FadeIn(Text(f"about {round(R['test mean'], -1):.0f} bikes an hour in the test weeks", font_size=26, color=TRUTH).move_to([-1.2, -2.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5: the day chart
    def average(self):
        self.section(4)
        self.clear_stage()
        self.ax, lab = self.day_axes()
        self.head = Text("workdays in the test weeks", font_size=24, color=GREY_A).move_to([0.3, 3.2, 0])
        key = VGroup(Text("truth", font_size=24, color=TRUTH), Text("guess", font_size=24, color=GUESS)).arrange(RIGHT, buff=0.6).move_to([4.6, 3.2, 0])
        self.play(FadeIn(self.ax), FadeIn(lab), FadeIn(self.head), FadeIn(key), FadeIn(self.curve(self.ax, H["truth"], TRUTH)), run_time=0.5)
        self.g = self.curve(self.ax, H["the average"], GUESS)
        self.at("181")
        self.play(Create(self.g), run_time=0.6)
        self.err = self.wrong(E["the average"])
        self.at("200")
        self.play(FadeIn(self.err), run_time=0.3)
        self.end_section()

    def wrong(self, e):
        return Text(f"all days: wrong by {e:.0f}", font_size=30, color=GUESS).move_to([0.6, 1.9, 0])

    def swap(self, name):
        g, err = self.curve(self.ax, H[name], GUESS), self.wrong(E[name])
        return g, err

    def by_hour(self):
        self.section(5)
        g, err = self.swap(KIND)
        self.at("four")
        dots = [Dot(self.ax.c2p(h, H["truth"][h]), color=WHITE, radius=0.1) for h in (4, 8)]
        self.play(FadeIn(dots[0], scale=2), run_time=0.3)
        self.at("eight", "8")
        self.play(FadeIn(dots[1], scale=2), run_time=0.3)
        self.at("average")
        self.play(FadeOut(self.g), FadeOut(self.err), Create(g), *[FadeOut(d) for d in dots], run_time=0.8)
        self.g, self.err = g, err
        self.at("118")
        self.play(FadeIn(err), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def too_low(self):
        self.section(6)
        gap = VGroup(*[Arrow(self.ax.c2p(h, H[KIND][h]), self.ax.c2p(h, H["truth"][h]), buff=0.04, color=BAD, stroke_width=5, max_tip_length_to_length_ratio=0.25) for h in (8, 12, 17, 19)])
        self.at("low")
        self.play(FadeIn(gap), run_time=0.3)
        self.at("growing")
        self.clear_stage(run_time=0.4)
        q = R["bikes per hour by quarter"]
        base = -2.2
        bars = VGroup()
        for i, (k, v) in enumerate(q.items()):
            b = Rectangle(width=1.05, height=v / 75, stroke_width=0, fill_color=GREY_C if "2011" in k else TRUTH, fill_opacity=0.9).move_to([-4.8 + 1.6 * i, base + v / 150, 0])
            bars.add(VGroup(b, Text(f"{v:.0f}", font_size=24).next_to(b, UP, buff=0.1), Text(k[5:] + "\n" + k[:4], font_size=20, color=GREY_B).next_to(b, DOWN, buff=0.12)))
        self.play(FadeIn(Text("bikes per hour, for each quarter of the past", font_size=26, color=GREY_A).move_to([0, 3.0, 0])), LaggedStart(*[FadeIn(b, shift=0.2 * UP) for b in bars], lag_ratio=0.1), run_time=0.9)
        self.at("first")
        self.play(*[b[0].animate.set_fill(BAD) for b in bars[:4]], run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def forget(self):
        self.section(7)
        self.clear_stage()
        self.ax, lab = self.day_axes()
        self.play(FadeIn(self.ax), FadeIn(lab), FadeIn(self.curve(self.ax, H["truth"], TRUTH)), FadeIn(self.curve(self.ax, H[KIND], GREY_C, dashed=True, width=3)),
                  FadeIn(Text("only the last eight weeks", font_size=26, color=GUESS).move_to([0.3, 3.2, 0])), run_time=0.4)
        g, err = self.swap(RECENT)
        self.at("8", "eight")
        self.play(Create(g), run_time=0.8)
        self.at("58")
        self.play(FadeIn(err), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-9: the scoreboard
    def last_week(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(Text("wrong by how many bikes an hour?", font_size=28, color=GREY_A).move_to([0, 3.1, 0])),
                  *[FadeIn(self.score(n, E[k], y, c)) for n, k, y, c in (("average of everything", "the average", 2.2, GREY_B), ("by hour and kind of day", KIND, 1.5, GREY_B),
                                                                            ("… only the last 8 weeks", RECENT, 0.8, GOOD))], run_time=0.4)
        self.at("62")
        self.play(FadeIn(self.score("same hour, one week ago", E[WEEK], 0.1, GUESS)), run_time=0.3)
        self.at("close")
        lo, hi = R["last week minus last 8 weeks"][1:]
        self.tie = Text("difference: 4, but it could be anything from −4 to 12", font_size=24, color=GREY_B).move_to([0, -0.8, 0])
        assert round(lo) == -4 and round(hi) == 12
        self.play(FadeIn(self.tie), run_time=0.3)
        self.end_section()

    def company(self):
        self.section(9)
        self.at("70")
        self.play(FadeOut(self.tie), FadeIn(self.score("the company says", 70, -0.6, BAD)), run_time=0.3)
        self.at("ask")
        self.play(FadeIn(Text("How good is the simplest guess?", font_size=34, color=GUESS).move_to([0, -2.1, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def storm(self):
        self.section(10)
        self.clear_stage()
        self.at("october")
        self.play(FadeIn(Text("30 October 2012, 5 in the afternoon", font_size=30, color=GREY_A).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("807", "eight")
        self.play(FadeIn(self.score("our guess", FIVE["guess"], 0.9, GUESS, top=850)), run_time=0.3)
        self.at("124")
        self.play(FadeIn(self.score("truth", FIVE["bikes"], 0.1, TRUTH, top=850)), run_time=0.3)
        self.at("weather")
        self.play(FadeIn(Text("the average doesn't know the weather", font_size=28).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def code(self):
        self.section(11)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("groups", 1), ("guess", 2)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        t = Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])
        self.at("line")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.5)
        self.at("58")
        self.play(FadeIn(Text("to beat: 58", font_size=32, color=GOOD).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

"""Classic Machine Learning, episode 3 — Give It Better Columns.

Render from the repo root:  ./render.sh classic-ml b03
Our numbers: code/b03_better_columns/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b03_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 3"
R = json.loads((Path(__file__).parent / "code/b03_better_columns/results.json").read_text())
T = R["test"]
BEST = "weather for each part of the day"
ROWS = [("simple guess (episode 1)", "simple guess", GOOD), ("the raw columns", "raw columns", GREY_B), ("each hour a column", "each hour its own column", GUESS),
        ("… on workdays, free days", "hours of workdays and free days", GUESS), ("… and growth for each", "growth for each hour", GUESS), ("… and weather by time", BEST, GUESS)]
CODE = """H = one_column_for_each(hour, kind_of_day)    # 48
G = H * date                                  # growth
W = weather * part_of_day
w = solve([H, G, W], bikes)                   # as before"""


class ColumnsVideo(ClassicScene):
    VIDEO = "b03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.hours, self.kinds, self.growth, self.weather, self.curve_now, self.rain, self.forgetting, self.trial, self.limits, self.code, self.outro):
            f()

    def row(self, i, y, top=200):
        name, key, color = ROWS[i]
        return self.score(name, T[key]["error"], y, color, top=top)

    def small(self, i):
        """The running score at the bottom of the screen."""
        return self.row(i, -3.2)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        self.at("lost")
        self.play(FadeIn(self.row(1, 1.9)), FadeIn(self.row(0, 1.2)), run_time=0.3)
        a, b = self.note("the method", GREY_B, w=3.6, size=30).move_to([-2.6, -0.7, 0]), self.note("the table", GUESS, w=3.6, size=30).move_to([2.6, -0.7, 0])
        self.at("method")
        self.play(FadeIn(a), FadeIn(Text("stays the same", font_size=24, color=GREY_B).next_to(a, DOWN, buff=0.2)), run_time=0.3)
        self.at("table")
        self.play(FadeIn(b), FadeIn(Text("gets better", font_size=24, color=GUESS).next_to(b, DOWN, buff=0.2)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def hours(self):
        self.section(2)
        self.clear_stage()
        rows = (7, 8, 9, 17)
        head = lambda xs, ts: VGroup(*[Text(t, font_size=22, color=GREY_B).move_to([x, 2.7, 0]) for x, t in zip(xs, ts)])
        left = VGroup(head([-5.2], ["hour"]), *[Text(str(h), font_size=28).move_to([-5.2, 2.0 - 0.65 * i, 0]) for i, h in enumerate(rows)])
        self.at("number")
        self.play(FadeIn(left), run_time=0.3)
        xs = [-2.6, -1.4, -0.2, 1.0, 2.2, 3.4, 4.6]
        cols = ["…", "7", "8", "9", "…", "17", "…"]
        cells = VGroup(head(xs, cols), *[Text("·" if c == "…" else ("1" if c == str(h) else "0"), font_size=28, color=GUESS if c == str(h) else GREY_C, weight=BOLD if c == str(h) else NORMAL)
                                         .move_to([x, 2.0 - 0.65 * i, 0]) for i, h in enumerate(rows) for x, c in zip(xs, cols)])
        self.at("own")
        self.play(FadeIn(Arrow([-4.6, 1.0, 0], [-3.2, 1.0, 0], buff=0, color=GREY_B)), FadeIn(cells), run_time=0.4)
        self.at("weight")
        self.play(FadeIn(Text("24 columns, 24 weights", font_size=28, color=GUESS).move_to([0.6, -1.2, 0])), run_time=0.3)
        self.at("155")
        self.play(FadeIn(self.row(1, -2.2)), run_time=0.3)
        self.at("110")
        self.play(FadeIn(self.row(2, -2.9)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def kinds(self):
        self.section(3)
        self.clear_stage()
        ax, lab = self.day_axes(height=3.7, center=(0.3, 0.2, 0))
        self.play(FadeIn(ax), FadeIn(lab), run_time=0.3)
        self.at("work", "workdays")
        self.play(Create(self.curve(ax, R["truth by hour"], TRUTH)), FadeIn(Text("workdays", font_size=26, color=TRUTH).move_to([-1.2, 3.1, 0])), run_time=0.7)
        self.at("free")
        self.play(Create(self.curve(ax, R["truth by hour, free days"], GREEN_C)), FadeIn(Text("free days", font_size=26, color=GREEN_C).move_to([1.6, 3.1, 0])), run_time=0.7)
        self.at("48", "forty")
        self.play(FadeIn(Text("24 + 24 = 48 columns", font_size=26, color=GUESS).move_to([0.3, -2.55, 0])), run_time=0.3)
        self.at("88", "eighty")
        self.play(FadeIn(self.small(3)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def growth(self):
        self.section(4)
        self.clear_stage()
        G = R["growth in 100 days, workday"]
        self.at("growth")
        self.play(FadeIn(Text("growth in 100 days, on workdays (from the weights)", font_size=26, color=GREY_A).move_to([0, 3.0, 0])), run_time=0.3)
        L = {h: self.score(f"{h}:00", max(G[h], 0), y, GUESS, top=80) for h, y in (("8", 2.0), ("17", 1.3), ("12", 0.6), ("3", -0.1))}
        for h, m in L.items():
            m[3].become(Text(f"{G[h]:+.0f}".replace("-", "−"), font_size=28).move_to(m[3], aligned_edge=LEFT))
        self.at("68")
        self.play(FadeIn(L["8"]), run_time=0.3)
        self.play(FadeIn(L["17"]), FadeIn(L["12"]), run_time=0.3)
        self.at("three", "3")
        self.play(FadeIn(L["3"]), run_time=0.3)
        self.at("52")
        self.play(FadeIn(self.row(4, -1.6)), run_time=0.3)
        self.at("beat")
        self.play(FadeIn(self.row(0, -2.3)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def weather(self):
        self.section(5)
        self.clear_stage()
        W = R["rain"]
        self.at("rain")
        self.play(FadeIn(Text("light rain or snow: how many bikes the line takes away", font_size=26, color=GREY_A).move_to([0, 3.0, 0])), run_time=0.3)
        L = VGroup(*[self.score(n, -W[k], 2.1 - 0.68 * i, TRUTH, top=120) for i, (n, k) in enumerate((("0 to 6", "night"), ("6 to 10", "morning"), ("10 to 16", "midday"), ("16 to 20", "afternoon"), ("20 to 24", "evening")))])
        self.at("night")
        self.play(FadeIn(L[0]), run_time=0.3)
        self.at("late")
        self.play(FadeIn(L[1:]), run_time=0.4)
        self.at("100")
        self.play(L[3][1].animate.set_fill(BAD), run_time=0.2)
        self.at("48", "forty")
        self.play(FadeIn(self.row(5, -2.3)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def curve_now(self):
        self.section(6)
        self.clear_stage()
        ax, lab = self.day_axes()
        key = VGroup(Text("truth", font_size=24, color=TRUTH), Text("now", font_size=24, color=GUESS), Text("episode 2", font_size=24, color=GREY_B)).arrange(RIGHT, buff=0.5).move_to([3.4, 3.2, 0])
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(key), FadeIn(Text("workdays in the test weeks", font_size=24, color=GREY_A).move_to([-2.4, 3.2, 0])),
                  FadeIn(self.curve(ax, R["truth by hour"], TRUTH)), FadeIn(self.curve(ax, T["raw columns"]["by hour"], GREY_C, dashed=True, width=3)), run_time=0.4)
        self.at("method")
        self.play(Create(self.curve(ax, T[BEST]["by hour"], GUESS)), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def rain(self):
        self.section(7)
        self.clear_stage()
        W, D = R["rain hours"], R["dry hours"]
        self.at("rain")
        self.play(FadeIn(Text(f"test hours with rain or snow ({W['n']})", font_size=26, color=GREY_A).move_to([0, 2.8, 0])), run_time=0.3)
        self.at("129")
        self.play(FadeIn(self.score("simple guess", W["simple guess"], 2.0, GOOD)), run_time=0.3)
        self.at("68")
        self.play(FadeIn(self.score("our line", W[BEST], 1.3, GUESS)), run_time=0.3)
        self.play(FadeIn(Text(f"all other hours ({D['n']:,})", font_size=26, color=GREY_A).move_to([0, 0.1, 0])), FadeIn(self.score("simple guess", D["simple guess"], -0.7, GOOD)),
                  FadeIn(self.score("our line", D[BEST], -1.4, GUESS)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def forgetting(self):
        self.section(8)
        self.clear_stage()
        self.at("forget")
        self.play(FadeIn(Text("our line, learning from …", font_size=28, color=GREY_A).move_to([0, 2.3, 0])), run_time=0.3)
        self.play(FadeIn(self.score("the whole past", T[BEST]["error"], 1.4, GUESS)), run_time=0.2)
        self.at("66")
        self.play(FadeIn(self.score("only the last 8 weeks", T["side test: everything, last 8 weeks"]["error"], 0.7, BAD)), run_time=0.3)
        self.at("useful")
        self.play(FadeIn(Text("growth has its own columns: old data helps again", font_size=28, color=GUESS).move_to([0, -0.9, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def trial(self):
        self.section(9)
        self.clear_stage()
        parts = (("learn", 4.8, GREY_D), ("try", 2.2, GUESS), ("test", 2.2, TRUTH), ("closed", 2.2, None))
        x, g = -5.7, {}
        for n, w, c in parts:
            b = Rectangle(width=w, height=0.9, stroke_width=2 if c is None else 0, stroke_color=GREY_B, fill_color=c or BLACK, fill_opacity=0.9 if c else 0).move_to([x + w / 2, 1.0, 0])
            g[n] = VGroup(b, Text(n, font_size=26, color=BLACK if n in ("try", "test") else WHITE).move_to(b))
            x += w
        self.at("columns")
        self.play(FadeIn(g["learn"]), FadeIn(g["test"]), FadeIn(g["closed"]), run_time=0.3)
        self.at("tried")
        self.play(FadeIn(g["try"]), FadeIn(Text("choose the columns here", font_size=24, color=GUESS).next_to(g["try"], DOWN, buff=0.25)), run_time=0.3)
        self.at("opened")
        self.play(FadeIn(Text("open only at the end", font_size=24, color=TRUTH).next_to(g["test"], UP, buff=0.25)), run_time=0.3)
        self.at("otherwise")
        q = R["trial"]
        self.play(FadeIn(Text(f"on the trial weeks: simple guess {q['simple guess']:.0f}, our line {q[BEST]:.0f}", font_size=26, color=GREY_A).move_to([0, -1.4, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def limits(self):
        self.section(10)
        self.clear_stage()
        a = self.note("our test:\nthe real weather\nof each hour", GUESS, w=4.6, size=28).move_to([-3.0, 0.5, 0])
        b = self.note("real life:\nonly a weather\nforecast", GREY_B, w=4.6, size=28).move_to([3.0, 0.5, 0])
        self.at("real")
        self.play(FadeIn(a), run_time=0.3)
        self.at("life")
        self.play(FadeIn(b), run_time=0.3)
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
        for w, i in (("again", 1), ("weather", 2), ("old", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        t = Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])
        self.at("good")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.5)
        self.at("zero")
        self.play(FadeIn(Text(f"to beat from now on: {T[BEST]['error']:.0f}", font_size=32, color=GOOD).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

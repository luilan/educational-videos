"""Classic Machine Learning, episode 14 — The Whole Scoreboard (finale).

Render from the repo root:  ./render.sh classic-ml b14
Our numbers: code/b14_scoreboard/rehearsal.json, results.json and why.json.
"""
import json
from pathlib import Path

from manim import *

from common import finish
from intro import play_token_intro
from b14_script import TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 14"
HERE = Path(__file__).parent / "code/b14_scoreboard"
OLD, NEW, WHY = (json.loads((HERE / f"{n}.json").read_text()) for n in ("rehearsal", "results", "why"))
O, N, W = {k: v["error"] for k, v in OLD["methods"].items()}, {k: v["error"] for k, v in NEW["methods"].items()}, WHY["groups"]
LLM, NET = "bigger language model", PURPLE_B
COLOR = {"simple guess": GREY_B, "line, better columns": TRUTH, "boosting": ORANGE, "forest": GOOD, "network": NET, "forest and network": TEAL_C, LLM: GUESS}


class ScoreboardVideo(ClassicScene):
    VIDEO = "b14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.rules, self.expect, self.closed, self.winner, self.weeks, self.thanksgiving, self.dates, self.memory, self.help, self.which, self.end):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def row(self, name, v, y, color=None, rng=None, top=130):
        m = self.score(name, v, y, color or COLOR[name], top=top)
        if rng:
            a, b = (m[0].get_left()[0] + 5.4 * x / top for x in rng)
            m.add(VGroup(Line([a, y, 0], [b, y, 0], stroke_width=3), *[Line([x, y - 0.1, 0], [x, y + 0.1, 0], stroke_width=3) for x in (a, b)]))
        return m

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("methods")
        names = ("averages", "straight lines", "a tree", "a forest", "boosting", "a network", "a language model")
        g = VGroup(*[self.note(n, c, size=24) for n, c in zip(names, (GREY_B, TRUTH, GOOD, GOOD, ORANGE, NET, GUESS))])
        VGroup(VGroup(*g[:4]).arrange(RIGHT, buff=0.35), VGroup(*g[4:]).arrange(RIGHT, buff=0.35)).arrange(DOWN, buff=0.35).move_to([0, 2.0, 0])
        self.play(FadeIn(g), FadeIn(data_credit()), run_time=0.4)
        self.at("eight", "8")
        box = Rectangle(width=2.6, height=1.0, stroke_width=3, color=GUESS, fill_color=GREY_D, fill_opacity=0.8).move_to([4.2, -0.7, 0])
        known = Rectangle(width=8.2, height=1.0, stroke_width=0, fill_color=TRUTH, fill_opacity=0.5).next_to(box, LEFT, buff=0.1)
        self.play(FadeIn(known), FadeIn(Text("January 2011 to 5 November 2012", font_size=24).move_to(known)), FadeIn(box), run_time=0.3)
        self.at("closed")
        lab = Text("closed", font_size=26, color=GUESS).move_to(box)
        self.play(FadeIn(lab), FadeIn(Text("6 Nov to 31 Dec", font_size=22, color=GREY_A).next_to(box, DOWN, buff=0.2)), run_time=0.3)
        self.at("open")
        self.play(box.animate.set_fill(GUESS, 0.9), Transform(lab, Text("open", font_size=26, color=BLACK).move_to(box)), run_time=0.4)
        self.end_section()

    def rules(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        for w, t, y, c in (("method", "1.  Write down every method and every setting", 2.0, WHITE), ("online", "2.  Put the plan online", 1.0, WHITE), ("open", "3.  Open the closed weeks, once", 0.0, GUESS), ("all", "All learn from everything before 6 November 2012.", -1.4, GREY_A)):
            self.at(w)
            self.play(FadeIn(Text(t, font_size=32, color=c).move_to([0, y, 0]).align_to([-4.8, 0, 0], LEFT)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-5
    def expect(self):
        self.section(3)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("old test weeks: wrong by, in bikes per hour")), run_time=0.2)
        for i, (w, n) in enumerate((("58", "simple guess"), ("48", "line, better columns"), ("45", "boosting"), ("41", "forest"), ("39", "forest and network"))):
            self.at(w)
            self.play(FadeIn(self.row(n, O[n], 2.2 - 0.75 * i)), run_time=0.3)
        self.at("expected")
        self.play(FadeIn(Text("our bet, written down before", font_size=30, color=GUESS).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def closed(self):
        self.section(4)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("closed weeks: wrong by, in bikes per hour")), run_time=0.2)
        ranges = {k: v["range"] for k, v in NEW["methods"].items()}
        for i, (w, n) in enumerate((("108", "simple guess"), ("68", "line, better columns"), ("58", "forest and network"), ("58", "forest"), ("57", "boosting"))):
            self.at(w)
            m = self.row(n, N[n], 2.2 - 0.75 * i, rng=ranges[n])
            self.play(FadeIn(m), FadeIn(Text(f"(old: {O[n]:.0f})", font_size=20, color=GREY_B).next_to(m[3], RIGHT, buff=0.25)), run_time=0.3)
        self.at("worse")
        self.end_section()

    def winner(self):
        self.section(5)
        self.at("35")
        m = self.row(LLM, N[LLM], -1.55, rng=NEW["methods"][LLM]["range"])
        self.play(FadeIn(m), run_time=0.3)
        self.at("wins")
        self.play(Create(SurroundingRectangle(m, color=GUESS, buff=0.12)), FadeIn(Text("white lines: 95% range over days", font_size=20, color=GREY_B).move_to([0, -2.4, 0])), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def weeks(self):
        self.section(6)
        self.clear_stage(run_time=0.3)
        ax = Axes(x_range=[0, 8, 1], y_range=[0, 130, 20], x_length=11, y_length=4.4, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0.2, -0.1, 0])
        F, L = ([W[f"week {i}"][k][0] for i in range(1, 9)] for k in ("forest", LLM))
        self.at("weeks")
        def bars(v, dx, c):
            return VGroup(*[Rectangle(width=0.5, height=ax.c2p(0, x)[1] - ax.c2p(0, 0)[1], stroke_width=0, fill_color=c, fill_opacity=0.9).move_to(ax.c2p(i + 0.5, 0) + dx * RIGHT, aligned_edge=DOWN) for i, x in enumerate(v)])
        f, l = bars(F, -0.27, GOOD), bars(L, 0.27, GUESS)
        num = VGroup(*[Text(f"{x:.0f}", font_size=20).next_to(b, UP, buff=0.08) for g, v in ((f, F), (l, L)) for b, x in zip(g, v)])
        start = ("6 Nov", "13 Nov", "20 Nov", "27 Nov", "4 Dec", "11 Dec", "18 Dec", "25 Dec")
        days = VGroup(*[Text(t, font_size=20, color=GREY_B).next_to(ax.c2p(i + 0.5, 0), DOWN, buff=0.15) for i, t in enumerate(start)])
        key = VGroup(Text("forest", font_size=24, color=GOOD), Text("language model", font_size=24, color=GUESS)).arrange(RIGHT, buff=0.6).move_to([-2.6, 2.5, 0])
        self.play(FadeIn(ax), FadeIn(days), FadeIn(key), FadeIn(self.title("wrong by, for each week")), FadeIn(f), FadeIn(l), FadeIn(num), run_time=0.5)
        self.at("three", "3")
        box = lambda i: SurroundingRectangle(VGroup(f[i], l[i], num[i], num[8 + i], days[i]), color=BAD, buff=0.1)
        self.play(*[Create(box(i)) for i in (2, 6, 7)], run_time=0.4)
        self.at("thanksgiving")
        self.play(FadeIn(Text("Thanksgiving", font_size=22, color=BAD).next_to(days[2], DOWN, buff=0.25)), run_time=0.3)
        self.at("weeks")
        self.play(FadeIn(Text("Christmas", font_size=22, color=BAD).next_to(VGroup(days[6], days[7]), DOWN, buff=0.25)), run_time=0.3)
        self.end_section()

    def thanksgiving(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        ix = [i for i, h in enumerate(NEW["hours"]) if h[0] == "2012-11-22"]
        v = lambda k: [NEW["methods"][k]["guesses"][i] for i in ix]
        ax, lab = self.day_axes(top=650)
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(self.title("Thanksgiving, 22 November 2012")), run_time=0.2)
        self.at("forest")
        self.play(Create(self.curve(ax, v("forest"), GOOD)), FadeIn(Text("forest", font_size=26, color=GOOD).move_to([-2.9, 1.6, 0])), run_time=0.6)
        self.at("stayed")
        self.play(Create(self.curve(ax, [NEW["truth"][i] for i in ix], TRUTH)), FadeIn(Text("truth", font_size=26, color=TRUTH).move_to([-2.9, 1.1, 0])), run_time=0.6)
        self.at("language")
        self.play(Create(self.curve(ax, v(LLM), GUESS)), FadeIn(Text("language model", font_size=26, color=GUESS).move_to([-2.9, 0.6, 0])), run_time=0.6)
        self.at("never")
        self.play(FadeIn(Text("the table says only: workday = 0", font_size=24, color=GREY_A).move_to([3.6, 2.4, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-10
    def dates(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        self.at("hide")
        cols = VGroup(*[self.note(t, c, size=22) for t, c in (("temperature", GREY_B), ("humidity", GREY_B), ("wind", GREY_B), ("weather", GREY_B), ("workday", GREY_B), ("hour", GREY_B), ("month", BAD), ("day number", BAD))]).arrange(RIGHT, buff=0.15)
        cols.scale_to_fit_width(12.6).move_to([0, 2.2, 0])
        self.play(FadeIn(cols), run_time=0.3)
        self.at("number")
        self.play(*[Create(Cross(c, stroke_color=BAD, stroke_width=4)) for c in cols[6:]], run_time=0.3)
        self.at("35")
        self.play(FadeIn(self.row("language model", N[LLM], 0.8, GUESS)), run_time=0.3)
        self.at("53")
        self.play(FadeIn(self.row("without the date", WHY["no date"]["error"], 0.05, GUESS)), run_time=0.3)
        self.at("almost")
        self.play(FadeIn(self.row("boosting", N["boosting"], -0.9)), FadeIn(self.row("forest", N["forest"], -1.65)), run_time=0.3)
        self.end_section()

    def memory(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        self.at("remember")
        self.play(FadeIn(Text("Does it remember a public table?", font_size=34, color=BAD).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("multiply")
        self.play(FadeIn(self.row("normal", N[LLM], 1.0, GUESS)), run_time=0.3)
        self.at("stays")
        self.play(FadeIn(self.row("all bikes × 1.7", WHY["times 1.7"]["error"], 0.25, GUESS)), run_time=0.3)
        self.at("repeat")
        self.play(FadeIn(Text("It doesn't just repeat numbers.", font_size=30, color=GOOD).move_to([0, -0.9, 0])), run_time=0.3)
        self.at("sure")
        self.play(FadeIn(Text("Has it seen the table before? We don't know.", font_size=30, color=GUESS).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def help(self):
        self.section(10)
        self.clear_stage(run_time=0.3)
        H = WHY["with a holiday column"]
        self.at("column")
        self.play(FadeIn(self.note("new column:  holiday time?  1 or 0", TRUTH, size=30).move_to([0, 2.4, 0])), run_time=0.3)
        self.at("network")
        self.play(FadeIn(self.row("network", N["network"], 1.1)), run_time=0.3)
        self.at("51")
        self.play(FadeIn(self.row("with holidays", H["network"]["error"], 0.4, NET)), run_time=0.3)
        self.at("forest")
        self.play(FadeIn(self.row("forest", N["forest"], -0.6)), FadeIn(self.row("with holidays", H["forest"]["error"], -1.3, GOOD)), run_time=0.3)
        self.at("one", "1")
        self.play(FadeIn(Text("only one Christmas to learn from", font_size=28, color=GUESS).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def which(self):
        self.section(11)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("Which one would you use?")), run_time=0.2)
        M = NEW["methods"]
        cents = 100 * NEW["language models"][LLM]["cost"] / NEW["days"]
        rows = (("simple", "simple guess", "48 numbers. Always start here."), ("line", "line, better columns", f"{M['line, better columns']['numbers']} numbers, {M['line, better columns']['seconds']:.1f} seconds. Easy to read."),
                ("forest", "forest", f"strong with the plain table, {M['forest']['seconds'] / 60:.0f} minutes"), ("boosting", "boosting", f"strong with the plain table, {M['boosting']['seconds']:.0f} seconds"),
                ("language", LLM, f"knows about the world, {cents:.0f} US cents a day"))
        for i, (w, n, t) in enumerate(rows):
            self.at(w)
            y = 2.0 - 0.85 * i
            self.play(FadeIn(Text(n.replace(", better columns", ""), font_size=28, color=COLOR[n]).move_to([0, y, 0]).align_to([-1.9, 0, 0], RIGHT)), FadeIn(Text(t, font_size=26).move_to([0, y, 0]).align_to([-1.4, 0, 0], LEFT)), run_time=0.3)
        self.at("costs")
        self.play(FadeIn(Text("times: our simple Python code, one processor core", font_size=20, color=GREY_B).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    def end(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        for k, (w, t) in enumerate((("compare", "Compare with a simple guess."), ("later", "Test on later weeks, not on random rows."), ("closed", "Keep one test closed until the end."))):
            self.at(w)
            self.play(FadeIn(Text(f"{k + 1}.  {t}", font_size=36).move_to([0, 2.3 - 0.95 * k, 0]).align_to([-4.6, 0, 0], LEFT)), run_time=0.3)
        self.at("classic")
        self.play(FadeIn(Text("Classic Machine Learning: all 14 episodes, with code and study guides", font_size=25, color=YELLOW).move_to([0, -1.2, 0])), FadeIn(study_footer()), run_time=0.5)
        self.end_section()
        finish(self, hold=1.5)

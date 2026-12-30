"""Classic Machine Learning, episode 9 — Ask a Crowd.

Render from the repo root:  ./render.sh classic-ml b09
Our numbers: code/b09_ask_a_crowd/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b09_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 9"
R = json.loads((Path(__file__).parent / "code/b09_ask_a_crowd/results.json").read_text())
T, N, X = R["test"], R["by number of trees"], R["example"]
CODE = """for seed in range(200):
    rows = random_draw(hours)               # with repeats
    trees.append(tree(rows, columns=6))     # 6 of 8 columns
guess = mean([t.guess(new) for t in trees])"""


class ForestVideo(ClassicScene):
    VIDEO = "b09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.same, self.rows, self.columns, self.hour, self.weeks, self.more, self.board, self.limits, self.code, self.outro):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def little(self, x, y, color=GOOD, s=1.0, flip=False):
        """A small drawing of a tree: a question, two questions, four answers."""
        p = [np.array(v, float) * s for v in ([0, 0.7, 0], [-0.45, 0.1, 0], [0.45, 0.1, 0], [-0.7, -0.5, 0], [-0.2, -0.5, 0], [0.2, -0.5, 0], [0.7, -0.5, 0])]
        if flip:
            p[3:5] = [p[1] + np.array([0, -0.6, 0]) * s] * 2
        g = VGroup(*[Line(p[a], p[b], color=GREY_B, stroke_width=2) for a, b in ((0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6))], *[Dot(q, radius=0.09 * s ** 0.5, color=color) for q in p])
        return g.move_to([x, y, 0])

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("jar")
        jar = RoundedRectangle(width=2.6, height=3.2, corner_radius=0.4, color=GREY_B, stroke_width=4)
        rng = np.random.default_rng(3)
        sweets = VGroup(*[Dot([-1.05 + 0.3 * (i % 8) + rng.uniform(-.05, .05), -1.35 + 0.3 * (i // 8) + rng.uniform(-.05, .05), 0], radius=0.13, color=[BAD, GOOD, GUESS, TRUTH][rng.integers(4)]) for i in range(64)])
        self.play(FadeIn(VGroup(jar, sweets).move_to([-3.8, 0.6, 0])), run_time=0.3)
        self.at("high")
        self.play(FadeIn(Text("90: too high", font_size=32, color=BAD).move_to([2.4, 1.8, 0])), run_time=0.2)
        self.at("low")
        self.play(FadeIn(Text("40: too low", font_size=32, color=BAD).move_to([2.4, 1.0, 0])), run_time=0.2)
        self.at("average")
        self.play(FadeIn(Text("average: 65", font_size=36, color=GUESS).move_to([2.4, 0.0, 0])), run_time=0.2)
        self.at("cancel")
        self.play(FadeIn(Text("(in the jar: 64)", font_size=28, color=GREY_A).move_to([2.4, -0.7, 0])), run_time=0.2)
        self.at("can")
        self.play(FadeIn(data_credit()), FadeIn(Text("Can we do this with trees?", font_size=34, color=GOOD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def same(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        self.at("five", "5")
        v = R["identical trees"]
        ts = VGroup(*[self.little(-4.8 + 2.4 * i, 1.6, s=1.3) for i in range(5)])
        self.play(FadeIn(ts), run_time=0.3)
        self.at("average")
        self.play(*[FadeIn(Text(f"{v['one']:.0f}", font_size=30).move_to([-4.8 + 2.4 * i, 0.2, 0])) for i in range(5)], run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(Text(f"all five together: {v['five']:.0f}", font_size=34, color=BAD).move_to([0, -0.9, 0])), run_time=0.3)
        self.at("copies")
        self.play(FadeIn(Text("(wrong by how many bikes an hour, test weeks)", font_size=22, color=GREY_B).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-4
    def rows(self):
        self.section(3)
        self.clear_stage(run_time=0.3)
        self.at("own")
        self.play(FadeIn(self.title("each tree gets its own hours")), run_time=0.2)
        rng = np.random.default_rng(11)
        top = VGroup(*[Square(0.62, color=GREY_B, stroke_width=2).move_to([-3.5 + 0.7 * i, 2.1, 0]) for i in range(12)])
        self.play(FadeIn(top), *[FadeIn(Text(str(i + 1), font_size=22).move_to(s)) for i, s in enumerate(top)], FadeIn(Text("the table", font_size=22, color=GREY_B).move_to([-5.4, 2.1, 0])), run_time=0.3)
        self.at("draw")
        for k in range(3):
            d = sorted(rng.integers(0, 12, 12))
            g = VGroup(Text(f"tree {k + 1}", font_size=22, color=GOOD).move_to([-5.4, 0.7 - 1.0 * k, 0]))
            for i, v in enumerate(d):
                q = Square(0.62, color=GUESS if d.count(v) > 1 else TRUTH, stroke_width=2).move_to([-3.5 + 0.7 * i, 0.7 - 1.0 * k, 0])
                g.add(q, Text(str(v + 1), font_size=22).move_to(q))
            self.play(FadeIn(g), run_time=0.4)
        self.at("twice")
        self.play(FadeIn(Text("yellow = drawn more than once", font_size=22, color=GUESS).move_to([-2.6, -2.2, 0])), run_time=0.2)
        self.at("37")
        self.play(FadeIn(Text(f"never seen: {100 * R['hours a tree never sees']:.0f}% of the hours", font_size=30, color=BAD).move_to([0, -2.9, 0])), run_time=0.3)
        self.end_section()

    def columns(self):
        self.section(4)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("each question gets its own choice of columns")), run_time=0.2)
        names = ("temperature", "humidity", "wind", "weather", "workday", "hour", "month", "day number")
        rng = np.random.default_rng(4)
        self.at("choose")
        for k in range(3):
            pick = set(rng.choice(8, R["columns at each question"], replace=False))
            g = VGroup(Text(f"question {k + 1}", font_size=22, color=GOOD).move_to([-5.9, 1.9 - 1.0 * k, 0]))
            words = VGroup(*[Text(n, font_size=20) for n in names]).arrange(RIGHT, buff=0.25).move_to([-4.8, 1.9 - 1.0 * k, 0], aligned_edge=LEFT)
            for i in range(8):
                on = i in pick
                g.add(words[i].set_color(WHITE if on else GREY_D))
                if not on:
                    g.add(Line(g[-1].get_left(), g[-1].get_right(), color=BAD, stroke_width=3))
            self.play(FadeIn(g), run_time=0.4)
        self.at("even")
        self.play(FadeIn(VGroup(*[self.little(-5.6 + 1.6 * i, -1.8, s=0.95, color=[GOOD, GUESS, TRUTH, BAD][i % 4], flip=i % 3 == 1) for i in range(8)])), run_time=0.4)
        self.at("this")
        self.play(FadeIn(Text("random forest", font_size=36, color=GUESS).move_to([0, -3.1, 0])), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def hour(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("Wednesday, 19 September 2012, 17:00")), run_time=0.2)
        x = lambda v: -5.6 + 11.2 * (v - 650) / 350
        ax = VGroup(Line([x(650), -0.4, 0], [x(1000), -0.4, 0], color=GREY_B), *[Text(str(v), font_size=20, color=GREY_B).move_to([x(v), -0.8, 0]) for v in (700, 800, 900, 1000)])
        self.play(FadeIn(ax), run_time=0.2)
        seen, dots = {}, []
        for v in X["trees"]:
            seen[v] = seen.get(v, 0) + 1
            dots.append((v, Dot([x(v), -0.4 + 0.35 * seen[v], 0], radius=0.13, color=GOOD)))
        lo, hi = min(X["trees"]), max(X["trees"])
        for w, v in ((("683", "six"), lo), (("968", "nine"), hi)):
            self.at(*w)
            self.play(*[FadeIn(d) for u, d in dots if u == v], FadeIn(Text(f"{v:.0f}", font_size=26, color=GOOD).move_to([x(v), 0.75, 0])), run_time=0.3)
        self.at("average")
        self.play(*[FadeIn(d) for u, d in dots if u not in (lo, hi)], FadeIn(Text("(12 of the 200 trees)", font_size=22, color=GREY_B).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("858")
        self.play(FadeIn(Line([x(X["forest"]), -1.1, 0], [x(X["forest"]), 1.1, 0], color=GUESS, stroke_width=5)), FadeIn(Text(f"forest: {X['forest']:.0f}", font_size=30, color=GUESS).move_to([x(X["forest"]) - 1.3, -1.6, 0])), run_time=0.3)
        self.at("886")
        self.play(FadeIn(Line([x(X["truth"]), -1.1, 0], [x(X["truth"]), 1.1, 0], color=TRUTH, stroke_width=5)), FadeIn(Text(f"truth: {X['truth']:.0f}", font_size=30, color=TRUTH).move_to([x(X["truth"]) + 1.3, -1.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def weeks(self):
        self.section(6)
        self.clear_stage(run_time=0.3)
        ax = Axes(x_range=[0, np.log10(200), 1], y_range=[30, 70, 10], x_length=9.0, y_length=4.2, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0.2, 0, 0])
        at = lambda n, v: ax.c2p(np.log10(n), v)
        self.ax, self.pt = ax, at
        lab = VGroup(*[Text(str(n), font_size=20, color=GREY_B).next_to(at(n, 30), DOWN, buff=0.15) for n in (1, 10, 50, 200)], *[Text(str(v), font_size=20, color=GREY_B).next_to(at(1, v), LEFT, buff=0.15) for v in (40, 50, 60)],
                     Text("number of trees", font_size=22, color=GREY_B).next_to(ax.c2p(1.15, 30), DOWN, buff=0.5))
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(self.title("test weeks: wrong by how many bikes an hour?")), FadeIn(Text("(the scale starts at 30)", font_size=18, color=GREY_B).move_to([0, 2.7, 0])), run_time=0.3)
        v = N["1"]
        self.at("66")
        self.play(FadeIn(Dot(at(1, v), radius=0.12, color=BAD)), FadeIn(Text(f"one tree: {v:.0f}", font_size=26, color=BAD).next_to(at(1, v), RIGHT, buff=0.3)), run_time=0.3)
        self.at("simple")
        s = T["simple guess"]["error"]
        self.play(FadeIn(DashedLine(at(1, s), at(200, s), color=GREY_B, stroke_width=3)), FadeIn(Text(f"simple average: {s:.0f}", font_size=24, color=GREY_A).next_to(at(120, s), UP, buff=0.12).shift(0.6 * LEFT)), run_time=0.3)
        self.at("44")
        ns = [int(n) for n in N]
        self.play(Create(VMobject(color=GOOD, stroke_width=5).set_points_as_corners([at(n, N[str(n)]) for n in ns])), run_time=0.7)
        self.play(FadeIn(Text(f"{N['10']:.0f}", font_size=28, color=GOOD).next_to(at(10, N["10"]), UR, buff=0.12)), run_time=0.15)
        self.at("41")
        self.play(FadeIn(Dot(at(200, N["200"]), radius=0.12, color=GOOD)), FadeIn(Text(f"{N['200']:.0f}", font_size=34, color=GOOD).next_to(at(200, N["200"]), RIGHT, buff=0.2)), run_time=0.3)
        self.end_section()

    def more(self):
        self.section(7)
        self.at("flat")
        self.play(FadeIn(Text("flat, not worse", font_size=28, color=GUESS).move_to(self.pt(90, 47))), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-9
    def board(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("test weeks: wrong by how many bikes an hour?")), run_time=0.2)
        self.at("48")
        self.play(FadeIn(self.score("line, columns by hand", T["line, better columns"]["error"], 1.1, TRUTH, top=70)), run_time=0.3)
        self.at("beats")
        self.play(FadeIn(self.score("forest, plain table", T["forest"]["error"], 1.9, GOOD, top=70)), run_time=0.3)
        d = T["line, better columns"]["forest is better by"]
        self.play(FadeIn(Text(f"better than the line by {d[0]:.0f}   (95% range: {d[1]:.0f} to {d[2]:.0f})", font_size=26, color=GREY_A).move_to([0, -1.6, 0])), run_time=0.2)
        self.at("scoreboard")
        self.play(FadeIn(self.score("one tree, 10 questions", T["tree, 10 questions"]["error"], 0.3, GREY_B, top=70)), FadeIn(self.score("simple average", T["simple guess"]["error"], -0.5, GREY_B, top=70)), run_time=0.3)
        self.at("first")
        self.play(FadeIn(Text(f"new number to beat: {T['forest']['error']:.0f}", font_size=34, color=GUESS).move_to([0, -2.5, 0])), run_time=0.3)
        self.end_section()

    def limits(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        self.at("read")
        self.play(FadeIn(self.note("nobody can read 200 deep trees", BAD, w=9.4, size=30).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("seen")
        self.play(FadeIn(self.note(f"largest guess {R['largest answer']:.0f}, busiest hour {R['largest truth']:.0f}", BAD, w=9.4, size=30).move_to([0, 0.3, 0])), run_time=0.3)
        self.at("growing")
        self.play(FadeIn(self.note(f"on average {T['forest']['too low by']:.0f} bikes too low", BAD, w=9.4, size=30).move_to([0, -1.0, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-11
    def code(self):
        self.section(10)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        for w, i in ((("grow",), 2), (("200", "times"), 0), (("average",), 3)):
            self.at(*w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("mistakes")
        self.play(FadeIn(Text("Each new tree repairs the ones before.", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

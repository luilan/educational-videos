"""Classic Machine Learning, episode 4 — Too Good to Be True.

Render from the repo root:  ./render.sh classic-ml b04
Our numbers: code/b04_too_good/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b04_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 4"
R = json.loads((Path(__file__).parent / "code/b04_too_good/results.json").read_text())
CODE = """X = table.drop("registered", "casual", "call_length")
old, new = X[before(day)], X[after(day)]      # not random
if error < half_of_the_best_so_far:
    look_for_the_leak()"""


class LeakVideo(ClassicScene):
    VIDEO = "b04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.answer, self.one, self.split, self.result, self.bank, self.first, self.question, self.signs, self.limits, self.code, self.outro):
            f()

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.play(FadeIn(Text("wrong by how many bikes an hour?", font_size=28, color=GREY_A).move_to([0, 3.0, 0])), run_time=0.3)
        self.at("48")
        self.play(FadeIn(self.score("our line (episode 3)", R["honest"], 2.1, GOOD, top=80)), run_time=0.3)
        self.at("zero")
        self.zero = self.score("… and two more columns", R["with registered and casual"], 1.4, BAD, top=80)
        self.play(FadeIn(self.zero), run_time=0.3)
        self.at("solve")
        self.q = Text("solved?", font_size=44).move_to([0, -0.6, 0])
        self.play(FadeIn(self.q), run_time=0.2)
        self.end_section()

    def answer(self):
        self.section(2)
        a, b, c = [self.note(t, col, w=3.5, size=26) for t, col in (("with a\nsubscription", GUESS), ("without a\nsubscription", GUESS), ("all bikes =\nthe answer", TRUTH))]
        a.move_to([-4.3, -0.9, 0]), b.move_to([0, -0.9, 0]), c.move_to([4.3, -0.9, 0])
        self.at("subscription")
        self.play(FadeOut(self.q), FadeIn(a), run_time=0.3)
        self.at("without")
        self.play(FadeIn(b), FadeIn(Text("+", font_size=40).move_to([-2.15, -0.9, 0])), run_time=0.3)
        self.at("answer")
        self.play(FadeIn(c), FadeIn(Text("=", font_size=40).move_to([2.15, -0.9, 0])), run_time=0.3)
        self.at("leakage")
        self.play(FadeIn(Text("leakage: the answer leaks into the table", font_size=32, color=BAD).move_to([0, -2.6, 0])), run_time=0.3)
        self.low = self.mobjects[-1]
        self.end_section()

    def one(self):
        self.section(3)
        self.at("15", "fifteen")
        self.play(FadeOut(self.low), FadeIn(self.score("… and only one of them", R["with registered"], 0.7, BAD, top=80)), run_time=0.3)
        self.at("dangerous")
        self.play(FadeIn(Text("a small leak looks like great work", font_size=32, color=BAD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def split(self):
        self.section(4)
        self.clear_stage()
        rng = np.random.default_rng(4)
        n, w = 40, 0.28
        t = rng.random(n) < 0.18
        t[[17, 19]] = False
        t[18] = True
        cells = VGroup(*[Square(w, stroke_width=1, stroke_color=BLACK, fill_color=TRUTH if v else GREY_D, fill_opacity=1).move_to([-5.5 + (i + 0.5) * w, 1.6, 0]) for i, v in enumerate(t)])
        self.at("random")
        self.play(FadeIn(cells), FadeIn(Text("hours in order; blue = test hours, picked at random", font_size=26, color=GREY_A).move_to([0, 2.7, 0])), run_time=0.4)
        self.at("before")
        self.play(FadeIn(Triangle(color=GUESS, fill_color=GUESS, fill_opacity=1).scale(0.12).next_to(cells[17], DOWN, buff=0.1)), run_time=0.25)
        self.at("after")
        self.play(FadeIn(Triangle(color=GUESS, fill_color=GUESS, fill_opacity=1).scale(0.12).next_to(cells[19], DOWN, buff=0.1)), run_time=0.25)
        self.at("average")
        self.play(FadeIn(Text("guess = average of the two neighbours", font_size=28, color=GUESS).move_to([0, 0.4, 0])), run_time=0.3)
        self.end_section()

    def result(self):
        self.section(5)
        self.at("38")
        self.play(FadeIn(self.score("neighbours, random test", R["random split"]["neighbour hours"], -0.6, BAD, top=240)), run_time=0.3)
        self.at("honest")
        self.play(FadeIn(self.score("our line, later weeks", R["honest"], -1.3, GOOD, top=240)), run_time=0.3)
        self.at("229")
        self.play(FadeIn(self.score("neighbours, later weeks", R["later weeks"]["neighbour hours"], -2.0, BAD, top=240)), run_time=0.3)
        self.at("nobody")
        self.play(FadeIn(Text("a real forecast has no hour after", font_size=26, color=GREY_A).move_to([0, -2.9, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def bank(self):
        self.section(6)
        self.clear_stage()
        self.at("bank")
        L = R["bank"]["by length"]
        self.play(FadeIn(Text(f"a bank in Portugal, {R['bank']['old'] + R['bank']['new']:,} customers", font_size=28, color=GREY_A).move_to([0, 3.1, 0])),
                  FadeIn(Text("Data: Bank Marketing (Moro, Rita, Cortez), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.3)
        self.at("length")
        self.play(FadeIn(Text("how many say yes, by the length of the call", font_size=26, color=GREY_A).move_to([0, 2.3, 0])), run_time=0.3)
        rows = []
        for i, (k, (_, share)) in enumerate(L.items()):
            m = self.score(k, 100 * share, 1.5 - 0.7 * i, GUESS, top=60)
            m[3].become(Text(f"{100 * share:.1f}%" if share < 0.01 else f"{100 * share:.0f}%", font_size=28).move_to(m[3], aligned_edge=LEFT))
            rows.append(m)
        self.at("under")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.at("over")
        self.play(*[FadeIn(r) for r in rows[1:]], run_time=0.4)
        self.end_section()

    def first(self):
        self.section(7)
        B = [self.note(t, c, w=3.4, size=26).move_to([x, -2.2, 0]) for t, c, x in (("choose a\ncustomer", GREY_B, -4.4), ("call", GREY_B, 0), ("now we know\nthe length", BAD, 4.4))]
        self.at("decide")
        self.play(FadeIn(B[0]), run_time=0.3)
        self.at("call", "calls")
        self.play(FadeIn(B[1]), Create(Arrow(B[0].get_right(), B[1].get_left(), buff=0.1, color=GREY_B)), run_time=0.3)
        self.at("first")
        self.play(FadeIn(B[2]), Create(Arrow(B[1].get_right(), B[2].get_left(), buff=0.1, color=GREY_B)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def question(self):
        self.section(8)
        self.clear_stage()
        self.at("do")
        self.play(FadeIn(Text("Do I know this at the moment\nwhen I have to guess?", font_size=38, color=GUESS, line_spacing=0.9).move_to([0, 2.1, 0])), run_time=0.3)
        rows = (("hour, workday", "yes", GOOD), ("age of the customer", "yes", GOOD), ("rentals by subscribers", "no", BAD), ("length of the call", "no", BAD))
        g = VGroup(*[VGroup(Text(a, font_size=28).move_to([-1.6, 0.2 - 0.65 * i, 0]).align_to([-4.2, 0, 0], LEFT), Text(b, font_size=28, color=c, weight=BOLD).move_to([3.0, 0.2 - 0.65 * i, 0])) for i, (a, b, c) in enumerate(rows)])
        self.at("moment")
        self.play(FadeIn(g[:2]), run_time=0.3)
        self.at("not")
        self.play(FadeIn(g[2:]), run_time=0.3)
        self.at("out")
        self.play(*[Create(Line(g[i][0].get_left(), g[i][0].get_right(), color=BAD, stroke_width=5)) for i in (2, 3)], run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def signs(self):
        self.section(9)
        self.clear_stage()
        self.at("jumps")
        self.play(FadeIn(self.note("the score jumps after one small change", BAD, w=9.4, size=30).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("better")
        self.play(FadeIn(self.note("it's much better than everything before", BAD, w=9.4, size=30).move_to([0, 0.3, 0])), run_time=0.3)
        self.at("look")
        self.play(FadeIn(Text("look for the leak", font_size=40, color=GUESS).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def limits(self):
        self.section(10)
        self.clear_stage()
        self.at("weather")
        a = self.note("our line knows:\nthe real weather of the hour", GUESS, w=6.0, size=26).move_to([-3.3, 0.6, 0])
        b = self.note("a real forecast knows:\nthe weather forecast", GREY_B, w=6.0, size=26).move_to([3.3, 0.6, 0])
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.at("small")
        self.play(FadeIn(Text("a small leak, so we say it", font_size=30, color=GREY_A).move_to([0, -1.3, 0])), run_time=0.3)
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
        for w, i in (("split", 1), ("changes", 2), ("check", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        t = Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])
        self.at("yes")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.5)
        self.at("bank")
        self.play(FadeIn(Text("Will this customer say yes?", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

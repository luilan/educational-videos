"""Why? Cause and Effect, episode 4 — Flip a Coin.

Render from the repo root:  ./render.sh cause-effect w04
Our numbers: code/w04_flip_a_coin/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w04_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 4"
R = json.loads((Path(__file__).parent / "code/w04_flip_a_coin/results.json").read_text())
ONE, NOT = R["one"], R["not everybody opens it"]
APP, NO = BLUE_C, ORANGE
MID = lambda k: R[k]["middle"]


class CoinVideo(CauseScene):
    VIDEO = "w04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.school, self.choose, self.result, self.equal, self.coin, self.balance, self.truth, self.few, self.obey, self.assigned, self.outro):
            f()

    # ---------------------------------------------------------------- helpers
    def pts(self, name, value, y, color, top=14):
        return self.bar(name, value, y, color, top=top, show=f"{value:.1f}".removesuffix(".0") if value < 2 else f"{value:.0f}")

    def coin_pic(self, y, r=0.55, x=0.0):
        return VGroup(Circle(r, color=THIRD, stroke_width=5, fill_color=THIRD, fill_opacity=0.15), Text("?", font_size=int(55 * r + 6), color=THIRD)).move_to([x, y, 0])

    # ---------------------------------------------------------------- 1
    def hook(self):
        self.section(1)
        self.at("app")
        self.play(FadeIn(self.title("points more with the learning app", 2.4)), run_time=0.3)
        self.at("12")
        self.play(FadeIn(self.pts("what we see", MID("choice"), 1.3, BAD)), run_time=0.3)
        self.at("three", "3")
        self.play(FadeIn(self.pts("what the app brings", 3.0, 0.5, GOOD)), run_time=0.3)
        self.at("nine", "9")
        self.play(FadeIn(Text("where do the other 9 come from?", font_size=32, color=THIRD).move_to([0, -0.7, 0])), run_time=0.3)
        self.at("coin")
        self.play(GrowFromCenter(self.coin_pic(-2.1, 0.7)), run_time=0.4)
        self.end_section()

    # ---------------------------------------------------------------- 2-3, 6: the dots
    Y = staticmethod(lambda d: 1.05 * np.clip(d, -2.6, 2.6) - 0.1)

    def stage(self):
        g = np.random.default_rng(1)
        self.drive = np.array(ONE["drive"])
        self.jit = g.uniform(-1.5, 1.5, len(self.drive))
        ax = Arrow([-6.0, -2.9, 0], [-6.0, 2.9, 0], buff=0, color=THIRD, stroke_width=4, max_tip_length_to_length_ratio=0.05)
        return VGroup(ax, Text("drive (hidden)", font_size=22, color=THIRD).rotate(PI / 2).next_to(ax, LEFT, buff=0.12))

    def heads(self):
        return VGroup(Text("app", font_size=30, color=APP).move_to([-2.6, 3.1, 0]), Text("no app", font_size=30, color=NO).move_to([2.6, 3.1, 0]))

    def move(self, who):
        return [d.animate.move_to([(-2.6 if a else 2.6) + j, self.Y(v), 0]).set_color(APP if a else NO) for d, a, j, v in zip(self.dots, who, self.jit, self.drive)]

    def means(self, k):
        out = VGroup()
        for x, m, c in zip((-2.6, 2.6), ONE[k], (APP, NO)):
            ln = Line([x - 1.8, self.Y(m), 0], [x + 1.8, self.Y(m), 0], color=c, stroke_width=7)
            out.add(VGroup(ln, Text("average", font_size=20, color=c).next_to(ln, RIGHT, buff=0.1)))
        return out

    def school(self):
        self.section(2)
        self.clear_stage()
        st = self.stage()
        self.at("dot")
        self.dots = VGroup(*[Dot([1.5 * j, self.Y(v), 0], radius=0.085, color=GREY_A) for j, v in zip(self.jit, self.drive)])
        self.play(LaggedStart(*[FadeIn(d) for d in self.dots], lag_ratio=0.01), run_time=0.8)
        self.at("higher")
        self.play(FadeIn(st), run_time=0.3)
        self.at("good")
        self.play(FadeIn(Text("more drive,\nbetter scores", font_size=26, color=GREY_A).move_to([4.8, 1.6, 0])), run_time=0.3)
        self.at("nobody")
        self.play(FadeIn(Text("not in the table", font_size=26, color=BAD).move_to([4.8, 0.3, 0])), run_time=0.3)
        self.keep = VGroup(*self.dots, st)
        self.end_section()

    def choose(self):
        self.section(3)
        self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text)], FadeIn(self.heads()), run_time=0.3)
        self.at("lot")
        self.play(*self.move(ONE["choice"]), run_time=1.2)
        self.at("advantage")
        self.play(Create(self.means("drive, choice")), run_time=0.5)
        self.end_section()

    # ---------------------------------------------------------------- 4-5
    def result(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(self.title("points more with the app", 2.8)), run_time=0.2)
        self.at("typically")
        self.play(FadeIn(self.pts("they choose", MID("choice"), 1.8, BAD)), run_time=0.3)
        self.at("truth")
        self.play(FadeIn(self.pts("truth", 3.0, 1.0, GOOD)), run_time=0.3)
        self.end_section()

    def equal(self):
        self.section(5)
        self.at("sleep")
        names = VGroup(*[Text(t, font_size=26, color=GREY_A) for t in ("sleep", "books at home", "age")]).arrange(RIGHT, buff=0.9).move_to([0, -1.35, 0])
        self.play(FadeIn(Text("held equal:", font_size=24, color=GREY_B).move_to([0, -0.75, 0])), FadeIn(names[0]), run_time=0.3)
        self.at("books")
        self.play(FadeIn(names[1]), run_time=0.25)
        self.at("age")
        self.play(FadeIn(names[2]), run_time=0.25)
        self.at("eight", "8")
        self.play(FadeIn(self.pts("those three held equal", MID("choice, sleep, books and age held equal"), 0.2, THIRD)), run_time=0.3)
        self.at("drive")
        d = Text("drive: not in the table", font_size=30, color=BAD).move_to([0, -2.4, 0])
        self.play(FadeIn(d), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 6-8
    def coin(self):
        self.section(6)
        self.clear_stage(0.3)
        st = self.stage()
        self.dots = VGroup(*[Dot([0.45 * j, self.Y(v), 0], radius=0.085, color=GREY_A) for j, v in zip(self.jit, self.drive)])
        self.play(FadeIn(st), FadeIn(self.dots), run_time=0.3)
        self.at("heads")
        H = self.heads()
        self.play(FadeIn(H[0]), run_time=0.2)
        self.at("tails")
        self.play(FadeIn(H[1]), run_time=0.2)
        self.play(*self.move(ONE["coin"]), run_time=1.3)
        self.at("both")
        self.play(Create(self.means("drive, coin")), run_time=0.4)
        self.end_section()

    def balance(self):
        self.section(7)
        self.clear_stage()
        D = R["difference of the groups"]
        self.play(FadeIn(self.title("how different are the two groups at the start?", 3.0)), run_time=0.2)
        x0, w = -0.6, 4.6
        key = VGroup(Dot(color=BAD, radius=0.1), Text("they choose", font_size=22, color=BAD), Dot(color=GOOD, radius=0.1), Text("coin", font_size=22, color=GOOD)).arrange(RIGHT, buff=0.2).move_to([1.7, 2.35, 0])
        self.play(FadeIn(key), FadeIn(Text("1,000 pupils", font_size=20, color=GREY_B).move_to([5.2, 2.35, 0])), run_time=0.2)
        for word, t, i in (("drive", "drive (hidden)", 0), ("sleep", "sleep", 1), ("books", "books at home", 2), ("age", "age", 3), ("shoe", "shoe size", 4)):
            y = 1.6 - 0.75 * i
            c, k = D[t]["choice, typical size"], D[t]["coin, typical size"]
            self.at(word)
            ln = Line([x0, y, 0], [x0 + w * 1.15, y, 0], color=GREY_D, stroke_width=3)
            pt = lambda v, col, dy: Dot([x0 + w * v, y + dy, 0], radius=0.12, color=col)
            near = abs(c - k) < 0.1
            self.play(FadeIn(Text(t, font_size=26, color=GREY_A).move_to([x0 - 0.4, y, 0], aligned_edge=RIGHT)), FadeIn(ln), FadeIn(pt(c, BAD, 0.12 if near else 0)), FadeIn(pt(k, GOOD, -0.12 if near else 0)), run_time=0.25)
        self.play(FadeIn(VGroup(Text("alike", font_size=22, color=GREY_B).move_to([x0, -2.1, 0]), Text("very different", font_size=22, color=GREY_B).move_to([x0 + w * 1.06, -2.1, 0]))), run_time=0.2)
        self.at("nobody")
        self.play(FadeIn(Text("even what nobody thought of", font_size=30, color=THIRD).move_to([0, -2.9, 0])), run_time=0.3)
        self.end_section()

    def truth(self):
        self.section(8)
        self.clear_stage(0.25)
        self.play(FadeIn(self.title("points more with the app", 2.4)), FadeIn(self.pts("they choose", MID("choice"), 1.3, GREY_B)), run_time=0.2)
        self.at("three", "3")
        self.play(FadeIn(self.pts("the coin chooses", MID("coin"), 0.5, GOOD)), run_time=0.3)
        self.at("truth")
        self.play(FadeIn(Text("truth: 3", font_size=32, color=GOOD).move_to([0, -0.7, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 9-11
    def few(self):
        self.section(9)
        self.clear_stage()
        lo, hi = -10, 17
        X = lambda v: -2.6 + (v - lo) * 8.2 / (hi - lo)
        self.play(FadeIn(self.title("points that a coin experiment finds (95 of 100 schools)", 2.9)), run_time=0.2)
        self.at("many")
        zero = DashedLine([X(0), 2.2, 0], [X(0), -1.75, 0], color=GREY_B)
        true = Line([X(3), 2.2, 0], [X(3), -1.75, 0], color=GOOD, stroke_width=3)
        self.play(Create(zero), Create(true), FadeIn(Text("0", font_size=22, color=GREY_B).move_to([X(0), -2.0, 0])), FadeIn(Text("truth: 3", font_size=22, color=GOOD).move_to([X(3) + 0.35, -2.0, 0])), run_time=0.3)

        def rng(n, y, c):
            s = R["size"][str(n)]
            return VGroup(Line([X(s["low"]), y, 0], [X(s["high"]), y, 0], color=c, stroke_width=12), Text(f"{n:,} pupils", font_size=26, color=GREY_A).move_to([-3.4, y, 0], aligned_edge=RIGHT))
        self.at("20")
        self.play(FadeIn(rng(20, 1.6, BAD)), run_time=0.3)
        self.at("group")
        self.play(FadeIn(rng(100, 0.7, THIRD)), FadeIn(rng(1000, -0.2, GOOD)), FadeIn(rng(4000, -1.1, GOOD)), run_time=0.3)
        self.at("quarter")
        self.play(FadeIn(Text(f"20 pupils: below 0 in {100 * R['size']['20']['app looks harmful']:.0f}% of the schools", font_size=28, color=BAD).move_to([0, -2.8, 0])), run_time=0.3)
        self.end_section()

    def obey(self):
        self.section(10)
        self.clear_stage()
        self.at("second")
        self.play(FadeIn(Text("trap 2: not everybody opens the app", font_size=32, color=THIRD).move_to([0, 3.0, 0])), run_time=0.3)
        self.at("half")
        box = lambda t, c, w, x: VGroup(Rectangle(width=w, height=0.9, color=c, fill_color=c, fill_opacity=0.3), Text(t, font_size=24)).move_to([x, 1.7, 0])
        A = VGroup(box("opened the app", APP, 3.1, -4.6), box("never opened it", APP, 3.1, -1.3), box("no app", NO, 5.4, 3.6))
        self.play(FadeIn(A), run_time=0.3)
        self.at("those")
        self.play(Create(SurroundingRectangle(A[0], color=BAD, buff=0.0, stroke_width=8)), run_time=0.3)
        self.at("nine", "9")
        self.play(FadeIn(self.pts("only those who opened it", NOT["users against the rest"]["middle"], 0.1, BAD).shift(0.5 * RIGHT)), run_time=0.3)
        self.at("groups")
        self.play(Create(SurroundingRectangle(A[:2], color=GOOD, buff=0.17, stroke_width=6)), Create(SurroundingRectangle(A[2], color=GOOD, buff=0.17, stroke_width=6)), run_time=0.4)
        self.end_section()

    def assigned(self):
        self.section(11)
        self.at("half")
        self.play(FadeIn(self.pts("as the coin said", NOT["as the coin said"]["middle"], -0.7, GOOD).shift(0.5 * RIGHT)), run_time=0.3)
        self.at("used")
        self.play(FadeIn(Text("half of them  ×  3 points  =  1.5", font_size=32, color=GOOD).move_to([0, -2.0, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 12
    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(GrowFromCenter(self.coin_pic(2.2, 0.75)), run_time=0.3)
        self.at("best")
        self.play(FadeIn(Text("the best tool against hidden causes", font_size=30, color=GOOD).move_to([0, 0.9, 0])), run_time=0.3)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, -0.3, 0])), FadeIn(study_footer()), run_time=0.3)
        self.at("many")
        self.play(LaggedStart(*[FadeIn(Dot([-3.8 + 0.4 * i, -1.6, 0], radius=0.12, color=(APP, NO)[i % 2])) for i in range(20)], lag_ratio=0.05), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

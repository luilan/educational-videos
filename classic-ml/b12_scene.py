"""Classic Machine Learning, episode 12 — Which Column Matters?

Render from the repo root:  ./render.sh classic-ml b12
Our numbers: code/b12_which_column/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b12_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 12"
R = json.loads((Path(__file__).parent / "code/b12_which_column/results.json").read_text())
S = {k: v["worse by"] for k, v in R["shuffle"].items()}
OUT = {k: v["worse by"] for k, v in R["remove"].items()}
HOUR, TEMP = ({k: v["worse by"] for k, v in R["copies"][n]["shuffle"].items()} for n in ("hour", "temperature"))
CODE = """new = table.copy()
new[column] = shuffle(new[column])
worse = error(forest(new)) - error(forest(table))"""


class ColumnVideo(ClassicScene):
    VIDEO = "b12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.shuffle, self.result, self.surprise, self.why, self.lesson, self.copies, self.warm, self.cause, self.code, self.outro):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def more(self, name, v, y, color, top=200):
        m = self.score(name, v, y, color, top=top)
        m[3].become(Text(f"+{v:.0f}" if round(v) else "0", font_size=28).move_to(m[3], aligned_edge=LEFT))
        return m

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("forest")
        g = VGroup()
        for i in range(60):
            x, y = -5.6 + 0.8 * (i % 15), 1.9 - 0.75 * (i // 15)
            top = Triangle(color=GOOD, fill_color=GOOD, fill_opacity=0.7, stroke_width=0).scale(0.24)
            g.add(VGroup(top, Rectangle(width=0.07, height=0.16, stroke_width=0, fill_color=GREY_B, fill_opacity=1).next_to(top, DOWN, buff=0)).move_to([x, y, 0]))
        self.play(FadeIn(g), FadeIn(data_credit()), run_time=0.4)
        self.at("200")
        self.play(FadeIn(Text("200 trees, wrong by 41 bikes an hour", font_size=28, color=GREY_A).move_to([0, -1.3, 0])), run_time=0.3)
        self.at("columns")
        self.play(FadeIn(Text("Which columns does it use?", font_size=40, color=GUESS).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    def shuffle(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        E = R["example"]
        xs = (-3.6, 0.0, 3.6)
        head = VGroup(*[Text(t, font_size=26, color=GREY_B).move_to([x, 2.3, 0]) for t, x in zip(("hour", "temperature", "bikes (truth)"), xs)])
        cell = lambda t, x, i, c=WHITE: Text(t, font_size=30, color=c).move_to([x, 1.5 - 0.65 * i, 0])
        hours = VGroup(*[cell(f"{r['hour']}:00", xs[0], i) for i, r in enumerate(E)])
        rest = VGroup(*[cell(f"{r['temperature']:.0f}°", xs[1], i) for i, r in enumerate(E)], *[cell(f"{r['bikes']:.0f}", xs[2], i, TRUTH) for i, r in enumerate(E)])
        self.play(FadeIn(head), FadeIn(hours), FadeIn(rest), FadeIn(self.title("five hours of the test table, 19 September 2012", 3.2)), run_time=0.4)
        self.at("hour")
        box = SurroundingRectangle(hours, color=GUESS, buff=0.25)
        self.play(Create(box), run_time=0.3)
        self.at("shuffle")
        new = VGroup(*[cell(f"{r['shuffled hour']}:00", xs[0], i, BAD) for i, r in enumerate(E)])
        self.play(*[Transform(a, b, path_arc=PI / 2) for a, b in zip(hours, new)], run_time=0.8)
        self.at("morning")
        self.play(FadeIn(Text(f"{E[0]['hour']}:00  →  {E[0]['shuffled hour']}:00", font_size=30, color=BAD).move_to([-3.6, -2.2, 0])), run_time=0.3)
        self.at("same")
        self.play(FadeIn(Text("the same forest guesses again", font_size=30, color=GUESS).move_to([1.6, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-4
    def result(self):
        self.section(3)
        self.clear_stage(run_time=0.3)
        self.at("worse")
        self.play(FadeIn(self.title("how many bikes worse with a shuffled column?")), run_time=0.3)
        self.at("41")
        self.play(FadeIn(Text(f"(not shuffled: wrong by {R['error']:.0f})", font_size=22, color=GREY_B).move_to([0, 2.65, 0])), run_time=0.3)
        rows = ((("192",), "hour"), (("56",), "workday"), (("humidity",), "humidity"), (("temperature",), "temperature"), (("wind",), "wind"))
        for i, (w, n) in enumerate(rows):
            self.at(*w)
            self.play(FadeIn(self.more(n, S[n], 2.0 - 0.6 * i, GOOD if S[n] > 1 else GREY_B)), run_time=0.25)
        self.end_section()

    def surprise(self):
        self.section(4)
        self.at("zero", "0")
        self.play(FadeIn(self.more("day number", S["day number"], -1.0, GUESS)), run_time=0.3)
        self.at("out")
        self.play(FadeIn(Text("take out the day number, grow a new forest:", font_size=28, color=GREY_A).move_to([0, -1.8, 0])), run_time=0.3)
        self.at("97")
        self.play(FadeIn(Text(f"wrong by {R['error'] + OUT['day number']:.0f} instead of {R['error']:.0f}", font_size=40, color=BAD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def why(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        self.at("grown")
        bar = Rectangle(width=8.2, height=0.9, stroke_width=0, fill_color=GREY_D, fill_opacity=0.8).move_to([-1.4, 1.2, 0])
        self.play(FadeIn(bar), FadeIn(Text("known hours: day 0 to 618", font_size=24).move_to([-1.4, 2.1, 0])), FadeIn(self.title("the day number")), run_time=0.3)
        self.at("after")
        t = Rectangle(width=2.6, height=0.9, stroke_width=0, fill_color=TRUTH, fill_opacity=0.9).move_to([4.1, 1.2, 0])
        self.play(FadeIn(t), FadeIn(Text("test: 619 to 674", font_size=22, color=BLACK).move_to(t)), run_time=0.3)
        self.at("equally")
        self.play(*[Create(Line([x, 0.6, 0], [x, 1.8, 0], color=GUESS, stroke_width=4)) for x in (-3.1, 0.2, 2.2)], FadeIn(Text("the trees' questions: “before day …?”", font_size=26, color=GUESS).move_to([-1.4, -0.2, 0])), run_time=0.4)
        self.play(FadeIn(Text("always: no", font_size=26, color=TRUTH).move_to([4.1, -0.2, 0])), run_time=0.2)
        self.at("shuffle")
        a = CurvedArrow([3.3, 1.8, 0], [4.9, 1.8, 0], angle=-PI / 2, color=TRUTH)
        self.play(Create(a), Create(CurvedArrow([4.9, 0.6, 0], [3.3, 0.6, 0], angle=-PI / 2, color=TRUTH)), run_time=0.3)
        self.at("nothing")
        self.play(FadeIn(Text("late ↔ late: nothing changes", font_size=32, color=BAD).move_to([0, -1.4, 0])), run_time=0.3)
        self.end_section()

    def lesson(self):
        self.section(6)
        self.clear_stage(run_time=0.3)
        self.at("does")
        self.play(FadeIn(self.note("shuffle: does this forest need the differences\nin this column, in these rows?", GOOD, w=10.4, size=30).move_to([0, 1.2, 0])), run_time=0.3)
        self.at("useless")
        self.play(FadeIn(self.note("not: is this column useless?", BAD, w=10.4, size=30).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def copies(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("how many bikes worse with a shuffled column?")), run_time=0.2)
        self.at("hour")
        self.play(FadeIn(self.more("hour, no copy", S["hour"], 2.2, GOOD)), run_time=0.3)
        self.at("half")
        self.play(FadeIn(self.more("hour", HOUR["hour"], 1.5, GUESS)), FadeIn(self.more("its copy", HOUR["the copy"], 0.9, GUESS)), run_time=0.3)
        self.end_section()

    def warm(self):
        self.section(8)
        self.at("14", "fourteen")
        self.play(FadeIn(self.more("temperature, no copy", S["temperature"], -0.1, GOOD, 20)), FadeIn(Text("(another scale)", font_size=18, color=GREY_B).move_to([-5.0, 0.35, 0])), run_time=0.3)
        self.at("five", "5")
        self.play(FadeIn(self.more("temperature", TEMP["temperature"], -0.8, GUESS, 20)), FadeIn(self.more("its copy", TEMP["the copy"], -1.4, GUESS, 20)), run_time=0.3)
        self.at("together")
        self.play(FadeIn(self.more("both together", TEMP["both"], -2.1, GOOD, 20)), run_time=0.3)
        self.end_section()

    def cause(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        self.at("important")
        self.play(FadeIn(Text("important for the guess", font_size=38, color=GOOD).move_to([0, 1.2, 0])), run_time=0.3)
        self.at("cause")
        self.play(FadeIn(Text("≠", font_size=52).move_to([0, 0.3, 0])), FadeIn(Text("the cause", font_size=38, color=BAD).move_to([0, -0.6, 0])), run_time=0.3)
        self.at("people")
        self.play(FadeIn(Text("(people ride to work at 8:00: the clock only tells us)", font_size=26, color=GREY_A).move_to([0, -1.8, 0])), run_time=0.3)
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
        for w, i in (("shuffle", 1), ("guess", 2)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("language")
        self.play(FadeIn(Text("Same tables, same rules, same test.", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

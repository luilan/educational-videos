"""The Frontier, episode 25 — Which Step Was It?

Render from the repo root:  ./render.sh frontier x25
Paper numbers: arXiv 2612.25716 (16 Dec 2026), Table 5 and section 5.1. Our numbers: code/x25_which_step/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from x25_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 25"
R = json.loads((Path(__file__).parent / "code/x25_which_step/results.json").read_text())
STEPS = ["rinse the pot", "add the powder", "stir", "heat", "add salt", "rest", "filter", "cool"]
CODE = """runs.append((settings, result))      # good runs, too
def blame(step):
    same = [r for s, r in runs if s[step] == now[step]]
    other = [r for s, r in runs if s[step] != now[step]]
    return failed(same) - failed(other)
step = max(steps, key=blame)
if run(change(now, step)).good:
    keep(step)"""


class WhichStepVideo(VoicedScene):
    VIDEO = "x25"

    def construct(self):
        play_token_intro(self, TITLE, 25, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.paper, self.paper_result, self.setup_ours, self.one_run, self.certainty, self.sign, self.runs,
                  self.counting, self.limits, self.code, self.outro):
            f()

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def entry(self, text, color=GREY_B, w=11.0, size=21):
        t = Text(text, font_size=size, line_spacing=0.9)
        if t.width > w - 0.5:
            t.scale_to_fit_width(w - 0.5)
        box = RoundedRectangle(width=w, height=t.height + 0.4, corner_radius=0.1, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def row(self, name, share, label, y, color, x=1.0, w=6.0):
        """One bar: share of the full width (0 to 1), with its label."""
        full = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=max(w * share, 0.01), height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=23, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(label, font_size=25).next_to(full, RIGHT, buff=0.25))

    def ours(self, key, name, y, color):
        n = R[key]["first try right"]
        return self.row(name, n / 60, f"{n} of 60", y, color)

    def chain(self, y, size=1.3):
        """The eight steps as numbered boxes."""
        return VGroup(*[VGroup(b := RoundedRectangle(width=size, height=0.9, corner_radius=0.1, color=GREY_B, stroke_width=2),
                               Text(str(i + 1), font_size=30).move_to(b)) for i in range(8)]).arrange(RIGHT, buff=0.25).move_to([0, y, 0])

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        c = self.chain(1.4)
        self.at("eight")
        self.play(LaggedStart(*[FadeIn(b) for b in c], lag_ratio=0.12), run_time=0.8)
        x = Text("result: bad", font_size=30, color=BAD).move_to([0, 0.3, 0])
        self.at("bad")
        self.play(FadeIn(x), run_time=0.2)
        a = self.entry("What went wrong?", GREY_B, w=4.6, size=28).move_to([-3.2, -1.1, 0])
        b = self.entry("It was step 4.", YELLOW, w=4.6, size=28).move_to([3.2, -1.1, 0])
        self.at("what")
        self.play(FadeIn(a), run_time=0.2)
        self.at("clear")
        self.play(FadeIn(b), c[3][0].animate.set_stroke(YELLOW, 5), run_time=0.3)
        self.at("true")
        self.play(FadeIn(Text("true?", font_size=34, color=BAD).next_to(b, DOWN, buff=0.4)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        S = VGroup(*[self.entry(t, BLUE_C, w=3.2, size=24) for t in ("read the\nfailed work", "name the\nmistake", "change it")]).arrange(RIGHT, buff=0.9).move_to([0, -0.4, 0])
        A = VGroup(*[Arrow(S[i].get_right(), S[i + 1].get_left(), buff=0.1) for i in range(2)])
        self.at("read")
        self.play(FadeIn(S[0]), run_time=0.3)
        self.at("name")
        self.play(FadeIn(A[0]), FadeIn(S[1]), run_time=0.3)
        self.at("change")
        self.play(FadeIn(A[1]), FadeIn(S[2]), run_time=0.3)
        card = paper_card("PinPatch: … Learn from Failure without Self-Diagnosis", "Zhao and others · arXiv 2612.25716 · 16 Dec 2026",
                          ["preprint · title shortened · tasks in simulated worlds"], width=11.5).to_edge(UP, buff=0.4)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def paper_result(self):
        self.section(3)
        self.clear_stage()
        h = Text("tries until a repair works (60 failures, simulated science lab)", font_size=24, color=GREY_B).move_to([0, 2.0, 0])
        self.play(FadeIn(h), run_time=0.3)
        for word, name, v, y, c in (("random", "random order", 4.37, 0.9, GREY_B), ("model", "the model's own order", 4.23, 0.0, YELLOW)):
            self.at(word)
            self.play(FadeIn(self.row(name, v / 6, f"{v:.1f}", y, c)), run_time=0.3)
        self.at("almost")
        self.play(FadeIn(self.row("the paper's method", 3.57 / 6, "3.6", -0.9, GOOD)),
                  FadeIn(Text("It learns from many finished runs: which ones worked, and which ones failed.", font_size=22, color=GREY_A).move_to([0, -1.9, 0])),
                  FadeIn(Text("section 5.1 · model: Qwen2.5-7B", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def setup_ours(self):
        self.section(4)
        self.clear_stage()
        lines = ["rinse the pot: cold / warm water", "add the powder: at once / in three parts", "stir: 5 / 10 minutes", "heat: to 60 / 80 degrees",
                 "add salt: 1 / 2 spoons", "rest: lid on / lid off", "filter: paper / cloth", "cool: fridge / table"]
        L = VGroup(*[self.entry(f"{i + 1}. {t}", w=6.2, size=22) for i, t in enumerate(lines)]).arrange(DOWN, buff=0.13).move_to([-3.2, 0.1, 0])
        self.at("eight")
        self.play(FadeIn(L), run_time=0.4)
        self.at("random")
        self.play(L[6][0].animate.set_stroke(BAD, 5), run_time=0.3)
        t = Text("spoils the glue\nin this workshop", font_size=24, color=BAD, line_spacing=0.9).next_to(L[6], RIGHT, buff=0.4)
        self.at("spoils")
        self.play(FadeIn(t), run_time=0.3)
        q = self.entry("The glue failed.\nWhich step do you\nchange first?", BLUE_C, w=4.4, size=26).move_to([3.7, 1.6, 0])
        self.at("failed")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def columns(self, values, color, y0, w=0.55):
        return VGroup(*[Rectangle(width=w, height=max(v * 0.07, 0.03), stroke_width=0, fill_color=color, fill_opacity=0.9)
                        .move_to([-5.6 + 1.6 * i, y0, 0], aligned_edge=DOWN) for i, v in enumerate(values)])

    def one_run(self):
        self.section(5)
        self.clear_stage()
        y0 = -2.1
        names = VGroup(*[Text(s.split()[-1], font_size=22, color=GREY_A).move_to([-5.6 + 1.6 * i, y0 - 0.3, 0]) for i, s in enumerate(STEPS)])
        blamed, true = R["end"]["first choices"], R["true steps"]
        B = self.columns(blamed, YELLOW, y0).shift(0.3 * LEFT)
        T = self.columns(true, BAD, y0).shift(0.3 * RIGHT)
        kb = Text("blamed first", font_size=26, color=YELLOW).move_to([-4.2, 2.6, 0])
        kt = Text("really guilty", font_size=26, color=BAD).move_to([-4.2, 2.1, 0])
        self.play(FadeIn(names), run_time=0.3)
        self.at("blamed")
        self.play(FadeIn(kb), *[GrowFromEdge(b, DOWN) for b in B], run_time=0.5)
        self.play(FadeIn(Text(str(blamed[3]), font_size=26, color=YELLOW).next_to(B[3], UP, buff=0.1)), run_time=0.2)
        self.at("guilty")
        self.play(FadeIn(kt), *[GrowFromEdge(b, DOWN) for b in T], run_time=0.4)
        self.play(FadeIn(Text(str(true[3]), font_size=26, color=BAD).next_to(T[3], UP, buff=0.1)), run_time=0.2)
        n = Text(f"tries needed: {R['end']['mean tries']:.1f}\nrandom order: {R['random order']}", font_size=28, line_spacing=0.9).move_to([3.4, 1.6, 0])
        self.at("tries")
        self.play(FadeIn(n), run_time=0.3)
        self.play(FadeIn(Text("60 workshops, one failed run each", font_size=20, color=GREY_B).to_edge(DOWN, buff=0.4)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def certainty(self):
        self.section(6)
        self.clear_stage()
        q = self.entry("I can't know.", GOOD, w=4.4, size=32).move_to([0, 2.0, 0])
        self.at("know")
        self.play(FadeIn(q), run_time=0.3)
        self.at("39")
        self.play(FadeIn(self.row("“I am … sure”", R["end"]["sure (mean)"] / 100, f"{R['end']['sure (mean)']:.0f}%", 0.2, YELLOW)), run_time=0.3)
        self.at("right")
        self.play(FadeIn(self.row("right", R["end"]["first try right"] / 60, f"{100 * R['end']['first try right'] / 60:.0f}%", -0.7, GOOD)),
                  FadeIn(Text("guessing: 1 in 8, about 13%", font_size=22, color=GREY_B).move_to([1.0, -1.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-9: one chart that grows
    def sign(self):
        self.section(7)
        self.clear_stage()
        c = self.chain(2.5)
        g = Text("looks grey", font_size=24, color=GREY_A).next_to(c[5], DOWN, buff=0.2)
        self.at("added")
        self.play(FadeIn(c), run_time=0.3)
        self.at("gray")
        self.play(c[5][0].animate.set_fill(GREY_B, 0.6), FadeIn(g), run_time=0.3)
        k = Text("the cause", font_size=24, color=BAD).next_to(c[3], DOWN, buff=0.2)
        self.at("earlier")
        self.play(c[3][0].animate.set_stroke(BAD, 5), FadeIn(k), run_time=0.3)
        h = Text("first try right", font_size=24, color=GREY_B).move_to([1.0, 0.75, 0])
        self.at("helped")
        self.play(FadeIn(h), FadeIn(self.ours("end", "the failed run", 0.1, GREY_B)), FadeIn(self.ours("sign", "+ the grey clue", -0.65, GREY_B)), run_time=0.3)
        n = Text(f"In {R['sign']['first choice = step with the sign']} of 60, it blamed the grey step.", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.at("blamed")
        self.play(FadeIn(n), c[5][0].animate.set_stroke(YELLOW, 5), run_time=0.3)
        self.top = VGroup(c, g, k, n)
        self.end_section()

    def runs(self):
        self.section(8)
        rng = np.random.default_rng(5)
        rows = VGroup()
        for _ in range(12):
            s = rng.integers(0, 2, 8)
            rows.add(VGroup(*[Square(0.2, stroke_width=0, fill_color=BLUE_C if v else GREY_C, fill_opacity=0.9) for v in s],
                            Square(0.2, stroke_width=0, fill_color=BAD if s[3] else GOOD, fill_opacity=0.9)).arrange(RIGHT, buff=0.07))
            rows[-1][-1].shift(0.25 * RIGHT)
        rows.arrange_in_grid(rows=4, cols=3, buff=(0.9, 0.13)).move_to([0, 2.55, 0])
        t = Text("12 earlier runs: 8 settings, and the result (good or failed)", font_size=22, color=GREY_A).move_to([0, 1.6, 0])
        self.at("12")
        self.play(FadeOut(self.top), FadeIn(rows), FadeIn(t), run_time=0.4)
        self.at("right")
        self.play(FadeIn(self.ours("end + runs", "+ 12 runs, no clue", -1.4, GOOD)), run_time=0.3)
        self.top = VGroup(rows, t)
        self.end_section()

    def counting(self):
        self.section(9)
        self.at("counted")
        self.play(FadeIn(self.ours("counting", "only counting, no AI", -2.15, BLUE_C)), run_time=0.3)
        n = Text("The answer was in the runs, not in the model.", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.45)
        self.at("answer")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def limits(self):
        self.section(10)
        self.clear_stage()
        L = VGroup(*[Text(t, font_size=30, color=c) for t, c in (("one guilty setting, drawn at random; one small model", WHITE),
                                                                  ("a real error message can point to the cause", GOOD), ("not tested here", GREY_A))]).arrange(DOWN, buff=0.65)
        for w, t in zip(("random", "error", "test"), L):
            self.at(w)
            self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("compare", 4), ("change", 5), ("run", 6), ("keep", 7)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        t = Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        s = Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("frontier")
        self.play(FadeIn(t), FadeIn(s), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

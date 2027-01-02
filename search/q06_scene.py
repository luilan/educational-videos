"""Find It: Search and Recommendations, episode 6 — Did You Mean…?

Render from the repo root:  ./render.sh search q06
Our numbers: code/q06_typos/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q06_script import NEXT, TAGLINE, TITLE
from search_common import A_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 6"
R = json.loads((Path(__file__).parent / "code/q06_typos/results.json").read_text())
T = R["typos"]
NAMES = {w: (x, n) for v in R["names"].values() for w, n, x in v}
CODE = """def repair(word):
    if word in dictionary:
        return word
    near = one_mistake_away(word) & dictionary.keys()
    if not near:
        return word
    return max(near, key=lambda w: dictionary[w])"""


class TyposVideo(SearchScene):
    VIDEO = "q06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.near, self.filter, self.test, self.wrong, self.hidden, self.names, self.many, self.share, self.advice, self.code, self.outro):
            f()

    def row(self, name, v, show, y, c, top, w=6.4, x0=-2.2):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show, font_size=30).next_to(r, RIGHT, buff=0.2))

    def box(self, word, color=GREY_B, size=40, w=None):
        t = Text(word, font_size=size, font="DejaVu Sans Mono")
        return VGroup(RoundedRectangle(width=max(t.width + 0.7, w or 0), height=0.95, corner_radius=0.12, color=color, stroke_width=2), t)

    def change(self, a, b, y, color=BAD, x=0.0):
        """typed -> what the computer makes of it"""
        l, r = self.box(a, A_C, w=3.0).move_to([x - 2.6, y, 0]), self.box(b, color, w=3.0).move_to([x + 2.6, y, 0])
        return VGroup(l, self.arrow(l.get_right(), r.get_left()), r)

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("holmes")
        self.play(FadeIn(self.box("holmes", A_C, 48).move_to([0, 1.8, 0])), run_time=0.3)
        self.at("did")
        self.play(FadeIn(VGroup(Text("Did you mean:", font_size=36, color=GREY_A), Text("holes", font_size=44, color=BAD), Text("?", font_size=44, color=GREY_A)).arrange(RIGHT, buff=0.3).move_to([0, 0, 0])), run_time=0.3)
        self.at("why")
        self.play(FadeIn(Text("?", font_size=90, color=THIRD).move_to([0, -2.0, 0])), run_time=0.2)
        self.end_section()

    def near(self):
        self.section(2)
        self.clear_stage()
        self.at("types")
        self.x = self.box("whael", A_C, 48).move_to([0, 2.7, 0])
        self.play(FadeIn(self.x), run_time=0.3)
        self.rest = VGroup()
        for i, (cue, name, ex) in enumerate((("letter", "one too many", "hael, wael, whal, …"), ("missing", "one missing", "whaele, wheael, whaeal, …"), ("wrong", "one wrong", "wheel, whaea, shael, …"), ("swapped", "two swapped", "whale, wheal, hwael, …"))):
            self.at(cue)
            y = 1.3 - 0.75 * i
            g = VGroup(Text(name, font_size=28, color=GREY_A).move_to([-1.9, y, 0], aligned_edge=RIGHT), Text(ex, font_size=28, font="DejaVu Sans Mono").move_to([-1.3, y, 0], aligned_edge=LEFT))
            self.rest.add(g)
            self.play(FadeIn(g), run_time=0.2)
        self.at("285")
        t = Text(f"{R['strings near whael']} strings", font_size=40, color=THIRD).move_to([0, -2.3, 0])
        self.rest.add(t)
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    def filter(self):
        self.section(3)
        self.at("three", "3")
        self.play(FadeOut(self.rest), run_time=0.3)
        rows = [self.row(w, n, f"{n:,} times" if n > 1 else "once", 1.0 - 0.95 * i, A_C, 1500) for i, (w, n) in enumerate(R["whael"])]
        for w, r in zip(("whale", "wheel", "wheel"), rows):
            self.at(w, "wheal")
            self.play(FadeIn(r), run_time=0.2)
        self.at("whale")
        self.play(rows[0][0].animate.set_fill(GOOD), FadeIn(Text("✓", font_size=44, color=GOOD).next_to(rows[0][1], LEFT, buff=0.3)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def test(self):
        self.section(4)
        self.clear_stage()
        self.at("10")
        self.play(FadeIn(self.title("10,000 made-up typing mistakes: repaired correctly", 2.6)), run_time=0.3)
        self.at("62")
        self.play(FadeIn(self.row("by chance", T["any"], f"{100 * T['any']:.0f}%", 1.0, A_C, 1)), run_time=0.3)
        self.at("84")
        self.play(FadeIn(self.row("most common", T["common"], f"{100 * T['common']:.0f}%", -0.1, GOOD, 1)), run_time=0.3)
        self.end_section()

    def wrong(self):
        self.section(5)
        self.clear_stage()
        self.at("lose")
        c = self.change("whae", "what", 2.1)
        self.play(FadeIn(c[0]), run_time=0.3)
        self.at("says")
        self.play(FadeIn(c[1:]), run_time=0.3)
        self.at("because")
        for i, (w, n) in enumerate(R["whae"][:2]):
            self.play(FadeIn(self.row(w, n, f"{n:,} times", 0.1 - 0.95 * i, BAD if w == "what" else A_C, 11500)), run_time=0.2)
        self.end_section()

    def hidden(self):
        self.section(6)
        self.clear_stage()
        self.at("form")
        self.play(FadeIn(self.box("form", A_C).move_to([-2.6, 1.5, 0])), run_time=0.3)
        self.at("from")
        self.play(FadeIn(Text("(I wanted: from)", font_size=32, color=GREY_B).move_to([2.2, 1.5, 0])), run_time=0.3)
        self.at("real")
        self.play(FadeIn(Text("a real word: nobody notices", font_size=34, color=BAD).move_to([0, 0, 0])), run_time=0.3)
        self.at("1", "one")
        self.play(FadeIn(Text(f"{100 * T['real word']:.1f}% of our mistakes", font_size=36, color=THIRD).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-9
    def names(self):
        self.section(7)
        self.clear_stage()
        self.at("take")
        B = VGroup(*[Rectangle(width=0.3, height=0.9, color=A_C, fill_color=A_C, fill_opacity=0.5, stroke_width=2) for _ in range(20)]).arrange(RIGHT, buff=0.14).move_to([0, 2.6, 0])
        self.play(FadeIn(B), run_time=0.3)
        self.at("away")
        self.play(B[12].animate.shift(0.75 * UP).set_color(THIRD), run_time=0.3)
        self.at("19")
        self.play(FadeIn(Text("dictionary: the other 19", font_size=26, color=GREY_B).move_to([0, 1.75, 0])), run_time=0.3)
        for cue, a, y in (("holmes", "holmes", 0.8), ("darcy", "darcy", -0.35)):
            self.at(cue)
            self.play(FadeIn(self.change(a, NAMES[a][0], y)), run_time=0.3)
        self.at("hong")
        self.play(FadeIn(self.change("hong", NAMES["hong"][0], -1.5)), FadeIn(self.change("kong", NAMES["kong"][0], -2.65)), run_time=0.3)
        self.end_section()

    def many(self):
        self.section(8)
        self.clear_stage()
        k, n = R["names changed"]
        self.at("15")
        D = VGroup(*[Square(0.26, stroke_width=0, fill_color=GREY_D, fill_opacity=0.9) for _ in range(n)]).arrange_in_grid(rows=10, flow_order="dr", buff=0.08).move_to([0, 0.9, 0])
        self.play(FadeIn(D), FadeIn(self.title("15 words that only one novel has, from each of the 20", 3.3, 26)), run_time=0.4)
        self.at("109")
        self.play(*[D[i].animate.set_fill(BAD) for i in range(k)], run_time=0.5)
        self.at("changed")
        self.play(FadeIn(Text(f"{k} of {n} get changed", font_size=36, color=BAD).move_to([0, -1.7, 0])), run_time=0.3)
        self.at("every")
        self.play(FadeIn(Text("jaggers → daggers,  nemo → nero,  becky → beck", font_size=26, color=GREY_B).move_to([0, -2.6, 0])), run_time=0.2)
        self.end_section()

    def share(self):
        self.section(9)
        self.clear_stage()
        o = R["one in ten"]
        self.at("1", "one")
        self.play(FadeIn(self.title("if 1 word in 10 has a mistake: 100 changed words", 3.0)), run_time=0.3)
        s = o["good"] + o["wrong word"] + o["was right before"]
        n = [round(100 * o[k] / s) for k in ("good", "wrong word", "was right before")]
        assert sum(n) == 100
        D = VGroup(*[Square(0.3, stroke_width=0, fill_color=c, fill_opacity=0.9) for k, c in zip(n, (GOOD, ORANGE, BAD)) for _ in range(k)]).arrange_in_grid(rows=5, flow_order="dr", buff=0.12).move_to([0, 1.1, 0])
        self.at("computer")
        self.play(FadeIn(D), run_time=0.4)
        for cue, k, c, t, y in (("right", n[0], GOOD, "repaired", -0.9), ("wrong", n[1], ORANGE, "had a mistake, and got the wrong word", -1.7), ("fine", n[2], BAD, "were fine before", -2.5)):
            self.at(cue)
            self.play(FadeIn(VGroup(Text(str(k), font_size=36, color=c).move_to([-3.5, y, 0], aligned_edge=RIGHT), Text(t, font_size=30, color=GREY_A).move_to([-3.1, y, 0], aligned_edge=LEFT))), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def advice(self):
        self.section(10)
        self.clear_stage()
        self.at("ask")
        self.play(FadeIn(Text("1.  Ask, don't just replace.", font_size=34).move_to([-5.2, 2.3, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("dictionary")
        self.play(FadeIn(Text("2.  Use the words of your own library.", font_size=34).move_to([-5.2, 1.3, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("sherlock")
        b = self.box("holmes", GOOD, 44).move_to([-1.2, -0.7, 0])
        self.play(FadeIn(b), run_time=0.3)
        self.at("known")
        self.play(FadeIn(Text("✓ known", font_size=36, color=GOOD).next_to(b, RIGHT, buff=0.5)), run_time=0.3)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("know")
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        self.at("most")
        self.play(highlight(hl, code, 6), run_time=0.2)
        self.at("mistake")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("side")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.9, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("white")
        self.play(FadeIn(VGroup(self.box("white whale", GOOD), Text("≠", font_size=44, color=BAD), self.box("white", A_C), Text("+", font_size=40), self.box("whale", A_C)).arrange(RIGHT, buff=0.35)), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

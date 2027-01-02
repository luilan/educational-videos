"""Find It: Search and Recommendations, episode 5 — One Word, Many Forms

Render from the repo root:  ./render.sh search q05
Our numbers: code/q05_endings/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q05_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 5"
R = json.loads((Path(__file__).parent / "code/q05_endings/results.json").read_text())
N = R["novels"]
CODE = """def cut(word):
    for end in ("s", "ing", "ed", "ly", "e"):
        if word.endswith(end) and len(word) - len(end) >= 3:
            word = word[:-len(end)]
    return word"""


class EndingsVideo(SearchScene):
    VIDEO = "q05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.idea, self.rules, self.result, self.friends, self.missed, self.test, self.short, self.cases, self.silly, self.code, self.outro):
            f()

    def row(self, name, v, show, y, c, top, w=7.0, x0=-2.6):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show, font_size=30).next_to(r, RIGHT, buff=0.2))

    def word(self, keep, cut="", size=44):
        """A word, its ending in red."""
        t = Text(keep + cut, font_size=size, font="DejaVu Sans Mono")
        if cut:
            t[len(keep):].set_color(BAD)
        return t

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("whales")
        self.play(FadeIn(self.note("whales", B_C, size=40).move_to([0, 2.6, 0])), run_time=0.3)
        self.at("182")
        self.play(FadeIn(self.row("whales", N["whales"]["exact"], f"{N['whales']['exact']} pages", 0.8, B_C, 600)), run_time=0.3)
        self.at("whale")
        self.play(FadeIn(self.row("whale", N["whale"]["exact"], f"{N['whale']['exact']} pages", -0.3, A_C, 600)), run_time=0.3)
        self.at("different")
        self.play(FadeIn(Text("whale  ≠  whales", font_size=40, color=THIRD).move_to([0, -2.0, 0])), run_time=0.3)
        self.end_section()

    def idea(self):
        self.section(2)
        self.clear_stage()
        W = VGroup(*[self.word("whal", e).move_to([-3.6, y, 0], aligned_edge=LEFT) for e, y in (("e", 1.8), ("es", 0.6), ("ing", -0.6))])
        box = self.note("whal", THIRD, size=44).move_to([3.4, 0.6, 0])
        for m, w in zip(W, ("whale", "whales", "whaling")):
            self.at(w)
            self.play(FadeIn(m), run_time=0.2)
        self.at("become")
        self.play(*[GrowArrow(self.arrow(m.get_right(), box.get_left())) for m in W], FadeIn(box), run_time=0.4)
        self.at("same")
        self.play(FadeIn(Text("not a word, but the same for all three", font_size=30, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def rules(self):
        self.section(3)
        self.clear_stage()
        for i, (w, keep, cut) in enumerate((("s", "wing", "s"), ("ing", "heat", "ing"), ("ed", "heat", "ed"), ("l", "exact", "ly"), ("e", "plat", "e"))):
            self.at(w, *{"l": ("ly", "y", "ellie", "and"), "ing": ("cut",)}.get(w, ("cut",)))
            self.play(FadeIn(VGroup(Text("−" + cut, font_size=36, color=BAD).move_to([-3.4, 2.7 - 0.9 * i, 0]), self.word(keep, cut, 40).move_to([-1.0, 2.7 - 0.9 * i, 0], aligned_edge=LEFT))), run_time=0.2)
        self.at("question")
        self.play(FadeIn(Text("the same rules for texts and questions", font_size=32, color=THIRD).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def result(self):
        self.section(4)
        self.clear_stage()
        v = N["whales"]
        self.play(FadeIn(self.title("search for “whales”", 2.6, 32)), FadeIn(self.row("before", v["exact"], f"{v['exact']} pages", 1.0, B_C, 600)), run_time=0.3)
        self.at("577")
        self.play(FadeIn(self.row("after", v["merged"], f"{v['merged']} pages", -0.1, GOOD, 600)), run_time=0.4)
        self.at("three", "3")
        self.play(FadeIn(Text("3 times as many", font_size=36, color=THIRD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def pair(self, keep, cut, other, y, sign="=", color=BAD):
        return VGroup(self.word(keep, cut), Text(sign, font_size=44, color=color), self.word(other)).arrange(RIGHT, buff=0.7).move_to([0, y, 0])

    def friends(self):
        self.section(5)
        self.clear_stage()
        self.at("evening")
        p = self.pair("even", "ing", "even", 2.4)
        self.play(FadeIn(p[0]), run_time=0.3)
        self.at("even")
        self.play(FadeIn(p[1:]), run_time=0.3)
        self.at("search")
        f = N["evening"]["forms"]
        self.play(FadeIn(self.row("evening", f["evening"], f"{f['evening']:,} pages", 1.0, GOOD, 2300, 6.2)), run_time=0.3)
        self.at("2", "two")
        self.play(FadeIn(self.row("even", f["even"], f"{f['even']:,} pages", 0.1, BAD, 2300, 6.2)), run_time=0.3)
        self.at("news")
        self.play(FadeIn(self.pair("new", "s", "new", -1.7)), run_time=0.3)
        self.end_section()

    def missed(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(self.title("still two words", 2.9, 32)), run_time=0.2)
        for w, a, b, y in (("knife", "knife", "knives", 1.5), ("mouse", "mouse", "mice", 0.2), ("run", "run", "ran", -1.1)):
            self.at(w)
            self.play(FadeIn(self.pair(a, "", b, y, "≠")), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-9
    def test(self):
        self.section(7)
        self.clear_stage()
        self.at("113")
        self.play(FadeIn(self.title("113 questions about flight: good texts in the first ten", 3.0)), run_time=0.3)
        a, b, c = 10 * R["exact"]["ten"], 10 * R["ours"]["ten"], R["ours"]["ten against exact"]
        self.at("before", "3")
        self.play(FadeIn(self.row("before", a, f"{a:.1f}", 1.9, A_C, 4)), run_time=0.3)
        self.at("after", "1")
        self.play(FadeIn(self.row("after", b, f"{b:.1f}", 1.0, GOOD, 4)), run_time=0.3)
        self.at("27")
        n = (c["better"], 113 - c["better"] - c["worse"], c["worse"])
        D = VGroup(*[Square(0.2, stroke_width=0, fill_color=col, fill_opacity=0.9) for k, col in zip(n, (GOOD, GREY_D, BAD)) for _ in range(k)]).arrange_in_grid(rows=4, flow_order="dr", buff=0.09).move_to([0, -0.6, 0])
        self.play(FadeIn(D), FadeIn(Text(f"{n[0]} better", font_size=28, color=GOOD).move_to([-3.4, -1.7, 0])), FadeIn(Text(f"{n[1]} the same", font_size=28, color=GREY_B).move_to([0, -1.7, 0])), run_time=0.3)
        self.at("16")
        self.play(FadeIn(Text(f"{n[2]} worse", font_size=28, color=BAD).move_to([3.4, -1.7, 0])), run_time=0.2)
        self.at("could")
        self.play(FadeIn(Text("could be luck", font_size=34, color=THIRD).move_to([0, -2.8, 0])), run_time=0.2)
        self.end_section()

    def short(self):
        self.section(8)
        self.clear_stage()
        self.at("sentences")
        q = "what problems of heat conduction in composite slabs have been solved so far"
        t = Text(q, font_size=23).move_to([0, 2.6, 0])
        self.play(FadeIn(t), run_time=0.3)
        self.at("rarest")
        i = q.replace(" ", "").index("slabs")
        self.play(t[:i].animate.set_opacity(0.25), t[i + 5:].animate.set_opacity(0.25), t[i:i + 5].animate.set_color(THIRD), run_time=0.4)
        v = R["short questions"]["1"]
        self.at("0", "9")
        self.play(FadeIn(Text("only one word per question: good texts in the first ten", font_size=26, color=GREY_A).move_to([0, 1.4, 0])), FadeIn(self.row("before", 10 * v["exact"], f"{10 * v['exact']:.1f}", 0.4, A_C, 1.4)), run_time=0.3)
        self.at("1")
        self.play(FadeIn(self.row("after", 10 * v["ours"], f"{10 * v['ours']:.1f}", -0.5, GOOD, 1.4)), run_time=0.3)
        self.at("small")
        self.play(FadeIn(Text(f"{v['ten']['better']} questions better, {v['ten']['worse']} worse", font_size=32, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def cases(self):
        self.section(9)
        self.clear_stage()
        by = {q["number"]: q for q in R["questions"]}
        one = R["one word at a time"]
        self.at("slabs")
        self.play(FadeIn(self.word("slab", "s").move_to([-3.4, 2.5, 0])), run_time=0.3)
        self.at("slab")
        self.play(FadeIn(Text("slabs: 6 texts\nslab: 11 texts", font_size=28, color=GREY_A, line_spacing=0.9).move_to([-3.4, 1.0, 0])), run_time=0.3)
        self.at("two", "2")
        self.play(FadeIn(Text(f"{by[3]['exact']} → {one['3 slab']} good", font_size=40, color=GOOD).move_to([-3.4, -0.9, 0])), run_time=0.3)
        self.at("flows")
        self.play(FadeIn(self.word("flow", "s").move_to([3.4, 2.5, 0])), run_time=0.3)
        self.at("rare")
        self.play(FadeIn(Text("flows: 136 texts\nflow: 701 texts", font_size=28, color=GREY_A, line_spacing=0.9).move_to([3.4, 1.0, 0])), run_time=0.3)
        self.at("lose")
        self.play(FadeIn(Text(f"{by[209]['exact']} → {one['209 flow']} good", font_size=40, color=BAD).move_to([3.4, -0.9, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def silly(self):
        self.section(10)
        self.clear_stage()
        self.at("first")
        self.play(FadeIn(VGroup(self.word("bounda", "ry", 38), self.word("bounda", "ries", 38)).arrange(RIGHT, buff=1.2).move_to([0, 3.0, 0])), run_time=0.3)
        self.at("gives")
        base, k = -2.3, 1.15
        B = VGroup()
        for i, n in enumerate(range(2, 11)):
            v = 10 * R[f"first {n}"]["ten"]
            r = Rectangle(width=0.8, height=k * v, stroke_width=0, fill_color=THIRD if n == 6 else BAD if n == 3 else A_C, fill_opacity=0.9).move_to([-4.6 + 1.15 * i, base, 0], aligned_edge=DOWN)
            B.add(VGroup(r, Text(f"{v:.1f}", font_size=24).next_to(r, UP, buff=0.1), Text(str(n), font_size=26, color=GREY_A).next_to(r, DOWN, buff=0.15)))
        self.play(FadeIn(B), FadeIn(Text("letters that we keep", font_size=24, color=GREY_B).move_to([0, -3.1, 0])), FadeIn(Text("good texts in the first ten", font_size=24, color=GREY_B).move_to([0, 2.2, 0])), run_time=0.4)
        self.at("worse")
        self.play(Indicate(B[1], color=BAD), run_time=0.5)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("endings")
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        self.at("enough")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("cut")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("did")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.9, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("wrong")
        self.play(FadeIn(VGroup(self.note("whael", BAD, size=36), Text("?", font_size=44, color=THIRD), self.note("whale", A_C, size=36)).arrange(RIGHT, buff=0.6)), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

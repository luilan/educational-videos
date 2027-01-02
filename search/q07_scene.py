"""Find It: Search and Recommendations, episode 7 — Side by Side

Render from the repo root:  ./render.sh search q07
Our numbers: code/q07_phrases/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q07_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 7"
R = json.loads((Path(__file__).parent / "code/q07_phrases/results.json").read_text())
N, F = R["novels"], R["flight"]
CODE = """hits = []
for page in places["white"].keys() & places["whale"].keys():
    for p in places["white"][page]:
        if p + 1 in places["whale"][page]:
            hits.append(page)
            break"""


class PhrasesVideo(SearchScene):
    VIDEO = "q07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.why, self.places, self.result, self.price, self.pairs, self.missed, self.questions, self.heavy, self.advice, self.code, self.outro):
            f()

    def row(self, name, v, show, y, c, top, w=5.8, x0=-1.6):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show, font_size=30).next_to(r, RIGHT, buff=0.2))

    def quote(self, lines, src, y=1.6):
        """Lines of (text, colour) pieces, with the place they come from."""
        L = VGroup()
        for l in lines:
            t = Text("".join(x for x, _ in l), font_size=32)
            k = 0
            for x, c in l:
                n = len(x.replace(" ", ""))
                t[k:k + n].set_color(c)
                k += n
            L.add(t)
        L.arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([0, y, 0])
        box = SurroundingRectangle(L, color=GREY_B, buff=0.35, corner_radius=0.12, stroke_width=2)
        return VGroup(box, L, Text(src, font_size=22, color=GREY_B).next_to(box, DOWN, buff=0.15))

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        v = N["phrases"]["red house"]
        self.at("red")
        self.play(FadeIn(VGroup(self.note("red", BAD, size=36), Text("+", font_size=40), self.note("house", A_C, size=36)).arrange(RIGHT, buff=0.4).move_to([0, 2.5, 0])), run_time=0.3)
        self.at("86")
        self.play(FadeIn(self.row("both words", v["both"], f"{v['both']} pages", 0.8, A_C, 100)), run_time=0.3)
        self.at("red", "house")
        g = self.row("“red house”", 0, "?", -0.3, GOOD, 100)
        self.play(FadeIn(g), run_time=0.3)
        self.at("not", "single")
        self.play(FadeOut(g[2]), FadeIn(Text("0 pages", font_size=40, color=THIRD).next_to(g[0], RIGHT, buff=0.25)), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(2)
        self.clear_stage()
        self.at("page")
        q = self.quote([[("… circle of the hunted sperm ", WHITE), ("whale.", WHITE)], [("The dancing ", WHITE), ("white", WHITE), (" water made by the chase …", WHITE)]], "Moby-Dick, page 352 of our cut")
        self.play(FadeIn(q), run_time=0.3)
        self.at("whale")
        self.play(q[1][0][-6:].animate.set_color(A_C), run_time=0.3)
        self.at("white")
        self.play(q[1][1][10:15].animate.set_color(THIRD), run_time=0.3)
        self.at("water")
        self.play(FadeIn(Text("white water, not a white whale", font_size=34, color=BAD).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    def places(self):
        self.section(3)
        self.clear_stage()
        book, page, w, h = next(x for x in N["places on a page"] if x[1] == 262)
        assert w == [205] and h == [206]
        self.at("place")
        self.play(FadeIn(self.title("Moby-Dick, page 262 of our cut", 2.9, 28)), run_time=0.2)
        S = VGroup(*[Square(1.25, color=GREY_B, stroke_width=2) for _ in range(6)]).arrange(RIGHT, buff=0.12).move_to([0, 0.6, 0])
        nums = VGroup(*[Text(str(203 + i), font_size=24, color=GREY_B).next_to(s, DOWN, buff=0.15) for i, s in enumerate(S)])
        self.play(FadeIn(S), FadeIn(nums), run_time=0.3)
        for cue, i, t, c in (("205", 2, "white", THIRD), ("206", 3, "whale", A_C)):
            self.at(cue)
            self.play(S[i].animate.set_fill(c, 0.35).set_stroke(c), nums[i].animate.set_color(c), FadeIn(Text(t, font_size=26).move_to(S[i])), run_time=0.3)
        self.at("side")
        self.play(FadeIn(Text("206 = 205 + 1:  side by side", font_size=36, color=GOOD).move_to([0, -1.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def result(self):
        self.section(4)
        self.clear_stage()
        v = N["phrases"]["white whale"]
        self.at("white")
        self.play(FadeIn(self.title("search for “white whale”", 2.6, 32)), run_time=0.3)
        self.at("142")
        self.play(FadeIn(self.row("both words", v["both"], f"{v['both']} pages", 1.0, A_C, 150)), run_time=0.3)
        self.at("84")
        self.play(FadeIn(self.row("side by side", v["side by side"], f"{v['side by side']} pages", -0.1, GOOD, 150)), run_time=0.3)
        self.end_section()

    def price(self):
        self.section(5)
        self.clear_stage()
        a, b = N["page numbers"]["bytes"] / 1e6, N["places"]["bytes"] / 1e6
        self.at("memory")
        self.play(FadeIn(self.title("memory for the index", 2.6, 32)), run_time=0.3)
        self.at("1")
        self.play(FadeIn(self.row("pages", a, f"{a:.1f} MB", 1.0, A_C, 6.5)), run_time=0.3)
        self.at("5")
        g = self.row("pages + places", a + b, f"{a + b:.1f} MB", -0.1, GOOD, 6.5)
        self.play(FadeIn(g), run_time=0.3)
        self.at("three", "3")
        self.play(FadeIn(Text(f"{(a + b) / a:.1f} times as much", font_size=36, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def pairs(self):
        self.section(6)
        self.clear_stage()
        self.at("pair")
        self.play(FadeIn(self.title("every pair of neighbours as its own entry?", 2.6, 30)), run_time=0.3)
        self.at("41")
        self.play(FadeIn(self.row("words", N["different words"], f"{N['different words']:,}", 1.0, A_C, 900000)), run_time=0.3)
        self.at("721")
        self.play(FadeIn(self.row("pairs", N["different pairs"], f"{N['different pairs']:,}", -0.1, BAD, 900000)), run_time=0.3)
        self.at("most")
        self.play(FadeIn(Text(f"{100 * N['pairs that come once'] / N['different pairs']:.0f}% of the pairs come only once", font_size=34, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-9
    def missed(self):
        self.section(7)
        self.clear_stage()
        self.at("page")
        self.play(FadeIn(self.quote([[("“… he caught once a ", WHITE), ("whale", A_C), (" in Spitzbergen", WHITE)], [("that was ", WHITE), ("white", THIRD), (" all over.”", WHITE)]], "Moby-Dick, page 9 of our cut")), run_time=0.3)
        self.at("real")
        self.play(FadeIn(Text("a white whale", font_size=36, color=GOOD).move_to([0, -0.9, 0])), run_time=0.3)
        self.at("arent")
        self.play(FadeIn(Text("not side by side: not found", font_size=36, color=BAD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def questions(self):
        self.section(8)
        self.clear_stage()
        s = F["side by side"]
        self.at("questions")
        self.play(FadeIn(self.title("113 questions about flight: good texts in the first ten", 3.0)), run_time=0.3)
        self.at("neighbors", "neighbours")
        self.play(FadeIn(self.note("… boundary layer separation …", GOOD, size=28).move_to([0, 2.1, 0])), run_time=0.3)
        a, b = s["by weight"][0][1], 10 * s["tested"]["ten"]
        self.at("3")
        self.play(FadeIn(self.row("words", a, f"{a:.2f}", 0.8, A_C, 4)), run_time=0.3)
        self.at("3")
        self.play(FadeIn(self.row("words + pairs", b, f"{b:.2f}", -0.2, GOOD, 4)), run_time=0.3)
        self.end_section()

    def heavy(self):
        self.section(9)
        self.at("twice")
        v = dict((w, t) for w, t, _ in F["side by side"]["by weight"])[2]
        self.play(FadeIn(self.row("pairs count double", v, f"{v:.2f}", -1.2, BAD, 4)), run_time=0.3)
        self.at("layer")
        n, _, ((_, _, _), (_, l, _)) = F["weight of a pair"]["boundary layer"]
        self.play(FadeIn(Text(f"“layer”: {l} texts,  “boundary layer”: {n} of them", font_size=30, color=THIRD).move_to([0, -2.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def advice(self):
        self.section(10)
        self.clear_stage()
        self.at("exact")
        self.play(FadeIn(self.note("“captain nemo”", GOOD, size=36).move_to([-2.6, 1.8, 0])), FadeIn(Text("exact words: a phrase", font_size=30, color=GOOD).move_to([3.0, 1.8, 0])), run_time=0.3)
        self.at("quotation")
        self.play(FadeIn(Text("“ … ”", font_size=48, color=THIRD).move_to([0, 0.4, 0])), run_time=0.3)
        self.at("loose")
        self.play(FadeIn(self.note("heat in thin plates", A_C, size=36).move_to([-2.6, -1.0, 0])), FadeIn(Text("loose: single words", font_size=30, color=A_C).move_to([3.0, -1.0, 0])), run_time=0.3)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("pages")
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        self.at("second")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("who")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.9, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("other")
        c = self.note("page", GOOD, size=32)
        o = [self.note("page", A_C, size=26).move_to([x, y, 0]) for x, y in ((-3.6, 0.5), (3.6, 0.5), (-3.6, -1.3), (3.6, -1.3))]
        c.move_to([0, -0.4, 0])
        self.play(FadeIn(c), *[FadeIn(m) for m in o], *[GrowArrow(self.arrow(m.get_right() if m.get_x() < 0 else m.get_left(), c.get_left() if m.get_x() < 0 else c.get_right())) for m in o], run_time=0.4)
        self.end_section()
        finish(self, hold=1.5)

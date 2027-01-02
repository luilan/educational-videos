"""Find It: Search and Recommendations, episode 11 — Better Together

Render from the repo root:  ./render.sh search q11
Our numbers: code/q11_together/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q11_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 11"
R = json.loads((Path(__file__).parent / "code/q11_together/results.json").read_text())
OR = ORANGE
ten = lambda k: 10 * R[k]["ten"]["mean"]
CODE = """points = {}
for ranking in (by_words, by_meaning):
    for place, text in enumerate(ranking, 1):
        points[text] = points.get(text, 0) + 1 / (60 + place)

first_20 = sorted(points, key=points.get, reverse=True)[:20]
best_10 = reader(question, first_20)"""


class TogetherVideo(SearchScene):
    VIDEO = "q11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.places, self.own, self.trained, self.partner, self.reader, self.result, self.why, self.ceiling, self.caution, self.code, self.outro):
            f()

    def row(self, name, v, y, c, show=None, top=5.0, w=6.4, x0=-1.6):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=28, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show or f"{v:.1f}", font_size=30).next_to(r, RIGHT, buff=0.2))

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        a = Circle(1.7, color=A_C, fill_color=A_C, fill_opacity=0.25).move_to([-3.2, 0.5, 0])
        b = Circle(1.7, color=OR, fill_color=OR, fill_opacity=0.25).move_to([3.2, 0.5, 0])
        ta, tb = Text("words", font_size=30, color=A_C).move_to(a), Text("meaning", font_size=30, color=OR).move_to(b)
        self.at("words")
        self.play(FadeIn(a), FadeIn(ta), run_time=0.3)
        self.at("meaning")
        self.play(FadeIn(b), FadeIn(tb), run_time=0.3)
        self.at("together")
        self.play(a.animate.shift(1.9 * RIGHT), ta.animate.shift(1.3 * RIGHT), b.animate.shift(1.9 * LEFT), tb.animate.shift(1.55 * LEFT), run_time=0.6)
        self.at("better")
        self.play(FadeIn(Text("better?", font_size=44, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def places(self):
        self.section(2)
        self.clear_stage()
        head = VGroup(*[Text(t, font_size=26, color=c).move_to([x, 2.6, 0]) for t, c, x in (("place by words", A_C, -2.2), ("place by meaning", OR, 1.4), ("points", THIRD, 4.9))])
        self.at("places")
        self.play(FadeIn(head), run_time=0.3)
        for cue, name, p, q, y, c in (("text", "text A", 1, 50, 1.5, WHITE), ("one", "text B", 5, 5, 0.2, GOOD)):
            self.at(cue)
            s = 1 / (60 + p) + 1 / (60 + q)
            g = VGroup(Text(name, font_size=32).move_to([-5.4, y, 0]), Text(str(p), font_size=36).move_to([-2.2, y, 0]), Text(str(q), font_size=36).move_to([1.4, y, 0]), Text(f"{s:.4f}", font_size=36, color=c).move_to([4.9, y, 0]))
            self.play(FadeIn(g[:3]), run_time=0.3)
            self.g = getattr(self, "g", []) + [g]
        self.at("together")
        self.play(*[FadeIn(g[3]) for g in self.g], FadeIn(Text("points = 1 / (60 + place), from each list", font_size=30, color=THIRD).move_to([0, -1.3, 0])), run_time=0.3)
        self.at("wins")
        self.play(FadeIn(SurroundingRectangle(self.g[1], color=GOOD, buff=0.2)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 3-5
    def own(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(self.title("113 questions: good texts in the first ten", 3.2)), run_time=0.2)
        self.at("3")
        self.play(FadeIn(self.row("words", ten("words"), 2.2, A_C)), run_time=0.3)
        self.at("2")
        self.play(FadeIn(self.row("words + our meaning", ten("words + meaning"), 1.3, BAD)), run_time=0.3)
        self.end_section()

    def trained(self):
        self.section(4)
        self.at("small")
        self.play(FadeIn(Text("a small trained model (MiniLM)", font_size=26, color=GREY_B).move_to([0, 0.35, 0])), run_time=0.2)
        self.at("3")
        self.play(FadeIn(self.row("trained meaning", ten("trained"), -0.5, OR)), run_time=0.3)
        self.at("together")
        self.at("3")
        self.play(FadeIn(self.row("words + trained", ten("words + trained"), -1.4, GOOD)), run_time=0.3)
        self.end_section()

    def partner(self):
        self.section(5)
        self.clear_stage()
        self.at("good")
        self.play(FadeIn(Text("a good partner", font_size=38, color=GOOD).move_to([0, 2.3, 0])), run_time=0.3)
        self.at("finds")
        self.play(FadeIn(self.note("finds other things", A_C, size=34).move_to([-3.2, 0.7, 0])), run_time=0.3)
        self.at("also")
        self.play(FadeIn(Text("and", font_size=34, color=GREY_A).move_to([0, 0.7, 0])), FadeIn(self.note("is good itself", A_C, size=34).move_to([3.0, 0.7, 0])), run_time=0.3)
        self.at("weak")
        self.play(FadeIn(Text("a weak one pushes bad texts into the list", font_size=32, color=BAD).move_to([0, -1.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-9
    def reader(self):
        self.section(6)
        self.clear_stage()
        self.at("20")
        S = VGroup(*[VGroup(Rectangle(width=0.62, height=0.8, color=A_C, stroke_width=2), Text(str(i + 1), font_size=22)) for i in range(20)]).arrange_in_grid(rows=4, buff=0.16).move_to([-4.2, 0.6, 0])
        self.play(FadeIn(S), FadeIn(Text("first 20", font_size=26, color=GREY_A).move_to([-4.2, 2.9, 0])), run_time=0.3)
        self.at("language")
        m = self.note("language model\nreads 20 texts", THIRD, size=30).move_to([0.9, 0.6, 0])
        self.play(GrowArrow(self.arrow(S.get_right(), m.get_left())), FadeIn(m), run_time=0.3)
        self.at("picks")
        T = VGroup(*[Rectangle(width=0.62, height=0.8, color=GOOD, stroke_width=2, fill_color=GOOD, fill_opacity=0.3) for _ in range(10)]).arrange_in_grid(rows=5, buff=0.14).move_to([5.3, 0.6, 0])
        self.play(GrowArrow(self.arrow(m.get_right(), T.get_left())), FadeIn(T), run_time=0.3)
        self.at("shuffle")
        o = [13, 4, 17, 0, 8, 11, 2, 19, 6, 15, 9, 1, 12, 18, 5, 3, 16, 7, 14, 10]
        pos = [s.get_center() for s in S]
        self.play(*[S[i].animate.move_to(pos[j]) for i, j in enumerate(o)], *[S[i][1].animate.set_opacity(0) for i in range(20)], run_time=0.8)
        self.play(FadeIn(Text("shuffled, without our places", font_size=28, color=GREY_A).move_to([-3.0, -2.2, 0])), run_time=0.2)
        self.end_section()

    def result(self):
        self.section(7)
        self.clear_stage()
        k = "reader: words + trained"
        self.play(FadeIn(self.title("good texts in the first ten", 3.1)), FadeIn(self.row("words", ten("words"), 2.2, A_C)), FadeIn(self.row("words + trained", ten("words + trained"), 1.3, A_C)), run_time=0.2)
        self.at("4")
        self.play(FadeIn(self.row("+ reader", ten(k), 0.4, GOOD)), run_time=0.3)
        n, o = (round(113 * R[x]["first"]["mean"]) for x in (k, "words"))
        self.at("93")
        self.play(FadeIn(Text("the first text is good:", font_size=28, color=GREY_A).move_to([0, -0.9, 0])), FadeIn(Text(f"with reader: {n} of 113", font_size=34, color=GOOD).move_to([0, -1.7, 0])), run_time=0.3)
        self.at("78")
        self.play(FadeIn(Text(f"words alone: {o} of 113", font_size=34, color=A_C).move_to([0, -2.5, 0])), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(8)
        self.clear_stage()
        f = [(1400, 5.2, A_C, "1,400 texts", "fast search"), (20, 2.6, THIRD, "20 texts", "careful reader, about 10 s"), (10, 1.9, GOOD, "10 texts", "")]
        self.at("slow")
        self.play(FadeIn(Text("reader: about 10 seconds for 20 texts", font_size=30, color=THIRD).move_to([0, 3.0, 0])), run_time=0.3)
        M = [VGroup(Rectangle(width=w, height=0.9, color=c, fill_color=c, fill_opacity=0.25), Text(t, font_size=28)).move_to([-1.6, 1.5 - 1.7 * i, 0]) for i, (_, w, c, t, _) in enumerate(f)]
        for i, cue in enumerate(("fast", "few", "careful")):
            self.at(cue)
            if i == 0:
                self.play(FadeIn(M[0]), run_time=0.3)
            else:
                a = self.arrow(M[i - 1].get_bottom(), M[i].get_top())
                self.play(GrowArrow(a), FadeIn(M[i]), FadeIn(Text(f[i - 1][4], font_size=26, color=GREY_A).next_to(a, RIGHT, buff=0.3)), run_time=0.3)
        self.end_section()

    def ceiling(self):
        self.section(9)
        self.clear_stage()
        p = R["perfect reader"]["words + trained"]
        self.play(FadeIn(self.title("good texts in the first ten", 2.9)), FadeIn(self.row("our reader", ten("reader: words + trained"), 1.6, GOOD, top=8)), run_time=0.2)
        self.at("perfect")
        self.play(FadeIn(self.row("perfect reader", p, 0.6, THIRD, top=8)), run_time=0.3)
        self.at("other")
        self.play(FadeIn(self.row("perfect search", self.best(), -0.4, GREY_B, top=8)), run_time=0.3)
        self.at("made")
        self.play(FadeIn(Text("not in the first 20: no reader can find it", font_size=32, color=BAD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def best(self):
        return 10 * json.loads((Path(__file__).parent / "code/q04_measure/results.json").read_text())["best possible ten"]

    # ------------------------------------------------------------------ 10-12
    def caution(self):
        self.section(10)
        self.clear_stage()
        self.at("old")
        self.play(FadeIn(self.note("questions and answers from the 1960s, public", A_C, size=32).move_to([0, 1.8, 0])), run_time=0.3)
        self.at("seen")
        self.play(FadeIn(Text("Has the language model seen them before?", font_size=34, color=BAD).move_to([0, 0.2, 0])), run_time=0.3)
        self.at("own")
        self.play(FadeIn(Text("Test it on your own questions, too.", font_size=34, color=THIRD).move_to([0, -1.3, 0])), run_time=0.3)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=23)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("gives")
        hl.match_y(code.line_numbers[3])
        self.play(Create(hl), run_time=0.2)
        self.at("20")
        self.play(highlight(hl, code, 5), run_time=0.2)
        self.at("reader")
        self.play(highlight(hl, code, 6), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("people")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.2, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("shop")
        self.play(FadeIn(Text("recommended for you", font_size=28, color=GREY_A).move_to([0, 1.0, 0])), FadeIn(VGroup(*[VGroup(RoundedRectangle(width=1.7, height=1.7, corner_radius=0.12, color=c, fill_color=c, fill_opacity=0.2), Text("?", font_size=48, color=c)) for c in (A_C, B_C, THIRD, OR)]).arrange(RIGHT, buff=0.5).move_to([0, -0.5, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

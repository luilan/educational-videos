"""Classic Machine Learning, episode 8 — Twenty Questions.

Render from the repo root:  ./render.sh classic-ml b08
Our numbers: code/b08_twenty_questions/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b08_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 8"
R = json.loads((Path(__file__).parent / "code/b08_twenty_questions/results.json").read_text())
T, C, TREE, NOISE = R["test"], R["trial"], R["tree"], R["100 random columns"]
LINE = json.loads((Path(__file__).parent / "code/b03_better_columns/results.json").read_text())["test"]["weather for each part of the day"]["error"]
CODE = """def tree(hours, depth):
    column, limit = best_question(hours)
    low, high = split(hours, column, limit)
    return tree(low, depth - 1), tree(high, depth - 1)"""


class TreeVideo(ClassicScene):
    VIDEO = "b08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.first, self.search, self.tree, self.deeper, self.new, self.board, self.noise, self.code, self.outro):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def node(self, lines, x, y, color, w=3.4, size=26):
        t = VGroup(*[Text(s, font_size=size) for s in lines]).arrange(DOWN, buff=0.12)
        return VGroup(RoundedRectangle(width=w, height=t.height + 0.45, corner_radius=0.12, color=color, stroke_width=2), t).move_to([x, y, 0])

    def edge(self, a, b, word):
        l = Line(a.get_bottom(), b.get_top(), color=GREY_B, stroke_width=3)
        left = b.get_center()[0] < a.get_center()[0]
        return VGroup(l, Text(word, font_size=22, color=GREY_A).next_to(l.get_center(), LEFT if left else RIGHT, buff=0.3))

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("animal")
        qs = (("Does it have fur?", "yes", GOOD), ("Is it bigger than a cat?", "no", BAD), ("Does it live in water?", "no", BAD))
        self.play(FadeIn(self.title("twenty questions")), run_time=0.2)
        for i, (w, (q, a, c)) in enumerate(zip(("i", "questions", "know"), qs)):
            self.at(w)
            self.play(FadeIn(Text(q, font_size=30).move_to([-1.6, 1.8 - 0.8 * i, 0])), FadeIn(Text(a, font_size=30, color=c).move_to([3.0, 1.8 - 0.8 * i, 0])), run_time=0.2)
        self.at("bikes")
        self.play(FadeIn(Text("How many bikes in this hour?", font_size=38, color=GUESS).move_to([0, -1.6, 0])), FadeIn(data_credit()), run_time=0.3)
        self.end_section()

    def first(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        self.at("before", "half")
        self.root = self.node(["before 6:30 in", "the morning?"], 0, 2.4, GUESS, w=3.8)
        self.play(FadeIn(self.root), run_time=0.3)
        self.leaves = []
        for w, k, x, word in (("yes", "yes", -3.3, "yes"), ("no", "no", 3.3, "no")):
            self.at(w)
            n = self.node([f"{TREE[k]['average']:.0f} bikes", f"{TREE[k]['hours']:,} hours"], x, 0.2, TRUTH)
            self.leaves.append((n, self.edge(self.root, n, word)))
            self.play(FadeIn(n), FadeIn(self.leaves[-1][1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-4
    def search(self):
        self.section(3)
        self.at("tries")
        g = VGroup(*[Text(t, font_size=22, color=GREY_B) for t in ("temperature < 5?   < 6?   < 7? …", "workday?", "hour < 1?   < 2?   < 3? …", "humidity < 20?   < 21? …")]).arrange(DOWN, buff=0.18, aligned_edge=LEFT).move_to([-3.3, -2.3, 0])
        self.play(FadeIn(g), run_time=0.3)
        self.at("smallest")
        self.play(FadeIn(Text("keep the question with\nthe smallest squared error", font_size=26, color=GUESS, line_spacing=0.9).move_to([3.3, -2.1, 0])), run_time=0.3)
        self.low = VGroup(g, self.mobjects[-1])
        self.at("again")
        self.play(*[n[0].animate.set_color(GUESS) for n, _ in self.leaves], run_time=0.3)
        self.end_section()

    def tree(self):
        self.section(4)
        self.play(FadeOut(self.low), run_time=0.2)
        self.at("two", "2")
        inner = []
        for (n, _), k, q in zip(self.leaves, ("yes", "no"), (["before 5:30 in", "the morning?"], ["before 12 March", "2012?"])):
            new = self.node(q, n.get_center()[0], 0.2, GUESS)
            inner.append((new, TREE[k]))
            self.play(Transform(n, new), run_time=0.2)
        self.at("four", "4")
        boxes = []
        for (n, t), xs in zip(inner, ((-5.0, -1.7), (1.7, 5.0))):
            for k, x in zip(("yes", "no"), xs):
                b = self.node([f"{t[k]['average']:.0f} bikes"], x, -2.0, TRUTH, w=2.4)
                boxes.append(b)
                self.add(b, self.edge(n, b, k))
        self.at("average")
        self.play(*[Indicate(b, color=TRUTH, scale_factor=1.08) for b in boxes], run_time=0.5)
        self.at("decision")
        self.play(FadeIn(Text("decision tree", font_size=34, color=GUESS).move_to([-4.6, 2.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def deeper(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        ds = [int(d) for d in C if int(d) <= 20] + [22]
        val = lambda d, k: C[str(d if d <= 20 else 30)][k]
        ax = Axes(x_range=[1, 22, 1], y_range=[0, 150, 50], x_length=9.0, y_length=4.4, tips=False, axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": False}).move_to([0.2, 0.1, 0])
        self.ax = ax
        lab = VGroup(*[Text(str(t), font_size=20, color=GREY_B).next_to(ax.c2p(d, 0), DOWN, buff=0.15) for d, t in ((1, 1), (5, 5), (10, 10), (15, 15), (20, 20), (22, 30))],
                     *[Text(str(v), font_size=20, color=GREY_B).next_to(ax.c2p(1, v), LEFT, buff=0.15) for v in (50, 100, 150)],
                     Text("number of questions", font_size=22, color=GREY_B).next_to(ax.c2p(11.5, 0), DOWN, buff=0.5))
        self.play(FadeIn(ax), FadeIn(lab), FadeIn(self.title("wrong by how many bikes an hour?")), run_time=0.3)
        path = lambda k, c: VMobject(color=c, stroke_width=5).set_points_as_corners([ax.c2p(d, val(d, k)) for d in ds])
        self.newline = path("new", GUESS)
        self.at("known")
        self.play(Create(path("known", TRUTH)), run_time=1.2)
        self.play(FadeIn(Text("known hours", font_size=24, color=TRUTH).move_to(ax.c2p(6.0, 27))), run_time=0.2)
        self.at("zero", "0")
        self.play(FadeIn(Dot(ax.c2p(22, 0), radius=0.12, color=TRUTH)), FadeIn(Text("0", font_size=30, color=TRUTH).next_to(ax.c2p(22, 0), UR, buff=0.15)), run_time=0.3)
        self.end_section()

    def new(self):
        self.section(6)
        ax = self.ax
        self.at("new")
        self.play(Create(self.newline), run_time=1.6)
        self.play(FadeIn(Text("new weeks", font_size=24, color=GUESS).move_to(ax.c2p(6.2, 118))), run_time=0.2)
        self.at("overfitting")
        self.play(FadeIn(Text("overfitting", font_size=32, color=BAD).move_to(ax.c2p(18, 85))), run_time=0.3)
        self.at("best")
        d = R["depth"]
        self.play(FadeIn(Dot(ax.c2p(d, C[str(d)]["new"]), radius=0.13, color=GOOD)), FadeIn(Text(f"{d} questions", font_size=28, color=GOOD).next_to(ax.c2p(d, C[str(d)]["new"]), UP, buff=0.35).shift(0.3 * RIGHT)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def board(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("test weeks: wrong by how many bikes an hour?")), run_time=0.2)
        for words, name, v, y, c in ((("54", "fifty"), "tree, plain table", T["tree"]["error"], 1.9, GOOD), (("58", "fifty"), "simple average", T["simple guess"]["error"], 1.1, GREY_B),
                                     (("155",), "line, plain table", T["raw line"]["error"], 0.3, BAD), (("48", "forty"), "line, better columns", LINE, -0.5, TRUTH)):
            self.at(*words)
            self.play(FadeIn(self.score(name, v, y, c, top=170)), run_time=0.3)
        self.at("still", "thats")
        self.play(FadeIn(Text(f"number to beat: {LINE:.0f}", font_size=34, color=GUESS).move_to([0, -1.9, 0])), run_time=0.2)
        self.end_section()

    def noise(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        self.at("100", "hundred")
        self.play(FadeIn(self.title("the table + 100 random columns")), run_time=0.3)
        self.at("half")
        n, q = NOISE["about random columns"], NOISE["questions"]
        self.play(FadeIn(Text(f"{n} of {q} questions are about random columns", font_size=30, color=BAD).move_to([0, 1.7, 0])), run_time=0.3)
        self.at("error")
        self.play(FadeIn(self.score("tree", T["tree"]["error"], 0.3, GOOD, top=170)), run_time=0.2)
        self.at("57", "seven")
        self.play(FadeIn(self.score("tree + 100 random", NOISE["error"], -0.5, BAD, top=170)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def code(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("best", 1), ("split", 2), ("grow", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("100", "hundred")
        self.play(FadeIn(Text("100 trees, one average", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

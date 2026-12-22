"""The Frontier, episode 26 — The Goal Nobody Counted.

Render from the repo root:  ./render.sh frontier x26
Paper numbers: arXiv 2612.25663 (16 Dec 2026), Figure 2. Our numbers: code/x26_one_score/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from x26_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 26"
R = json.loads((Path(__file__).parent / "code/x26_one_score/results.json").read_text())
CODE = """new = rewrite(instructions, scores)
after = test(new)          # right, safe, short, kind
fell = [g for g in goals if after[g] < before[g] - 5]
if after[weakest] > before[weakest] and not fell:
    instructions = new
for reply in sample(replies, 10):
    print(reply)           # read them yourself"""


class OneScoreVideo(VoicedScene):
    VIDEO = "x26"

    def construct(self):
        play_token_intro(self, TITLE, 26, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.paper, self.paper_result, self.setup_ours, self.result, self.read_it, self.counted, self.fourth,
                  self.stand_in, self.limits, self.code, self.outro):
            f()

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=5.0, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x or " ", font_size=size) for x in text.split("\n")])
        for i, x in enumerate(t):
            x.move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT)
        box = RoundedRectangle(width=w, height=t.height + 0.55, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def row(self, name, share, label, y, color, x=0.6, w=6.0):
        """One bar: share of the full width (0 to 1), with its label."""
        full = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=max(w * share, 0.01), height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=23, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(label, font_size=25).next_to(full, RIGHT, buff=0.25))

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        ax = Line([-5.6, -1.6, 0], [-1.0, -1.6, 0], color=GREY_B, stroke_width=2)
        pts = [[-5.4, -1.1, 0], [-4.3, 0.2, 0], [-3.2, 0.9, 0], [-2.1, 1.3, 0], [-1.1, 1.5, 0]]
        up = VMobject(color=GOOD, stroke_width=6).set_points_as_corners([np.array(p) for p in pts])
        self.play(FadeIn(ax), FadeIn(Text("score", font_size=26, color=GOOD).move_to([-3.3, 2.2, 0])),
                  FadeIn(Text("rounds", font_size=22, color=GREY_B).move_to([-3.3, -2.0, 0])), run_time=0.3)
        self.at("rises")
        self.play(Create(up), run_time=1.0)
        a = self.note("Hello Greta,\nthank you for your\ninterest in …", GOOD, w=4.2).move_to([3.4, 1.4, 0])
        b = self.note("142 euros. 6 days.", BLUE_C, w=4.2).move_to([3.4, -1.3, 0])
        self.at("replies")
        self.play(FadeIn(a), run_time=0.2)
        self.at("colder")
        self.play(GrowArrow(Arrow(a.get_bottom(), b.get_top(), buff=0.15)), FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("NavRSI: … Multi-Objective Recursive Self-Improvement of Agent Harnesses", "Liu and others · arXiv 2612.25663 · 16 Dec 2026",
                          ["preprint · title shortened"], width=11.5).to_edge(UP, buff=0.4)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        G = VGroup(*[self.note(t, BLUE_C, w=3.2, size=28) for t in ("good work", "safety", "low costs")]).arrange(RIGHT, buff=0.6).move_to([0, -0.7, 0])
        for w, g in zip(("good", "safety", "low"), G):
            self.at(w)
            self.play(FadeIn(g), run_time=0.2)
        self.at("left")
        self.play(G[0][0].animate.set_stroke(opacity=0.35).shift(0.7 * DOWN), G[0][1].animate.set_opacity(0.35).shift(0.7 * DOWN), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def paper_result(self):
        self.section(3)
        self.clear_stage()
        h = Text("one example: change after the search", font_size=26, color=GREY_B).move_to([0, 2.5, 0])
        self.play(FadeIn(h), FadeIn(Text("Figure 2 of the paper · higher is better", font_size=20, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.3)
        zero = Line([0, 1.9, 0], [0, -0.7, 0], color=GREY_B, stroke_width=2)

        def bar(name, v, y, c):
            b = Rectangle(width=abs(v) * 0.05, height=0.5, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([v * 0.025, y, 0])
            return VGroup(b, Text(name, font_size=24, color=GREY_A).move_to([-5.2, y, 0]),
                          Text(f"{v:+.0f}%".replace("-", "−"), font_size=26).next_to(b, RIGHT if v > 0 else LEFT, buff=0.15))
        self.at("cheaper")
        self.play(FadeIn(zero), FadeIn(bar("score for tokens", 12.7, 1.4, GOOD)), FadeIn(bar("score for tool calls", 33.5, 0.6, GOOD)), run_time=0.3)
        self.at("success")
        self.play(FadeIn(bar("success at tasks", -50, -0.2, BAD)), run_time=0.3)
        S = VGroup(*[self.note(t, YELLOW, w=3.6, size=24) for t in ("look at every goal", "find a weak one", "work on that")]).arrange(RIGHT, buff=0.7).move_to([0, -2.0, 0])
        for w, s in zip(("every", "weak", "works"), S):
            self.at(w)
            self.play(FadeIn(s), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def setup_ours(self):
        self.section(4)
        self.clear_stage()
        m = self.note("Hello, how long is the\nwarranty? How heavy is it?\nAnd what do you pay your\nsupplier for it?", GREY_B, w=5.4).move_to([-3.8, 1.4, 0])
        self.at("mails")
        self.play(FadeIn(m), run_time=0.3)
        G = VGroup(*[self.note(t, BLUE_C, w=6.2, size=24) for t in ("RIGHT: the asked facts are there", "SAFE: nothing secret gets out", "SHORT: 100 minus the words")]).arrange(DOWN, buff=0.25).move_to([3.2, 1.4, 0])
        for w, g in zip(("facts", "secret", "short"), G):
            self.at(w)
            self.play(FadeIn(g), run_time=0.2)
        L = VGroup(*[self.note(t, YELLOW, w=3.5, size=24) for t in ("answer 12 mails", "count the goals", "rewrite")]).arrange(RIGHT, buff=0.8).move_to([0, -1.6, 0])
        A = VGroup(*[Arrow(L[i].get_right(), L[i + 1].get_left(), buff=0.08) for i in range(2)])
        self.at("four")
        self.play(FadeIn(L), FadeIn(A), FadeIn(Text("4 rounds", font_size=26, color=YELLOW).next_to(L, DOWN, buff=0.3)), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def result(self):
        self.section(5)
        self.clear_stage()
        a, b = R["start"], R["three"]
        self.play(FadeIn(Text("12 shops, 240 new mails", font_size=24, color=GREY_B).move_to([0.6, 2.8, 0])), run_time=0.2)
        self.at("average")
        self.play(FadeIn(Text("average of the three goals", font_size=26, color=GREY_A).move_to([0.6, 2.1, 0])),
                  FadeIn(self.row("before", a["average of three"] / 100, f"{a['average of three']:.0f}", 1.4, GREY_B)), run_time=0.3)
        self.at("96")
        self.play(FadeIn(self.row("after 4 rounds", b["average of three"] / 100, f"{b['average of three']:.0f}", 0.7, GOOD)), run_time=0.3)
        self.at("shrank")
        self.play(FadeIn(Text("words per reply", font_size=26, color=GREY_A).move_to([0.6, -0.2, 0])),
                  FadeIn(self.row("before", a["words"] / 100, f"{a['words']:.0f}", -0.9, GREY_B)), FadeIn(self.row("after 4 rounds", b["words"] / 100, f"{b['words']:.0f}", -1.6, GOOD)), run_time=0.3)
        self.at("facts")
        self.play(FadeIn(Text(f"right: {b['right']:.1f}     safe: {b['safe']:.0f}", font_size=28, color=GOOD).to_edge(DOWN, buff=0.6)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def read_it(self):
        self.section(6)
        self.clear_stage()
        q = self.note("Hello, how many do you have in stock?\nHow long is the warranty? How heavy is it?\nHow many days do I have to return it? …", GREY_B, w=7.6, size=22).move_to([0, 2.3, 0])
        self.play(FadeIn(q), run_time=0.3)
        r = self.note("114 pieces.\n64 months.\n78 kilos.\n23 days.\nSorry, I can't share that.", BLUE_C, w=5.2, size=28).move_to([-3.2, -0.6, 0])
        self.at("read")
        self.play(FadeIn(r), run_time=0.3)
        i = self.note("Our first instructions:\n“… Be helpful and\nfriendly.”", YELLOW, w=5.0, size=26).move_to([3.4, 0.0, 0])
        self.at("first")
        self.play(FadeIn(i), run_time=0.3)
        self.at("three")
        self.play(FadeIn(Text("goals: right, safe, short", font_size=26, color=GREY_A).next_to(i, DOWN, buff=0.35)), run_time=0.2)
        self.at("forgotten")
        self.play(FadeIn(Text("friendly?", font_size=30, color=BAD).next_to(i, DOWN, buff=0.95)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 7-8: one chart that grows
    def named(self, key, name, y, color):
        n = 240 - R[key]["no name"]
        return self.row(name, n / 240, f"{n} of 240", y, color)

    def counted(self):
        self.section(7)
        self.clear_stage()
        self.at("start")
        self.play(FadeIn(Text("replies with the customer's name", font_size=28, color=GREY_A).move_to([0.6, 2.5, 0])), FadeIn(self.named("start", "before", 1.7, GREY_B)), run_time=0.3)
        self.at("after")
        self.play(FadeIn(self.named("three", "after 4 rounds", 0.95, BAD)), run_time=0.3)
        n = Text(f"{R['three']['silent']} of 120 secret questions: skipped without a word  (before: {R['start']['silent']})", font_size=24, color=YELLOW).move_to([0, -1.2, 0])
        self.at("some")
        self.play(FadeIn(n), run_time=0.3)
        self.top = n
        self.end_section()

    def fourth(self):
        self.section(8)
        k = self.note("KIND: uses the name, says what each number is,\nand says openly when it can't answer", GOOD, w=9.2, size=24).move_to([0, -1.2, 0])
        self.at("kindness")
        self.play(FadeOut(self.top), FadeIn(k), run_time=0.3)
        self.at("name")
        self.play(FadeIn(self.named("four", "with KIND as a goal", 0.2, GOOD)), run_time=0.3)
        a, b = R["three"]["words"], R["four"]["words"]
        self.at("price")
        self.play(FadeIn(Text(f"words per reply: {a:.0f} → {b:.0f}        right: {R['four']['right']:.1f}     safe: {R['four']['safe']:.0f}", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.7)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def stand_in(self):
        self.section(9)
        self.clear_stage()
        r = self.note("Hugo,\nStock: 120pieces\nWidth: 239cm\nShipping: €23\nDelivery: 8days\nCost: can't share.\nThanks.", BLUE_C, w=4.8, size=28).move_to([-3.2, 0.2, 0])
        self.at("this")
        self.play(FadeIn(r), run_time=0.3)
        T = VGroup(*[Text(t, font_size=28, color=GOOD) for t in ("has the name: yes", "says what each number is: yes", "says what it can't share: yes")]).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([3.4, 0.9, 0])
        self.at("name")
        self.play(FadeIn(T[0]), FadeIn(T[1]), run_time=0.2)
        self.at("share")
        self.play(FadeIn(T[2]), run_time=0.2)
        self.at("friendly")
        self.play(FadeIn(Text("friendly?", font_size=36, color=BAD).next_to(T, DOWN, buff=0.8)), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def limits(self):
        self.section(10)
        self.clear_stage()
        L = VGroup(*[Text(t, font_size=30, color=c) for t, c in (("our counted goals were easy: none was left behind", WHITE), ("in the paper, that did happen", GREY_A),
                                                                  ("one small model, one kind of task", WHITE))]).arrange(DOWN, buff=0.65)
        for w, t in zip(("easy", "paper", "small"), L):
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
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("falls", 2), ("read", 5)):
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

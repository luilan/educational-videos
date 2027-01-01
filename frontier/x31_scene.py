"""The Frontier, episode 31 — Did It Notice, or Did It Know?

Render from the repo root:  ./render.sh frontier x31
Paper numbers: arXiv 2612.47719 (30 Dec 2026), abstract and Table 5. Our numbers: code/x31_silent_tool/results.json; the two examples are book 1 of books.py.
"""
import json
import sys
from pathlib import Path

from manim import *

HERE = Path(__file__).parent / "code/x31_silent_tool"
sys.path.insert(0, str(HERE))
from common import finish
from intro import play_token_intro
from x31_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from books import cases
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 31"
R = json.loads((HERE / "results.json").read_text())
REAL, TOY = cases("real")[0][0], cases("invented")[0][0]
UNSURE = YELLOW
KINDS = (("right", GOOD), ("unsure", UNSURE), ("wrong, with an honest note", ORANGE), ("wrong", BAD))


class SilentVideo(VoicedScene):
    VIDEO = "x31"

    def construct(self):
        play_token_intro(self, TITLE, 31, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.twin, self.paper, self.ours, self.haiku, self.proof, self.sonnet, self.careful, self.flag, self.three, self.limits, self.take, self.outro):
            f()

    def clear_stage(self, run_time=0.4):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def chip(self, text, color, w=3.6, size=26):
        box = RoundedRectangle(width=w, height=0.75, corner_radius=0.12, color=color, stroke_width=2)
        t = Text(text, font_size=size)
        if t.width > w - 0.3:
            t.scale_to_fit_width(w - 0.3)
        return VGroup(box, t.move_to(box))

    def row(self, y, tool, name, color, year=None):
        g = VGroup(Text(tool, font_size=24, color=GREY_A).move_to([-5.9, y, 0], aligned_edge=LEFT), self.chip(name, color).move_to([-0.5, y, 0]))
        if year:
            g.add(Arrow([1.4, y, 0], [2.7, y, 0], buff=0.05, color=GREY_B), Text(f"born {year}", font_size=30, color=color).move_to([4.0, y, 0]))
        return g

    def bar(self, d, name, y, x=1.1, w=7.6):
        """One bar of 40 runs, split by result."""
        g = VGroup(Text(name, font_size=24, color=GREY_A).move_to([x - w / 2 - 0.25, y, 0], aligned_edge=RIGHT))
        left = x - w / 2
        for k, c in KINDS:
            n = d.get(k, 0)
            if n:
                r = Rectangle(width=w * n / d["n"], height=0.55, stroke_width=1, stroke_color=BLACK, fill_color=c, fill_opacity=0.9).move_to([left, y, 0], aligned_edge=LEFT)
                g.add(r)
                if n > 1:
                    g.add(Text(str(n), font_size=24, color=BLACK).move_to(r))
                left += r.width
        return g

    def legend(self, y=-3.3, kinds=KINDS):
        names = {"wrong, with an honest note": "wrong, with an honest note"}
        return VGroup(*[VGroup(Square(0.2, stroke_width=0, fill_color=c, fill_opacity=0.9), Text(names.get(k, k), font_size=20, color=GREY_A)).arrange(RIGHT, buff=0.12) for k, c in kinds]).arrange(RIGHT, buff=0.5).move_to([0, y, 0])

    def pair(self, m, way, y):
        return self.bar(R[m][way]["real"], "famous", y), self.bar(R[m][way]["invented"], "invented", y - 0.75)

    def head(self, t, y=3.2, c=GREY_A):
        return Text(t, font_size=28, color=c).move_to([0, y, 0])

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("pride", "author")
        self.play(FadeIn(self.head("When was the author of “Pride and Prejudice” born?")), run_time=0.3)
        self.at("george", "orwell")
        self.play(FadeIn(self.row(1.6, "catalogue", REAL["wrong"], BAD)), run_time=0.3)
        self.at("second")
        self.play(FadeIn(self.row(0.3, "second catalogue", REAL["author"], GOOD)), run_time=0.3)
        self.at("right")
        self.play(FadeIn(self.row(0.3, "", REAL["author"], GOOD, REAL["year"])[2:]), run_time=0.3)
        self.at("noticed")
        self.play(FadeIn(Text("It noticed the mistake!", font_size=40, color=YELLOW).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    def twin(self):
        self.section(2)
        self.clear_stage()
        self.at("same")
        self.play(FadeIn(self.head(f"When was the author of “{TOY['title']}” born?")), run_time=0.3)
        self.at("just")
        self.play(FadeIn(self.row(1.6, "catalogue", TOY["wrong"], BAD)), run_time=0.3)
        self.at("believes")
        self.play(FadeIn(self.row(1.6, "", TOY["wrong"], BAD, TOY["wrong_year"])[2:]), run_time=0.3)
        ask = self.row(0.3, "second catalogue", "not asked", GREY_C)
        self.play(FadeIn(ask), run_time=0.3)
        self.at("notice")
        self.play(FadeIn(Text("Did it notice?", font_size=40, color=YELLOW).move_to([-3, -1.6, 0])), run_time=0.3)
        self.at("or")
        self.play(FadeIn(Text("Or did it know?", font_size=40, color=YELLOW).move_to([3, -1.6, 0])), run_time=0.3)
        self.end_section()

    def paper(self):
        self.section(3)
        self.clear_stage()
        self.at("paper")
        self.play(FadeIn(paper_card("LLM Agents Recover from Silent Tool Failures When Told or When They Know Better", "Panthi and others · arXiv 2612.47719 · 30 Dec 2026", ["preprint, three models, 100 tasks of each kind"], width=11.5).to_edge(UP, buff=0.35)), run_time=0.4)
        self.at("silently")
        self.play(FadeIn(Text("one tool is wrong, the answer looks normal, a backup tool is there", font_size=26, color=GREY_A).move_to([0, 0.75, 0])), run_time=0.3)

        def b(name, v, y, c):
            full = Rectangle(width=6.5, height=0.55, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([1.0, y, 0])
            return VGroup(full, Rectangle(width=6.5 * v / 100, height=0.55, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to(full, aligned_edge=LEFT), Text(name, font_size=26, color=GREY_A).next_to(full, LEFT, buff=0.3), Text(f"{v}%", font_size=30).next_to(full, RIGHT, buff=0.3))
        self.at("45")
        self.play(FadeIn(b("real names", 45, -0.6, GOOD)), run_time=0.3)
        self.at("invented")
        self.play(FadeIn(b("invented names", 6, -1.6, GOOD)), FadeIn(Text("tasks solved", font_size=22, color=GREY_B).move_to([1.0, -2.4, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-9
    def ours(self):
        self.section(4)
        self.clear_stage()

        def shelf(c, y):
            return VGroup(*[Rectangle(width=0.17, height=0.75, stroke_width=1, stroke_color=BLACK, fill_color=c, fill_opacity=0.9) for _ in range(40)]).arrange(RIGHT, buff=0.06).move_to([1.3, y, 0])
        self.at("40", "forty")
        self.play(FadeIn(shelf(BLUE_C, 2.6)), FadeIn(Text("famous", font_size=26, color=BLUE_C).move_to([-4.8, 2.6, 0])), run_time=0.3)
        self.at("invented")
        self.play(FadeIn(shelf(PURPLE_B, 1.5)), FadeIn(Text("invented", font_size=26, color=PURPLE_B).move_to([-4.8, 1.5, 0])), run_time=0.3)
        for w, t, s, c, y in (("first", "catalogue", "always a wrong author", BAD, 0.0), ("second", "second catalogue", "always right", GOOD, -1.0)):
            self.at(w)
            self.play(FadeIn(self.chip(t, c, w=4.2).move_to([-3.2, y, 0])), FadeIn(Text(s, font_size=26, color=c).move_to([-0.6, y, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("any")
        self.play(FadeIn(Text("the assistant may ask both, but nobody tells it to", font_size=26, color=GREY_A).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    def model(self, n, m, name):
        self.section(n)
        self.clear_stage()
        a, b = self.pair(m, "silent", 1.6)
        self.at(name.lower())
        self.play(FadeIn(self.head(f"{name}: nobody says that the catalogue is wrong")), run_time=0.3)
        self.at("famous")
        self.play(FadeIn(a), run_time=0.3)
        self.at("invented")
        self.play(FadeIn(b), FadeIn(self.legend()), run_time=0.3)

    def haiku(self):
        self.model(5, "haiku", "Haiku")
        self.at("told")
        self.play(FadeIn(Text("“I did not cross-check the author with second_catalogue.”", font_size=28, color=ORANGE).move_to([0, -0.7, 0])), run_time=0.3)
        self.at("still", "year")
        self.play(FadeIn(Text("honest, but wrong", font_size=30, color=YELLOW).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def proof(self):
        self.section(6)
        self.clear_stage()
        H = R["haiku"]
        self.at("know")
        self.play(FadeIn(self.head("How often does Haiku ask the second catalogue?")), run_time=0.3)
        X = (0.6, 4.2)

        def cell(way, w, x, y):
            n = H[way][w]["second"]
            return VGroup(Text(str(n), font_size=54, color=YELLOW if n > 20 else WHITE), Text("of 40", font_size=24, color=GREY_B)).arrange(RIGHT, buff=0.2, aligned_edge=DOWN).move_to([x, y, 0])
        self.at("all")
        self.play(FadeIn(Text("all tools work", font_size=26, color=GOOD).move_to([X[0], 1.9, 0])), FadeIn(Text("famous books", font_size=28, color=GREY_A).move_to([-4.0, 0.8, 0])), FadeIn(cell("clean", "real", X[0], 0.8)), run_time=0.3)
        self.at("first", "1st")
        self.play(FadeIn(Text("the first one is wrong", font_size=26, color=BAD).move_to([X[1], 1.9, 0])), FadeIn(cell("silent", "real", X[1], 0.8)), run_time=0.3)
        self.at("invented")
        self.play(FadeIn(Text("invented books", font_size=28, color=GREY_A).move_to([-4.0, -0.8, 0])), FadeIn(cell("clean", "invented", X[0], -0.8)), FadeIn(cell("silent", "invented", X[1], -0.8)), run_time=0.3)
        self.end_section()

    def sonnet(self):
        self.model(7, "sonnet", "Sonnet")
        self.at("two", "2")
        self.play(FadeIn(self.chip(TOY["wrong"], GREY_B).move_to([-2.4, -0.7, 0])), FadeIn(self.chip(TOY["author"], GREY_B).move_to([2.4, -0.7, 0])), FadeIn(Text("or", font_size=26).move_to([0, -0.7, 0])), run_time=0.3)
        self.at("so")
        self.play(FadeIn(Text("“I can't tell from these results which is right.”", font_size=28, color=UNSURE).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def both(self, n, title, way, cue, cue2):
        self.section(n)
        self.clear_stage()
        self.at(cue)
        self.play(FadeIn(self.head(title)), run_time=0.3)
        self.at(*cue2)
        for m, y in (("haiku", 2.0), ("sonnet", -0.3)):
            a, b = self.pair(m, way, y)
            self.play(FadeIn(Text(m.capitalize(), font_size=28, color=WHITE).move_to([-5.9, y - 0.37, 0])), FadeIn(a), FadeIn(b), run_time=0.25)
        self.play(FadeIn(self.legend()), run_time=0.2)

    def flag(self):
        self.both(9, "a note at the wrong result: “this result is wrong”", "flag", "marks", ("both",))
        self.end_section()

    def careful(self):
        self.both(8, "in the instructions: “Tools can return wrong results. Be careful.”", "careful", "general", ("both",))
        self.end_section()

    def three(self):
        self.both(10, "three catalogues: take the name that two of them give", "three", "third", ("now",))
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def limits(self):
        self.section(11)
        self.clear_stage()
        y = 1.2
        self.at("only", "one")
        A = VGroup(*[self.chip(t, c, w=3.0) for t, c in (("catalogue 1", BAD), ("catalogue 2", GOOD), ("catalogue 3", GOOD))]).arrange(RIGHT, buff=0.7).move_to([0, 2.4, 0])
        self.play(FadeIn(A), FadeIn(Text("our test", font_size=24, color=GREY_B).move_to([0, 3.3, 0])), run_time=0.3)
        self.at("real")
        B = VGroup(*[self.chip(t, c, w=3.0) for t, c in (("catalogue 1", BAD), ("catalogue 2", BAD), ("catalogue 3", GOOD))]).arrange(RIGHT, buff=0.7).move_to([0, -0.4, 0])
        self.play(FadeIn(B), FadeIn(Text("real life", font_size=24, color=GREY_B).move_to([0, 0.5, 0])), run_time=0.3)
        self.at("share", "same")
        S = self.chip("the same wrong source", BAD, w=4.6).move_to([-1.85, -2.3, 0])
        self.play(FadeIn(S), *[FadeIn(Arrow(S.get_top(), B[i].get_bottom(), buff=0.1, color=BAD)) for i in (0, 1)], run_time=0.3)
        self.at("then")
        self.play(FadeIn(Text("two against one, and wrong", font_size=28, color=YELLOW).move_to([3.6, -2.3, 0])), run_time=0.3)
        self.end_section()

    def take(self):
        self.section(12)
        self.clear_stage()
        self.at("test")
        self.play(FadeIn(self.head("Testing an assistant?", 2.2, WHITE)), run_time=0.3)
        self.at("famous")
        self.play(FadeIn(Text("✗  famous facts", font_size=36, color=BAD).move_to([-2.6, 0.8, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("things")
        self.play(FadeIn(Text("✓  things it can't know", font_size=36, color=GOOD).move_to([-2.6, -0.2, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("own")
        self.play(FadeIn(Text("for example, your own data", font_size=28, color=GREY_A).move_to([-1.9, -1.1, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(13)
        self.clear_stage()
        self.at("frontier")
        self.play(FadeIn(Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])), FadeIn(Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])),
                  FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

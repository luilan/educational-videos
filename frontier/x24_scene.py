"""The Frontier, episode 24 — Test the Lesson.

Render from the repo root:  ./render.sh frontier x24
Paper numbers: arXiv 2612.27408 (16 Dec 2026). Our numbers: code/x24_test_the_lesson/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from x24_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 24"
R = json.loads((Path(__file__).parent / "code/x24_test_the_lesson/results.json").read_text())
F = R["fresh"]
CODE = """for lesson in lessons:
    tried = [c for c in other_cases if lesson.fits(c)][:8]
    right = sum(agent(c, [lesson]) == c.answer for c in tried)
    if right >= 6:
        notes.append(lesson)
save(other_cases)"""


class TestTheLessonVideo(VoicedScene):
    VIDEO = "x24"

    def construct(self):
        play_token_intro(self, TITLE, 24, TAGLINE, label=SERIES_LABEL)
        self.hook()          # 1
        self.paper()         # 2
        self.paper_result()  # 3
        self.setup_ours()    # 4
        self.all_lessons()   # 5
        self.two_tests()     # 6
        self.eight_tests()   # 7
        self.control()       # 8
        self.twist()         # 9
        self.limits()        # 10
        self.code()          # 11
        self.outro()         # 12

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def entry(self, text, color=GREY_B, w=11.0, size=21):
        t = Text(text, font_size=size, line_spacing=0.9)
        if t.width > w - 0.5:
            t.scale_to_fit_width(w - 0.5)
        box = RoundedRectangle(width=w, height=t.height + 0.4, corner_radius=0.1, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def row(self, name, v, y, color, x=1.0, w=6.0, label=None):
        """One bar: v percent."""
        full = Rectangle(width=w, height=0.46, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=w * v / 100, height=0.46, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=22, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(label or f"{v:.0f}%", font_size=24).next_to(full, RIGHT, buff=0.25))

    def ours(self, key, name, y, color):
        r = F[key]
        return self.row(name, 100 * r["right"] / r["of"], y, color)

    def passed(self, k):
        """The lessons that passed: green = states the real rule, red = useless."""
        r = R["tests"][k]
        return VGroup(*[Square(0.32, stroke_width=0, fill_color=GOOD if i < r["real"] else BAD, fill_opacity=0.9)
                        for i in range(r["passed"])]).arrange_in_grid(cols=17, buff=0.1)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        box = RoundedRectangle(width=3.0, height=2.4, corner_radius=0.15, color=GREY_B, stroke_width=3).move_to([-3.6, 0.2, 0])
        lamp = Circle(0.3, color=BAD, fill_color=BAD, fill_opacity=0.9).move_to(box.get_top() + 0.65 * DOWN)
        part = Square(0.7, color=BLUE_C, stroke_width=3).move_to(box.get_bottom() + 0.7 * UP)
        self.at("machine")
        self.play(FadeIn(box), run_time=0.3)
        self.at("red")
        self.play(FadeIn(lamp), run_time=0.2)
        self.at("part")
        self.play(FadeIn(part), run_time=0.2)
        self.play(part.animate.set_color(GOOD).set_fill(GOOD, 0.8), run_time=0.3)
        n = self.entry("Lesson:  If the lamp is red,\nreplace the velk.", YELLOW, w=5.6, size=28).move_to([2.9, 0.5, 0])
        self.at("writes")
        self.play(FadeIn(n), GrowArrow(Arrow(box.get_right(), n.get_left(), buff=0.15)), run_time=0.4)
        q = Text("really the lamp?", font_size=32, color=BAD).next_to(n, DOWN, buff=0.5)
        self.at("but")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("Experience Is Not Evidence: Toward Evidence-Governed Memory", "Xu and others · arXiv 2612.27408 · 16 Dec 2026",
                          ["preprint · title shortened · simulated patients, no real people"], width=11.5).to_edge(UP, buff=0.4)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        S = VGroup(*[self.entry(t, BLUE_C, w=3.1, size=24) for t in ("up to 12\nquestions", "name the\nillness", "write a\nlesson")]).arrange(RIGHT, buff=0.9).move_to([0, 0.3, 0])
        A = VGroup(*[Arrow(S[i].get_right(), S[i + 1].get_left(), buff=0.1) for i in range(2)])
        self.at("questions")
        self.play(FadeIn(S[0]), run_time=0.3)
        self.at("names")
        self.play(FadeIn(A[0]), FadeIn(S[1]), run_time=0.3)
        self.at("cases")
        self.play(FadeIn(A[1]), FadeIn(S[2]), run_time=0.3)
        n = Text("1,000 cases  →  88 lessons", font_size=34, color=YELLOW).move_to([0, -2.0, 0])
        self.at("almost")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def paper_result(self):
        self.section(3)
        self.clear_stage()
        sq = VGroup(*[Square(0.3, stroke_width=2, color=GREY_B, fill_color=GREY_B, fill_opacity=0.5) for _ in range(88)]).arrange_in_grid(cols=22, buff=0.12).move_to([0, 2.2, 0])
        self.at("lesson")
        self.play(FadeIn(sq), run_time=0.3)
        t = Text("25 of 88 lessons allowed", font_size=26, color=GOOD).move_to([0, 0.95, 0])
        self.at("25")
        self.play(*[s.animate.set_color(GOOD).set_fill(GOOD, 0.9) for s in sq[:25]], *[s.animate.set_fill(opacity=0).set_stroke(GREY_D) for s in sq[25:]], FadeIn(t), run_time=0.4)
        h = Text("right diagnosis in 500 new cases", font_size=22, color=GREY_B).move_to([1.0, 0.15, 0])
        for w, name, v, y, c in (("55", "no memory", 55.13, -0.55, GREY_B), ("56", "all lessons", 56.07, -1.35, GREY_B), ("62", "tested lessons", 61.87, -2.15, GOOD)):
            self.at(w)
            self.play(*([FadeIn(h)] if w == "55" else []), FadeIn(self.row(name, v, y, c, label=f"{v:.1f}%")), run_time=0.3)
        self.play(FadeIn(Text("Table I", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.1)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def setup_ours(self):
        self.section(4)
        self.clear_stage()
        signs = ["lamp: red", "sound: buzzing", "smell: sweet", "room: office", "age: new"]
        S = VGroup(*[self.entry(t, w=3.0, size=22) for t in signs]).arrange(DOWN, buff=0.2).move_to([-4.6, 0.3, 0])
        h = Text("one machine: five signs", font_size=24, color=GREY_B).next_to(S, UP, buff=0.3)
        self.at("five")
        self.play(FadeIn(h), FadeIn(S), run_time=0.4)
        self.at("one")
        self.play(S[1][0].animate.set_stroke(GOOD, 5), run_time=0.3)
        lines = ["If lamp is red, replace the velk.", "If sound is buzzing, replace the dorn.", "If room is office, replace the dorn.", "If smell is sweet, replace the velk.", "If age is new, replace the velk."]
        L = VGroup(*[self.entry(t, w=6.2, size=22) for t in lines]).arrange(DOWN, buff=0.2).move_to([2.9, 0.3, 0])
        h2 = Text("lessons, each from one case", font_size=24, color=GREY_B).next_to(L, UP, buff=0.3)
        m = Text("… 15 in all", font_size=22, color=GREY_A).next_to(L, DOWN, buff=0.25)
        self.at("15")
        self.play(FadeIn(h2), FadeIn(L), FadeIn(m), run_time=0.4)
        self.at("most")
        self.play(*[L[i][0].animate.set_stroke(BAD) for i in (0, 2, 3, 4)], L[1][0].animate.set_stroke(GOOD, 5), run_time=0.4)
        n = Text(f"12 shops, {R['lessons']} lessons: only {R['real']} state the real rule", font_size=22, color=YELLOW).to_edge(DOWN, buff=0.45)
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-9: one chart that grows
    def all_lessons(self):
        self.section(5)
        self.clear_stage()
        h = Text("right part in 240 new repairs", font_size=24, color=GREY_B).move_to([1.0, 0.75, 0])
        self.at("35")
        self.play(FadeIn(h), FadeIn(self.ours("none", "no lessons", 0.1, GREY_B)), run_time=0.3)
        self.at("46")
        self.play(FadeIn(self.ours("all", "all 15 lessons", -0.55, GREY_B)), run_time=0.3)
        a = self.entry("If sound is silent, replace the velk.", GOOD, w=6.0, size=22).move_to([-3.3, 2.5, 0])
        b = self.entry("If lamp is green, replace the dorn.", BAD, w=6.0, size=22).move_to([3.3, 2.5, 0])
        self.at("good")
        self.play(FadeIn(a), run_time=0.3)
        self.at("bad")
        self.play(FadeIn(b), run_time=0.3)
        self.top = VGroup(a, b)
        self.end_section()

    def swap(self, k, title, cue_n):
        r = R["tests"][k]
        head = Text(title, font_size=28, color=YELLOW).to_edge(UP, buff=0.45)
        self.play(FadeOut(self.top), FadeIn(head), run_time=0.4)
        sq = self.passed(k).move_to([0, 2.25, 0])
        self.at(cue_n)
        self.play(FadeIn(sq.copy().set_fill(GREY_B)), run_time=0.2)
        t = Text(f"{r['passed']} lessons passed, {r['passed'] - r['real']} useless", font_size=24).move_to([0, 1.45, 0])
        self.at("useless")
        self.play(FadeIn(sq), FadeIn(t), run_time=0.3)
        self.top = VGroup(head, sq, t)

    def two_tests(self):
        self.section(6)
        self.at("quick")
        self.swap("tested 2", "2 tests, both right", "thirty")
        self.at("lucky")
        self.play(FadeIn(self.ours("tested 2", "passed 2 tests", -1.2, GREY_B)), run_time=0.3)
        self.end_section()

    def eight_tests(self):
        self.section(7)
        self.clear_top_copies()
        self.at("eight")
        self.swap("tested 8", "8 tests, at least 6 right", "twenty")
        self.at("75")
        self.play(FadeIn(self.ours("tested 8", "passed 8 tests", -1.85, GOOD)), run_time=0.3)
        self.end_section()

    def clear_top_copies(self):
        """Remove the grey squares that lie under the coloured ones."""
        self.remove(*[m for m in self.mobjects if m.get_center()[1] > 1.0 and m not in (self.top, *self.top)])

    def control(self):
        self.section(8)
        self.clear_top_copies()
        t = Text("only because the list is shorter?", font_size=30, color=YELLOW).move_to([0, 2.3, 0])
        self.at("shorter")
        self.play(FadeOut(self.top), FadeIn(t), run_time=0.3)
        self.top = VGroup(t)
        self.at("35")
        self.play(FadeIn(self.ours("random 8", "as many, at random", -2.5, BAD)), run_time=0.3)
        self.end_section()

    def twist(self):
        self.section(9)
        t = self.entry("lamp: red, sound: silent, smell: none, room: office, age: new  →  velk\n… 48 finished cases, no lessons", BLUE_C, w=11.4, size=22).move_to([0, 2.5, 0])
        self.at("48")
        self.play(FadeOut(self.top), FadeIn(t), run_time=0.3)
        self.at("82")
        self.play(FadeIn(self.ours("cases", "the 48 test cases", -3.15, BLUE_C)), run_time=0.3)
        n = Text("a test removes bad lessons, but adds no good ones", font_size=26, color=YELLOW).move_to([0, 1.5, 0])
        self.at("remove")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def limits(self):
        self.section(10)
        self.clear_stage()
        L = VGroup(*[Text(t, font_size=30, color=c) for t, c in (("simulated patients, one benchmark, one model", WHITE), ("in 500 cases, the tested lessons fixed about 60 answers\nand broke about 27", WHITE),
                                                                  ("not ready for real patients", BAD))]).arrange(DOWN, buff=0.65)
        for w, t in zip(("simulated", "wrong", "ready"), L):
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
        for w, i in (("other", 1), ("count", 2), ("only", 3), ("passes", 4), ("cases", 5)):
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

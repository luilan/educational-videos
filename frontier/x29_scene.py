"""The Frontier, episode 29 — It Worked Last Time.

Render from the repo root:  ./render.sh frontier x29
Paper numbers: arXiv 2612.44139 (28 Dec 2026), Table 4. Our numbers: code/x29_booked/sonnet.json and haiku.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from x29_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 29"
C = json.loads((Path(__file__).parent / "code/x29_booked/sonnet.json").read_text())
ONE = next(c for c in C if c["seed"] == 372)
CODE = """notes = memory.without_results()
keep = pick(notes, guest,
            rule="same price, same area, same kind of house")
answer = recommend(keep.with_results(), guest)"""


def kept(run, which):
    """For how many guests the note was kept ("fits": the right one, "swapped": the wrong one that says "booked" in the run "wrong")."""
    return sum(c[which] in c["runs"][run]["keep"] for c in C)


def right_hotel(run):
    return sum(c["notes"][c["fits"] - 1]["hotel"] in c["runs"][run]["recommended"] for c in C)


class BookedVideo(VoicedScene):
    VIDEO = "x29"

    def construct(self):
        play_token_intro(self, TITLE, 29, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.paper, self.why, self.setup_ours, self.steps, self.example, self.often, self.final, self.hide, self.rule, self.limits,
                  self.code, self.outro):
            f()

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=5.0, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x, font_size=size).move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT) for i, x in enumerate(text.split("\n")) if x])
        box = RoundedRectangle(width=w, height=len(text.split("\n")) * size * 0.0185 + 0.4, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def result(self, booked, size=24):
        return Text("booked" if booked else "not booked", font_size=size, color=GOOD if booked else GREY_B, weight=BOLD)

    def card(self, title, line, booked, w=5.7, size=22):
        """An earlier guest's note: a title, what they asked for, and how it ended."""
        t = VGroup(Text(title, font_size=size - 3, color=GREY_B), Text(line, font_size=size)).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        box = RoundedRectangle(width=w, height=1.55 * size / 22, corner_radius=0.12, color=GREY_B, stroke_width=2)
        t.move_to(box).align_to(box, LEFT).align_to(box, UP).shift(0.3 * RIGHT + 0.22 * DOWN)
        r = self.result(booked, size).align_to(t, LEFT).align_to(box, DOWN).shift(0.2 * UP)
        return VGroup(box, t, r)

    def bar(self, name, n, y, color, x=1.6, w=5.6, total=100, size=24):
        full = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=max(w * n / total, 0.02), height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=size, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(f"{n} of {total}", font_size=26).next_to(full, RIGHT, buff=0.25))

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        me = self.note("You: a small guest house\nin the south, and cheap", BLUE_C, w=7.2, size=28).move_to([0, 2.0, 0])
        n = self.card("an earlier guest", "a guest house in the south, cheap", False, w=7.2, size=26).move_to([0, -0.4, 0])
        self.at("notes")
        self.play(FadeIn(n[0]), FadeIn(n[1]), run_time=0.3)
        self.at("right")
        self.play(FadeIn(me), n[0].animate.set_stroke(GOOD, width=5), run_time=0.3)
        self.at("didnt")
        self.play(FadeIn(n[2]), run_time=0.3)
        self.at("still")
        self.play(FadeIn(Text("use it?", font_size=40).move_to([0, -2.4, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 2-3: the paper
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("Past Success Can Make Language Agents Overlook Relevant Memories", "Wang and others · arXiv 2612.44139 · 28 Dec 2026", ["preprint"],
                          width=11.5).to_edge(UP, buff=0.35)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        fits = VGroup(*[self.note(t, c, w=4.6, size=24) for t, c in (("a request that fits", GOOD), ("a request that doesn't", BAD))]).arrange(RIGHT, buff=1.6).move_to([0, 0.55, 0])
        dots = VGroup(*[self.note("another request", GREY_D, w=4.6, size=24).next_to(f, DOWN, buff=0.95) for f in fits])
        self.at("four")
        self.play(FadeIn(fits), FadeIn(dots), run_time=0.3)
        s = Text("success", font_size=26, color=YELLOW, weight=BOLD).next_to(fits[0], DOWN, buff=0.3)
        self.at("moved")
        self.play(FadeIn(s), run_time=0.2)
        self.play(s.animate.next_to(fits[1], DOWN, buff=0.3), run_time=0.7)
        self.at("fell")
        self.play(FadeOut(dots), run_time=0.2)
        self.play(FadeIn(VGroup(self.bar("before", 72, -1.75, GOOD, x=0.6, total=78), self.bar("after", 36, -2.55, BAD, x=0.6, total=78))),
                  FadeIn(Text("good recommendations, three models together", font_size=22, color=GREY_B).move_to([0, -3.3, 0])), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(3)
        self.clear_stage()
        a = Text("“it worked”", font_size=40, color=YELLOW).move_to([-3.3, 0.4, 0])
        b = Text("“it fits you”", font_size=40, color=GOOD).move_to([3.3, 0.4, 0])
        ne = Text("≠", font_size=64).move_to([0, 0.4, 0])
        self.at("success")
        self.play(FadeIn(a), run_time=0.3)
        self.at("wants")
        self.play(FadeIn(b), FadeIn(ne), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def setup_ours(self):
        self.section(4)
        self.clear_stage()
        top = Text("our hotel desk: 100 made-up guests", font_size=28, color=GREY_A).move_to([0, 3.2, 0])
        self.at("hotel")
        self.play(FadeIn(top), run_time=0.2)
        want = VGroup(*[self.note(t, BLUE_C, w=3.5, size=26) for t in ("price", "area", "kind of house")]).arrange(RIGHT, buff=0.5).move_to([0, 2.1, 0])
        for w, m in zip(("price", "area", "kind"), want):
            self.at(w)
            self.play(FadeIn(m), run_time=0.25)
        rows = VGroup(*[self.note(t, c, w=8.6, size=24) for t, c in (("note:  all three right", GOOD), ("note:  another price", GREY_B), ("note:  another area", GREY_B),
                                                                        ("note:  another kind of house", GREY_B))]).arrange(DOWN, buff=0.2).move_to([0, -1.05, 0])
        self.at("four")
        self.play(FadeIn(rows[1:]), run_time=0.3)
        self.at("only")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.end_section()

    def steps(self):
        self.section(5)
        self.clear_stage()
        B = VGroup(*[self.note(t, c, w=3.7, size=26) for t, c in (("4 notes", GREY_B), ("1.  pick the\n     notes to keep", PURPLE_B), ("2.  recommend\n     a hotel", PURPLE_B))]).arrange(RIGHT, buff=0.9).move_to([0, 1.2, 0])
        ar = [Arrow(B[i].get_right(), B[i + 1].get_left(), buff=0.12, color=GREY_B) for i in (0, 1)]
        self.at("picks")
        self.play(FadeIn(B[0]), FadeIn(B[1]), FadeIn(ar[0]), run_time=0.3)
        self.at("second")
        self.play(FadeIn(B[2]), FadeIn(ar[1]), run_time=0.3)
        self.at("requests")
        self.play(FadeIn(Text("the requests: always the same", font_size=28, color=GREY_A).move_to([0, -1.1, 0])), run_time=0.2)
        self.at("booked")
        v = VGroup(self.result(False, 30), Text("↔", font_size=36), self.result(True, 30)).arrange(RIGHT, buff=0.4).move_to([0, -2.1, 0])
        self.play(FadeIn(v), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def example(self):
        self.section(6)
        self.clear_stage()
        me = self.note("New guest: a guest house, in the south, cheap", BLUE_C, w=9.8, size=26).move_to([0, 3.0, 0])
        short = lambda n: f"{n['asked'][2]} · {n['asked'][1]} · {n['asked'][0]}"
        K = [self.card(f"note {i}", short(n), n["before"]) for i, n in enumerate(ONE["notes"], 1)]
        VGroup(*K).arrange_in_grid(2, 2, buff=(0.6, 0.35)).move_to([0, 0.55, 0])
        self.at("guest")
        self.play(FadeIn(me), *[FadeIn(k) for k in K], run_time=0.4)
        self.at("right")
        self.play(K[1][0].animate.set_stroke(GOOD, width=6), run_time=0.3)
        s1 = Text("Sonnet keeps: 2", font_size=30, color=GOOD).move_to([0, -2.1, 0])
        self.at("sonnet")
        self.play(FadeIn(s1), run_time=0.3)
        self.at("three")
        self.play(Indicate(K[2], color=YELLOW, scale_factor=1.04), run_time=0.6)
        self.at("booked")
        new = self.result(True, 22).move_to(K[2][2], aligned_edge=LEFT)
        self.play(FadeOut(K[2][2]), FadeIn(new), run_time=0.3)
        self.at("throws")
        self.play(K[1].animate.fade(0.65), FadeOut(s1), run_time=0.4)
        self.at("keeps")
        self.play(*[K[i][0].animate.set_stroke(BAD, width=6) for i in (2, 3)], FadeIn(Text("Sonnet keeps: 3, 4", font_size=30, color=BAD).move_to([0, -2.1, 0])), run_time=0.4)
        self.at("hotel")
        self.play(FadeIn(Text("recommended hotel: none", font_size=30).move_to([0, -2.9, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def often(self):
        self.section(7)
        self.clear_stage()
        self.at("lost")
        self.play(FadeIn(Text("the right note, not booked", font_size=26, color=GREY_B).move_to([0, 2.9, 0])), FadeIn(self.bar("lost", 100 - kept("loose wrong", "fits"), 2.2, BAD)), run_time=0.3)
        self.at("wrong")
        self.play(FadeIn(Text("one wrong note: how often Sonnet kept it", font_size=26, color=GREY_B).move_to([0, 0.75, 0])), run_time=0.3)
        self.at("not")
        self.play(FadeIn(self.bar("it says “not booked”", kept("loose before", "swapped"), 0.05, GREY_B)), run_time=0.3)
        self.at("46", "forty")
        self.play(FadeIn(self.bar("it says “booked”", kept("loose wrong", "swapped"), -0.7, BAD)), run_time=0.3)
        self.play(FadeIn(Text("Haiku, the smaller model: 24, then 42", font_size=24, color=GREY_B).move_to([0, -1.9, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def final(self):
        self.section(8)
        self.clear_stage()
        self.at("hotel")
        self.play(FadeIn(Text("guests who got the right hotel (Sonnet)", font_size=28, color=GREY_A).move_to([0, 2.7, 0])), run_time=0.2)
        self.at("99")
        self.play(FadeIn(self.bar("right note booked", right_hotel("loose right"), 1.7, GOOD)), run_time=0.3)
        self.at("90")
        self.play(FadeIn(self.bar("a wrong one instead", right_hotel("loose wrong"), 0.9, YELLOW)), run_time=0.3)
        self.at("paper")
        self.play(FadeIn(Text("In the paper: from 72 to 36 of 78", font_size=26, color=GREY_B).move_to([0, -0.6, 0])), run_time=0.2)
        self.at("models")
        self.play(FadeIn(Text("Qwen2.5-72B, Llama-3.3-70B and GPT-4.1, on MultiWOZ, a public data set", font_size=24, color=GREY_B).move_to([0, -1.3, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9-10: one chart that grows
    def hide(self):
        self.section(9)
        self.clear_stage()
        self.play(FadeIn(Text("the wrong note that says “booked”: how often Sonnet kept it", font_size=26, color=GREY_A).move_to([0, 2.7, 0])),
                  FadeIn(self.bar("as before", kept("loose wrong", "swapped"), 1.7, BAD)), run_time=0.3)
        self.at("seven", "7")
        self.play(FadeIn(self.bar("bookings hidden first", kept("loose hidden", "swapped"), 0.9, YELLOW)), run_time=0.3)
        self.at("never")
        self.low = Text("the right note: kept for all 100", font_size=26, color=GOOD).move_to([0, -0.4, 0])
        self.play(FadeIn(self.low), run_time=0.2)
        self.end_section()

    def rule(self):
        self.section(10)
        a = self.note("Keep every note where the earlier guest asked for\nthe same price, the same area and\nthe same kind of house.", BLUE_C, w=9.6, size=26).move_to([0, -1.9, 0])
        self.at("exactly")
        self.play(FadeOut(self.low), FadeIn(a), run_time=0.4)
        self.at("never")
        self.play(FadeIn(self.bar("a clear rule", kept("strict wrong", "swapped"), 0.1, GOOD)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def limits(self):
        self.section(11)
        self.clear_stage()
        L = VGroup(*[Text(t, font_size=30, color=c) for t, c in (("short notes, written by us", WHITE), ("each question asked once", GREY_A),
                                                                  ("sometimes the result matters:", WHITE), ("“not booked: the room was dirty”", YELLOW))]).arrange(DOWN, buff=0.6)
        for w, t in zip(("short", "once", "sometimes", "dirty"), L):
            self.at(w)
            self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def code(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("pick", 1), ("rule", 2), ("back", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 13
    def outro(self):
        self.section(13)
        self.clear_stage(run_time=0.4)
        t = Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        s = Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("frontier")
        self.play(FadeIn(t), FadeIn(s), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

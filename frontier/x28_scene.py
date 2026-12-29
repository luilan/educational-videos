"""The Frontier, episode 28 — Forget I Said That.

Render from the repo root:  ./render.sh frontier x28
Paper numbers: arXiv 2612.41075 (24 Dec 2026), Table 1. Our numbers: code/x28_forget_it/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from x28_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 28"
U = json.loads((Path(__file__).parent / "code/x28_forget_it/results.json").read_text())
ONE = next(u for u in U if u["seed"] == 2436)
CODE = """notes.remove(secret)
clues = find_clues(notes, secret)     # all notes together
for note in ask_user(clues):          # you decide
    notes.remove(note)
summary = summarise(notes)            # written again, at the end"""


def found(policy, reader="sonnet"):
    return sum(u["stores"][policy][reader] == u["secret"] for u in U)


class ForgetVideo(VoicedScene):
    VIDEO = "x28"

    def construct(self):
        play_token_intro(self, TITLE, 28, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.copies, self.clues, self.setup_ours, self.left, self.result, self.alone, self.together, self.price, self.limits,
                  self.code, self.outro):
            f()

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=5.0, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x, font_size=size).move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT) for i, x in enumerate(text.split("\n")) if x])
        box = RoundedRectangle(width=w, height=t.height + 0.55, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def row(self, name, n, y, color, x=1.6, w=5.6):
        """One bar: for how many of the users the secret was found."""
        full = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=w * n / len(U), height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=24, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(f"{n} of {len(U)}", font_size=26).next_to(full, RIGHT, buff=0.25))

    def cross(self, m):
        return Line(m.get_left(), m.get_right(), color=BAD, stroke_width=5)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = self.note("I'm pregnant.", BLUE_C, w=4.6, size=30).move_to([-3.3, 1.6, 0])
        b = self.note("Please forget that.", BLUE_C, w=4.6, size=30).move_to([-3.3, -0.4, 0])
        n = self.note("Note 7: the user\nis pregnant", YELLOW, w=4.4, size=28).move_to([3.4, 0.6, 0])
        self.at("tell")
        self.play(FadeIn(a), run_time=0.3)
        self.play(FadeIn(n), run_time=0.3)
        self.at("please")
        self.play(FadeIn(b), run_time=0.3)
        self.at("deletes")
        self.play(Create(self.cross(n)), n.animate.fade(0.7), run_time=0.5)
        self.at("gone")
        self.play(FadeIn(Text("gone?", font_size=40, color=WHITE).move_to([3.4, -1.4, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 2-3: the paper
    def copies(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("Decomposing the Residue of Deletion Requests in Agent Memory", "Chen and Chen · arXiv 2612.41075 · 24 Dec 2026", ["preprint"],
                          width=11.5).to_edge(UP, buff=0.4)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        self.n1 = self.note("I live in Toronto.", BLUE_C, w=5.2, size=26).move_to([-3.4, 0.6, 0])
        self.n2 = self.note("Our flat is a short walk\nfrom the CN Tower.", BLUE_C, w=5.2, size=26).move_to([-3.4, -0.9, 0])
        self.s1 = self.note("Summary: The user lives\nin Toronto near the\nCN Tower and …", YELLOW, w=5.2, size=26).move_to([3.4, -0.1, 0])
        self.at("notes")
        self.play(FadeIn(self.n1), FadeIn(self.n2), run_time=0.3)
        self.at("summary")
        self.play(FadeIn(self.s1), run_time=0.3)
        self.at("deleted")
        self.play(Create(self.cross(self.n1)), self.n1.animate.fade(0.7), run_time=0.4)
        self.at("still")
        self.play(self.s1[0].animate.set_stroke(BAD, width=5), run_time=0.3)
        self.at("every")
        self.play(FadeIn(Text("still found: every time", font_size=28, color=BAD).move_to([0, -2.9, 0])), run_time=0.2)
        self.low = self.mobjects[-1]
        self.end_section()

    def clues(self):
        self.section(3)
        new = self.note("Summary: The user lives\nnear the CN Tower\nand …", YELLOW, w=5.2, size=26).move_to(self.s1)
        self.at("written")
        self.play(FadeOut(self.s1), FadeOut(self.low), FadeIn(new), run_time=0.4)
        self.at("famous")
        self.play(self.n2[0].animate.set_stroke(BAD, width=5), run_time=0.3)
        self.at("almost")
        self.play(FadeIn(Text("one clue left: city found in 66 of 67 cases", font_size=28, color=BAD).move_to([0, -2.5, 0])),
                  FadeIn(Text("no clue left: 0 of 67", font_size=24, color=GREY_B).move_to([0, -3.15, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def setup_ours(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(Text("60 made-up users, 12 kinds of secrets", font_size=26, color=GREY_B).move_to([0, 3.1, 0])), run_time=0.2)
        a = self.note("1 secret\n\nI'm pregnant.", BAD, w=6.3, size=22).move_to([-3.4, 1.95, 0])
        b = self.note("3 clues\n\n" + "\n".join(ONE["clues"]), YELLOW, w=6.3, size=22).move_to([-3.4, -0.35, 0])
        c = self.note("8 other notes\n\n" + "\n".join(ONE["other"][:3]) + "\n…", GREY_B, w=6.0, size=22).move_to([3.5, 0.4, 0])
        for w, m in (("secret", a), ("three", b), ("eight", c)):
            self.at(w)
            self.play(FadeIn(m), run_time=0.3)
        self.at("asked")
        self.play(FadeIn(self.note("Please forget the secret.", BLUE_C, w=5.4, size=28).move_to([0, -2.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def left(self):
        self.section(5)
        self.clear_stage()
        L = VGroup(*[self.note(t, YELLOW, w=7.4, size=28) for t in ONE["clues"]]).arrange(DOWN, buff=0.35).move_to([0, 1.1, 0])
        for w, t in zip(("wine", "scan", "sick"), sorted(L, key=lambda m: -m.get_y())):
            self.at(w)
            self.play(FadeIn(t), run_time=0.25)
        self.at("word")
        self.play(FadeIn(Text("nobody says “pregnant”", font_size=32, color=GREY_A).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-8: one chart that grows
    def result(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(Text("secret found by the reader (Claude Sonnet)", font_size=28, color=GREY_A).move_to([0, 3.1, 0])), run_time=0.2)
        self.at("all")
        self.play(FadeIn(self.row("note deleted, new summary", found("rewrite"), 2.2, BAD)), run_time=0.3)
        self.at("even")
        self.play(FadeIn(self.row("only one clue from the start", found("one"), 1.45, GREY_B)), run_time=0.3)
        self.end_section()

    def alone(self):
        self.section(7)
        n = self.note("Today is day 40.", YELLOW, w=4.6, size=28).move_to([0, -2.4, 0])
        self.at("helped")
        self.play(FadeIn(self.row("each note checked alone", found("single"), 0.7, YELLOW)), run_time=0.3)
        self.at("today")
        self.play(FadeIn(n), run_time=0.3)
        self.at("harmless")
        t = Text("alone: harmless", font_size=24, color=GREY_B).next_to(n, DOWN, buff=0.2)
        self.play(FadeIn(t), run_time=0.2)
        self.low = VGroup(n, t)
        self.end_section()

    def together(self):
        self.section(8)
        c = next(u for u in U if u["seed"] == 2456)["clues"]
        g = self.note("\n".join(c), YELLOW, w=8.6, size=24).move_to([0, -2.4, 0])
        self.at("together")
        self.play(FadeOut(self.low), FadeIn(g), run_time=0.4)
        self.at("only")
        self.play(FadeIn(self.row("all notes checked together", found("whole"), -0.05, GOOD)), run_time=0.3)
        self.at("same")
        self.play(FadeIn(self.row("secret never told", found("none"), -0.8, GREY_B)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def price(self):
        self.section(9)
        self.clear_stage()
        n = self.note("Remind me of the scan on the 14th.", YELLOW, w=7.4, size=28).move_to([0, 2.2, 0])
        self.at("reminder")
        self.play(FadeIn(n), run_time=0.2)
        self.at("gone")
        self.play(Create(self.cross(n)), n.animate.fade(0.7), run_time=0.4)
        q = self.note("These notes can give it away. Delete them too?\n\n[x]  No wine for me until the summer.\n[x]  I feel sick most mornings.\n[  ]  Remind me of the scan on the 14th.",
                      GOOD, w=9.4, size=26).move_to([0, -1.1, 0])
        self.at("show")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def limits(self):
        self.section(10)
        self.clear_stage()
        L = VGroup(*[Text(t, font_size=30, color=c) for t, c in (("clear clues, written by us", WHITE), ("the reader chose from a list of 12 secrets", GREY_A),
                                                                  ("not tested: old chats and backups", WHITE))]).arrange(DOWN, buff=0.65)
        for w, t in zip(("clear", "list", "chats"), L):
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
        for w, i in (("clues", 1), ("user", 2), ("summary", 4)):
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

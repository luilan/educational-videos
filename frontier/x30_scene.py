"""The Frontier, episode 30 — Undo Just One Thing.

Render from the repo root:  ./render.sh frontier x30
Paper numbers: arXiv 2612.48887 (30 Dec 2026), introduction and Table 1. Our numbers: code/x30_undo/results.json; the example is event 2 of undo.py.
"""
import json
import sys
from pathlib import Path

from manim import *

HERE = Path(__file__).parent / "code/x30_undo"
sys.path.insert(0, str(HERE))
from common import code_panel, finish, highlight
from intro import play_token_intro
from x30_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from undo import case
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 30"
R = json.loads((HERE / "results.json").read_text())
ONE = case(2)
HAIKU, SONNET = TEAL_C, PURPLE_B
CODE = """log.append(request, cell, old, new)

def undo(n):
    replay(start, log.requests[:n] + log.requests[n+1:])"""


class UndoVideo(VoicedScene):
    VIDEO = "x30"

    def construct(self):
        play_token_intro(self, TITLE, 30, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.two, self.paper, self.ours, self.haiku, self.sonnet, self.own, self.rule, self.words, self.limits, self.code, self.outro):
            f()

    def clear_stage(self, run_time=0.4):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=5.0, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x, font_size=size).move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT) for i, x in enumerate(text.split("\n")) if x])
        box = RoundedRectangle(width=max(w, t.width + 0.6), height=len(text.split("\n")) * size * 0.0185 + 0.4, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def bar(self, name, n, y, color, x=1.2, w=5.4, total=64):
        full = Rectangle(width=w, height=0.46, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=max(w * n / total, 0.02), height=0.46, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=24, color=GREY_A).next_to(full, LEFT, buff=0.25), Text(f"{n} of {total}", font_size=26).next_to(full, RIGHT, buff=0.25))

    def chart_title(self):
        return Text("sheets with a wrong number", font_size=28, color=GREY_A).move_to([0, 3.2, 0])

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("100", "hundred")
        S = VGroup(*[self.note(t, c, w=2.4, size=44) for t, c in (("100", GREY_B), ("120", GREY_B), ("130", GREY_B))]).arrange(RIGHT, buff=2.0).move_to([0, 1.3, 0])
        self.play(FadeIn(S[0]), FadeIn(Text("seats", font_size=26, color=GREY_A).move_to([0, 2.6, 0])), run_time=0.3)
        ar = [Arrow(S[i].get_right(), S[i + 1].get_left(), buff=0.12, color=GREY_B) for i in (0, 1)]
        lab = [Text(t, font_size=22, color=GREY_B).next_to(a, DOWN, buff=0.6) for t, a in zip(("change 1", "change 2"), ar)]
        self.at("assistant")
        self.play(FadeIn(ar[0]), FadeIn(S[1]), FadeIn(lab[0]), run_time=0.3)
        self.at("colleague")
        self.play(FadeIn(ar[1]), FadeIn(S[2]), FadeIn(lab[1]), run_time=0.3)
        self.at("back")
        self.play(Create(Cross(VGroup(ar[0], lab[0]), stroke_color=BAD, stroke_width=5)), run_time=0.3)
        self.at("how")
        self.play(FadeIn(Text("How many seats now?", font_size=40, color=YELLOW).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    def two(self):
        self.section(2)
        self.clear_stage()
        a = self.note("“Set it to 130.”", BLUE_C, w=5.0, size=30).move_to([-3.4, 1.9, 0])
        b = self.note("“Add ten seats.”", BLUE_C, w=5.0, size=30).move_to([3.4, 1.9, 0])
        self.at("set")
        self.play(FadeIn(a), run_time=0.3)
        self.at("stays")
        self.play(FadeIn(Text("100  →  130", font_size=40, color=GOOD).move_to([-3.4, 0.5, 0])), run_time=0.3)
        self.at("add")
        self.play(FadeIn(b), run_time=0.3)
        self.at("110")
        self.play(FadeIn(Text("100  →  110", font_size=40, color=GOOD).move_to([3.4, 0.5, 0])), run_time=0.3)
        self.at("sheet")
        self.play(FadeIn(self.note("the sheet, both times:   120 → 130", GREY_B, w=7.6, size=30).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def paper(self):
        self.section(3)
        self.clear_stage()
        self.at("paper")
        self.play(FadeIn(paper_card("What Must an Agent Remember to Undo Its Work?", "Huang and others · arXiv 2612.48887 · 30 Dec 2026", ["preprint"], width=11.5).to_edge(UP, buff=0.35)), run_time=0.4)
        self.at("keeps")
        K = VGroup(*[self.note(t, BLUE_C, w=3.4, size=26) for t in ("set to 130", "add 10")]).arrange(DOWN, buff=0.4).move_to([-4.2, 0.1, 0])
        self.play(FadeIn(K), run_time=0.3)
        self.at("plays")
        E = VGroup(*[self.note(t, GREY_B, w=3.0, size=26).move_to([0.4, k.get_y(), 0]) for t, k in zip(("sheet A", "sheet B"), K)])
        self.play(*[FadeIn(Arrow(k.get_right(), e.get_left(), buff=0.12, color=GREY_B)) for k, e in zip(K, E)], FadeIn(E), run_time=0.4)
        self.at("same")
        self.play(FadeIn(VGroup(Text("A = B:  repair", font_size=26, color=GOOD), Text("A ≠ B:  leave it open", font_size=26, color=YELLOW)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([4.6, 0.1, 0])), run_time=0.3)
        self.at("19")
        self.play(FadeIn(self.bar("all must end the same", 19, -1.9, GOOD, total=32)), run_time=0.3)
        self.at("only")
        self.play(FadeIn(self.bar("only one meaning allowed", 5, -2.65, GREY_B, total=32)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5: one event
    def event(self, last=None, color=BAD):
        """The sheet of event 2: before and after the five changes, and one more column if given."""
        cols = [("before", ONE["start"], GREY_B), ("now", ONE["now"], WHITE)] + ([last] if last else [])
        g = VGroup()
        for j, c in enumerate(("guests", "chairs", "meals", "bottles", "music")):
            y = 1.5 - 0.62 * j
            g.add(Text(c, font_size=26, color=GREY_A).move_to([-5.6, y, 0], aligned_edge=LEFT), *[Text(str(d[c]), font_size=26, color=k).move_to([-2.6 + 2.5 * i, y, 0]) for i, (_, d, k) in enumerate(cols)])
        return VGroup(g, *[Text(n, font_size=22, color=GREY_B).move_to([-2.6 + 2.5 * i, 2.15, 0]) for i, (n, _, _) in enumerate(cols)])

    def ours(self):
        self.section(4)
        self.clear_stage()
        self.at("64")
        self.play(FadeIn(Text("64 made-up events, 5 changes in each", font_size=28, color=GREY_A).move_to([0, 3.1, 0])), run_time=0.3)
        ev = self.event()
        g = ev[0]
        self.at("guests")
        self.play(FadeIn(ev[1:]), FadeIn(g[0:3]), run_time=0.3)
        for w, j in (("chairs", 1), ("meals", 2), ("bottles", 3), ("music", 4)):
            self.at(w)
            self.play(FadeIn(g[3 * j:3 * j + 3]), run_time=0.2)
        q = {c: t for c, t, _, _ in ONE["steps"]}
        self.at("made")
        say = lambda c, j, k: Text(f"“{q[c].replace(', please.', '.').split('. ')[0].rstrip('.')}.”", font_size=20, color=k).move_to([1.35, 1.5 - 0.62 * j, 0], aligned_edge=LEFT)
        self.play(FadeIn(say("chairs", 1, YELLOW)), FadeIn(say("bottles", 3, YELLOW)), FadeIn(Text("made from the guests", font_size=24, color=YELLOW).move_to([-2.2, -2.0, 0])), run_time=0.3)
        self.at("fixed")
        self.play(FadeIn(say("meals", 2, BLUE_C)), FadeIn(Text("fixed", font_size=24, color=BLUE_C).move_to([1.6, -2.0, 0])), run_time=0.3)
        self.at("show")
        self.play(FadeIn(Text("the sheet keeps only the numbers", font_size=26, color=GREY_A).move_to([0, -2.8, 0])), run_time=0.3)
        self.end_section()

    def haiku(self):
        self.section(5)
        self.clear_stage()
        answer = {**ONE["now"], "guests": ONE["start"]["guests"]}
        ev = self.event(("Haiku", answer, HAIKU))
        g, heads = ev[0], ev[1:]
        base = VGroup(*[m for i, m in enumerate(g) if i % 4 != 3])
        self.at("back")
        self.play(FadeIn(Text("“Please take back change 1, and only this one.”", font_size=28, color=GREY_A).move_to([0, 3.1, 0])), FadeIn(base), FadeIn(heads[:2]), run_time=0.3)
        self.at("haiku")
        self.play(FadeIn(heads[2]), FadeIn(VGroup(*[g[4 * j + 3] for j in range(5)])), run_time=0.3)
        self.at("none")
        self.play(FadeIn(self.note("“None of the later changes (…) depend on the guest count,\nso they stay as they are.”", HAIKU, w=9.0, size=24).move_to([0, -1.95, 0])), run_time=0.3)
        self.at("did")
        marks = [SurroundingRectangle(g[4 * j + 3], color=BAD, buff=0.1) for j in (1, 3)]
        self.play(*[Create(m) for m in marks], FadeIn(Text("right", font_size=22, color=GREY_B).move_to([4.9, 2.15, 0])),
                  *[FadeIn(Text(str(ONE["truth"][c]), font_size=26, color=GOOD).move_to([4.9, 1.5 - 0.62 * j, 0])) for j, c in enumerate(("guests", "chairs", "meals", "bottles", "music"))], run_time=0.3)
        self.at("55")
        self.play(FadeIn(self.bar("wrong sheets, Haiku", R["haiku"]["values, may ask"]["a wrong number"], -3.1, HAIKU)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-9: the chart
    def sonnet(self):
        self.section(6)
        self.clear_stage()
        H, S = (R[m]["values, may ask"] for m in ("haiku", "sonnet"))
        self.play(FadeIn(self.chart_title()), FadeIn(Text("only the numbers, may ask", font_size=26, color=YELLOW).move_to([0, 2.4, 0])), FadeIn(self.bar("Haiku", H["a wrong number"], 1.7, HAIKU)), run_time=0.3)
        self.at("two", "2")
        self.play(FadeIn(self.bar("Sonnet", S["a wrong number"], 1.05, SONNET)), run_time=0.3)
        self.at("ask")
        asked = lambda d: d["made from guests"]["asked"] + d["fixed"]["asked"]
        self.play(FadeIn(Text("numbers they asked about", font_size=26, color=YELLOW).move_to([0, -0.3, 0])), FadeIn(self.bar("Haiku", asked(H), -1.0, HAIKU, total=192)), FadeIn(self.bar("Sonnet", asked(S), -1.65, SONNET, total=192)), run_time=0.3)
        self.at("three", "3")
        self.play(FadeIn(Text("about 3 questions for each event", font_size=28).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    def pair(self, how, label, y):
        return [Text(label, font_size=24, color=YELLOW).move_to([-4.6, y - 0.28, 0]), self.bar("Haiku", R["haiku"][how]["a wrong number"], y, HAIKU, x=2.0, w=4.6), self.bar("Sonnet", R["sonnet"][how]["a wrong number"], y - 0.55, SONNET, x=2.0, w=4.6)]

    def own(self):
        self.section(7)
        self.clear_stage()
        self.play(FadeIn(self.chart_title()), *[FadeIn(m) for m in self.pair("values, may ask", "only the numbers", 2.4)], run_time=0.3)
        lab, h, s = self.pair("own log", "its own log", 0.95)
        self.at("log")
        self.play(FadeIn(lab), run_time=0.3)
        self.at("sonnets")
        self.play(FadeIn(s), run_time=0.3)
        self.at("haikus")
        self.play(FadeIn(h), run_time=0.3)
        self.at("half")
        self.low = VGroup(self.note("“3. bottles: 35 → 200”", HAIKU, w=5.2, size=24), Text("a line of Haiku's log", font_size=22, color=GREY_B)).arrange(RIGHT, buff=0.5).move_to([0, -1.6, 0])
        self.play(FadeIn(self.low), run_time=0.3)
        self.end_section()

    def rule(self):
        self.section(8)
        lab, h, s = self.pair("own log, rule", "log with the rule", -0.5)
        self.at("rule")
        self.play(FadeOut(self.low), FadeIn(lab), run_time=0.3)
        self.at("fixed")
        self.low = VGroup(Text("“fixed”", font_size=26, color=BLUE_C), Text("or", font_size=24, color=GREY_B), Text("“made from guests: guests + 20”", font_size=26, color=YELLOW)).arrange(RIGHT, buff=0.4).move_to([0, -2.4, 0])
        self.play(FadeIn(self.low), run_time=0.3)
        self.at("two", "2")
        self.play(FadeIn(h), run_time=0.3)
        self.at("sonnet")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    def words(self):
        self.section(9)
        lab, h, s = self.pair("requests", "the user's words", -1.95)
        self.at("words")
        self.play(FadeOut(self.low), FadeIn(lab), run_time=0.3)
        self.at("no")
        self.play(FadeIn(h), FadeIn(s), run_time=0.3)
        self.at("five", "5")
        self.play(FadeIn(Text("questions: Haiku 0, Sonnet 5", font_size=24, color=GREY_A).move_to([0, -3.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def limits(self):
        self.section(10)
        self.clear_stage()
        self.at("wrote")
        self.play(FadeIn(self.note("“The kitchen can make 180 meals.\nOrder that many, please.”", BLUE_C, w=7.6, size=30).move_to([0, 1.9, 0])), run_time=0.3)
        self.at("many")
        self.play(FadeIn(Text("we meant: 180", font_size=30, color=GOOD).move_to([-3.2, 0.2, 0])), run_time=0.3)
        self.at("one", "1")
        self.play(FadeIn(Text("Haiku: one for each guest", font_size=30, color=BAD).move_to([3.0, 0.2, 0])), run_time=0.3)
        self.at("early")
        self.play(FadeIn(Text("Ask at the moment of the change, not months later.", font_size=30, color=YELLOW).move_to([0, -1.4, 0])), run_time=0.3)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("request")
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        self.at("undo")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("leave")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("frontier")
        self.play(FadeIn(Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])), FadeIn(Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])),
                  FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

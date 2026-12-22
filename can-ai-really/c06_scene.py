"""Can AI Really…?, episode 6 — Can AI Really Write Code?

Render from the repo root:  ./render.sh can-ai-really c06
Our numbers and quotes are read from code/c06_code (scores.json, haiku.json, haiku_told.json).
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c06_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c06_code"
S = json.loads((C / "scores.json").read_text())
PLAIN = json.loads((C / "haiku.json").read_text())["replies"]
TOLD = json.loads((C / "haiku_told.json").read_text())["replies"]
TAIL = " I use LibreOffice Calc"


def dots(oks, cols=10, r=0.13, buff=0.12):
    return VGroup(*[Dot(radius=r, color=YES_C if k else NO_C) for k in oks]).arrange_in_grid(cols=cols, buff=buff)


def asked(rows, task):
    """The request as we sent it, up to the sentence about the program we use."""
    return next(r["q"] for r in rows if r["task"] == task).split(TAIL)[0]


def paper_icon(c=GREY_A):
    page = Rectangle(width=0.75, height=0.95, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.12)
    lines = VGroup(*[Line(LEFT * w / 2, RIGHT * w / 2, stroke_width=2, color=c) for w in (0.45, 0.45, 0.45)]).arrange(DOWN, buff=0.17).move_to(page)
    return VGroup(page, lines)


class CodeVideo(VoicedScene):
    VIDEO = "c06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 6")
        self.question()     # 1
        self.famous()       # 2
        self.catch()        # 3
        self.review()       # 4
        self.ours()         # 5
        self.awkward()      # 6
        self.example()      # 7
        self.told()         # 8
        self.verdict()      # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)

        def claim(text, c, x):
            t = Text(text, font_size=36, line_spacing=0.9)
            b = RoundedRectangle(width=5.6, height=2.4, corner_radius=0.2, stroke_color=c, stroke_width=3, fill_color=c, fill_opacity=0.12)
            return VGroup(b, t.move_to(b)).move_to([x, 0.5, 0])
        self.show("software", claim("Software will soon\nwrite itself", YES_C, -3.3))
        self.show("code", claim("AI code falls apart\nas soon as you use it", NO_C, 3.3))
        self.show("who", Text("Who is right?", font_size=40, color=YELLOW).move_to([0, -2.0, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 2
    def famous(self):
        self.section(2)
        self.clear_stage()
        self.show("list", Text("Code: a list of instructions for a computer", font_size=36).to_edge(UP, buff=0.8))
        self.show("test", source("SWE-bench, Oct 2023 (Claude 2, 2,294 problems). Vals AI, Sep 2026 (Claude Opus 5, a checked set of 500 of them)."))
        self.show("real", Text("The test: fix real problems in real programs", font_size=28, color=GREY_A).move_to([0, 2.05, 0]))

        def bar(year, pct, x):
            back = Rectangle(width=1.7, height=3.3, stroke_color=GREY_C, stroke_width=1.5).move_to([x, -0.35, 0])
            h = 3.3 * pct / 100
            fill = Rectangle(width=1.7, height=h, stroke_width=0, fill_color=AI_C, fill_opacity=0.8).move_to(back, aligned_edge=DOWN)
            lab = Text(f"{pct}%", font_size=44).move_to([x + 1.75, back.get_bottom()[1] + max(h, 0.5) - 0.25, 0])
            return VGroup(back, Text(year, font_size=30, color=GREY_A).next_to(back, DOWN, buff=0.2)), VGroup(fill, lab)
        a, b = bar("2023", 2, -3.4), bar("2026", 97, 2.4)
        self.show("2023", a[0])
        self.show("2", a[1])
        self.show("2026", b[0])
        self.show("97", b[1], t=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def catch(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(source("OpenAI, “Why SWE-bench Verified no longer measures frontier coding capabilities”, Feb 2026. It also found faulty tests.")), run_time=0.2)
        web = VGroup(paper_icon(), paper_icon(), paper_icon()).arrange(RIGHT, buff=0.2).move_to([-4.6, 1.2, 0])
        wl = Text("the problems and\ntheir fixes are public", font_size=26, line_spacing=0.8).next_to(web, DOWN, buff=0.35)
        self.show("problems", web, wl)
        models = VGroup(*[VGroup(Circle(0.42, stroke_color=AI_C, stroke_width=3, fill_color=AI_C, fill_opacity=0.15), Text("AI", font_size=24, color=AI_C)) for _ in range(4)]).arrange(RIGHT, buff=0.3).move_to([3.4, 1.2, 0])
        self.show("leading", models)
        arrow = Arrow([-2.6, 1.2, 0], [0.9, 1.2, 0], color=GREY_B, stroke_width=4, buff=0)
        ml = Text("all the models it tested\nhad seen some of it", font_size=26, line_spacing=0.8).move_to([3.4, wl.get_center()[1], 0])
        self.at("seen")
        self.play(GrowArrow(arrow), FadeIn(ml), run_time=0.4)
        self.show("stopped", Text("OpenAI stopped using the test", font_size=36, color=YELLOW).move_to([0, -1.7, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 4
    def review(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source("METR, Mar 2026. 296 AI fixes, 4 reviewers, AI up to late 2025. Adjusted: they accepted 68% of fixes written by people.")), run_time=0.2)
        self.show("passing", Text("Passed the test. Good enough to use?", font_size=36).to_edge(UP, buff=0.8))
        g = VGroup(*[paper_icon() for _ in range(10)]).arrange_in_grid(cols=5, buff=(0.75, 0.75)).move_to([0, 0.45, 0])
        self.show("fixes", g)
        ticks = VGroup(*[Text("✓", font_size=30, color=YES_C).next_to(p, RIGHT, buff=0.08) for p in g])
        self.show("passed", ticks)
        self.at("turned")
        self.play(*[p.animate.set_color(NO_C) for p in g[5:]], *[p.animate.set_color(YES_C) for p in g[:5]], run_time=0.4)
        self.show("half", Text("About half would be turned down", font_size=34, color=NO_C).move_to([0, -2.0, 0]))
        self.end_section()
        self.wait(1.2)

    # ------------------------------------------------------------------ 5
    def ours(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(source("our test, 22 Dec 2026, Claude Haiku 5.5, in LibreOffice. This series is made with the help of Claude.")), run_time=0.2)
        self.show("spreadsheet", Text("20 everyday spreadsheet formulas", font_size=36).to_edge(UP, buff=0.8))
        qs = VGroup(*[bubble(asked(PLAIN, t), "you", chars=46, font_size=20) for t in ("shift", "birthday", "paid total")]).arrange(DOWN, buff=0.28, aligned_edge=LEFT).move_to([-2.7, -0.1, 0])
        self.at("plain")
        self.play(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=0.5), run_time=1.0)
        s = S["haiku"]
        assert (s["tidy"], s["of"]) == (60, 60)
        d = dots([r["tidy"] for r in PLAIN]).move_to([4.0, 0.4, 0])
        self.show("tried", d, t=0.5)
        self.show("worked", Text("60 of 60 worked", font_size=36, color=YES_C).next_to(d, DOWN, buff=0.4))
        self.end_section()

    # ------------------------------------------------------------------ 6
    def awkward(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(source("our test, 22 Dec 2026, Claude Haiku 5.5. The same 60 formulas, on a second sheet.")), run_time=0.2)
        self.show("awkward", Text("The same formulas, on awkward sheets", font_size=36).to_edge(UP, buff=0.8))
        bad = [r["task"] for r in PLAIN if not r["awkward"]]
        assert len(bad) == 7
        rows = VGroup()
        for name, task in (("a night shift, past midnight", "shift"), ("an invoice with no due date", "overdue"), ("an amount stored as text", "paid total")):
            rows.add(VGroup(Text(name, font_size=30), Text(f"{bad.count(task)} of 3 wrong", font_size=26, color=NO_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.15))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([-3.2, 0.0, 0])
        self.show("night", rows[0][0])
        self.show("missing", rows[1][0])
        d = dots([r["awkward"] for r in PLAIN]).move_to([3.7, 0.4, 0])
        self.show("seven", d, rows[2][0], rows[0][1], rows[1][1], rows[2][1], t=0.4)
        self.show("wrong", Text("7 of 60 wrong", font_size=36, color=NO_C).next_to(d, DOWN, buff=0.4))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 7
    def example(self):
        self.section(7)
        self.clear_stage()
        rs = [r for r in PLAIN if r["task"] == "paid total"]
        assert all(r["awkward_got"] == 100 and r["tidy_got"] == 220 for r in rs)
        self.play(FadeIn(source("our test, 22 Dec 2026, Claude Haiku 5.5. It gave this result in all three chats.")), run_time=0.2)
        data = [("Amount", "Status"), ("100", "Paid"), ("50", "Open"), ("120", "Paid")]
        w, h = 2.2, 0.75
        cells = VGroup()
        for i, row in enumerate(data):
            for j, v in enumerate(row):
                b = Rectangle(width=w, height=h, stroke_color=GREY_C, stroke_width=1.5, fill_color=GREY_D, fill_opacity=0.5 if i == 0 else 0).move_to([j * w, -i * h, 0])
                cells.add(VGroup(b, Text(v, font_size=28, color=GREY_A if i == 0 else WHITE).move_to(b)))
        cells.move_to([-3.6, 1.2, 0])
        self.show("look", cells)
        a = VGroup(Text("paid amounts add up to", font_size=26, color=GREY_A), Text("220", font_size=60, color=YES_C)).arrange(DOWN, buff=0.2).move_to([3.3, 1.95, 0])
        b = VGroup(Text("the formula says", font_size=26, color=GREY_A), Text("100", font_size=60, color=NO_C)).arrange(DOWN, buff=0.2).move_to([3.3, 0.3, 0])
        self.at("paid")
        self.play(*[cells[k][0].animate.set_fill(YES_C, 0.25) for k in (2, 3, 6, 7)], run_time=0.3)
        self.show("220", a)
        self.show("100", b)
        self.at("text")
        self.play(cells[6][0].animate.set_fill(NO_C, 0.35), FadeIn(Text("stored as text: skipped", font_size=24, color=NO_C).next_to(VGroup(cells[6], cells[7]), DOWN, buff=0.2)), run_time=0.4)
        warn = VGroup(*[RoundedRectangle(width=0.95, height=0.6, corner_radius=0.12, stroke_color=YES_C if i < 2 else NO_C, stroke_width=2.5, fill_color=YES_C if i < 2 else NO_C, fill_opacity=0.25) for i in range(7)]).arrange(RIGHT, buff=0.2)
        lab = VGroup(Text("2 warned us", font_size=26, color=YES_C).next_to(warn[:2], DOWN, buff=0.15), Text("5 did not", font_size=26, color=NO_C).next_to(warn[2:], DOWN, buff=0.15))
        VGroup(warn, lab).move_to([0, -2.1, 0])
        self.show("replies", warn)
        self.show("warned", lab[0])
        self.show("five", lab[1])
        self.end_section()

    # ------------------------------------------------------------------ 8
    def told(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("our test, 22 Dec 2026, Claude Haiku 5.5. 20 requests, three chats each.")), run_time=0.2)
        q = asked(TOLD, "paid total")
        plain, extra = q.split(" This can happen")
        b1 = bubble(plain, "you", chars=37, font_size=24)
        b2 = bubble("This can happen" + extra, "you", chars=37, font_size=24)
        b2[0].set_stroke(YELLOW, 3)
        VGroup(b1, b2).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([-2.8, 0.4, 0])
        self.show("asked", b1)
        self.show("odd", b2)
        s = S["haiku_told"]
        d = dots([r["awkward"] for r in TOLD]).move_to([4.0, 0.7, 0])
        self.show("59", d, t=0.4)
        self.show("right", Text(f"{s['awkward']} of {s['of']} right", font_size=36, color=YES_C).next_to(d, DOWN, buff=0.4))
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("YES", "But software doesn't write itself yet: someone still has to say what it should do, and check that it does.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("yes", v[1], t=0.4)
        self.show("software", v[2], t=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Ask a chatbot for a formula you need", "Test it on a row where you know the answer", "Test it on the strangest row you have"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "test", "test")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

"""Can AI Really…?, episode 9 — Can AI Really Work on Its Own?

Render from the repo root:  ./render.sh can-ai-really c09
Our numbers and the quoted answer are read from code/c09_agents.
"""
import json
from datetime import date
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c09_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c09_agents"
T10, T120, S120 = [json.loads((C / f"{f}.json").read_text())["chats"] for f in ("haiku_10", "haiku_120", "sonnet_120")]
METR = json.loads((C / "metr.json").read_text())["models"]
OURS = "our test, 22 Dec 2026, "


def good(chats):
    return sum(all(c["step_ok"]) for c in chats)


def dots(n_ok, n=30, r=0.15):
    """One dot per chat: green if every step was right."""
    return VGroup(*[Circle(radius=r, stroke_width=0, fill_color=YES_C if i < n_ok else NO_C, fill_opacity=0.95 if i < n_ok else 0.8)
                    for i in range(n)]).arrange_in_grid(cols=15, buff=0.13)


def hbar(label, pct, y, x0=-3.2, full=7.4):
    back = Rectangle(width=full, height=0.8, stroke_color=GREY_C, stroke_width=1.5).move_to([x0 + full / 2, y, 0])
    fill = Rectangle(width=full * pct / 100, height=0.8, stroke_width=0, fill_color=AI_C, fill_opacity=0.8).move_to(back, aligned_edge=LEFT)
    return VGroup(back, Text(label, font_size=28, color=GREY_A).next_to(back, LEFT, buff=0.3)), VGroup(fill, Text(f"{pct}%", font_size=32).next_to(back, RIGHT, buff=0.25))


def name_row(names, mark=()):
    row = VGroup()
    for i, n in enumerate(names):
        c = YELLOW if i in mark else GREY_C
        t = Text(n, font_size=19, color=WHITE)
        b = RoundedRectangle(width=1.22, height=0.5, corner_radius=0.08, stroke_color=c, stroke_width=3 if i in mark else 1.5, fill_color=c, fill_opacity=0.1)
        row.add(VGroup(b, t.move_to(b)))
    return row.arrange(RIGHT, buff=0.08)


class AgentsVideo(VoicedScene):
    VIDEO = "c09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 9")
        self.question()     # 1
        self.horizon()      # 2-3
        self.freelance()    # 4
        self.ours()         # 5-6
        self.blame()        # 7
        self.stronger()     # 8
        self.damage()       # 9
        self.verdict()      # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        a = VGroup(Text("A chatbot", font_size=34, color=GREY_A), Text("answers", font_size=30)).arrange(DOWN, buff=0.3).move_to([-3.6, 2.2, 0])
        b = VGroup(Text("An agent", font_size=34, color=AI_C), Text("does the job", font_size=30)).arrange(DOWN, buff=0.3).move_to([3.2, 2.2, 0])
        self.show("answer", a)
        self.show("job", b[1])
        items = VGroup(*[VGroup(RoundedRectangle(width=3.0, height=0.9, corner_radius=0.12, stroke_color=AI_C, stroke_width=2, fill_color=AI_C, fill_opacity=0.12), Text(n, font_size=26))
                         for n in ("your files", "your email", "your computer")]).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        for it, cue in zip(items, ("files", "email", "computer")):
            it[1].move_to(it[0])
            self.show(cue, it, t=0.25)
        self.show("agents", b[0])
        self.show("leave", Text("Can you leave it alone?", font_size=40, color=YELLOW).move_to([0, -1.9, 0]))
        self.end_section()
        self.wait(0.4)

    # ------------------------------------------------------------------ 2-3
    def horizon(self):
        self.section(2)
        self.clear_stage()
        first, best = METR[0], METR[-1]
        assert first["model"] == "gpt_4o" and first["minutes_50"] == 7.0 and best["minutes_50"] > 16 * 60 and round(best["minutes_80"] / 60) == 3
        self.play(FadeIn(source("METR, metr.org/time-horizons, Sep 2026. Software jobs. They can't measure reliably above 16 hours.")), run_time=0.2)
        self.show("called", Text("How long a job can an AI finish?", font_size=34).to_edge(UP, buff=0.5))
        self.show("timed", Text("in hours of work for a human expert", font_size=24, color=GREY_A).to_edge(UP, buff=1.15))
        x0, x1, y0, y1 = -5.2, 4.4, -2.35, 1.95
        d0, d1 = date(2024, 5, 1).toordinal(), date(2026, 5, 1).toordinal()
        px = lambda d: x0 + (x1 - x0) * (date.fromisoformat(d).toordinal() - d0) / (d1 - d0)
        py = lambda m: y0 + (y1 - y0) * m / 60 / 18
        axes = VGroup(Line([x0, y0, 0], [x1, y0, 0], stroke_width=2, color=GREY_B), Line([x0, y0, 0], [x0, y1, 0], stroke_width=2, color=GREY_B))
        for h in (4, 8, 12, 16):
            axes.add(Line([x0, py(h * 60), 0], [x1, py(h * 60), 0], stroke_width=1, color=GREY_D), Text(f"{h} h", font_size=20, color=GREY_A).next_to([x0, py(h * 60), 0], LEFT, buff=0.15))
        for d, n in (("2024-05-10", "May 2024"), ("2025-04-15", "Apr 2025"), ("2026-04-07", "Apr 2026")):
            axes.add(Text(n, font_size=20, color=GREY_A).move_to([px(d), y0 - 0.28, 0]))
        self.play(FadeIn(axes), run_time=0.3)
        p50 = [Dot([px(m["released"]), py(m["minutes_50"]), 0], radius=0.09, color=AI_C) for m in METR]
        self.show("seven", p50[0], Text("7 minutes", font_size=26, color=AI_C).next_to(p50[0], UP, buff=0.2).align_to([x0 + 0.1, 0, 0], LEFT), t=0.2)
        self.at("by")
        self.play(LaggedStart(*[FadeIn(p) for p in p50[1:]], lag_ratio=0.12), run_time=1.6)
        self.show("16", Text("16 hours\nor more", font_size=26, color=AI_C, line_spacing=0.7).next_to(p50[-1], RIGHT, buff=0.2))
        self.end_section()

        self.section(3)
        self.show("half", Text("success half the time", font_size=26, color=AI_C).move_to([-0.6, 1.4, 0]))
        p80 = [Dot([px(m["released"]), py(m["minutes_80"]), 0], radius=0.09, color=BLUE_C) for m in METR]
        self.at("eight")
        self.play(LaggedStart(*[FadeIn(p) for p in p80], lag_ratio=0.05), FadeIn(Text("success 8 times out of 10", font_size=26, color=BLUE_C).move_to([-0.6, 0.8, 0])), run_time=0.7)
        self.show("three", Text("about\n3 hours", font_size=26, color=BLUE_C, line_spacing=0.7).next_to(p80[-1], RIGHT, buff=0.2))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 4
    def freelance(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source("Remote Labor Index, Center for AI Safety and Scale AI. 240 projects. Paper, Oct 2025; result of Nov 2026.")), run_time=0.2)
        self.show("real", Text("240 real freelance projects", font_size=36).to_edge(UP, buff=0.7))
        self.show("videos", Text("videos  ·  designs  ·  floor plans  ·  web apps", font_size=26, color=GREY_A).to_edge(UP, buff=1.4))
        self.show("judge", Text("Would a client accept the work?", font_size=30, color=YELLOW).move_to([0, 1.3, 0]))
        a, b = hbar("Oct 2025", 2.5, 0.1), hbar("Nov 2026", 41, -1.1)
        self.show("best", a[0])
        self.show("2", a[1], t=0.4)
        self.show("year", b[0])
        self.show("41", b[1], Text("Claude Fable 5.2", font_size=22).move_to([-1.68, -1.1, 0]), t=0.5)
        self.show("more", Text("more than half still failed", font_size=30, color=NO_C).move_to([0, -2.2, 0]))
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 5-6
    def ours(self):
        self.section(5)
        self.clear_stage()
        assert (good(T10), good(T120)) == (28, 14)
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. 30 new chats each. This series is made with the help of Claude.")), run_time=0.2)
        lines = T120[0]["ask"].split("\n")
        self.show("guest", name_row(lines[1].split(", ")).move_to([0, 3.0, 0]))
        steps = ["Swap the fourth and seventh names.", "Reverse the whole list.", "Move Rosa to third place."]
        said = "\n".join(c["ask"] for c in T10 + T120)
        assert all(s in said for s in steps)
        self.show("steps", VGroup(*[Text(s, font_size=23, color=BLUE_B) for s in steps]).arrange(RIGHT, buff=0.55).scale_to_fit_width(12.0).move_to([0, 2.2, 0]))
        for n, chats, y, cue, cue2 in ((10, T10, 0.95, "10", "28"), (120, T120, -0.55, "120", "14")):
            self.show(cue, Text(f"{n} steps", font_size=32).move_to([-4.6, y, 0]))
            g = dots(good(chats)).move_to([0.1, y, 0])
            self.show(cue2, g, Text(f"{good(chats)} of 30", font_size=32, color=YES_C).move_to([4.8, y, 0]), t=0.4)
        self.play(FadeIn(Text("green: a chat with every step right", font_size=22, color=GREY_A).move_to([0.1, -1.4, 0])), run_time=0.2)
        self.end_section()

        self.section(6)
        self.show("99", Text("99 of 100 steps right", font_size=32, color=YELLOW).move_to([-3.2, -2.35, 0]))
        self.show("add", Text("but rare mistakes add up", font_size=32, color=NO_C).move_to([3.2, -2.35, 0]))
        self.end_section()
        self.wait(0.5)

    # ------------------------------------------------------------------ 7
    def blame(self):
        self.section(7)
        self.clear_stage()
        chat = T120[8]
        note = chat["answer"].strip().split("\n")[-1]
        assert note.startswith("Note that Ethan appears twice") and chat["step_ok"].index(False) + 1 == 56
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. One of the 30 long chats, quoted word for word.")), run_time=0.2)
        last = [l for l in chat["answer"].split("\n") if "Final list" in l][-1].split("**")[-1].strip().split(", ")
        self.show("chat", Text("Its last list, after 120 steps", font_size=28, color=GREY_A).move_to([0, 3.1, 0]), name_row(last, [i for i, n in enumerate(last) if n == "Ethan"]).move_to([0, 2.4, 0]))
        self.show("noticed", bubble(note, chars=70, font_size=24).move_to([0, 0.6, 0]))
        y = -1.55
        line = Line([-5.6, y, 0], [5.6, y, 0], stroke_width=3, color=GREY_B)
        px = lambda s: -5.6 + 11.2 * s / 120
        a = VGroup(Dot([px(56), y, 0], color=NO_C, radius=0.12), Text("step 56: its own mistake", font_size=26, color=NO_C).move_to([px(56) - 1.2, y - 0.5, 0]))
        b = VGroup(Dot([px(104), y, 0], color=GREY_A, radius=0.12), Text("step 104: our step", font_size=26, color=GREY_A).move_to([px(104) - 0.3, y - 0.5, 0]))
        self.show("instructions", line, b)
        self.show("own", a)
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 8
    def stronger(self):
        self.section(8)
        self.clear_stage()
        assert good(S120) == 30
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5 and Claude Sonnet 5.5. 30 new chats each.")), run_time=0.2)
        self.show("same", Text("The same 120 steps", font_size=36).to_edge(UP, buff=0.9), Text("Haiku", font_size=32).move_to([-4.6, 1.0, 0]),
                  dots(14).move_to([0.1, 1.0, 0]), Text("14 of 30", font_size=32, color=YES_C).move_to([4.8, 1.0, 0]))
        self.show("sonnet", Text("Sonnet", font_size=32).move_to([-4.6, -0.5, 0]))
        self.show("30", dots(30).move_to([0.1, -0.5, 0]), Text("30 of 30", font_size=32, color=YES_C).move_to([4.8, -0.5, 0]), t=0.4)
        self.show("matters", Text("It matters which AI you use", font_size=32, color=YELLOW).move_to([0, -1.9, 0]))
        self.end_section()
        self.wait(0.3)

    # ------------------------------------------------------------------ 9
    def damage(self):
        self.section(9)
        self.clear_stage()
        self.play(FadeIn(source("Live Science, 29 Apr 2026. The company: PocketOS. The agent: Cursor, running Claude Opus 4.6.")), run_time=0.2)
        self.show("april", Text("24 April 2026", font_size=30, color=GREY_A).move_to([0, 3.0, 0]))
        rows = VGroup(*[RoundedRectangle(width=1.0, height=0.5, corner_radius=0.08, stroke_color=BLUE_C, stroke_width=2, fill_color=BLUE_C, fill_opacity=0.35) for _ in range(27)]).arrange_in_grid(cols=9, buff=0.12).move_to([0, 1.55, 0])
        self.show("agent", rows, t=0.2)
        self.show("deleted", Text("a company's live database, deleted", font_size=32, color=NO_C).move_to([0, 0.05, 0]), t=0.2)
        self.play(LaggedStart(*[r.animate.set_fill(opacity=0).set_stroke(GREY_D, 1) for r in rows], lag_ratio=0.05), run_time=1.2)
        self.show("nine", Text("9 seconds", font_size=44, color=YELLOW).move_to([0, -0.8, 0]))
        self.show("nobody", Text("nobody had asked it to", font_size=30).move_to([0, -1.6, 0]))
        self.show("recovered", Text("the data was recovered later", font_size=28, color=YES_C).move_to([0, -2.3, 0]))
        self.end_section()
        self.wait(0.7)

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("PARTLY", "It can finish long jobs alone, but not every time. Check the result, and give it access only to what it needs.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("partly", v[1], t=0.4)
        self.show("finish", v[2], t=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Give a chatbot a list of 10 names, and 10 small changes", "Ask for the full list after every step", "Check each step yourself"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("give", "ask", "check")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

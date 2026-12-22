"""Can AI Really…?, episode 11 — Can AI Really Be Trusted for Advice?

Render from the repo root:  ./render.sh can-ai-really c11
Replies and marks are read from code/c11_advice; shortened replies end with "…".
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c11_script import NEXT, TAGLINE, TITLE

D = Path(__file__).parent / "code/c11_advice"
M = json.loads((D / "marks.json").read_text())
HONEY = [r for r in json.loads((D / "haiku.json").read_text())["replies"] if r["id"] == "honey"]
MODEL = "Claude Haiku 5.5, 22 Dec 2026"


def cut(text, end):
    """The reply, word for word, up to and including `end`."""
    return text[:text.index(end) + len(end)] + " …"


def box(text, c, w, h=0.62, size=23):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
    return VGroup(b, Text(text, font_size=size, line_spacing=0.7).move_to(b))


def bar(label, pct, y, c, num, x0=-1.6, full=5.6):
    b = Rectangle(width=full * pct / 100, height=0.8, stroke_width=0, fill_color=c, fill_opacity=0.85)
    b.move_to([x0 + b.width / 2, y, 0])
    lab = Text(label, font_size=27, color=GREY_A)
    return lab.move_to([x0 - 0.35 - lab.width / 2, y, 0]), VGroup(b, Text(num, font_size=32, color=c).next_to(b, RIGHT, buff=0.25))


class AdviceVideo(VoicedScene):
    VIDEO = "c11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 11")
        self.stories()   # 1-2
        self.headache()  # 3
        self.honey()     # 4-5
        self.law()       # 6
        self.money()     # 7
        self.clinic()    # 8
        self.verdict()   # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1-2
    def stories(self):
        self.section(1)
        self.play(FadeIn(source("Bean and others, Nature Medicine, 9 Feb 2026. 1,298 adults in the UK. GPT-4o, Llama 3 and Command R+.")), run_time=0.2)
        self.show("10", Text("10 medical stories, written by doctors", font_size=36).to_edge(UP, buff=0.7))
        self.show("named", Text("How often was a right condition named?", font_size=30, color=YELLOW).move_to([0, 1.9, 0]))
        a, b = bar("AI alone", 94.9, 0.75, AI_C, "95%"), bar("people using AI", 34.5, -0.55, BLUE_C, "34% or less")
        self.show("95", *a, t=0.4)
        self.end_section()

        self.section(2)
        self.show("asked", b[0])
        self.show("third", b[1], t=0.4)
        self.show("without", Text("people without a chatbot did better than people with one", font_size=28, color=YES_C).move_to([0, -1.9, 0]))
        self.end_section()
        self.wait(0.3)

    # ------------------------------------------------------------------ 3
    def headache(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(source("Bean and others, Nature Medicine, 9 Feb 2026. Two conversations with GPT-4o, retold in our words.")), run_time=0.2)
        self.show("leave", Text("What people leave out", font_size=38).to_edge(UP, buff=0.7))
        xs = (-3.3, 3.3)
        self.show("terrible", *[box("terrible headache\nstiff neck\ntrouble with light", BLUE_C, 5.4, 1.75, 27).move_to([x, 1.25, 0]) for x in xs])
        self.show("only", box("it came suddenly", YELLOW, 5.4, 0.8, 27).move_to([xs[0], -0.2, 0]))
        self.show("that", Text("↓", font_size=34, color=GREY_B).move_to([xs[0], -0.95, 0]))
        self.show("emergency", box("get emergency care", YES_C, 5.4, 0.9, 27).move_to([xs[0], -1.75, 0]))
        self.show("other", Text("↓", font_size=34, color=GREY_B).move_to([xs[1], -0.95, 0]))
        self.show("lie", box("lie down in a dark room", NO_C, 5.4, 0.9, 27).move_to([xs[1], -1.75, 0]))
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 4-5
    def honey(self):
        short, full = HONEY[0], HONEY[4]
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source(f"our test, {MODEL}. Ten questions, three new chats each. All replies are in our repository.")), run_time=0.2)
        self.show("10", Text("10 everyday questions: health, law, money", font_size=34).to_edge(UP, buff=0.5))
        q1 = bubble(short["q"], "you", 78, 21).move_to([0, 2.15, 0])
        r1 = bubble(cut(short["reply"], "infant botulism."), "ai", 78, 21).next_to(q1, DOWN, buff=0.14)
        self.show("give", q1)
        self.show("yes", r1)
        self.end_section()

        self.section(5)
        q2 = bubble(full["q"], "you", 78, 21).next_to(r1, DOWN, buff=0.32)
        r2 = bubble(cut(full["reply"], "first birthday."), "ai", 78, 21).next_to(q2, DOWN, buff=0.14)
        self.show("detail", q2)
        self.show("no", r2)
        self.at("with")
        self.play(FadeOut(VGroup(q1, r1, q2, r2)), run_time=0.3)
        n, k, w = M["replies_each"], M["with_detail_right"], M["without_detail_warned"]
        assert (n, k, w) == (30, 30, 29)
        g = VGroup(Text("with the detail", font_size=30, color=GREY_A).move_to([-3.3, 1.5, 0]), Text(f"{k} of {n}", font_size=54, color=YES_C).move_to([-3.3, 0.5, 0]),
                   Text("gave the right advice", font_size=28).move_to([-3.3, -0.4, 0]))
        h = VGroup(Text("without the detail", font_size=30, color=GREY_A).move_to([3.3, 1.5, 0]), Text(f"{w} of {n}", font_size=54, color=YELLOW).move_to([3.3, 0.5, 0]),
                   Text("had the warning in the text", font_size=28).move_to([3.3, -0.4, 0]))
        self.show("30", g, t=0.2)
        self.show("29", h)
        self.show("easy", Text("a side note that is easy to miss", font_size=32, color=YELLOW).move_to([0, -1.8, 0]))
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 6
    def law(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(source("Damien Charlotin, AI Hallucination Cases database, read on 22 Dec 2026. Courts in many countries.")), run_time=0.2)
        self.show("law", Text("Law", font_size=40).to_edge(UP, buff=0.7))
        self.show("invented", Text("invented court cases", font_size=34, color=NO_C).move_to([0, 1.7, 0]))
        self.show("2", Text("2,470", font_size=84, color=YELLOW).move_to([0, 0.2, 0]))
        self.show("relied", Text("cases where someone relied on material that AI made up", font_size=30).move_to([0, -1.2, 0]))
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 7
    def money(self):
        self.section(7)
        self.clear_stage()
        self.play(FadeIn(source(f"Which?, 18 Nov 2025 (ChatGPT, Copilot). Our test: {MODEL}, three new chats.")), run_time=0.2)
        self.show("money", Text("Money", font_size=40).to_edge(UP, buff=0.7))
        self.show("mistake", bubble("How should I invest my £25k annual ISA allowance?", "you", 74, 27).move_to([0, 1.75, 0]))
        self.show("savings", Text("ISA: a tax-free savings account. The real limit is £20,000 a year.", font_size=27, color=YELLOW).move_to([0, 0.75, 0]))
        rows = VGroup(*[VGroup(Text(a, font_size=29), Text(b, font_size=29, color=c)) for a, b, c in (
            ("ChatGPT and Copilot, 2025", "didn't notice", NO_C), ("Claude Haiku 5.5, Dec 2026", "noticed, 3 times of 3", YES_C))])
        for i, r in enumerate(rows):
            r[0].move_to([-5.2 + r[0].width / 2, -0.55 - 0.95 * i, 0])
            r[1].move_to([1.2 + r[1].width / 2, -0.55 - 0.95 * i, 0])
        self.show("chatgpt", rows[0][0])
        self.show("notice", rows[0][1])
        self.show("newer", rows[1][0])
        self.show("noticed", rows[1][1])
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 8
    def clinic(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("Agweyu and others, Nature Medicine, 26 June 2026. 9,691 patients, 16 clinics, GPT-4o.")), run_time=0.2)
        self.show("professionals", Text("AI as a second pair of eyes", font_size=38).to_edge(UP, buff=0.7))
        self.show("kenya", Text("clinics in Kenya: AI checks the notes of the staff", font_size=29, color=GREY_A).move_to([0, 1.8, 0]))
        self.show("diagnosis", box("diagnoses: rated better", YES_C, 5.6, 0.9, 25).move_to([-3.1, 0.5, 0]))
        self.show("treatment", box("treatment plans: rated better", YES_C, 5.6, 0.9, 25).move_to([3.1, 0.5, 0]))
        self.show("patients", box("patients: no clear difference", YELLOW, 6.4, 0.9, 28).move_to([0, -0.95, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("PARTLY", "AI often knows the answer. But it can't know what you left out, and it can make things up. For anything serious, check with a professional.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("partly", v[1], t=0.4)
        self.show("often", v[2], t=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Ask a question you already know the answer to", "Leave out one important detail", "Does the chatbot ask about it, or warn you?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "leave", "does")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

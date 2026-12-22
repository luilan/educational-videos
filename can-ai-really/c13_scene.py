"""Can AI Really…?, episode 13 — Can AI Really Fool Us?

Render from the repo root:  ./render.sh can-ai-really c13
The two descriptions and the counts of our test come from the saved replies in code/c13_fool.
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c13_script import NEXT, TAGLINE, TITLE

TEXTS = json.loads((Path(__file__).parent / "code/c13_fool/haiku.json").read_text())["texts"]
MODEL = "Claude Haiku 5.5, 22 Dec 2026"


def said_ai(kind):
    """Percent of answers that were "AI" for one kind of text."""
    v = [a.lower().startswith("ai") for t in TEXTS if t["kind"] == kind for a in t["judged"]]
    return 100 * sum(v) / len(v)


def town(kind):
    return next(t for t in TEXTS if t["town"] == "Astoria" and t["kind"] == kind)


def town_date():
    rows = json.loads((Path(__file__).parent / "code/c13_fool/human.json").read_text())
    return next(r["date"] for r in rows if r["town"] == "Astoria")


def box(text, c, w, h=0.62, size=23):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
    return VGroup(b, Text(text, font_size=size, line_spacing=0.7).move_to(b))


def bar(label, value, y, c, x0=-1.6, full=6.4, num=None, h=0.8):
    """A percentage bar on a track from 0 to 100: (label, track, bar with its number)."""
    lab = Text(label, font_size=27, color=GREY_A, line_spacing=0.7)
    lab.move_to([x0 - 0.35 - lab.width / 2, y, 0])
    track = Rectangle(width=full, height=h, stroke_width=1.5, stroke_color=GREY_D).move_to([x0 + full / 2, y, 0])
    b = Rectangle(width=full * value / 100, height=h, stroke_width=0, fill_color=c, fill_opacity=0.85)
    b.move_to([x0 + b.width / 2, y, 0])
    return VGroup(lab, track), VGroup(b, Text(num or f"{value:.0f}%", font_size=32, color=c).next_to(track, RIGHT, buff=0.25))


class FoolVideo(VoicedScene):
    VIDEO = "c13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 13")
        self.quiz()        # 1
        self.call()        # 2
        self.people()      # 3
        self.voices()      # 4
        self.practice()    # 5
        self.detectors()   # 6
        self.fancy()       # 7
        self.ours()        # 8
        self.answer()      # 9
        self.verdict()     # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    def title(self, cue, text):
        self.show(cue, Text(text, font_size=38).to_edge(UP, buff=0.7))

    def pair(self):
        """The two descriptions, side by side, both in the same color."""
        out = VGroup()
        for n, (kind, x) in enumerate((("human", -3.3), ("imitate", 3.3)), 1):
            b = bubble(town(kind)["text"], "ai", 37, 22)
            num = Text(str(n), font_size=34, color=YELLOW)
            b.move_to([x, 0.05, 0]).align_to([0, 1.75, 0], UP)
            out.add(VGroup(num.next_to(b, UP, buff=0.2), b))
        return out

    # ------------------------------------------------------------------ 1
    def quiz(self):
        self.section(1)
        p = self.pair()
        self.play(*[FadeIn(m) for m in p], run_time=0.4)
        self.show("which", Text("Which one did a person write?", font_size=36).to_edge(UP, buff=0.55))
        self.show("pause", Text("Pause, and pick one.", font_size=30, color=YELLOW).move_to([0, -2.95, 0]))
        self.end_section()
        self.wait(1.5)

    # ------------------------------------------------------------------ 2
    def call(self):
        self.section(2)
        self.clear_stage()
        self.play(FadeIn(source("Arup, to CNN, 16 May 2024. Hong Kong police. HK$200 million, about 25 million US dollars.")), run_time=0.2)
        self.title("expensive", "Being fooled can be expensive")
        people = VGroup()
        for i in range(5):
            c = BLUE_C if i == 0 else AI_C
            tile = RoundedRectangle(width=2.2, height=1.9, corner_radius=0.12, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.1)
            face = VGroup(Circle(radius=0.3, stroke_width=0, fill_color=c, fill_opacity=0.8),
                          AnnularSector(inner_radius=0, outer_radius=0.55, angle=PI, start_angle=0, stroke_width=0, fill_color=c, fill_opacity=0.8))
            face.arrange(DOWN, buff=0.08).move_to(tile)
            people.add(VGroup(tile, face))
        people.arrange(RIGHT, buff=0.3).move_to([0, 0.9, 0])
        self.show("employee", people[0], Text("employee", font_size=26, color=BLUE_C).next_to(people[0], DOWN, buff=0.2))
        self.show("video", *people[1:])
        self.show("fake", Text("all fake", font_size=30, color=AI_C).next_to(people[1:], DOWN, buff=0.2))
        self.show("25", Text("$25 million lost", font_size=48, color=NO_C).move_to([0, -1.9, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 3
    def people(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(source("Diel and others, Computers in Human Behavior Reports, 2024. The likely range, 49 to 62%, includes 50%.")), run_time=0.2)
        self.title("spotting", "How well do people spot fakes?")
        self.show("56", Text("56 studies, 86,000 people", font_size=30, color=YELLOW).move_to([0, 1.75, 0]))
        a, b = bar("people", 56, 0.5, BLUE_C), bar("tossing a coin", 50, -0.8, GREY_B)
        self.show("average", a[0])
        self.show("56", a[1])
        self.show("tossing", b[0])
        self.show("50", b[1])
        self.show_late(Text("pictures, voices, video and text together", font_size=27, color=GREY_A).move_to([0, -2.1, 0]))
        self.end_section()
        self.wait(1.2)

    def show_late(self, m):
        self.play(FadeIn(m), run_time=0.3)

    # ------------------------------------------------------------------ 4
    def voices(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source("Lavan and others, PLOS ONE, Sept 2025. AI copies of real people's voices.")), run_time=0.2)
        self.title("voices", "Is this voice human?")
        self.show("listeners", Text("How often listeners said “human”", font_size=30, color=YELLOW).move_to([0, 1.75, 0]))
        a, b = bar("real people", 62, 0.5, YES_C), bar("AI copies", 58, -0.8, AI_C)
        self.show("real", a[0])
        self.show("copies", b[0])
        self.show("62", a[1])
        self.show("58", b[1])
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 5
    def practice(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(source("Russell, Karpinska and Iyyer, ACL 2025. Nine readers in total. Half of the articles were written by AI.")), run_time=0.2)
        self.title("practice", "With writing, practice helps")
        l, r = box("often write with chatbots", BLUE_C, 5.9, 0.9, 28).move_to([-3.25, 1.4, 0]), box("without that practice", GREY_B, 5.9, 0.9, 28).move_to([3.25, 1.4, 0])
        self.show("five", l)
        self.show("voted", Text("five people vote together", font_size=28, color=GREY_A).move_to([-3.25, 0.45, 0]))
        self.show("one", Text("1 wrong", font_size=52, color=YES_C).move_to([-3.25, -0.6, 0]),
                  Text("of 300 articles", font_size=28).move_to([-3.25, -1.5, 0]))
        self.show("people", r)
        self.show("guessing", Text("guessing", font_size=52, color=NO_C).move_to([3.25, -0.6, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 6
    def detectors(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(source("Epoch AI, 15 July 2026. Pangram and GPTZero. A third detector wrongly flagged 4% of the human texts.")), run_time=0.2)
        self.title("software", "Two AI detectors")
        rows = (("human", "written by a person", "0 of 495 accused", YES_C, 1.3), ("ordinary", "ordinary AI text", "at most 1 in 100 missed", YES_C, 0.0),
                ("imitated", "AI imitating an author", "1 in 10 missed", NO_C, -1.3))
        for cue, lab, res, c, y in rows:
            if cue == "ordinary":
                self.at("caught")
                self.play(FadeIn(box(lab, BLUE_C, 5.6, 0.9, 28).move_to([-3.2, y, 0])), run_time=0.3)
                self.show("all", Text(res, font_size=32, color=c).move_to([3.2, y, 0]))
                continue
            self.show(cue if cue != "human" else "never", box(lab, BLUE_C, 5.6, 0.9, 28).move_to([-3.2, y, 0]))
            self.show("human" if cue == "human" else "missed", Text(res, font_size=32, color=c).move_to([3.2, y, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 7
    def fancy(self):
        self.section(7)
        self.clear_stage()
        self.play(FadeIn(source("University of Florida, 19 May 2026. Layton and others, IEEE Symposium on Security and Privacy 2026.")), run_time=0.2)
        self.title("five", "Five detectors, scientific papers")
        dots = VGroup(*[RoundedRectangle(width=1.7, height=1.2, corner_radius=0.12, stroke_color=GREY_B, stroke_width=2) for _ in range(5)])
        dots.arrange(RIGHT, buff=0.35).move_to([0, 1.2, 0])
        self.play(FadeIn(dots), run_time=0.3)
        self.at("two")
        self.play(*[d.animate.set_stroke(YES_C, 4).set_fill(YES_C, 0.3) for d in dots[:2]], *[d.animate.set_stroke(NO_C).set_fill(NO_C, 0.12) for d in dots[2:]], run_time=0.3)
        self.show("well", Text("did well", font_size=28, color=YES_C).next_to(dots[:2], DOWN, buff=0.25))
        self.show("told", box("“Use fancier words.”", AI_C, 5.6, 0.9, 30).move_to([0, -0.9, 0]))
        self.show("less", Text("much less reliable", font_size=34, color=NO_C).move_to([0, -2.1, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 8
    def ours(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source(f"our test, {MODEL}. 50 texts of each kind, three answers for each text. All are in our repository.")), run_time=0.2)
        self.title("chatbot", "Person or AI? We asked a chatbot")
        self.show("tried", Text("How often it said “AI”", font_size=30, color=YELLOW).move_to([0, 1.85, 0]))
        a, b, c = bar("AI, plain request", said_ai("plain"), 0.85, YES_C), bar("AI imitating a person", said_ai("imitate"), -0.35, YES_C), bar("written by a person", said_ai("human"), -1.75, NO_C)
        self.show("nearly", a[0], b[0])
        self.show("ai", a[1], b[1])
        self.show("but", c[0])
        self.show("half", c[1])
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 9
    def answer(self):
        self.section(9)
        self.clear_stage()
        assert all(a.lower().startswith("ai") for k in ("human", "imitate") for a in town(k)["judged"])
        self.play(FadeIn(source(f"1: Wikivoyage, version of {int(town_date()[8:])} July 2019, CC BY-SA 3.0. 2: {MODEL}.")), run_time=0.2)
        p = self.pair()
        self.play(*[FadeIn(m) for m in p], run_time=0.3)
        self.show("person", Text("a person", font_size=34, color=YES_C).next_to(p[0][0], RIGHT, buff=0.4))
        self.show("ai", Text("AI", font_size=34, color=AI_C).next_to(p[1][0], RIGHT, buff=0.4))
        self.show("chatbot", Text("The chatbot said “AI” for both.", font_size=32, color=YELLOW).move_to([0, -2.7, 0]))
        self.end_section()
        self.wait(1.2)

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("YES", "AI can fool most of us, and no detector is certain. If a call asks for money, call back on a number you know.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("yes", v[1], t=0.4)
        self.show("fool", v[2], t=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Take something you wrote", "Ask a chatbot: did a person or AI write this?", "Ask five times, each in a new chat. Does it ever accuse you?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("take", "ask", "five")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

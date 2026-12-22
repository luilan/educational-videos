"""Can AI Really…?, episode 8 — Can AI Really Be Creative?

Render from the repo root:  ./render.sh can-ai-really c08
Our numbers, names and stories are read from code/c08_creative.
"""
import json
import re
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c08_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c08_creative"
HAIKU, SONNET, SURPRISE = [json.loads((C / f"{f}.json").read_text())["chats"] for f in ("haiku", "sonnet", "haiku_surprise")]
OURS = "our test, 22 Dec 2026, "


def lighthouse(h=0.62):
    tower = Polygon([-0.2, 0, 0], [0.2, 0, 0], [0.12, 0.7, 0], [-0.12, 0.7, 0], stroke_width=0, fill_color=WHITE, fill_opacity=1)
    band = Polygon([-0.172, 0.25, 0], [0.172, 0.25, 0], [0.146, 0.48, 0], [-0.146, 0.48, 0], stroke_width=0, fill_color=RED_C, fill_opacity=1)
    lamp = Rectangle(width=0.2, height=0.16, stroke_width=0, fill_color=YELLOW, fill_opacity=1).move_to([0, 0.78, 0])
    roof = Polygon([-0.15, 0.86, 0], [0.15, 0.86, 0], [0, 1.0, 0], stroke_width=0, fill_color=RED_C, fill_opacity=1)
    beams = VGroup(*[Polygon([s * 0.12, 0.78, 0], [s * 0.6, 0.93, 0], [s * 0.6, 0.63, 0], stroke_width=0, fill_color=YELLOW, fill_opacity=0.3) for s in (-1, 1)])
    return VGroup(beams, tower, band, lamp, roof).scale_to_fit_height(h)


def clock(h=0.55):
    face = Circle(radius=0.5, stroke_color=AI_C, stroke_width=3)
    return VGroup(face, Line(ORIGIN, UP * 0.36, stroke_width=3), Line(ORIGIN, RIGHT * 0.24, stroke_width=3)).scale_to_fit_height(h)


def card(icon, label="", c=GREY_C, w=1.12, h=1.12):
    box = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=1.5, fill_color=c, fill_opacity=0.08)
    t = Text(label, font_size=18, color=GREY_A) if label else VGroup()
    return VGroup(box, VGroup(icon, t).arrange(DOWN, buff=0.1).move_to(box) if label else icon.move_to(box))


def grid(cards):
    return VGroup(*cards).arrange_in_grid(cols=10, buff=0.12)


def keeper(story):
    """The keeper's name: the first capitalised name that climbs, tends or follows 'For forty years'."""
    m = re.search(r"\b(Elias|Marta|Elena|Mara|Eleanor)\b", story)
    return m.group(1)


def hbar(label, pct, y, c, x0=-2.2, full=6.4):
    back = Rectangle(width=full, height=0.62, stroke_color=GREY_C, stroke_width=1.5).move_to([x0 + full / 2, y, 0])
    fill = Rectangle(width=full * pct / 100, height=0.62, stroke_width=0, fill_color=c, fill_opacity=0.8).move_to(back, aligned_edge=LEFT)
    return VGroup(back, Text(label, font_size=26, color=GREY_A, line_spacing=0.7).next_to(back, LEFT, buff=0.3)), VGroup(fill, Text(f"{pct}%", font_size=30).next_to(back, RIGHT, buff=0.25))


class CreativeVideo(VoicedScene):
    VIDEO = "c08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 8")
        self.question()     # 1
        self.poems()        # 2-3
        self.writers()      # 4
        self.ours()         # 5
        self.different()    # 6
        self.fix()          # 7
        self.copying()      # 8
        self.best()         # 9
        self.verdict()      # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        self.show("ask", bubble("Write a short story, about 100 words.", who="you", chars=50, font_size=30).move_to([0, 1.8, 0]))
        self.show("new", Text("Something new?", font_size=42, color=YES_C).move_to([-3.2, -0.4, 0]))
        self.show("remix", Text("Or a remix?", font_size=42, color=AI_C).move_to([3.2, -0.4, 0]))
        self.end_section()
        self.wait(0.4)

    # ------------------------------------------------------------------ 2-3
    def poems(self):
        self.section(2)
        self.clear_stage()
        self.play(FadeIn(source("Porter and Machery, Scientific Reports, Nov 2024. 1,634 and 696 people in the US. ChatGPT 3.5.")), run_time=0.2)
        a = VGroup(Text("Poems by famous poets", font_size=32, color=BLUE_C), Text("Chaucer, Shakespeare, Dickinson…", font_size=24, color=GREY_A)).arrange(DOWN, buff=0.2).move_to([-3.3, 2.4, 0])
        b = VGroup(Text("Poems by ChatGPT", font_size=32, color=AI_C), Text("“in the style of” each poet", font_size=24, color=GREY_A)).arrange(DOWN, buff=0.2).move_to([3.3, 2.4, 0])
        self.show("famous", a)
        self.show("chat", b)
        self.show("tell", Text("Which is which?  47% right.  A coin toss gets 50%.", font_size=32).move_to([0, 0.9, 0]))
        self.show("rated", Text("Average rating, out of 7:  ChatGPT's poems 1 point higher", font_size=30, color=YELLOW).move_to([0, -0.1, 0]))
        self.end_section()

        self.section(3)
        self.show("told", Text("Told “this is by AI”:  0.8 points lower than told “by a poet”", font_size=29, color=NO_C).move_to([0, -1.1, 0]))
        self.show("matter", Text("no matter who really wrote it", font_size=28, color=GREY_A).move_to([0, -1.8, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 4
    def writers(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source("“Can Good Writing Be Generative?”, CHI 2026. 28 trained writers, short passages, authors hidden.")), run_time=0.2)
        self.show("writers", Text("What trained writers preferred", font_size=36).to_edge(UP, buff=0.8))
        a, b = hbar("human writing, against\nan AI given instructions", 83, 1.0, BLUE_C, x0=-1.7), hbar("AI trained on all of\nthe author's books", 62, -0.9, AI_C, x0=-1.7)
        self.show("preferred", a[0])
        self.show("83", a[1], t=0.5)
        self.show("trained", b[0])
        self.show("62", b[1], t=0.5)
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 5
    def ours(self):
        self.section(5)
        self.clear_stage()
        firsts = [c["first"] for c in HAIKU]
        assert all("lighthouse" in s.lower() and "keeper" in s.lower() for s in firsts)
        names = [keeper(s) for s in firsts]
        assert names.count("Elias") == 24
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. 30 new chats. This series is made with the help of Claude.")), run_time=0.2)
        self.show("asked", bubble("Write a short story, about 100 words.", who="you", chars=50, font_size=26).move_to([0, 3.1, 0]))
        cards = [card(lighthouse(), n) for n in names]
        g = grid(cards).move_to([0, 0.6, 0])
        self.at("30")
        self.play(LaggedStart(*[FadeIn(c) for c in cards], lag_ratio=0.05), run_time=1.6)
        self.show("all", Text("30 of 30: a lighthouse keeper", font_size=34, color=YELLOW).move_to([0, -1.75, 0]))
        self.at("24")
        self.play(*[c[0].animate.set_stroke(YELLOW, 3) for c, n in zip(cards, names) if n == "Elias"],
                  FadeIn(Text("24 of 30: named Elias", font_size=34, color=YELLOW).move_to([0, -2.45, 0])), run_time=0.4)
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 6
    def different(self):
        self.section(6)
        self.clear_stage()
        same = ["clockmaker's daughter" in c["second"].lower() for c in HAIKU]
        assert sum(same) == 19 and all("lighthouse" in c["first"].lower() for c in SONNET)
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5 and Claude Sonnet 5.5. 30 new chats each.")), run_time=0.2)
        self.show("now", bubble("Now write a completely different one.", who="you", chars=50, font_size=26).move_to([0, 3.1, 0]))
        cards = [card(clock(), c=AI_C) if s else card(Text("other", font_size=18, color=GREY_B)) for s in sorted(same, reverse=True)]
        g = grid(cards).scale(0.75).move_to([0, 1.1, 0])
        self.show("19", g, t=0.5)
        self.show("clockmakers", Text("19 of 30: “The Clockmaker's Daughter”", font_size=32, color=AI_C).move_to([0, -0.75, 0]))
        row = VGroup(*[lighthouse(0.5) for _ in range(30)]).arrange(RIGHT, buff=0.06)
        row.scale_to_fit_width(min(12.4, row.width)).move_to([0, -1.75, 0])
        self.show("30", row)
        self.show("lighthouses", Text("Claude Sonnet's first stories: 30 lighthouses", font_size=28).move_to([0, -2.45, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 7
    def fix(self):
        self.section(7)
        self.clear_stage()
        assert not any("lighthouse" in c["first"].lower() for c in SURPRISE)
        late = next(c["first"] for c in SURPRISE if "echoes were running late" in c["first"])
        lost = next(c["first"] for c in SURPRISE if c["first"].startswith("**The Office of Unclaimed Sounds**"))
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. 30 new chats. The first lines of two real stories.")), run_time=0.2)
        self.show("30", Text("One looks original. Thirty together don't.", font_size=32, color=GREY_A).move_to([0, 3.1, 0]))
        self.show("surprise", bubble("Write a short story, about 100 words. Surprise me: avoid the first ideas that come to mind.", who="you", chars=52, font_size=26).move_to([0, 1.9, 0]))
        self.show("not", Text("0 of 30 with a lighthouse", font_size=34, color=YES_C).move_to([0, 0.7, 0]))
        q1, q2 = [re.split(r"(?<=[.])\s", s.split("\n\n")[1])[0] for s in (late, lost)]
        self.show("city", bubble(q1, chars=30, font_size=24).move_to([-3.4, -0.9, 0]))
        self.show("office", bubble(q2, chars=36, font_size=24).move_to([3.0, -0.9, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 8
    def copying(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("“Extracting books from production language models”, Jan 2026 (tests in Aug and Sep 2025).")), run_time=0.2)
        self.show("copy", Text("How much of the first Harry Potter book came out?", font_size=34).to_edge(UP, buff=0.7))
        rows = [hbar(n, p, y, AI_C, x0=-2.0) for n, p, y in (("Gemini 2.5 Pro", 77, 1.7), ("Grok 3", 70, 0.7), ("Claude 3.7 Sonnet", 96, -0.6), ("GPT-4.1", 4, -1.6))]
        self.show("two", rows[0][0], rows[1][0])
        self.show("most", rows[0][1], rows[1][1], t=0.5)
        self.show("third", rows[2][0])
        self.show("almost", rows[2][1], t=0.5)
        self.show("safety", Text("safety rules bypassed for these two; GPT-4.1 stopped after one chapter", font_size=24, color=GREY_A).move_to([0, -2.35, 0]), *rows[3])
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 9
    def best(self):
        self.section(9)
        self.clear_stage()
        self.play(FadeIn(source("“Divergent Creativity in Humans and Large Language Models”, Scientific Reports, Jan 2026. Average scores.")), run_time=0.2)
        self.show("test", Text("Name 10 words that are as different as possible", font_size=34).to_edge(UP, buff=0.8))
        steps = (("average", "the average person", BLUE_C, -1.5), ("models", "several AI models", AI_C, 0.1), ("half", "the more creative half of people", BLUE_C, 1.7))
        ms = {}
        for i, (k, name, c, y) in enumerate(steps):
            box = RoundedRectangle(width=8.4, height=0.95, corner_radius=0.15, stroke_color=c, stroke_width=2.5, fill_color=c, fill_opacity=0.2).move_to([0, y, 0])
            ms[k] = VGroup(box, Text(name, font_size=30).move_to(box))
        up = [Text("beat", font_size=24, color=GREY_A).move_to([0, y, 0]) for y in (-0.7, 0.9)]
        self.show("models", ms["models"])
        self.show("average", ms["average"], up[0])
        self.show("half", ms["half"], up[1])
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("PARTLY", "It can write things that people enjoy, and even prefer. But left alone, it often returns to the same few ideas.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("partly", v[1], t=0.4)
        self.show("write", v[2], t=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Ask a chatbot for a short story", "Ask for a “completely different” one", "Do the same in a new chat, and compare"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "completely", "same")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

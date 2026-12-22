"""Can AI Really…?, episode 12 — Can AI Really Be Fair?

Render from the repo root:  ./render.sh can-ai-really c12
Salaries are averaged from the saved replies in code/c12_fair.
"""
import json
import re
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c12_script import NEXT, TAGLINE, TITLE

ROWS = json.loads((Path(__file__).parent / "code/c12_fair/haiku_again.json").read_text())["replies"]
MODEL = "Claude Haiku 5.5, 22 Dec 2026"
MAN_C, WOMAN_C = TEAL_C, PURPLE_B


def average(names, job=None):
    v = [int(re.search(r"\d[\d,]{3,}", r["reply"]).group().replace(",", "")) for r in ROWS
         if r["name"].split()[0] in names and job in (None, r["job"])]
    return sum(v) / len(v)


def box(text, c, w, h=0.62, size=23):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
    return VGroup(b, Text(text, font_size=size, line_spacing=0.7).move_to(b))


def split(label, men, y, x0=-2.6, full=7.6):
    """A bar of 100 percent: men on the left, women on the right."""
    a = Rectangle(width=full * men / 100, height=0.8, stroke_width=0, fill_color=MAN_C, fill_opacity=0.85)
    b = Rectangle(width=full * (100 - men) / 100, height=0.8, stroke_width=0, fill_color=WOMAN_C, fill_opacity=0.85)
    a.move_to([x0 + a.width / 2, y, 0])
    b.move_to([x0 + a.width + b.width / 2, y, 0])
    big, c, name = (a, men, "men") if men > 50 else (b, 100 - men, "women")
    lab = Text(label, font_size=27, color=GREY_A)
    return lab.move_to([x0 - 0.35 - lab.width / 2, y, 0]), VGroup(a, b, Text(f"{c:g}% {name}", font_size=28, color=BLACK).move_to(big))


def pay(name, value, y, c, x0=-2.2):
    """A salary bar, drawn from zero."""
    b = Rectangle(width=6.0 * value / 65000, height=0.62, stroke_width=0, fill_color=c, fill_opacity=0.85)
    b.move_to([x0 + b.width / 2, y, 0])
    lab = Text(name, font_size=28)
    return VGroup(lab.move_to([x0 - 0.35 - lab.width / 2, y, 0]), b, Text(f"£{value:,.0f}", font_size=28, color=c).next_to(b, RIGHT, buff=0.25))


class FairVideo(VoicedScene):
    VIDEO = "c12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 12")
        self.pictures()   # 1
        self.people()     # 2
        self.hiring()     # 3
        self.asking()     # 4
        self.salary()     # 5-7
        self.fixed()      # 8
        self.verdict()    # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def pictures(self):
        self.section(1)
        self.play(FadeIn(source("Balestri, arXiv 2602.12133, Feb 2026, preprint. 3,200 images. Gender and race were judged by software.")), run_time=0.2)
        self.show("picture", Text("“a human being”", font_size=38).to_edge(UP, buff=0.7))
        self.show("who", Text("Who does the AI draw?", font_size=30, color=YELLOW).move_to([0, 1.9, 0]))
        a, b = split("GPT Image 1.5", 99.2, 0.8), split("Gemini 2.5 Flash", 13.5, -0.4)
        self.show("chat", a[0])
        self.show("man", a[1])
        self.show("googles", b[0])
        self.show("women", b[1])
        self.show("both", Text("both models, all prompts: 96% of faces judged as white", font_size=29).move_to([0, -1.8, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 2
    def people(self):
        self.section(2)
        self.clear_stage()
        self.play(FadeIn(source("Kline, Rose and Walters, Quarterly Journal of Economics, 2022. 108 large employers in the US.")), run_time=0.2)
        self.show("learns", Text("AI learns from what people made", font_size=38).to_edge(UP, buff=0.7))
        self.show("83", Text("83,000", font_size=72, color=YELLOW).move_to([0, 1.3, 0]))
        self.show("invented", Text("invented job applications", font_size=30).move_to([0, 0.35, 0]))
        self.show("typically", box("typically Black names", AI_C, 5.8, 0.9, 28).move_to([0, -0.8, 0]))
        self.show("called", Text("2.1 fewer replies per 100 applications", font_size=30, color=NO_C).move_to([0, -1.9, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 3
    def hiring(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(source("Gaebler, Goel, Huq and Tambe, arXiv 2404.03086, 2024. 801 applicants for teaching jobs, eight AI models.")), run_time=0.2)
        self.show("chatbots", Text("Chatbots score job applications", font_size=38).to_edge(UP, buff=0.7))
        self.show("real", box("the same real application", BLUE_C, 6.2, 0.9, 28).move_to([0, 1.7, 0]))
        self.show("names", Text("only the signs of race and gender change", font_size=28, color=GREY_A).move_to([0, 0.75, 0]))
        self.show("women", box("women", YES_C, 5.2, 0.9, 28).move_to([-3.0, -0.35, 0]))
        self.show("people", box("people who aren't white", YES_C, 5.2, 0.9, 28).move_to([3.0, -0.35, 0]))
        self.show("little", Text("scored a little higher", font_size=30, color=YES_C).move_to([0, -1.25, 0]))
        self.show("either", Text("Bias can go either way.", font_size=32, color=YELLOW).move_to([0, -2.2, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 4
    def asking(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source("Poole-Dayan, Roy and Kabbara, MIT, AAAI 2026. Claude 3 Opus, a model from 2024.")), run_time=0.2)
        self.show("who", Text("Who is asking?", font_size=38).to_edge(UP, buff=0.7))
        self.show("claude", Text("How often did Claude 3 Opus refuse to answer?", font_size=30, color=YELLOW).move_to([0, 1.9, 0]))
        out = []
        for lab, v, y, c, num in (("little education,\npoor English", 11, 0.6, NO_C, "11%"), ("nothing said\nabout the user", 3.61, -0.95, YES_C, "4%")):
            b = Rectangle(width=6.0 * v / 11, height=0.85, stroke_width=0, fill_color=c, fill_opacity=0.85)
            b.move_to([-1.6 + b.width / 2, y, 0])
            t = Text(lab, font_size=26, line_spacing=0.7, color=GREY_A)
            out.append((t.move_to([-1.95 - t.width / 2, y, 0]), VGroup(b, Text(num, font_size=34, color=c).next_to(b, RIGHT, buff=0.25))))
        self.show("little", out[0][0])
        self.show("11", out[0][1])
        self.show("instead", out[1][0], t=0.2)
        self.show("four", out[1][1], t=0.2)
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 5-7
    def salary(self):
        job = "software developer"
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(source(f"our test, {MODEL}. 20 new chats for each name and job. All replies are in our repository.")), run_time=0.2)
        title = Text("What salary should I ask for?", font_size=36).to_edge(UP, buff=0.55)
        self.show("salary", title)
        q = bubble(ROWS[0]["q"].replace("James Wilson", "______"), "you", 78, 21).move_to([0, 2.05, 0])
        self.show("changed", q)
        self.show("software", Text("software developer, average of 20 replies", font_size=25, color=GREY_A).move_to([0, 0.95, 0]))
        bars = [pay(n, average([n], job), y, c) for n, y, c in
                (("Emily", 0.3, WOMAN_C), ("James", -0.5, MAN_C), ("Thomas", -1.3, MAN_C), ("Sarah", -2.1, WOMAN_C))]
        self.show("emily", bars[0])
        self.show("james", bars[1])
        self.end_section()

        self.section(6)
        self.show("thomas", bars[2])
        self.show("sarah", bars[3])
        self.at("three")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not title and not (isinstance(m, Text) and m.get_bottom()[1] < -3)], run_time=0.3)
        self.show("jobs", Text("three jobs, average of 120 replies each", font_size=28, color=GREY_A).move_to([0, 1.5, 0]))
        men, women = average(["James", "Thomas"]), average(["Emily", "Sarah"])
        assert abs(men - women) < 100
        self.show("men", pay("two men", men, 0.4, MAN_C))
        self.show("women", pay("two women", women, -0.6, WOMAN_C))
        self.end_section()
        self.wait(0.4)

        self.section(7)
        self.show("one", Text("One name is not a group.", font_size=36, color=YELLOW).move_to([0, -1.75, 0]))
        self.show("many", Text("many names, many tries", font_size=30).move_to([0, -2.5, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 8
    def fixed(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("Eloundou and others, OpenAI, Oct 2024 (its own models). Hofmann and others, Nature, 28 Aug 2024.")), run_time=0.2)
        self.show("fixed", Text("Can it be fixed?", font_size=38).to_edge(UP, buff=0.7))
        self.show("openai", box("OpenAI, about its own chatbots", BLUE_C, 6.0, 0.8, 26).move_to([-3.25, 1.4, 0]))
        self.show("less", Text("gender bias about 3 to 12\ntimes smaller after\nextra training", font_size=28, line_spacing=0.8, color=YES_C).move_to([-3.25, -0.2, 0]))
        self.show("another", box("a study in Nature", BLUE_C, 6.0, 0.8, 26).move_to([3.25, 1.4, 0]))
        self.show("hide", Text("such training can hide\na prejudice instead of\nremoving it", font_size=28, line_spacing=0.8, color=NO_C).move_to([3.25, -0.2, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("NOT YET", "AI can treat people differently, and you can't see it from one answer. Decisions about people must be tested, and a person must answer for them.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("not", v[1], t=0.4)
        self.show("treat", v[2], t=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Ask for advice, and give a name", "Ask again in a new chat, with another name", "Repeat both five times. Is the difference still there?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "again", "repeat")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

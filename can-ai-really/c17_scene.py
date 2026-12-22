"""Can AI Really…?, episode 17 — How to Judge Any AI Claim (series finale).

Render from the repo root:  ./render.sh can-ai-really c17
The patient counts and the result of our simulation come from code/c17_judge.
"""
import json
import re
import sys
from pathlib import Path

from manim import *

from can_common import AI_C, ASK_C, NO_C, VERDICTS, YES_C, source, study_footer, try_card, verdict_card
from common import finish
from intro import play_token_intro
from voiced_scene import VoicedScene
from c17_script import TAGLINE, TITLE

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE / "code/c17_judge"))
from luck import AI, DOCTORS, GAP, PATIENTS  # noqa: E402

LUCK = json.loads((HERE / "code/c17_judge/luck.json").read_text())["equally hard"]
ROWS = re.findall(r"^\| (\d+) \| (.+?) \| (.+?) \|$", (HERE / "README.md").read_text(), re.M)[:16]
QUESTIONS = ("Who measured it?", "What exactly?", "Compared with whom?", "Like real life?", "Could it be luck?", "What does it not prove?")
STUDY = "Brodeur, Buckley and others, Science, 30 April 2026, and arXiv 2412.10849."


def box(text, c, w, h=0.62, size=23):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
    return VGroup(b, Text(text, font_size=size, line_spacing=0.7).move_to(b))


class JudgeVideo(VoicedScene):
    VIDEO = "c17"

    def construct(self):
        play_token_intro(self, TITLE, 17, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 17")
        self.headline()    # 1
        self.who()         # 2
        self.what()        # 3
        self.compared()    # 4
        self.real_life()   # 5
        self.luck()        # 6
        self.simulation()  # 7
        self.not_proved()  # 8
        self.verdict()     # 9
        self.series()      # 10
        self.changes()     # 11
        self.try_it()      # 12

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    def title(self, cue, text):
        self.show(cue, Text(text, font_size=38).to_edge(UP, buff=0.7))

    def begin(self, n, src=None):
        self.section(n)
        self.clear_stage()
        if src:
            self.play(FadeIn(source(src)), run_time=0.2)

    def question(self, n, cue):
        t = VGroup(Text(str(n), font_size=44, color=YELLOW), Text(QUESTIONS[n - 1], font_size=38)).arrange(RIGHT, buff=0.4)
        self.show(cue, t.to_edge(UP, buff=0.7))

    def six(self, size=30):
        rows = VGroup(*[VGroup(Text(str(i), font_size=size, color=YELLOW), Text(q, font_size=size)).arrange(RIGHT, buff=0.3)
                        for i, q in enumerate(QUESTIONS, 1)])
        for col, x in ((rows[:3], -5.4), (rows[3:], 0.9)):
            for i, r in enumerate(col):
                r.move_to([x, -i * 0.85, 0], aligned_edge=LEFT)
        return rows

    # ------------------------------------------------------------------ 1
    def headline(self):
        self.section(1)
        self.play(FadeIn(source("headline by NPR, 30 April 2026.")), run_time=0.15)
        h = box("“In real-world test, an AI model did better\nthan doctors at diagnosing patients”", WHITE, 11.4, 1.7, 34).move_to([0, 2.1, 0])
        self.show("headline", h)
        self.show("true", Text("Is that true?", font_size=36, color=YELLOW).move_to([0, 0.6, 0]))
        rows = self.six().shift(0.6 * DOWN)
        self.show("six", rows, t=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def who(self):
        self.begin(2, STUDY + " AI model: o1 by OpenAI.")
        self.question(1, "who")
        self.show("researchers", box("doctors and researchers", YES_C, 7.4, 1.0, 32).move_to([0, 1.2, 0]))
        self.show("company", box("not the company that sells the AI", YES_C, 7.4, 1.0, 30).move_to([0, 0.0, 0]))
        self.show("microsoft", box("one author: Microsoft, an investor in that company", YELLOW, 11.4, 1.0, 28).move_to([0, -1.2, 0]))
        self.show("good", Text("Good to know. Not a proof of anything.", font_size=28, color=GREY_A).move_to([0, -2.3, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 3
    def what(self):
        self.begin(3, STUDY)
        self.question(2, "exactly")
        people = VGroup(*[Dot(radius=0.1, color=ASK_C) for _ in range(PATIENTS)]).arrange_in_grid(4, 19, buff=0.17).move_to([0, 1.3, 0])
        self.show("76", people, Text(f"{PATIENTS} emergency patients", font_size=28, color=ASK_C).next_to(people, DOWN, buff=0.3))
        self.show("listed", box("task: read the records,\nlist possible illnesses", YES_C, 5.9, 1.4, 28).move_to([-3.3, -1.5, 0]))
        self.show("nobody", box("not: examine or treat\nthe patient", NO_C, 5.9, 1.4, 28).move_to([3.3, -1.5, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 4
    def compared(self):
        self.begin(4, "NPR, 30 April 2026, correction of 1 May 2026.")
        self.question(3, "compared")
        self.show("two", box("two doctors", ASK_C, 5.0, 1.0, 32).move_to([-3.2, 1.2, 0]))
        self.show("werent", box("not emergency doctors", NO_C, 5.8, 1.0, 30).move_to([3.2, 1.2, 0]))
        quote = Text("“… In fact, the study compared AI\nto internal medicine doctors.”", font_size=32, line_spacing=0.8).move_to([0, -0.9, 0])
        self.show("headline", quote)
        self.show("corrected", Text("from the correction, word for word", font_size=24, color=GREY_A).next_to(quote, DOWN, buff=0.4))
        self.end_section()
        self.wait(1.2)

    # ------------------------------------------------------------------ 5
    def real_life(self):
        self.begin(5, STUDY)
        self.question(4, "real")
        self.show("patients", box("real patients", YES_C, 5.0, 1.0, 32).move_to([0, 1.5, 0]))
        self.show("text", box("in the test:\nonly text", AI_C, 5.0, 1.5, 32).move_to([-3.2, -0.5, 0]))
        self.show("look", box("at work: text,\nlooking, asking", ASK_C, 5.0, 1.5, 32).move_to([3.2, -0.5, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 6
    def luck(self):
        self.begin(6, "Science, 30 April 2026. o1: 67.1%, doctors: 55.3% and 50.0% of 76 patients in the first round.")
        self.question(5, "luck")
        for y, cue, name, n, c in ((1.3, "ai", "AI", AI, AI_C), (0.0, "better", "better doctor", DOCTORS[0], ASK_C)):
            track = Rectangle(width=7.0, height=0.6, stroke_width=1.5, stroke_color=GREY_D).move_to([0.9, y, 0])
            fill = Rectangle(width=7.0 * n / PATIENTS, height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to(track).align_to(track, LEFT)
            self.show(cue, Text(name, font_size=30).next_to(track, LEFT, buff=0.35), track)
            self.show(str(n), fill, Text(f"{n} of {PATIENTS}", font_size=30, color=c).next_to(track, RIGHT, buff=0.3))
        self.show("lead", Text(f"a lead of {GAP} patients", font_size=36, color=YELLOW).move_to([0, -1.6, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 7
    def simulation(self):
        self.begin(7, "our simulation, 100,000 tries: 16% if all patients are equally hard, 5 to 8% if some are harder than others.")
        self.show("simulated", Text("Two equally good doctors", font_size=38).to_edge(UP, buff=0.7))
        tries = VGroup(*[Square(1.0, stroke_width=2, stroke_color=GREY_B, fill_color=YELLOW, fill_opacity=0) for _ in range(6)])
        tries.arrange(RIGHT, buff=0.35).move_to([0, 1.4, 0])
        assert round(1 / LUCK) == 6
        self.show("six", tries)
        self.at("led")
        self.play(tries[2].animate.set_fill(YELLOW, 0.9), run_time=0.3)
        self.show("luck", Text(f"a lead of {GAP} or more, by pure luck: up to 1 in 6", font_size=30, color=YELLOW).move_to([0, 0.2, 0]))
        self.show("both", box("ahead of both doctors", YES_C, 5.8, 0.95, 28).move_to([-3.2, -1.1, 0]))
        self.show("tests", box("did well in other tests", YES_C, 5.8, 0.95, 28).move_to([3.2, -1.1, 0]))
        self.show("probably", Text("Probably not just luck. But the exact lead is uncertain.", font_size=30).move_to([0, -2.4, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 8
    def not_proved(self):
        self.begin(8, "NPR, 30 April 2026, interview with Raj Manrai, one of the authors. Study: Science, 30 April 2026.")
        self.question(6, "what")
        self.show("replace", box("“AI can replace doctors”", NO_C, 7.4, 1.1, 34).move_to([0, 1.1, 0]))
        self.show("themselves", Text("The researchers don't believe that either.", font_size=30, color=GREY_A).move_to([0, 0.0, 0]))
        self.show("test", box("next test: do patients get better care?", ASK_C, 9.4, 1.1, 32).move_to([0, -1.3, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 9
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("PARTLY", "The AI did better in this test. That doesn't make it a better doctor.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("partly", v[1], t=0.4)
        self.show("better", v[2], t=0.4)
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 10
    def series(self):
        self.begin(10)
        colors = dict(VERDICTS)
        cards = VGroup()
        for _, q, v in ROWS:
            c = colors[v.upper()]
            b = RoundedRectangle(width=3.1, height=1.15, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
            t = Text(q.replace("Can AI Really ", ""), font_size=20)
            if t.width > 2.85:
                t.scale_to_fit_width(2.85)
            w = Text(v, font_size=21, color=c)
            cards.add(VGroup(b, t.move_to(b).shift(0.24 * UP), w.move_to(b).shift(0.24 * DOWN)))
        cards.arrange_in_grid(4, 4, buff=0.2).move_to([0, -0.4, 0])
        counts = [sum(v.upper() == k for _, _, v in ROWS) for k in ("YES", "NO", "PARTLY")]
        assert len(ROWS) == 16 and counts == [4, 0, 8]
        self.show("series", Text("Can AI really …", font_size=38).to_edge(UP, buff=0.5))
        self.at("16")
        self.play(FadeIn(VGroup(*[VGroup(c[0], c[1]) for c in cards])), run_time=0.5)
        def reveal(cue, keep):
            self.at(cue)
            self.play(*[FadeIn(c[2]) for c, (_, _, v) in zip(cards, ROWS) if v.upper() in keep], run_time=0.4)
        reveal("four", ("YES",))
        reveal("half", ("PARTLY",))
        self.play(*[FadeIn(c[2]) for c, (_, _, v) in zip(cards, ROWS) if v.upper() not in ("YES", "PARTLY")], run_time=0.4)
        self.end_section()
        self.wait(1.6)

    # ------------------------------------------------------------------ 11
    def changes(self):
        self.begin(11)
        self.show("changes", Text("Answers get old. Questions don't.", font_size=38, color=YELLOW).move_to([0, 2.2, 0]))
        self.show("six", self.six().shift(0.6 * UP), t=0.5)
        self.end_section()
        self.wait(1.2)

    # ------------------------------------------------------------------ 12
    def try_it(self):
        self.section(12)
        self.clear_stage()
        t = try_card(["Find a headline about AI from this week.", "Ask the six questions.", "No answers in the article? Look for the study.",
                      "No study? Be careful."])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("find", "ask", "look", "careful")):
            self.show(cue, row)
        self.end_section()
        self.wait(1.2)
        self.clear_stage()
        self.play(FadeIn(Text("Thank you for watching the series!", font_size=40)), run_time=0.4)
        finish(self, hold=2.0)

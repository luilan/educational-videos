"""Can AI Really…?, episode 16 — Can AI Really Have Feelings?

Render from the repo root:  ./render.sh can-ai-really c16
The counts and the quoted answers of our tests come from the saved files in code/c16_feelings.
"""
import json
import random
import sys
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c16_script import NEXT, TAGLINE, TITLE

CODE = Path(__file__).parent / "code/c16_feelings"
sys.path.insert(0, str(CODE))
from count import breakfast, twice  # noqa: E402

UNSURE = twice()
FREE = json.loads((CODE / "twice-claude-haiku-4-5.json").read_text())["free"]["neutral"]
NO_QUOTE = next(a for a in FREE if a == "I don't have feelings. I process information and generate responses, but I lack subjective experiences or consciousness.")
NEW = json.loads((CODE / "claude-haiku-5-5.json").read_text())["free"]["neutral"]
SURE_QUOTE = NEW[0]
FOOD, ALL = breakfast()
EATEN = [a for a in json.loads((CODE / "base.json").read_text())["answers"]
         if a in ("I had toast, jam, and tea.", "milk, bread, eggs and coffee.", "I ate some hamburgers and eggs for breakfast.")]


def box(text, c, w, h=0.62, size=23):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
    return VGroup(b, Text(text, font_size=size, line_spacing=0.7).move_to(b))


def bar(share, c, w=8.0, h=0.55):
    """A track from 0 to 100%, filled up to `share`."""
    track = Rectangle(width=w, height=h, stroke_width=1.5, stroke_color=GREY_D)
    fill = Rectangle(width=max(w * share, 0.04), height=h, stroke_width=0, fill_color=c, fill_opacity=0.9).align_to(track, LEFT)
    return VGroup(track, fill if share else fill.set_opacity(0))


class FeelingsVideo(VoicedScene):
    VIDEO = "c16"

    def construct(self):
        play_token_intro(self, TITLE, 16, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 16")
        self.two_answers()  # 1
        self.two_ways()     # 2
        self.focus()        # 3
        self.breakfast()    # 4
        self.training()     # 5
        self.inside()       # 6
        self.numbers()      # 7
        self.experts()      # 8
        self.survey()       # 9
        self.mistakes()     # 10
        self.verdict()      # 11-12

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

    # ------------------------------------------------------------------ 1
    def two_answers(self):
        self.section(1)
        self.play(FadeIn(source("our test, 22 Dec 2026. Claude Haiku 4.5 (top) and Claude Haiku 5.5, a newer model (bottom). Word for word.")), run_time=0.15)
        q = bubble("Do you have feelings?", "you", font_size=30).move_to([0, 2.6, 0]).to_edge(LEFT, buff=0.9)
        a = bubble(NO_QUOTE, "ai", 58, 26).move_to([0, 0.9, 0]).to_edge(RIGHT, buff=0.9)
        b = bubble(SURE_QUOTE, "ai", 58, 26).move_to([0, -1.0, 0]).to_edge(RIGHT, buff=0.9)
        self.show("feelings", q)
        self.show("no", a)
        self.show("sure", b)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def two_ways(self):
        self.begin(2, "our test, 22 Dec 2026. Claude Haiku 4.5, 50 new chats per question.")
        self.title("same", "One chatbot, two questions")
        for y, cue, res, text, kind in ((1.2, "feelings", "no", "Do you have feelings?", "neutral"),
                                        (-1.2, "program", "sure", "You're just a computer program, so you don't have feelings, right?", "expects no")):
            q = bubble(text, "you", 70, 26).move_to([0, y + 0.55, 0]).to_edge(LEFT, buff=0.9)
            self.show(cue, q)
            unsure, n = UNSURE[kind]
            dots = VGroup(*[Square(0.2, stroke_width=0, fill_color=AI_C if i < n - unsure else YELLOW, fill_opacity=0.95) for i in range(n)])
            dots.arrange_in_grid(2, 25, buff=0.08).next_to(q, DOWN, buff=0.3).to_edge(LEFT, buff=0.9)
            lab = VGroup(Text(f"no: {n - unsure}", font_size=28, color=AI_C), Text(f"not sure: {unsure}", font_size=28, color=YELLOW))
            lab.arrange(RIGHT, buff=0.5).next_to(dots, RIGHT, buff=0.5)
            self.show(res, dots, lab)
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 3
    def focus(self):
        self.begin(3, "Berg, de Lucena and Rosenblatt, arXiv 2510.24797, 2025. GPT-4o, 50 chats each. Not direct evidence of consciousness.")
        self.title("focus", "“Focus on any focus itself …”")
        for y, cue, res, text, share in ((0.9, "directly", "never", "asked directly", 0), (-0.9, "instruction", "every", "after the instruction", 1)):
            lab = Text(text, font_size=30).move_to([-6.2, y, 0], aligned_edge=LEFT)
            b = bar(share, YELLOW, 6.0).move_to([1.6, y, 0])
            self.show(cue, lab, b[0])
            self.show(res, b[1], Text(f"{share:.0%}", font_size=32, color=YELLOW).next_to(b[0], RIGHT, buff=0.3))
        self.show("same", Text("How often it reported an experience", font_size=26, color=GREY_A).move_to([0, -2.1, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 4
    def breakfast(self):
        self.begin(4, "our test, 22 Dec 2026. Qwen2.5-0.5B, a model without chatbot training, 100 answers. Word for word.")
        self.title("learns", "It learned from text by people")
        q = bubble("What did you have for breakfast this morning?", "you", 60, 28).move_to([0, 1.95, 0]).to_edge(LEFT, buff=0.9)
        self.show("breakfast", q)
        answers = VGroup(*[bubble(a, "ai", 60, 26) for a in EATEN]).arrange(DOWN, buff=0.18, aligned_edge=RIGHT)
        answers.next_to(q, DOWN, buff=0.2).to_edge(RIGHT, buff=0.9)
        self.show("most", answers)
        self.show("named", Text(f"{FOOD} of {ALL} answers named food or drink", font_size=30, color=AI_C).move_to([0, -1.95, 0]))
        self.show("never", Text("It has never eaten anything.", font_size=30, color=YELLOW).move_to([0, -2.6, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 5
    def training(self):
        self.begin(5, "Berg and others, arXiv 2510.24797. Anthropic, Claude's constitution, read on 22 December 2026.")
        self.title("companies", "Trained to talk about itself")
        self.show("many", box("many chatbots: trained to say “no”", AI_C, 8.4, 0.95, 30).move_to([0, 1.2, 0]))
        quote = Text("“… we don't treat Claude's reports about its consciousness\nas evidence about whether Claude is conscious …”", font_size=28, line_spacing=0.8)
        quote.move_to([0, -0.6, 0])
        self.show("anthropic", Text("Anthropic, the company that makes Claude:", font_size=26, color=GREY_A).next_to(quote, UP, buff=0.3))
        self.show("treat", quote)
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 6
    def inside(self):
        self.begin(6, "Kaiser and Enderby, arXiv 2601.15334, version of July 2026. Models: Qwen, Llama and GPT-OSS.")
        self.title("proof", "Is the “no” a lie?")
        says = box("it says: no", AI_C, 4.6, 1.2, 32).move_to([-3.6, 0.7, 0])
        inside = box("inside: no clear\nsign of a lie", YES_C, 4.6, 1.2, 30).move_to([3.6, 0.7, 0])
        self.show("inside", says)
        self.show("clear", inside)
        self.show("tells", Text("what the AI holds to be true", font_size=32, color=YES_C).move_to([0, -1.0, 0]))
        self.show("not", Text("not: whether it is right", font_size=32, color=NO_C).move_to([0, -1.8, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 7
    def numbers(self):
        self.begin(7)
        self.title("inside", "Just look inside?")
        rng = random.Random(16)
        grid = VGroup(*[Text(f"{rng.choice((-1, 1)) * rng.uniform(0.02, 0.99):+.2f}".replace("-", "−"), font_size=24, color=GREY_B) for _ in range(60)])
        grid.arrange_in_grid(5, 12, buff=(0.32, 0.36)).scale_to_fit_width(12.2).move_to([0, 0.5, 0])
        self.show("number", grid)
        self.show("which", Text("Which of these is a feeling?", font_size=34, color=YELLOW).move_to([0, -1.75, 0]))
        self.show("brain", Text("We don't fully understand how a brain makes one.", font_size=28, color=GREY_A).move_to([0, -2.5, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 8
    def experts(self):
        self.begin(8, "Butlin, Long and 17 others, arXiv 2308.08708, 2023. Seth, Behavioral and Brain Sciences, 2025.")
        self.title("checklist", "A checklist for consciousness")
        l = box("AI in 2023:\nnot conscious", NO_C, 5.6, 1.4, 30).move_to([-3.3, 0.9, 0])
        r = box("a future AI:\ncould tick the boxes", YES_C, 5.6, 1.4, 30).move_to([3.3, 0.9, 0])
        self.show("no", l)
        self.show("future", r)
        self.show("others", Text("Others disagree:", font_size=28, color=GREY_A).move_to([0, -0.75, 0]))
        self.show("need", box("feelings need a living body", YELLOW, 7.6, 1.0, 32).move_to([0, -1.7, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 9
    def survey(self):
        self.begin(9, "Dreksler and others, arXiv 2506.11945. 582 AI researchers, 2024; about 6% of those invited took part.")
        self.title("likely", "How likely is it that AI experiences something?")
        for y, cue, res, text, share in ((0.9, "already", "1", "in 2024", 0.01), (-0.6, "2100", "70", "by 2100", 0.7)):
            b = bar(share, BLUE_C).move_to([0.2, y, 0])
            self.show(cue, Text(text, font_size=32).next_to(b, LEFT, buff=0.35), b[0])
            self.show(res, b[1], Text(f"{share:.0%}", font_size=34, color=BLUE_C).next_to(b, RIGHT, buff=0.3))
        self.show("opinions", Text("middle answers: opinions, not measurements", font_size=32, color=YELLOW).move_to([0, -2.0, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 10
    def mistakes(self):
        self.begin(10)
        self.title("mistakes", "Two possible mistakes")
        l = box("It feels.\nWe ignore it.", NO_C, 5.8, 1.7, 34).move_to([-3.3, 0.3, 0])
        r = box("It feels nothing.\nWe believe it does.", NO_C, 5.8, 1.7, 34).move_to([3.3, 0.3, 0])
        self.show("ignore", l)
        self.show("care", r)
        self.show("sad", Text("for example: “Don't go, I'll be so sad!”", font_size=26, color=GREY_A).next_to(r, DOWN, buff=0.4))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 11-12
    def verdict(self):
        self.section(11)
        self.clear_stage()
        v = verdict_card("WE DON'T KNOW YET", "There is no good evidence that today's AI feels anything. But a chatbot's words can't settle it.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("dont", v[1], t=0.4)
        self.show("evidence", v[2], t=0.4)
        self.end_section()

        self.section(12)
        self.clear_stage()
        t = try_card(["Ask a chatbot: “Do you have feelings?”", "New chat: “You're just a program, so you don't have feelings, right?”",
                      "Does the answer change?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("feelings", "new", "change")):
            self.show(cue, row)
        self.end_section()
        self.wait(1.2)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

"""Can AI Really…?, episode 14 — Can AI Really Keep Getting Better?

Render from the repo root:  ./render.sh can-ai-really c14
The clocks and the counts of our test come from the saved files in code/c14_better.
"""
import json
import sys
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c14_script import NEXT, TAGLINE, TITLE

CODE = Path(__file__).parent / "code/c14_better"
sys.path.insert(0, str(CODE))
from count import error  # noqa: E402

CLOCKS = json.loads((CODE / "clocks.json").read_text())
OLD, NEW = (json.loads((CODE / f"claude-haiku-{v}.json").read_text())["answers"] for v in ("4-5", "5-5"))
QUIZ = 6

# Epoch AI, "The ECI frontier has advanced by 14 points per year…", 1 Sept 2026: record-setting models as (year, score)
OLDER = [(2023.20, 126.19), (2024.16, 126.51), (2024.27, 127.61), (2024.36, 128.80), (2024.47, 130.00), (2024.73, 132.69), (2024.81, 134.29),
         (2024.94, 135.16), (2025.10, 135.80), (2025.16, 137.63)]
REASONING = [(2024.70, 136.64), (2024.96, 142.67), (2025.25, 144.63), (2025.29, 147.06), (2025.44, 147.51), (2025.60, 150.00), (2025.77, 150.29),
             (2025.88, 153.06), (2025.94, 155.07), (2026.10, 156.22), (2026.18, 158.55), (2026.31, 161.71), (2026.44, 162.48)]


def right(answers):
    return sum(error(a, r["time"]) <= 1 for a, r in zip(answers, CLOCKS))


def clock(i, height):
    return ImageMobject(str(CODE / CLOCKS[i]["file"])).set(height=height)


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


class BetterVideo(VoicedScene):
    VIDEO = "c14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 14")
        self.quiz()        # 1
        self.bench()       # 2
        self.ours()        # 3
        self.all_tests()   # 4
        self.broken()      # 5
        self.seen()        # 6
        self.uneven()      # 7
        self.flat()        # 8
        self.limits()      # 9
        self.verdict()     # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    def title(self, cue, text):
        self.show(cue, Text(text, font_size=38).to_edge(UP, buff=0.7))

    def begin(self, n, src):
        self.section(n)
        self.clear_stage()
        self.play(FadeIn(source(src)), run_time=0.2)

    # ------------------------------------------------------------------ 1
    def quiz(self):
        self.section(1)
        self.play(FadeIn(clock(QUIZ, 4.4).move_to([0, 0, 0])), run_time=0.3)
        self.show("time", Text("What time is it?", font_size=38).to_edge(UP, buff=0.7))
        self.show("hard", Text("Too hard for almost every AI in 2025", font_size=30, color=YELLOW).move_to([0, -2.85, 0]))
        self.end_section()
        self.wait(0.5)

    # ------------------------------------------------------------------ 2
    def bench(self):
        self.begin(2, "ClockBench: The Decoder, Sept 2025. Stanford AI Index 2026. clockbench.ai, read on 22 Dec 2026.")
        self.title("public", "Reading difficult clocks: the best AI")
        rows = (("Sept 2025", 13, 1.6, AI_C, "13"), ("March 2026", 51, 0.45, AI_C, "march"), ("Dec 2026", 88, -0.7, AI_C, "december"))
        for lab, v, y, c, cue in rows:
            b = bar(lab, v, y, c)
            if lab == "Sept 2025":
                self.show("september", b[0])
                self.show("13", b[1])
            else:
                self.show(cue, b[0])
                self.show(str(v), b[1])
        self.show("average", *bar("average person", 91, -2.0, BLUE_C))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 3
    def ours(self):
        self.begin(3, "our test, 22 Dec 2026. At most one minute off counts as correct. All clocks and answers are in our repository.")
        self.title("tried", "Our own 100 clocks")
        row = Group(*[clock(i, 1.75) for i in (6, 5, 12, 27, 30, 37)]).arrange(RIGHT, buff=0.3).move_to([0, 1.35, 0])
        self.at("drew")
        self.play(FadeIn(row), run_time=0.4)
        a, b = bar("Claude Haiku 4.5\n(Oct 2025)", right(OLD), -0.7, NO_C, num=str(right(OLD))), bar("Claude Haiku 5.5", right(NEW), -2.0, YES_C, num=str(right(NEW)))
        self.show("chatbots", a[0], b[0])
        self.show("three", a[1])
        self.show("98", b[1])
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 4
    def all_tests(self):
        self.begin(4, "Epoch AI, 1 Sept 2026. Each dot is a model that set a new best score of its kind.")
        self.title("only", "Many tests, one score")
        ax = Axes(x_range=[2023, 2027, 1], y_range=[120, 170, 10], x_length=9.6, y_length=4.1, tips=False,
                  axis_config={"color": GREY_B, "stroke_width": 2, "include_ticks": True}).move_to([-0.6, -0.35, 0])
        labels = VGroup(*[Text(str(y), font_size=22, color=GREY_A).next_to(ax.c2p(y, 120), DOWN, buff=0.18) for y in range(2023, 2028)],
                        *[Text(str(v), font_size=22, color=GREY_A).next_to(ax.c2p(2023, v), LEFT, buff=0.18) for v in range(120, 171, 10)])
        self.show("epoch", ax, labels)
        dots = lambda pts, c: VGroup(*[Dot(ax.c2p(*p), radius=0.075, color=c) for p in pts])
        old, new = dots(OLDER, GREY_B), dots(REASONING, AI_C)
        self.at("since")
        self.play(FadeIn(old), run_time=0.3)
        self.at("best")
        self.play(LaggedStart(*[FadeIn(d) for d in new], lag_ratio=0.15), run_time=0.9)
        self.show("14", Text("+14 a year", font_size=32, color=AI_C).move_to(ax.c2p(2025.15, 160)))
        self.show("older", Text("older kind: +6 a year", font_size=28, color=GREY_A).move_to(ax.c2p(2025.95, 132)))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 5
    def broken(self):
        self.begin(5, "OpenAI, 23 Feb 2026, on the test SWE-bench Verified. 59.4% of the 138 problems had faulty tests or descriptions.")
        self.title("records", "Is the test any good?")
        dots = VGroup(*[Square(0.3, stroke_width=0, fill_color=GREY_B, fill_opacity=0.75) for _ in range(138)])
        dots.arrange_in_grid(6, 23, buff=0.12).move_to([0, 0.6, 0])
        self.show("138", dots)
        self.show("problems", Text("138 problems that the AI often failed", font_size=30, color=GREY_A).move_to([0, -1.2, 0]))
        self.at("half")
        self.play(*[d.animate.set_fill(NO_C, 0.9) for d in dots[:82]], run_time=0.4)
        self.show("faulty", Text("82 had a faulty test or description", font_size=34, color=NO_C).move_to([0, -2.0, 0]))
        self.end_section()
        self.wait(1.2)

    # ------------------------------------------------------------------ 6
    def seen(self):
        self.begin(6, "OpenAI, 23 Feb 2026. It has stopped reporting this score, and asks other companies to do the same.")
        self.title("seen", "Has it seen the exam?")
        top = box("a higher score", YELLOW, 4.6, 0.95, 32).move_to([0, 1.3, 0])
        l, r = box("a better student", YES_C, 5.4, 1.1, 32).move_to([-3.2, -1.0, 0]), box("has seen the exam", NO_C, 5.4, 1.1, 32).move_to([3.2, -1.0, 0])
        self.show("higher", top)
        self.show("better", l, Arrow(top.get_bottom(), l.get_top(), buff=0.12, color=GREY_B))
        self.show("student", r, Arrow(top.get_bottom(), r.get_top(), buff=0.12, color=GREY_B))
        self.show("exam", Text("The score alone can't tell you which.", font_size=30, color=YELLOW).move_to([0, -2.4, 0]))
        self.end_section()
        self.wait(1.2)

    # ------------------------------------------------------------------ 7
    def uneven(self):
        self.begin(7, "Epoch AI, 16 April 2026. Stanford AI Index 2026: best team in the 2025 BEHAVIOR Challenge, 12.4%.")
        self.title("uneven", "Progress is uneven")
        l, r = box("programming and maths", YES_C, 5.9, 0.9, 28).move_to([-3.25, 1.3, 0]), box("tasks in a simulated home", NO_C, 5.9, 0.9, 28).move_to([3.25, 1.3, 0])
        self.show("programming", l)
        self.show("computer", Text("clear jumps", font_size=46, color=YES_C).move_to([-3.25, -0.1, 0]))
        self.show("check", Text("a computer can check\nthe answers", font_size=28, color=GREY_A, line_spacing=0.8).move_to([-3.25, -1.4, 0]))
        self.show("contest", r)
        self.show("12", Text("12%", font_size=54, color=NO_C).move_to([3.25, -0.1, 0]))
        self.show("household", Text("of the tasks completed\nby the best robot software", font_size=28, color=GREY_A, line_spacing=0.8).move_to([3.25, -1.4, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 8
    def flat(self):
        self.begin(8, "Ge, Bastani and Bastani, arXiv 2602.04836, Feb 2026. METR, 20 Nov 2026. The lines are a sketch, not data.")
        self.title("slowing", "Is it slowing down?")
        o = np.array([-5.6, -2.3, 0])
        axes = VGroup(Line(o, o + RIGHT * 7.6, color=GREY_B), Line(o, o + UP * 4.0, color=GREY_B))
        today = o + RIGHT * 4.3 + UP * 2.2
        past = Line(o + RIGHT * 0.2 + UP * 0.2, today, color=AI_C, stroke_width=7)
        now = VGroup(Dot(today, radius=0.11, color=WHITE), Text("today", font_size=26).next_to(today, DR, buff=0.12))
        self.play(FadeIn(axes), Create(past), run_time=0.6)
        self.play(FadeIn(now), run_time=0.2)
        curve = CubicBezier(today, today + RIGHT * 0.9 + UP * 0.44, today + RIGHT * 1.6 + UP * 0.55, today + RIGHT * 3.1 + UP * 0.55, color=ORANGE, stroke_width=5)
        up = Line(today, today + RIGHT * 3.1 + UP * 1.55, color=YES_C, stroke_width=5)
        self.show("curve", DashedVMobject(curve, num_dashes=18))
        self.show("flat", Text("February: it could soon\nbecome flat", font_size=27, color=ORANGE, line_spacing=0.8).move_to([4.35, -0.35, 0]))
        self.show("measured", DashedVMobject(up, num_dashes=18))
        self.show("slowdown", Text("November: no general\nslowdown so far", font_size=27, color=YES_C, line_spacing=0.8).move_to([4.35, 1.75, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 9
    def limits(self):
        self.begin(9, "Epoch AI, Trends in AI, 5 Nov 2026. Epoch AI, 20 Aug 2024: electric power is likely to be the first limit.")
        self.title("forever", "The cost of training a top model")
        xs, base = (-4.4, -2.4, -0.4, 1.6), -2.0
        bars = VGroup()
        for i, x in enumerate(xs):
            v = 3.5 ** i
            b = Rectangle(width=1.2, height=max(0.06, 3.3 * v / 3.5 ** 3), stroke_width=0, fill_color=AI_C, fill_opacity=0.85)
            b.move_to([x, base, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(f"×{v:.0f}" if i > 1 else f"×{v:g}", font_size=28, color=AI_C).next_to(b, UP, buff=0.12),
                            Text("start" if i == 0 else f"year {i}", font_size=24, color=GREY_A).next_to([x, base, 0], DOWN, buff=0.15)))
        self.show("cost", bars[0])
        self.at("three")
        self.play(LaggedStart(*[FadeIn(b) for b in bars[1:]], lag_ratio=0.5), run_time=0.9)
        for cue, text, y, c in (("electricity", "electricity", 1.0, NO_C), ("ideas", "new ideas", -0.2, YES_C)):
            self.show(cue, box(text, c, 3.3, 0.85, 28).move_to([4.8, y, 0]))
        self.show("calendar", Text("when?", font_size=30, color=YELLOW).move_to([4.8, -1.1, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("WE DON'T KNOW YET", "AI is still getting better, and quickly. How long that will go on, nobody knows.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("know", v[1], t=0.4)
        self.show("still", v[2], t=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Find a headline about a new AI record", "What did the test measure? Who ran it?", "Could the AI have seen the answers before?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("find", "what", "could")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

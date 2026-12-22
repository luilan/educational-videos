"""Can AI Really…?, episode 10 — Can AI Really Take My Job?

Render from the repo root:  ./render.sh can-ai-really c10
Our count is read from code/c10_jobs.
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c10_script import NEXT, TAGLINE, TITLE

J = json.loads((Path(__file__).parent / "code/c10_jobs/jobs.json").read_text())


def box(text, c, w, h=0.62, size=23):
    b = RoundedRectangle(width=w, height=h, corner_radius=0.1, stroke_color=c, stroke_width=2, fill_color=c, fill_opacity=0.14)
    return VGroup(b, Text(text, font_size=size).move_to(b))


def change(label, pct, y, c, x0=1.9, unit=0.26):
    """A bar from a zero line: left if the number fell, right if it grew."""
    w = abs(pct) * unit
    bar = Rectangle(width=w, height=0.75, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x0 + (w / 2 if pct > 0 else -w / 2), y, 0])
    num = Text(f"{'+' if pct > 0 else '−'}{abs(pct)}%", font_size=34, color=c).next_to(bar, RIGHT if pct > 0 else LEFT, buff=0.2)
    return Text(label, font_size=26, color=GREY_A).move_to([-5.0, y, 0]), VGroup(bar, num)


class JobsVideo(VoicedScene):
    VIDEO = "c10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 10")
        self.prediction()   # 1-2
        self.tasks()        # 3
        self.count()        # 4-5
        self.young()        # 6-7
        self.denmark()      # 8
        self.experiment()   # 9
        self.verdict()      # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1-2
    def prediction(self):
        self.section(1)
        src = source("Fortune, 4 May 2026. The scientist: Geoffrey Hinton. He later said that he meant only the reading of images.")
        self.show("2016", Text("2016", font_size=34, color=GREY_A).move_to([0, 3.1, 0]), src)
        self.show("stop", Text("“Stop training radiologists”", font_size=42, color=YELLOW).move_to([0, 2.2, 0]))
        self.show("doctors", Text("the doctors who read X-rays", font_size=28, color=GREY_A).move_to([0, 1.45, 0]))
        self.show("five", Text("in five years, AI would do it better", font_size=30, color=AI_C).move_to([0, 0.75, 0]))
        self.end_section()

        self.section(2)
        self.at("by")
        self.play(FadeOut(src), run_time=0.2)
        self.play(FadeIn(source("Neiman Health Policy Institute, June 2024. Radiologists enrolled to treat Medicare patients in the US.")), run_time=0.2)
        y0, k = -2.35, 2.2 / 36024
        g = VGroup()
        for x, yr, n in ((-1.9, "2014", 30723), (1.9, "2023", 36024)):
            b = Rectangle(width=1.9, height=n * k, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.8).move_to([x, y0 + n * k / 2, 0])
            g.add(VGroup(b, Text(f"{n:,}", font_size=28).move_to(b), Text(yr, font_size=24, color=GREY_A).next_to(b, DOWN, buff=0.15)))
        self.show("more", g, t=0.4)
        self.show("17", Text("+17%", font_size=44, color=YES_C).move_to([4.6, -1.2, 0]))
        self.end_section()
        self.wait(0.3)

    # ------------------------------------------------------------------ 3
    def tasks(self):
        self.section(3)
        self.clear_stage()
        assert len(J["radiologists"]) == 30
        self.play(FadeIn(source("O*NET, the US government's description of jobs. Radiologists: 30 tasks, shortened here.")), run_time=0.2)
        self.show("job", Text("One job, many tasks", font_size=38).to_edge(UP, buff=0.6))
        cells = VGroup(*[RoundedRectangle(width=1.6, height=0.62, corner_radius=0.08, stroke_color=GREY_C, stroke_width=1.5, fill_color=GREY_D, fill_opacity=0.3) for _ in range(30)]).arrange_in_grid(cols=6, buff=0.16).move_to([0, 0.75, 0])
        self.at("30")
        self.play(LaggedStart(*[FadeIn(c) for c in cells], lag_ratio=0.03), run_time=0.8)
        for i, x, cue, text, c in ((0, -4.4, "reading", "read the scan", AI_C), (9, 0, "explaining", "explain results", BLUE_C), (23, 4.4, "treating", "treat a patient\nwho gets worse", BLUE_C)):
            self.at(cue)
            self.play(cells[i].animate.set_fill(c, 0.8).set_stroke(c), FadeIn(Text(text, font_size=28, color=c, line_spacing=0.7).move_to([x, -2.1, 0])), run_time=0.3)
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 4-5
    def count(self):
        self.section(4)
        self.clear_stage()
        assert (J["jobs"], J["none"], J["some"], len(J["all"])) == (923, 58, 850, 15)
        self.play(FadeIn(source("our count, from the ratings published with “GPTs are GPTs”, arXiv 2303.10130. Extra software allowed.")), run_time=0.2)
        self.show("923", Text("923 jobs", font_size=38).to_edge(UP, buff=0.5))
        self.show("cut", Text("Could AI cut the time for a task in half?", font_size=30, color=YELLOW).move_to([0, 2.4, 0]))
        groups = [("yes, for some tasks", 850, BLUE_C), ("yes, for every task", 15, AI_C), ("no, for every task", 58, GREY_B)]
        order = [c for _, n, c in groups for _ in range(n)]
        dots = VGroup(*[Dot(radius=0.043, color=GREY_D) for _ in range(923)]).arrange_in_grid(cols=71, buff=0.075).move_to([0, 1.0, 0])
        self.at("counted")
        self.play(FadeIn(dots), run_time=0.4)
        rows = VGroup(*[VGroup(Text(str(n), font_size=34, color=c), Text(t, font_size=28)) for t, n, c in groups])
        for i, r in enumerate(rows):
            r[0].move_to([-2.4, -0.55 - 0.72 * i, 0], aligned_edge=RIGHT)
            r[1].next_to(r[0], RIGHT, buff=0.35)
        self.at("most")
        self.play(*[d.animate.set_color(c) for d, c in zip(dots[:850], order[:850])], FadeIn(rows[0]), run_time=0.6)
        self.at("15")
        self.play(*[d.animate.set_color(c).scale(1.35) for d, c in zip(dots[850:865], order[850:865])], FadeIn(rows[1]), run_time=0.4)
        self.play(*[d.animate.set_color(c) for d, c in zip(dots[865:], order[865:])], FadeIn(rows[2]), run_time=0.4)
        self.end_section()

        self.section(5)
        self.at("those")
        self.play(FadeOut(rows), run_time=0.3)
        self.show("2023", Text("rated in 2023: today's AI can do more", font_size=30).move_to([0, -0.7, 0]))
        self.show("faster", Text("faster work can still mean fewer workers", font_size=30).move_to([0, -1.45, 0]))
        self.show("what", Text("What do the job numbers say?", font_size=34, color=YELLOW).move_to([0, -2.4, 0]))
        self.end_section()
        self.wait(0.3)

    # ------------------------------------------------------------------ 6-7
    def young(self):
        self.section(6)
        self.clear_stage()
        src = source("Brynjolfsson, Chandar, Chen, Stanford, Aug 2026. US payroll data from ADP, Nov 2022 to June 2026.")
        self.play(FadeIn(src), run_time=0.2)
        self.show("no", Text("No wide loss of jobs", font_size=36, color=YES_C).to_edge(UP, buff=0.5))
        self.show("22", Text("Workers aged 22 to 25", font_size=32, color=YELLOW).move_to([0, 2.1, 0]))
        a, b = change("jobs most open to AI", -11, 1.05, NO_C), change("other jobs", 10, 0.0, YES_C)
        zero = Line([1.9, 1.6, 0], [1.9, -0.55, 0], stroke_width=2, color=GREY_B)
        self.show("most", a[0], zero)
        self.show("11", a[1], t=0.4)
        self.show("other", b[0])
        self.show("10", b[1], t=0.4)
        self.end_section()

        self.section(7)
        self.show("older", Text("older workers: no such gap", font_size=28).move_to([0, -1.05, 0]))
        self.show("hiring", Text("mostly less hiring, not more firing", font_size=28).move_to([0, -1.65, 0]))
        self.show("prove", Text("not proof that AI is the cause", font_size=30, color=YELLOW).move_to([0, -2.3, 0]))
        self.at("national")
        self.play(FadeOut(src), run_time=0.2)
        self.play(FadeIn(source("Stanford, Aug 2026 (payroll data). Bhardwaj, arXiv 2612.08082, Nov 2026 (national survey).")), run_time=0.2)
        self.show("half", Text("national survey: a gap about half as big", font_size=28).move_to([0, -2.9, 0]))
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 8
    def denmark(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("Humlum and Vestergaard, Brookings, 6 Oct 2026. 11 jobs, records up to December 2024.")), run_time=0.2)
        self.show("denmark", Text("Denmark", font_size=38).to_edge(UP, buff=0.7))
        self.show("25", Text("25,000 workers", font_size=34, color=BLUE_B).move_to([0, 1.9, 0]))
        self.show("accounting", Text("accountants  ·  teachers  ·  journalists  ·  software developers", font_size=25, color=GREY_A).move_to([0, 1.2, 0]))
        self.show("those", Text("workers who used chatbots, two years after ChatGPT", font_size=28).move_to([0, 0.2, 0]))
        r = VGroup(box("pay: about the same", YES_C, 4.6, 0.9, 28), box("hours: about the same", YES_C, 4.6, 0.9, 28)).arrange(RIGHT, buff=0.6).move_to([0, -0.95, 0])
        self.show("pay", r[0], t=0.2)
        self.show("hours", r[1], t=0.2)
        self.play(FadeIn(Text("any average change was 2% or less", font_size=26, color=GREY_A).move_to([0, -2.0, 0])), run_time=0.2)
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 9
    def experiment(self):
        self.section(9)
        self.clear_stage()
        self.play(FadeIn(source("Cruces and others, arXiv 2608.04198, May 2026. 1,174 adults, one business problem, with or without AI.")), run_time=0.2)
        self.show("more", Text("AI can also help people do more", font_size=36).to_edge(UP, buff=0.7))
        self.show("thousand", Text("1,174 adults, one work problem", font_size=28, color=GREY_A).move_to([0, 2.0, 0]))
        self.show("improved", Text("The gap between more and less education", font_size=30, color=YELLOW).move_to([0, 1.1, 0]))
        full = 6.4
        for y, label, v, c, cue in ((0.1, "without AI", 0.548, GREY_B, "work"), (-1.0, "with AI", 0.139, AI_C, "helped")):
            b = Rectangle(width=full * v / 0.548, height=0.72, stroke_width=0, fill_color=c, fill_opacity=0.85)
            b.move_to([-2.2 + b.width / 2, y, 0])
            self.show(cue, b, Text(label, font_size=28).move_to([-4.0, y, 0]))
        self.show("less", Text("three quarters of the gap closed", font_size=30, color=YES_C).move_to([0, -2.15, 0]))
        self.end_section()
        self.wait(0.7)

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("NOT YET", "So far, AI takes over tasks more than whole jobs. But a first job may be getting harder to find, and nobody knows what comes next.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("not", v[1], t=0.4)
        self.show("far", v[2], t=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Write down 10 things you did at work this week", "Give a chatbot one of them", "Time it, and include the time you spend checking"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("write", "give", "time")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

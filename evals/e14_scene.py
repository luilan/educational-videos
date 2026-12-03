"""Evaluating LLMs, Hands-On, episode 14 — Can We Trust the Leaderboard? (series finale).

Render from the repo root:  ./render.sh evals e14
Numbers come from code/e14_leaderboard (analysis.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from e14_script import TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 14"
A = json.load(open("code/e14_leaderboard/analysis.json"))
SC = A["scores"]
ORDER = A["rank"]["test"]
COL = {"A": MODEL_C, "B": "#E8A33D", "C": GOOD, "E": NOISE_C, "F": BAD}
SETS = [("test", "the test\n(200 questions)"), ("fresh", "fresh questions,\nsame templates"), ("reworded", "reworded\nquestions")]
RECAP = [("1", "the setup is part of the score"), ("2", "scores need intervals"), ("3", "wording moves scores"),
         ("4", "scorers fail differently"), ("5", "read the choice fairly"), ("6", "unseen test data"),
         ("7", "useful questions"), ("8", "choose off the test"), ("9", "calibration"), ("10", "validate the judge"),
         ("11", "judge both orders"), ("12", "pass@k, fairly counted"), ("13", "agents: cost and steps")]


def pct(x):
    return f"{100 * x:.1f}%".replace(".0%", "%")


class BoardVideo(VoicedScene):
    VIDEO = "e14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.systems()     # 2
        self.errorbars()   # 3
        self.wording()     # 4
        self.fresh()       # 5
        self.reworded()    # 6
        self.verdict()     # 7
        self.recap()       # 8
        self.lesson()      # 9
        self.thanks()      # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def board(self, key="test", y0=1.6):
        rows = VGroup()
        for i, s in enumerate(A["rank"][key]):
            rows.add(VGroup(Text(f"{i + 1}.", font_size=24, color=GREY_B), Text(A["names"][s], font_size=24, color=COL[s]),
                            Text(pct(SC[s][key]["p"]), font_size=24, color=COL[s])))
        for i, r in enumerate(rows):
            r[0].move_to([-4.6, y0 - i * 0.65, 0])
            r[1].move_to([-4.2, y0 - i * 0.65, 0], aligned_edge=LEFT)
            r[2].move_to([3.6, y0 - i * 0.65, 0])
        return rows

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        t = Text("LEADERBOARD", font_size=30, color=SCORE_C).to_edge(UP, buff=0.7)
        rows = VGroup()
        for i, s in enumerate(ORDER):
            rows.add(VGroup(Text(f"{i + 1}.", font_size=26, color=GREY_B), Text(f"system {s}", font_size=26, color=COL[s]),
                            Text(pct(SC[s]["test"]["p"]), font_size=26, color=COL[s])).arrange(RIGHT, buff=0.8))
        rows.arrange(DOWN, buff=0.3).move_to([0, -0.2, 0])
        self.at("leaderboard")
        self.play(FadeIn(t), LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.15), run_time=1.0)
        q = Text("which differences are real?", font_size=24, color=CHECK_C).to_edge(DOWN, buff=0.5)
        self.at("real")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. systems
    def systems(self):
        self.section(2)
        self.clear_stage()
        t = Text("the five systems, scored on 200 test questions", font_size=24, color=GREY_A).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        rows = self.board()
        order = ["A", "B", "C", "E", "F"]
        cues = ["three", "base", "step", "picked", "fine"]
        for s, cue in zip(order, cues):
            r = rows[A["rank"]["test"].index(s)]
            self.at(cue)
            self.play(FadeIn(r[:2]), run_time=0.3)
        self.at("97")
        self.play(*[FadeIn(r[2]) for r in rows], run_time=0.5)
        self.end_section()

    def slope(self, keys, x0=-4.0, gap=3.6, base_y=-2.6, unit=5.0, lo=0.45):
        g = VGroup()
        for j, k in enumerate(keys):
            x = x0 + j * gap
            g.add(Text(dict(SETS)[k], font_size=16, color=GREY_B, line_spacing=0.8).move_to([x, base_y - 0.45, 0]))
        for s in A["names"]:
            pts = []
            for j, k in enumerate(keys):
                x = x0 + j * gap
                p, (a, b) = SC[s][k]["p"], SC[s][k]["ci95"]
                y = base_y + (p - lo) / (1 - lo) * unit
                ya, yb = base_y + (a - lo) / (1 - lo) * unit, base_y + (b - lo) / (1 - lo) * unit
                g.add(Line([x + (list(A["names"]).index(s) - 2) * 0.12, ya, 0], [x + (list(A["names"]).index(s) - 2) * 0.12, yb, 0], color=COL[s], stroke_width=3, stroke_opacity=0.6))
                pts.append([x + (list(A["names"]).index(s) - 2) * 0.12, y, 0])
                g.add(Dot(pts[-1], radius=0.07, color=COL[s]))
            if len(pts) > 1:
                g.add(VMobject(color=COL[s], stroke_width=2.5).set_points_as_corners(pts))
            g.add(Text(f"{s} {pct(SC[s][keys[-1]]['p'])}", font_size=16, color=COL[s]).next_to(pts[-1], RIGHT, buff=0.25))
        return g

    # ------------------------------------------------------------------ 3. error bars
    def errorbars(self):
        self.section(3)
        self.clear_stage()
        t = Text("the test, with 95% intervals", font_size=24, color=GREY_A).to_edge(UP, buff=0.4)
        g = self.slope(["test"], x0=-2.0)
        leg = VGroup(*[Text(f"{s}: {A['names'][s]}", font_size=16, color=COL[s]) for s in A["names"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([-5.0, 1.0, 0])
        self.at("error")
        self.play(FadeIn(t), FadeIn(g), FadeIn(leg), run_time=0.6)
        P = A["pairs_test"]
        r = VGroup(Text(f"E − A: {100 * P['E-A']['test'][0]:+.1f} points, interval {100 * P['E-A']['test'][1][0]:+.1f} to {100 * P['E-A']['test'][1][1]:+.1f}", font_size=20, color=NOISE_C),
                   Text("no difference", font_size=20, color=BAD),
                   Text(f"A − B: {100 * P['A-B']['test'][0]:+.1f} points, interval {100 * P['A-B']['test'][1][0]:+.1f} to {100 * P['A-B']['test'][1][1]:+.1f}", font_size=20, color=MODEL_C),
                   Text("holds", font_size=20, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.6, 0.5, 0])
        self.at("difference")
        self.play(FadeIn(r[:2]), run_time=0.3)
        self.at("holds")
        self.play(FadeIn(r[2:]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. wording
    def wording(self):
        self.section(4)
        self.clear_stage()
        t = Text("the test, with different labels (three solved examples each)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("wording")
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -2.2, 5.0
        g = VGroup()
        labs = list(A["formats"]["A"])
        for j, lab in enumerate(["default"] + labs):
            for k, s in enumerate(("A", "B")):
                v = SC[s]["test"]["p"] if lab == "default" else A["formats"][s][lab]["test"]
                x = -4.5 + j * 2.6 + k * 0.85
                r = Rectangle(width=0.75, height=v * unit, stroke_width=0, fill_color=COL[s], fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(pct(v), font_size=14, color=COL[s]).next_to(r, UP, buff=0.05)))
            g.add(Text(lab if lab != "default" else "default format", font_size=16, color=GREY_B).move_to([-4.5 + j * 2.6 + 0.42, base_y - 0.3, 0]))
        leg = VGroup(Text("A chat model", font_size=18, color=COL["A"]), Text("B base model", font_size=18, color=COL["B"])).arrange(RIGHT, buff=0.5).next_to(t, DOWN, buff=0.2)
        bl = Line([-5.2, base_y, 0], [5.2, base_y, 0], color=GREY_C)
        self.at("labels")
        self.play(Create(bl), FadeIn(g), FadeIn(leg), run_time=0.6)
        self.at("ahead")
        self.play(Indicate(VGroup(g[3], g[4])), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 5. fresh
    def fresh(self):
        self.section(5)
        self.clear_stage()
        g = self.slope(["test", "fresh"], x0=-3.0, gap=4.0)
        t = Text("fresh questions from the same templates", font_size=24, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("fresh")
        self.play(FadeIn(t), FadeIn(g), run_time=0.8)
        n = VGroup(Text("E (chosen on the test)", font_size=18, color=NOISE_C), Text("slips below A", font_size=18, color=NOISE_C),
                   Text(f"F (trained on the test)", font_size=18, color=BAD), Text(f"still {pct(SC['F']['fresh']['p'])}:", font_size=18, color=BAD),
                   Text("it learned the templates", font_size=18, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.9, -0.6, 0])
        self.at("slips")
        self.play(FadeIn(n[0]), run_time=0.3)
        self.at("82")
        self.play(FadeIn(n[1:]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. reworded
    def reworded(self):
        self.section(6)
        self.clear_stage()
        g = self.slope(["test", "fresh", "reworded"], x0=-4.6, gap=3.6)
        t = Text("reworded questions: the same arithmetic, new templates", font_size=24, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("reword")
        self.play(FadeIn(t), FadeIn(g), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 7. verdict
    def verdict(self):
        self.section(7)
        self.clear_stage()
        cols = ["test", "fresh", "reworded"]
        hdr = VGroup(*[Text(c, font_size=20, color=GREY_B) for c in cols])
        for j, h in enumerate(hdr):
            h.move_to([1.9 + j * 2.1, 2.4, 0])
        rows = VGroup()
        for i, s in enumerate(["C", "F", "E", "A", "B"]):
            r = VGroup(Text(f"{s}  {A['names'][s]}", font_size=20, color=COL[s]).move_to([-5.6, 1.7 - i * 0.65, 0], aligned_edge=LEFT))
            for j, c in enumerate(cols):
                rk = A["rank"][c].index(s) + 1
                r.add(Text(f"#{rk}  {pct(SC[s][c]['p'])}", font_size=20, color=COL[s]).move_to([1.9 + j * 2.1, 1.7 - i * 0.65, 0]))
            rows.add(r)
        self.play(FadeIn(hdr), FadeIn(rows), run_time=0.6)
        box = SurroundingRectangle(rows[0], color=GOOD, buff=0.12)
        v = Text("one result survives every check: step by step is better", font_size=24, color=GOOD).to_edge(DOWN, buff=0.6)
        self.at("survives")
        self.play(Create(box), FadeIn(v), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8. recap
    def recap(self):
        self.section(8)
        self.clear_stage()
        cards = VGroup()
        for ep, lesson in RECAP:
            box = RoundedRectangle(width=3.2, height=0.9, corner_radius=0.1, color=GREY_D)
            t = VGroup(Text(f"episode {ep}", font_size=14, color=SCORE_C), Text(lesson, font_size=16, color=GREY_A)).arrange(DOWN, buff=0.06)
            t[1].scale_to_fit_width(min(t[1].width, 3.0))
            cards.add(VGroup(box, t.move_to(box)))
        cards.arrange_in_grid(4, 4, buff=(0.2, 0.2)).move_to([0, 0.0, 0])
        self.at("whole")
        self.play(LaggedStart(*[FadeIn(c, shift=0.1 * UP) for c in cards], lag_ratio=0.1), run_time=2.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. lesson
    def lesson(self):
        self.section(9)
        self.clear_stage()
        a = Text("a leaderboard number is a claim", font_size=32, color=SCORE_C).move_to([0, 1.2, 0])
        b = VGroup(Text("trust the differences that survive", font_size=26, color=GREY_A),
                   Text("intervals · rewording · fresh questions · a test nothing was chosen on", font_size=22, color=GOOD)).arrange(DOWN, buff=0.25).move_to([0, -0.4, 0])
        self.at("claim")
        self.play(FadeIn(a), run_time=0.3)
        self.at("trust")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 10. thanks
    def thanks(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        parts = [("Part 1", "one number", "setup · error bars · prompts · scoring · multiple choice", SCORE_C),
                 ("Part 2", "when the number lies", "contamination · useless questions · overfitting · calibration", BAD),
                 ("Part 3", "judges, samples, agents", "model judges · their biases · pass@k · agents · leaderboard", GOOD)]
        cards = VGroup()
        for a, b, c, col in parts:
            box = RoundedRectangle(width=4.1, height=1.8, corner_radius=0.15, color=col, fill_color=col, fill_opacity=0.08)
            t = VGroup(Text(a, font_size=18, color=col), Text(b, font_size=24), Text(c, font_size=14, color=GREY_B)).arrange(DOWN, buff=0.16)
            for line in t[1:]:
                line.scale_to_fit_width(min(line.width, 3.8))
            cards.add(VGroup(box, t.move_to(box)))
        cards.arrange(RIGHT, buff=0.3).move_to([0, 1.0, 0])
        self.at("completes")
        self.play(LaggedStart(*[FadeIn(c, shift=0.2 * UP) for c in cards], lag_ratio=0.3), run_time=1.0)
        t = Text("Thanks for watching", font_size=40).move_to([0, -1.3, 0])
        self.at("thanks")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=2.0)

"""The Frontier, episode 19 — Strategies That Rise and Fall.

Render from the repo root:  ./render.sh frontier x19
Paper numbers: arXiv 2612.07676 (4/9 Dec 2026). Our numbers: code/x19_strategies_that_rise_and_fall/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from x19_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 19"
R = json.loads((Path(__file__).parent / "code/x19_strategies_that_rise_and_fall/results.json").read_text())["rounds"]
CODE = """style = "compact" if len(answer) < 60 else "long"
# compare styles on the same problems only:
both = [p for p in problems if has_compact[p] and has_long[p]]
acc_compact = mean(accuracy(p, "compact") for p in both)"""


class StrategiesVideo(VoicedScene):
    VIDEO = "x19"

    def construct(self):
        play_token_intro(self, TITLE, 19, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.paper()       # 2
        self.unstable()    # 3
        self.ours()        # 4
        self.why()         # 5-6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def axes(self, ymax, center, w=6.0, h=3.6, xlabels=None, ylab=""):
        ax = Axes(x_range=[0, len(xlabels) - 1, 1], y_range=[0, ymax, ymax / 4], x_length=w, y_length=h, tips=False,
                  axis_config={"color": GREY_B}).move_to(center)
        xl = VGroup(*[Text(t, font_size=16, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.1) for i, t in enumerate(xlabels)])
        yl = VGroup(*[Text(f"{v:g}%", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, ymax / 2, ymax)])
        yt = Text(ylab, font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT) if ylab else VGroup()
        return ax, VGroup(ax, xl, yl, yt)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = Text("Answer: 54", font=MONO, font_size=26).move_to([-3.5, 1.0, 0])
        b = Text("```python\nprint(30 + 4 * 6)\n```\nAnswer: 54", font=MONO, font_size=22, line_spacing=0.8).move_to([3.5, 1.0, 0])
        arr = Arrow(a.get_right(), b.get_left(), buff=0.3)
        self.at("changes")
        self.play(FadeIn(a), run_time=0.3)
        self.play(GrowArrow(arr), FadeIn(b), run_time=0.6)
        card = paper_card("Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits",
                          "Lu, Wang, Han · arXiv 2612.07676 · 4 Dec 2026 (v2 9 Dec)", ["self-training with RL on Qwen2.5-Math-1.5B"],
                          width=12.0).to_edge(DOWN, buff=0.6)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        h = Text("Qwen2.5-Math-1.5B, reward = 1 for a right answer, else 0", font_size=24).to_edge(UP, buff=0.5)
        self.at("maths")
        self.play(FadeIn(h), run_time=0.4)
        acc = Text("accuracy: 31.1% → 67.8%", font_size=30, color=GOOD).move_to([0, 1.8, 0])
        self.at("accuracy")
        self.play(FadeIn(acc), run_time=0.4)
        ax, grp = self.axes(100, [-0.8, -1.0, 0], w=7, h=3.2, xlabels=["start", "R5–R6", "R15"], ylab="answers containing Python code (paper)")
        self.play(FadeIn(grp), run_time=0.4)
        pts = [(0, 40.3), (1, 87.6), (2, 63.4)]
        dots = VGroup(*[Dot(ax.c2p(x, y), color=YELLOW) for x, y in pts])
        l1 = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([ax.c2p(*pts[0]), ax.c2p(*pts[1])])
        l2 = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([ax.c2p(*pts[1]), ax.c2p(*pts[2])])
        t1 = Text("40%", font_size=20, color=YELLOW).next_to(dots[0], RIGHT, buff=0.15)
        t2 = Text("86–90%", font_size=20, color=YELLOW).next_to(dots[1], UP, buff=0.1)
        t3 = Text("−19 to −29 points", font_size=20, color=RED_B).next_to(dots[2], RIGHT, buff=0.15)
        self.at("python")
        self.play(FadeIn(dots[0]), FadeIn(t1), run_time=0.3)
        self.at("90")
        self.play(Create(l1), FadeIn(dots[1]), FadeIn(t2), run_time=0.6)
        self.at("fall")
        self.play(Create(l2), FadeIn(dots[2]), FadeIn(t3), run_time=0.6)
        n = Text("(peak = range of three seeds; the drop is drawn as its midpoint)", font_size=14, color=GREY_B).next_to(grp, DOWN, buff=0.15)
        self.play(FadeIn(n), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def unstable(self):
        self.section(3)
        self.clear_stage()
        h = Text("one run (seed 1, with a code tool), round 16 → 17", font_size=26).to_edge(UP, buff=0.8)
        self.at("run")
        self.play(FadeIn(h), run_time=0.4)
        r1 = Text("tool use        89.2% → 95.0%", font=MONO, font_size=28, color=YELLOW).move_to([0, 0.8, 0])
        r2 = Text("accuracy        73.0% → 67.7%", font=MONO, font_size=28, color=BAD).move_to([0, -0.2, 0])
        self.at("tool")
        self.play(FadeIn(r1), run_time=0.4)
        self.at("fell")
        self.play(FadeIn(r2), run_time=0.4)
        q = Text("“an empirical late-stage stability boundary”", font_size=24, color=GREY_A).move_to([0, -1.5, 0])
        self.at("boundary")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def ours(self):
        self.section(4)
        self.clear_stage()
        h = Text("our episode-17 run: share of sampled answers in each style", font_size=24).to_edge(UP, buff=0.5)
        self.at("episode")
        self.play(FadeIn(h), run_time=0.4)
        ax, grp = self.axes(60, [-2.6, -0.6, 0], w=6.4, h=4.2, xlabels=["base model", "after round 1", "after round 2"], ylab="")
        self.play(FadeIn(grp), run_time=0.4)
        series = [("compact", "short, like the example", GREY_A, "short"), ("latex", "LaTeX maths", BLUE_C, "latte"),
                  ("bold", "bold text", GOLD, "bold")]
        for key, lab, col, cue in series:
            ys = [r["styles"][key]["share"] * 100 for r in R]
            line = VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(i, y) for i, y in enumerate(ys)])
            dots = VGroup(*[Dot(ax.c2p(i, y), color=col, radius=0.07) for i, y in enumerate(ys)])
            t = Text(f"{lab}: {ys[0]:.0f}% → {ys[-1]:.0f}%", font_size=20, color=col).next_to(ax.c2p(2, ys[-1]), RIGHT, buff=0.25)
            self.at(cue)
            self.play(Create(line), FadeIn(dots), FadeIn(t), run_time=0.8)
        ln = Text(f"mean length {R[0]['mean_chars']:.0f} → {R[-1]['mean_chars']:.0f} characters", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.35)
        self.at("doubled")
        self.play(FadeIn(ln), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def why(self):
        self.section(5)
        self.clear_stage()
        h = Text("accuracy on the same problems: short vs long answers", font_size=26).to_edge(UP, buff=0.5)
        self.at("filter")
        self.play(FadeIn(h), run_time=0.4)
        groups = []
        for i, r in enumerate(R):
            p = r["paired"]
            x = -4.2 + 4.2 * i
            b1 = Rectangle(width=1.1, height=3.6 * p["compact_acc"], fill_color=GREY_A, fill_opacity=0.85, stroke_width=0).move_to([x - 0.65, -2.4, 0], aligned_edge=DOWN)
            b2 = Rectangle(width=1.1, height=3.6 * p["long_acc"], fill_color=BLUE_C, fill_opacity=0.85, stroke_width=0).move_to([x + 0.65, -2.4, 0], aligned_edge=DOWN)
            groups.append(VGroup(b1, b2, Text(f"{p['compact_acc'] * 100:.0f}%", font_size=20).next_to(b1, UP, buff=0.08),
                                 Text(f"{p['long_acc'] * 100:.0f}%", font_size=20, color=BLUE_C).next_to(b2, UP, buff=0.08),
                                 Text(["base model", "after round 1", "after round 2"][i] + f"\n({p['problems']} problems)",
                                      font_size=16, color=GREY_B, line_spacing=0.9).move_to([x, -2.85, 0])))
        leg = VGroup(Text("■ short", font_size=20, color=GREY_A), Text("■ long", font_size=20, color=BLUE_C)).arrange(RIGHT, buff=0.5).next_to(h, DOWN, buff=0.25)
        self.at("start")
        self.play(FadeIn(leg), FadeIn(groups[0]), run_time=0.5)
        t = Text("long answers filled the training data", font_size=22, color=BLUE_C).move_to([2.6, 1.6, 0])
        self.at("filled")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

        self.section(6)
        self.at("flipped")
        self.play(FadeIn(groups[1]), FadeIn(groups[2]), FadeOut(t), run_time=0.6)
        n = Text("only 49 problems: noisy", font_size=20, color=GREY_A).move_to([-3.8, 1.4, 0])
        self.at("noisy")
        self.play(FadeIn(n), run_time=0.3)
        s = Text(f"short answers left: {R[-1]['styles']['compact']['share'] * 100:.0f}%", font_size=22, color=RED_B).move_to([-3.8, 0.9, 0])
        self.at("left")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def lesson(self):
        self.section(7)
        self.clear_stage()
        t1 = Text("selecting correct answers also selects a style", font_size=30, color=YELLOW).move_to([0, 0.9, 0])
        t2 = Text("what helped early gets locked in", font_size=28).move_to([0, -0.1, 0])
        t3 = Text("watch what the model does, not only its score", font_size=28, color=GREEN_B).move_to([0, -1.1, 0])
        self.at("selecting")
        self.play(FadeIn(t1), run_time=0.4)
        self.at("locked")
        self.play(FadeIn(t2), run_time=0.4)
        self.at("watch")
        self.play(FadeIn(t3), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("label")
        self.play(Create(hl), run_time=0.2)
        self.at("compare")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        t = Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        s = Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("frontier")
        self.play(FadeIn(t), FadeIn(s), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

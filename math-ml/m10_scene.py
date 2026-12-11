"""Math for Machine Learning, Properly, episode 10 — Landscapes and Minima.

Render from the repo root:  ./render.sh math-ml m10
Numbers: code/m10_landscapes/results.json (land.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m10_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 10"
R = json.loads((Path(__file__).parent / "code/m10_landscapes/results.json").read_text())
CODE = """for a in np.linspace(0, 1, 21):
    load(model, (1 - a) * w_A + a * w_B)   # a point on the line
    losses.append(held_out_loss(model))"""


class LandscapeVideo(VoicedScene):
    VIDEO = "m10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.shapes()      # 2
        self.model()       # 3
        self.lines()       # 4-7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        ax = Axes(x_range=[-3, 3, 1], y_range=[0, 3, 1], x_length=10, y_length=4, tips=False,
                  axis_config={"color": GREY_D, "include_ticks": False}).move_to([0, 0, 0])
        f = lambda x: 1.2 + 0.6 * np.sin(2.1 * x) + 0.35 * np.cos(4.3 * x + 1) + 0.08 * x * x
        c = ax.plot(f, x_range=[-3, 3], color=BLUE_C, stroke_width=4)
        self.at("surface")
        self.play(Create(ax), Create(c), run_time=1.0)
        a, b = -2.2, 2.0
        seg = DashedLine(ax.c2p(a, f(a)), ax.c2p(b, f(b)), color=YELLOW)
        d = VGroup(Dot(ax.c2p(a, f(a)), color=YELLOW), Dot(ax.c2p(b, f(b)), color=YELLOW))
        self.at("straight")
        self.play(FadeIn(d), Create(seg), run_time=0.8)
        t = Text("walk straight lines between weights", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def shapes(self):
        self.section(2)
        self.clear_stage()
        c1 = np.array([-3.5, -0.3, 0])
        hyp = VGroup()
        for lv in (-1.5, -0.7, 0.7, 1.5):
            for sgn in (1, -1):
                pts = []
                for t in np.linspace(-1.6, 1.6, 40):
                    if lv > 0:
                        x, y = sgn * np.sqrt(lv) * np.cosh(t), np.sqrt(lv) * np.sinh(t)
                    else:
                        x, y = np.sqrt(-lv) * np.sinh(t), sgn * np.sqrt(-lv) * np.cosh(t)
                    if abs(x) < 2.4 and abs(y) < 2.4:
                        pts.append(c1 + 0.95 * np.array([x, y, 0]))
                if len(pts) > 2:
                    hyp.add(VMobject(color=RED_C if lv > 0 else BLUE_C, stroke_width=2).set_points_smoothly(pts))
        up = VGroup(Arrow(c1, c1 + 1.6 * RIGHT, buff=0, color=RED_C), Arrow(c1, c1 + 1.6 * LEFT, buff=0, color=RED_C))
        dn = VGroup(Arrow(c1, c1 + 1.6 * UP, buff=0, color=BLUE_C), Arrow(c1, c1 + 1.6 * DOWN, buff=0, color=BLUE_C))
        t1 = Text("x² − y²: a saddle", font_size=26).move_to(c1 + 3.0 * UP)
        l1 = Text("← → uphill (curvature +2)", font_size=20, color=RED_C).move_to(c1 + 2.75 * DOWN)
        l2 = Text("↑ ↓ downhill (curvature −2)", font_size=20, color=BLUE_C).move_to(c1 + 3.2 * DOWN)
        self.at("saddle")
        self.play(FadeIn(t1), Create(hyp), run_time=0.8)
        self.at("uphill")
        self.play(GrowArrow(up[0]), GrowArrow(up[1]), FadeIn(l1), run_time=0.4)
        self.at("downhill")
        self.play(GrowArrow(dn[0]), GrowArrow(dn[1]), FadeIn(l2), run_time=0.4)
        ax = Axes(x_range=[-1.8, 1.8, 1], y_range=[0, 2, 1], x_length=5, y_length=3.4, tips=False,
                  axis_config={"color": GREY_D, "include_ticks": False}).move_to([3.4, -0.5, 0])
        dw = ax.plot(lambda x: (x * x - 1) ** 2, x_range=[-1.55, 1.55], color=GREEN_C, stroke_width=4)
        t2 = Text("double well: two minima, a hill between", font_size=22).next_to(ax, UP, buff=0.3)
        mins = VGroup(Dot(ax.c2p(-1, 0), color=YELLOW), Dot(ax.c2p(1, 0), color=YELLOW))
        self.at("double")
        self.play(Create(ax), Create(dw), FadeIn(t2), run_time=0.8)
        self.at("minima")
        self.play(FadeIn(mins), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def model(self):
        self.section(3)
        self.clear_stage()
        r = R["runs"]
        box = VGroup(*[Text(s, font_size=30, color=c) for s, c in (
            ("previous 3 characters  →  next character", WHITE),
            (f"{r['params']:,} weights · {r['steps']:,} Adam steps", GREY_A),
            (f"held-out loss {R['lines']['init_to_A']['loss'][0]:.2f}  →  {r['held_end']['A']:.2f}", YELLOW))]
                    ).arrange(DOWN, buff=0.5)
        self.at("predicts")
        self.play(FadeIn(box[0]), run_time=0.4)
        self.at("15")
        self.play(FadeIn(box[1]), run_time=0.4)
        self.at("falls")
        self.play(FadeIn(box[2]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4-7
    def lines(self):
        self.section(4)
        self.clear_stage()
        L = R["lines"]
        ax = Axes(x_range=[0, 1, 0.25], y_range=[2.0, 4.4, 0.5], x_length=7.4, y_length=4.8, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.4, -0.3, 0])
        xl = VGroup(*[Text(f"{v:g}", font_size=18, color=GREY_B).next_to(ax.c2p(v, 2.0), DOWN, buff=0.1) for v in (0, 0.5, 1)])
        yl = VGroup(*[Text(f"{v:.1f}", font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (2.0, 2.5, 3.0, 3.5, 4.0)])
        xt = Text("position on the line  (0 = one end, 1 = the other)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("held-out loss", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)

        def curve(key, col, dashed=False):
            ys = L[key]["loss"]
            m = VMobject(color=col, stroke_width=4).set_points_smoothly([ax.c2p(i / 20, y) for i, y in enumerate(ys)])
            return DashedVMobject(m, num_dashes=40) if dashed else m

        def label(text, col, y):
            return Text(text, font_size=21, color=col).move_to([4.2, y, 0])

        self.at("walk")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.6)
        c0 = curve("init_to_A", GREY_A)
        self.play(Create(c0), run_time=1.6)
        l0 = label("start → trained: downhill", GREY_A, 2.0)
        self.at("smoothly")
        self.play(FadeIn(l0), run_time=0.3)
        self.end_section()

        self.section(5)
        self.play(c0.animate.set_stroke(opacity=0.3), l0.animate.set_opacity(0.4), run_time=0.4)
        cb = curve("A_to_B", RED_C)
        self.at("halfway")
        self.play(Create(cb), run_time=1.4)
        top = L["A_to_B"]["loss"][10]
        br = DoubleArrow(ax.c2p(0.5, R["runs"]["held_end"]["A"]), ax.c2p(0.5, top), buff=0, color=RED_B, stroke_width=3)
        lb = label(f"different starts: barrier {L['A_to_B']['barrier']:.2f}", RED_C, 1.3)
        self.at("barrier")
        self.play(GrowFromCenter(br), FadeIn(lb), run_time=0.5)
        self.end_section()

        self.section(6)
        cc = curve("A_to_C", GOLD)
        lc = label(f"same start, other batches: {L['A_to_C']['barrier']:.2f}", GOLD, 0.6)
        self.at("shrinks")
        self.play(Create(cc), FadeIn(lc), run_time=1.0)
        cd = curve("A_to_D", GREEN_C)
        ld = label(f"shared 300 steps: {L['A_to_D']['barrier']:.3f}", GREEN_C, -0.1)
        mid = Text(f"(midpoint {L['A_to_D']['loss'][10]:.2f}, ends {L['A_to_D']['loss'][0]:.2f})", font_size=18, color=GREEN_B).next_to(ld, DOWN, buff=0.1)
        self.at("split")
        self.play(Create(cd), FadeIn(ld), run_time=1.0)
        self.at("midpoint")
        self.play(FadeIn(mid), run_time=0.3)
        self.end_section()

        self.section(7)
        t = Text("the start picks the valley", font_size=26, color=YELLOW).move_to([4.2, 3.1, 0])
        self.at("valley")
        self.play(FadeIn(t), run_time=0.4)
        t2 = Text("averaging works within a valley", font_size=20, color=GREY_A).next_to(t, DOWN, buff=0.2)
        self.at("averaging")
        self.play(FadeIn(t2), run_time=0.4)
        cp = curve("A_to_Bperm", RED_B, dashed=True)
        lp = label(f"units reordered: {L['A_to_Bperm']['barrier']:.2f}", RED_B, -1.2)
        self.at("reordering")
        self.play(Create(cp), FadeIn(lp), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("mix")
        self.play(Create(hl), run_time=0.2)
        self.at("measure")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

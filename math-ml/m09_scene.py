"""Math for Machine Learning, Properly, episode 9 — Curvature and the Hessian.

Render from the repo root:  ./render.sh math-ml m09
Numbers: code/m09_hessian/results.json (hess.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m09_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 9"
R = json.loads((Path(__file__).parent / "code/m09_hessian/results.json").read_text())
CODE = """def hvp(loss_fn, params, v):
    g = torch.autograd.grad(loss_fn(), params, create_graph=True)
    gv = sum((gi * vi).sum() for gi, vi in zip(g, v))
    return torch.autograd.grad(gv, params)       # = H v"""
COLS = {"0.5": GREEN_C, "1.0": YELLOW, "2.0": RED_C}


class HessianVideo(VoicedScene):
    VIDEO = "m09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.by_hand()     # 2
        self.hvp()         # 3
        self.power()       # 4
        self.eos()         # 5-6
        self.meaning()     # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        ax = Axes(x_range=[-2, 2, 1], y_range=[0, 3, 1], x_length=7, y_length=4, tips=False,
                  axis_config={"color": GREY_D, "include_ticks": False}).move_to([0, 0.3, 0])
        f = lambda x: 0.7 * x * x
        c = ax.plot(f, x_range=[-2, 2], color=BLUE_C, stroke_width=4)
        self.play(Create(ax), Create(c), run_time=0.6)
        x0 = 1.2
        tan = ax.plot(lambda x: f(x0) + 1.4 * x0 * (x - x0), x_range=[0.3, 2.0], color=YELLOW)
        tl = Text("gradient: the slope", font_size=24, color=YELLOW).next_to(ax.c2p(2.0, 3.0), LEFT, buff=0.1)
        self.at("downhill")
        self.play(Create(tan), FadeIn(tl), run_time=0.5)
        hl = Text("Hessian: how the slope changes (curvature)", font_size=24, color=RED_B).to_edge(DOWN, buff=1.0)
        self.at("hessian")
        self.play(FadeIn(hl), run_time=0.4)
        sl = Text("top eigenvalue = sharpness", font_size=24, color=GREY_A).next_to(hl, DOWN, buff=0.2)
        self.at("sharpness")
        self.play(FadeIn(sl), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def by_hand(self):
        self.section(2)
        self.clear_stage()
        h = R["hand"]
        f = Text("f = x² + 3xy + 5y²", font_size=30).move_to([3.3, 2.8, 0])
        self.play(FadeIn(f), run_time=0.4)
        Hm = Text("H = [ 2   3 ]\n    [ 3  10 ]", font=MONO, font_size=28, line_spacing=0.8).move_to([3.3, 1.4, 0])
        self.at("hessian")
        self.play(FadeIn(Hm), run_time=0.4)
        ev = Text(f"eigenvalues {h['eigenvalues'][1]:.0f} and {h['eigenvalues'][0]:.0f}", font_size=26, color=YELLOW).move_to([3.3, 0.1, 0])
        self.at("eigenvalues")
        self.play(FadeIn(ev), run_time=0.4)
        c = np.array([-3.2, -0.3, 0])
        v1 = np.array(h["top_vec"]); v2 = np.array([-v1[1], v1[0]])
        R2 = np.array([[v2[0], v1[0]], [v2[1], v1[1]]])          # columns: flat dir, steep dir
        conts = VGroup()
        for lv in (0.5, 2, 4.5, 8):
            pts = []
            for t in np.linspace(0, 2 * np.pi, 80):
                a, b = np.sqrt(2 * lv / 1) * np.cos(t), np.sqrt(2 * lv / 11) * np.sin(t)
                p = R2 @ np.array([a, b]) * 0.85
                pts.append(c + np.array([p[0], p[1], 0]))
            conts.add(VMobject(color=BLUE_D, stroke_width=2).set_points_smoothly(pts))
        self.play(Create(conts), run_time=0.6)
        a1 = Arrow(c, c + 1.2 * np.array([v1[0], v1[1], 0]), buff=0, color=RED_C)
        a2 = Arrow(c, c + 3.4 * np.array([v2[0], v2[1], 0]), buff=0, color=GREEN_C)
        l1 = Text("steep: 11", font_size=20, color=RED_C).next_to(a1.get_end(), UP, buff=0.1)
        l2 = Text("flat: 1", font_size=20, color=GREEN_C).next_to(a2.get_end(), UP, buff=0.15)
        self.at("steep")
        self.play(GrowArrow(a1), FadeIn(l1), run_time=0.4)
        self.at("flat")
        self.play(GrowArrow(a2), FadeIn(l2), run_time=0.4)
        s = Text("sharpness 11  →  lr < 2/11", font=MONO, font_size=26, color=YELLOW).move_to([3.3, -1.2, 0])
        self.at("below")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def hvp(self):
        self.section(3)
        self.clear_stage()
        big = VGroup(Square(side_length=2.6, color=GREY_C, fill_opacity=0.15),
                     Text("10¹² entries", font_size=26, color=GREY_B)).move_to([-3.6, 0.6, 0])
        big[1].move_to(big[0])
        self.at("trillion")
        self.play(FadeIn(big), run_time=0.4)
        cross = Cross(big[0], stroke_color=RED_C, stroke_width=6)
        self.at("never")
        self.play(Create(cross), run_time=0.4)
        f = Text("H v = ∇( ∇L · v )", font=MONO, font_size=34, color=YELLOW).move_to([2.6, 1.3, 0])
        self.at("gradient")
        self.play(FadeIn(f), run_time=0.5)
        two = Text("two backward passes", font_size=24, color=GREY_A).next_to(f, DOWN, buff=0.3)
        self.at("backward")
        self.play(FadeIn(two), run_time=0.3)
        c = R["hvp_check"]
        chk = Text(f"{c['params']}-weight network: vs the full Hessian ({c['hessian_entries']:,} entries)\n"
                   f"largest difference {c['max_diff']:.0e}", font_size=22, color=GREEN_B, line_spacing=0.9).move_to([0, -2.4, 0])
        self.at("matches")
        self.play(FadeIn(chk), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def power(self):
        self.section(4)
        self.clear_stage()
        loop = VGroup(*[Text(s, font=MONO, font_size=26) for s in ("v ← H v   (one HVP)", "v ← v / |v|", "λ ≈ v · H v")]
                      ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).move_to([-2.6, 0.8, 0])
        lab = Text("power iteration (episode 3)", font_size=22, color=GREY_B).next_to(loop, UP, buff=0.4)
        self.at("power")
        self.play(FadeIn(lab), FadeIn(loop, lag_ratio=0.2), run_time=0.7)
        n = R["char_init"]
        m = Text(f"character model: {n['params']:,} weights", font_size=26).move_to([3.0, 0.9, 0])
        self.at("character")
        self.play(FadeIn(m), run_time=0.4)
        s = Text(f"sharpness at the start: {n['top_eig']:.2f}", font_size=28, color=YELLOW).next_to(m, DOWN, buff=0.4)
        self.at("31")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def eos(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 1000, 250], y_range=[0, 4.5, 1], x_length=8.4, y_length=5.0, tips=False,
                  axis_config={"color": GREY_B}).move_to([-1.6, -0.3, 0])
        xl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 250, 500, 750, 1000)])
        yl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in range(5)])
        xt = Text("step (full-batch gradient descent)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("sharpness (top Hessian eigenvalue)", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)

        def run(key):
            tr = R["eos"][key]["track"]
            lim = R["eos"][key]["limit"]
            col = COLS[key]
            c = VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(t["step"], t["sharpness"]) for t in tr])
            d = DashedLine(ax.c2p(0, lim), ax.c2p(1000, lim), color=col, dash_length=0.1, stroke_opacity=0.7)
            l = Text(f"lr {float(key):g}: limit 2/lr = {lim:g}", font_size=20, color=col).move_to([4.6, ax.c2p(0, lim)[1], 0])
            return c, d, l

        self.at("train")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.6)
        c1, d1, l1 = run("1.0")
        self.at("limit")
        self.play(Create(d1), FadeIn(l1), run_time=0.5)
        self.at("climbs")
        self.play(Create(c1), run_time=2.0)
        self.end_section()

        self.section(6)
        c2, d2, l2 = run("2.0")
        self.at("2")
        self.play(Create(d2), FadeIn(l2), Create(c2), run_time=1.5)
        c3, d3, l3 = run("0.5")
        self.at("5")
        self.play(Create(d3), FadeIn(l3), Create(c3), run_time=1.5)
        t = Text("training drifts to the sharpest place its step allows", font_size=22, color=GREY_A).to_edge(UP, buff=0.2).shift(1.5 * RIGHT)
        self.at("drifts")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def meaning(self):
        self.section(7)
        self.clear_stage()
        t1 = Text("the edge of stability", font_size=40, color=YELLOW).move_to([0, 1.2, 0])
        self.at("edge")
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text("the learning rate chooses where training can settle:", font_size=26).move_to([0, -0.2, 0])
        t3 = Text("bigger steps → flatter regions", font_size=28, color=GREEN_B).move_to([0, -1.0, 0])
        self.at("decides")
        self.play(FadeIn(t2), run_time=0.4)
        self.at("bigger")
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
        hl.match_y(code.line_numbers[1])
        self.at("gradient")
        self.play(Create(hl), run_time=0.2)
        self.at("dot")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("differentiate")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

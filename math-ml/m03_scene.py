"""Math for Machine Learning, Properly, episode 3 — Eigenvectors.

Render from the repo root:  ./render.sh math-ml m03
Numbers: code/m03_eigenvectors/results.json (eigen.py: 2x2 example, 50 random layers, Qwen2.5-0.5B RoPE, GPT-2 covariance).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m03_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 3"
R = json.loads((Path(__file__).parent / "code/m03_eigenvectors/results.json").read_text())
A = np.array([[2.0, 1.0], [1.0, 2.0]])
CODE = """v = np.random.randn(768)
for step in range(10):
    v = C @ v              # multiply
    v /= np.linalg.norm(v) # normalise
top = v @ C @ v"""


def arrow(plane, v, color, **kw):
    return Arrow(plane.c2p(0, 0), plane.c2p(*v), buff=0, color=color, stroke_width=5, max_tip_length_to_length_ratio=0.15, **kw)


class EigenVideo(VoicedScene):
    VIDEO = "m03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.by_hand()     # 2
        self.power()       # 3
        self.deep()        # 4
        self.rotation()    # 5
        self.rope()        # 6
        self.relative()    # 7
        self.real()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        plane = NumberPlane(x_range=[-7, 7], y_range=[-4, 4], background_line_style={"stroke_opacity": 0.35})
        dirs = [(1, 0), (0, 1), (1, 0.5), (-0.5, 1), (1, 1), (1, -1)]
        cols = [GREY_B, GREY_B, GREY_B, GREY_B, YELLOW, GOLD]
        vecs = VGroup(*[arrow(plane, np.array(d) / np.linalg.norm(d) * 1.2, c) for d, c in zip(dirs, cols)])
        lines = VGroup(*[DashedLine(plane.c2p(*(-4 * np.array(d))), plane.c2p(*(4 * np.array(d))), color=c, stroke_opacity=0.5)
                         for d, c in zip([(1, 1), (1, -1)], [YELLOW, GOLD])])
        self.play(Create(plane), FadeIn(vecs), run_time=0.8)
        self.at("turned")
        self.play(ApplyMatrix(A, vecs), ApplyMatrix(A, plane), run_time=1.6)
        self.at("stretched")
        self.play(Create(lines), Indicate(vecs[4]), Indicate(vecs[5]), run_time=0.8)
        t = Text("eigenvectors: only stretched", font_size=30, color=YELLOW).to_edge(DOWN, buff=0.5)
        t.add_background_rectangle(opacity=0.8)
        self.at("eigenvectors")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def by_hand(self):
        self.section(2)
        self.clear_stage()
        plane = NumberPlane(x_range=[-2, 4], y_range=[-2, 4], x_length=5.6, y_length=5.6,
                            background_line_style={"stroke_opacity": 0.35}).move_to([-3.2, -0.3, 0])
        mt = Text("A = [2 1]\n    [1 2]", font=MONO, font_size=28, line_spacing=0.8).move_to([3.0, 2.6, 0])
        self.at("matrix")
        self.play(Create(plane), FadeIn(mt), run_time=0.6)
        rows = VGroup()
        v1 = arrow(plane, (1, 1), YELLOW)
        self.at("vector")
        self.play(GrowArrow(v1), run_time=0.4)
        self.at("3")
        self.play(Transform(v1, arrow(plane, (3, 3), YELLOW)), run_time=0.7)
        rows.add(Text("A(1, 1) = (3, 3)    λ = 3", font=MONO, font_size=24, color=YELLOW))
        rows[-1].move_to([3.0, 1.2, 0])
        self.play(FadeIn(rows[-1]), run_time=0.3)
        v2 = arrow(plane, (1, -1), GOLD)
        self.at("minus")
        self.play(GrowArrow(v2), run_time=0.4)
        rows.add(Text("A(1, −1) = (1, −1)  λ = 1", font=MONO, font_size=24, color=GOLD).next_to(rows[-1], DOWN, buff=0.35, aligned_edge=LEFT))
        self.at("unchanged")
        self.play(Indicate(v2), FadeIn(rows[-1]), run_time=0.5)
        v3 = arrow(plane, (1, 0), RED_B)
        self.at("but")
        self.play(GrowArrow(v3), run_time=0.4)
        self.at("2")
        self.play(Transform(v3, arrow(plane, (2, 1), RED_B)), run_time=0.7)
        rows.add(Text("A(1, 0) = (2, 1)    turned", font=MONO, font_size=24, color=RED_B).next_to(rows[-1], DOWN, buff=0.35, aligned_edge=LEFT))
        self.at("turned")
        self.play(FadeIn(rows[-1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def power(self):
        self.section(3)
        self.clear_stage()
        c = np.array([-3.2, -0.2, 0])
        r = 2.6
        circ = Circle(radius=r, color=GREY_D).move_to(c)
        tgt = DashedLine(c - r * 1.15 * np.array([1, 1, 0]) / np.sqrt(2), c + r * 1.15 * np.array([1, 1, 0]) / np.sqrt(2),
                         color=YELLOW, stroke_opacity=0.6)
        tl = Text("(1, 1)", font_size=22, color=YELLOW).next_to(tgt.get_end(), UR, buff=0.05)
        steps = R["power_hand"]

        def vec(k):
            v = steps[k]["v"]
            return Arrow(c, c + r * np.array([v[0], v[1], 0]), buff=0, color=RED_B, stroke_width=6)

        cur = vec(0)
        self.at("multiply")
        self.play(Create(circ), Create(tgt), FadeIn(tl), GrowArrow(cur), run_time=0.7)
        hdr = Text("step   angle to (1, 1)", font=MONO, font_size=22, color=GREY_B).move_to([3.1, 2.6, 0])
        self.play(FadeIn(hdr), run_time=0.3)
        rows = VGroup()
        cues = ["45", "18", "6", "2", "under"]
        for k in range(5):
            row = Text(f"{k:>3}    {steps[k]['angle_deg']:7.2f}°", font=MONO, font_size=24).move_to([3.1, 1.9 - 0.55 * k, 0])
            rows.add(row)
            self.at(cues[k])
            if k == 0:
                self.play(FadeIn(row), run_time=0.3)
            else:
                self.play(Transform(cur, vec(k)), FadeIn(row), run_time=0.45)
        note = Text("each step: error ÷ 3  (= λ₁ / λ₂)", font_size=22, color=YELLOW).move_to([3.1, -1.3, 0])
        self.at("divides")
        self.play(FadeIn(note), run_time=0.4)
        pi = Text("power iteration → the largest eigenvector", font_size=22, color=GREEN_B).move_to([3.1, -2.3, 0])
        self.at("power")
        self.play(FadeIn(pi), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def deep(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, 50, 10], y_range=[-3, 3, 1], x_length=9.5, y_length=5.0, tips=False,
                  axis_config={"color": GREY_B, "include_numbers": False}).move_to([-1.5, -0.3, 0])
        xl = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(v, -3), DOWN, buff=0.12) for v in range(0, 51, 10)])
        yl = VGroup(*[Text(lab, font_size=18, color=GREY_B).next_to(ax.c2p(0, e), LEFT, buff=0.12)
                      for e, lab in [(-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10"), (2, "100"), (3, "1000")]])
        xt = Text("layer", font_size=20, color=GREY_B).next_to(ax, DOWN, buff=0.5)
        yt = Text("length", font_size=20, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.at("50")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.7)
        curves = {}
        for s, col in (("0.9", BLUE_C), ("1.0", GREY_A), ("1.1", RED_C)):
            ys = np.log10(R["deep"][s])
            curves[s] = (VMobject(color=col, stroke_width=4).set_points_as_corners([ax.c2p(i, y) for i, y in enumerate(ys)]),
                         Text(f"scale {s}: {R['deep'][s][-1]:.3g}", font_size=22, color=col).next_to(ax.c2p(50, ys[-1]), RIGHT, buff=0.15))
        self.at("9")
        self.play(Create(curves["0.9"][0]), run_time=1.2)
        self.at("200th")
        self.play(FadeIn(curves["0.9"][1]), run_time=0.3)
        self.at("grows")
        self.play(Create(curves["1.1"][0]), run_time=1.2)
        self.play(FadeIn(curves["1.1"][1]), run_time=0.3)
        self.at("near")
        self.play(Create(curves["1.0"][0]), FadeIn(curves["1.0"][1]), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def rotation(self):
        self.section(5)
        self.clear_stage()
        plane = NumberPlane(x_range=[-2, 2], y_range=[-2, 2], x_length=5, y_length=5,
                            background_line_style={"stroke_opacity": 0.3}).move_to([-3.4, -0.3, 0])
        circ = Circle(radius=plane.x_length / 4, color=GREY_D).move_to(plane.c2p(0, 0))
        vs = VGroup(*[arrow(plane, (np.cos(a), np.sin(a)), c) for a, c in zip((0.3, 1.6, 3.4), (BLUE_C, GREEN_C, GOLD))])
        self.at("rotation")
        self.play(Create(plane), Create(circ), FadeIn(vs), run_time=0.6)
        self.play(Rotate(vs, angle=PI / 6, about_point=plane.c2p(0, 0)), run_time=0.7)
        self.play(Rotate(vs, angle=PI / 6, about_point=plane.c2p(0, 0)), run_time=0.7)
        ev = R["rotation"]["eigenvalues"]
        t1 = Text("rotation by 30°", font_size=26).move_to([3.2, 2.2, 0])
        t2 = Text(f"eigenvalues  {ev[0][0]:.3f} ± {abs(ev[0][1]):.3f} i", font=MONO, font_size=24, color=YELLOW).move_to([3.2, 1.2, 0])
        self.at("complex")
        self.play(FadeIn(t1), FadeIn(t2), run_time=0.5)
        t3 = Text("size = 1.000  →  lengths never change", font=MONO, font_size=22, color=GREEN_B).move_to([3.2, 0.2, 0])
        self.at("size")
        self.play(FadeIn(t3), run_time=0.4)
        self.at("however")
        self.play(Rotate(vs, angle=2 * PI / 3, about_point=plane.c2p(0, 0)), run_time=1.5)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def rope(self):
        self.section(6)
        self.clear_stage()
        rp = R["rope"]
        h = Text("rotary position embeddings (RoPE)", font_size=30).to_edge(UP, buff=0.5)
        self.at("rotary")
        self.play(FadeIn(h), run_time=0.4)
        periods = rp["periods"]
        dials, hands = VGroup(), VGroup()
        for i in range(32):
            ctr = np.array([-5.6 + (i % 16) * 0.75, 1.0 - (i // 16) * 1.6, 0])
            dials.add(Circle(radius=0.3, color=GREY_C, stroke_width=2).move_to(ctr))
            hands.add(Line(ctr, ctr + 0.28 * RIGHT, color=interpolate_color(RED_C, BLUE_C, i / 31), stroke_width=4))
        lab = Text("pair 1  (fastest)", font_size=16, color=RED_B).next_to(dials[0], UP, buff=0.12)
        lab2 = Text("pair 32  (slowest)", font_size=16, color=BLUE_B).next_to(dials[31], DOWN, buff=0.12)
        self.at("pair")
        self.play(FadeIn(dials, lag_ratio=0.02), FadeIn(hands, lag_ratio=0.02), FadeIn(lab), FadeIn(lab2), run_time=1.0)
        pos = ValueTracker(0)
        ctrs = [d.get_center() for d in dials]

        def upd(i):
            return lambda m: m.put_start_and_end_on(ctrs[i], ctrs[i] + 0.28 * np.array(
                [np.cos(2 * np.pi * pos.get_value() / periods[i]), np.sin(2 * np.pi * pos.get_value() / periods[i]), 0]))

        for i, hd in enumerate(hands):
            hd.add_updater(upd(i))
        pt = always_redraw(lambda: Text(f"position {pos.get_value():5.1f}", font=MONO, font_size=24, color=YELLOW).move_to([0, -2.3, 0]))
        self.add(pt)
        self.at("position")
        self.play(pos.animate.set_value(12), run_time=4.0, rate_func=linear)
        t = Text(f"Qwen2.5: {rp['pairs']} pairs per head · periods {rp['fastest_period_tokens']:.1f} to "
                 f"{rp['slowest_period_tokens'] / 1e6:.1f} million tokens", font_size=22).move_to([0, -3.1, 0])
        self.at("32")
        self.play(FadeIn(t), run_time=0.4)
        self.at("periods")
        self.play(pos.animate.set_value(40), run_time=3.0, rate_func=linear)
        for hd in hands:
            hd.clear_updaters()
        self.end_section()

    # ------------------------------------------------------------------ 7
    def relative(self):
        self.section(7)
        self.clear_stage()
        sc = R["rope"]["score_check"]
        t = Text("score = rotate(q, m) · rotate(k, n)  depends only on m − n", font_size=26).to_edge(UP, buff=0.8)
        self.at("distance")
        self.play(FadeIn(t), run_time=0.5)
        rows = VGroup(*[Text(f"m = {m:>4},  n = {n:>4}   →   {s:.5f}", font=MONO, font_size=28)
                        for (m, n), s in zip(sc["pairs"], sc["scores"])]).arrange(DOWN, buff=0.45).move_to([0, 0, 0])
        self.at("five")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.at("1")
        self.play(FadeIn(rows[1]), run_time=0.4)
        self.play(FadeIn(rows[2]), run_time=0.4)
        n = Text(f"|q| = {sc['norm_before']:.4f} before and after rotating to position 1000", font_size=20,
                 color=GREY_A).next_to(rows, DOWN, buff=0.6)
        self.at("same")
        self.play(*[Indicate(r[-7:], color=YELLOW) for r in rows], FadeIn(n), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def real(self):
        self.section(8)
        self.clear_stage()
        g = R["gpt2_cov"]
        est = g["estimates"][:20]
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 0.25, 0.05], x_length=4.2, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([-4.3, 0.3, 0])
        xl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 5, 10, 15, 20)])
        yl = VGroup(*[Text(f"{v:.2f}", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 0.1, 0.2)])
        hdr = Text("power iteration on GPT-2's embedding covariance (768 × 768)", font_size=24).to_edge(UP, buff=0.4)
        self.at("covariance")
        self.play(FadeIn(hdr), Create(ax), FadeIn(xl), FadeIn(yl), run_time=0.6)
        top = DashedLine(ax.c2p(0, g["top"]), ax.c2p(20, g["top"]), color=YELLOW, dash_length=0.08)
        curve = VMobject(color=RED_B, stroke_width=4).set_points_as_corners([ax.c2p(i + 1, v) for i, v in enumerate(est)])
        tl = Text(f"top eigenvalue {g['top']:.5f}", font_size=18, color=YELLOW).next_to(top, UP, buff=0.05).align_to(top, RIGHT)
        self.at("finds")
        self.play(Create(top), FadeIn(tl), Create(curve), run_time=1.2)
        s1 = Text(f"within 1e-6 after {g['steps_to_1e-6']} steps", font_size=20, color=GREEN_B).next_to(ax, DOWN, buff=0.45)
        self.at("10")
        self.play(FadeIn(s1), run_time=0.3)
        s2 = Text(f"λ₂ / λ₁ = {g['second']:.4f} / {g['top']:.4f} = {g['ratio']:.3f}", font_size=20).next_to(s1, DOWN, buff=0.2)
        self.at("half")
        self.play(FadeIn(s2), run_time=0.3)
        code, hl = code_panel(CODE, font_size=28, max_width=7.2)
        code.move_to([2.9, 0.0, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.at("code")
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[2])
        self.at("multiply")
        self.play(Create(hl), run_time=0.2)
        self.at("normalize")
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

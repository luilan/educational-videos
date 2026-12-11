"""Math for Machine Learning, Properly, episode 4 — The SVD.

Render from the repo root:  ./render.sh math-ml m04
Numbers: code/m04_svd/results.json (svd.py) and code/m04_svd/lora_results.json (lora.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m04_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 4"
HERE = Path(__file__).parent / "code/m04_svd"
R = json.loads((HERE / "results.json").read_text())
L = json.loads((HERE / "lora_results.json").read_text())
CODE = """U, S, Vt = np.linalg.svd(W, full_matrices=False)
W_k = (U[:, :k] * S[:k]) @ Vt[:k]     # best rank k

# LoRA: W stays frozen, A (in x r) and B (r x out) learn
y = x @ W + (x @ A) @ B"""


def svd_rotations():
    M = np.array(R["hand"]["M"])
    U, S, Vt = np.linalg.svd(M)
    if np.linalg.det(U) < 0:          # make both factors proper rotations (same product)
        U[:, 0] *= -1
        Vt[0] *= -1
    return U, S, Vt


class SVDVideo(VoicedScene):
    VIDEO = "m04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.by_hand()     # 2
        self.best_k()      # 3
        self.compress()    # 4
        self.finetune()    # 5
        self.lora()        # 6
        self.why()         # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        U, S, Vt = svd_rotations()
        steps = VGroup(*[Text(t, font_size=30, color=c) for t, c in
                         (("rotate", BLUE_C), ("stretch", YELLOW), ("rotate", GREEN_C))]).arrange(RIGHT, buff=0.9).to_edge(DOWN, buff=0.6)
        circ = Circle(radius=0.55, color=WHITE, stroke_width=4).move_to([0, 0.6, 0])
        mark = Line(circ.get_center(), circ.get_center() + 0.55 * RIGHT, color=RED_C, stroke_width=4)
        g = VGroup(circ, mark)
        self.play(Create(circ), Create(mark), run_time=0.5)
        about = circ.get_center()
        self.at("rotation")
        self.play(FadeIn(steps[0]), ApplyMatrix(Vt, g, about_point=about), run_time=0.7)
        self.at("stretch")
        self.play(FadeIn(steps[1]), ApplyMatrix(np.diag(S) * 0.5, g, about_point=about), run_time=0.7)
        self.at("another")
        self.play(FadeIn(steps[2]), ApplyMatrix(U, g, about_point=about), run_time=0.7)
        t = Text("the singular value decomposition  M = U S Vᵀ", font_size=28, color=YELLOW).to_edge(UP, buff=0.6)
        self.at("singular")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def by_hand(self):
        self.section(2)
        self.clear_stage()
        U, S, Vt = svd_rotations()
        plane = NumberPlane(x_range=[-7, 7], y_range=[-7, 7], x_length=6.6, y_length=6.6,
                            background_line_style={"stroke_opacity": 0.3}).move_to([-3.0, -0.2, 0])
        o = plane.c2p(0, 0)
        unit = plane.c2p(1, 0)[0] - o[0]
        circ = Circle(radius=unit, color=WHITE, stroke_width=4).move_to(o)
        v1 = Arrow(o, plane.c2p(*Vt[0]), buff=0, color=YELLOW, stroke_width=5)
        v2 = Arrow(o, plane.c2p(*Vt[1]), buff=0, color=ORANGE, stroke_width=5)
        g = VGroup(circ, v1, v2)
        mt = Text("M = [3 0]\n    [4 5]", font=MONO, font_size=28, line_spacing=0.8).move_to([3.4, 2.6, 0])
        self.at("matrix")
        self.play(Create(plane), FadeIn(mt), Create(circ), GrowArrow(v1), GrowArrow(v2), run_time=0.8)
        ell = circ.copy().apply_matrix(np.array(R["hand"]["M"]), about_point=o).set_color(GREY_B).set_stroke(opacity=0.6)
        self.at("ellipse")
        self.play(Create(ell), run_time=0.7)
        lines = VGroup()
        txt = [("1. turn (Vᵀ)", BLUE_C), (f"2. stretch ×{R['hand']['S'][0]:.2f}, ×{R['hand']['S'][1]:.2f}", YELLOW), ("3. turn (U)", GREEN_C)]
        for i, (s, c) in enumerate(txt):
            lines.add(Text(s, font_size=26, color=c).move_to([3.4, 1.2 - 0.7 * i, 0], aligned_edge=LEFT).shift(1.6 * LEFT))
        self.at("turn")
        self.play(FadeIn(lines[0]), ApplyMatrix(Vt, g, about_point=o), run_time=0.8)
        self.at("stretch")
        self.play(FadeIn(lines[1]), ApplyMatrix(np.diag(S), g, about_point=o), run_time=0.9)
        self.at("second")
        self.play(FadeIn(lines[2]), ApplyMatrix(U, g, about_point=o), run_time=0.8)
        sv = Text("singular values = the stretch factors", font_size=24, color=YELLOW).move_to([3.3, -1.4, 0])
        self.at("factors")
        self.play(FadeIn(sv), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def best_k(self):
        self.section(3)
        self.clear_stage()
        om = R["one_matrix"]
        sig = np.array(om["sigma"])
        ax = Axes(x_range=[0, 768, 128], y_range=[0, float(sig[0]) * 1.05, 10], x_length=6.0, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([-3.2, 0.3, 0])
        xl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 256, 512, 768)])
        ttl = Text("singular values of GPT-2's layer-5 MLP matrix (768 × 3072)", font_size=22).to_edge(UP, buff=0.5)
        curve = VMobject(color=YELLOW, stroke_width=3).set_points_as_corners([ax.c2p(i, s) for i, s in enumerate(sig)])
        self.at("approximate")
        self.play(FadeIn(ttl), Create(ax), FadeIn(xl), Create(curve), run_time=1.0)
        k = 256
        kept = Polygon(*([ax.c2p(0, 0)] + [ax.c2p(i, s) for i, s in enumerate(sig[:k + 1])] + [ax.c2p(k, 0)]),
                       stroke_width=0, fill_color=GREEN_C, fill_opacity=0.35)
        drop = Polygon(*([ax.c2p(k, 0)] + [ax.c2p(i, s) for i, s in enumerate(sig) if i >= k] + [ax.c2p(767, 0)]),
                       stroke_width=0, fill_color=RED_C, fill_opacity=0.35)
        kl = Text("keep k", font_size=20, color=GREEN_B).move_to(ax.c2p(120, sig[0] * 0.35))
        dl = Text("drop", font_size=20, color=RED_B).move_to(ax.c2p(500, sig[0] * 0.35))
        self.at("keep")
        self.play(FadeIn(kept), FadeIn(kl), run_time=0.5)
        self.at("drop")
        self.play(FadeIn(drop), FadeIn(dl), run_time=0.5)
        ey = Text("error = √(Σ dropped σ²)   (Eckart–Young)", font_size=22, color=GREY_A).move_to([3.3, 2.2, 0])
        self.at("exactly")
        self.play(FadeIn(ey), run_time=0.4)
        rows = {r_["k"]: r_ for r_ in om["rows"]}
        tbl = VGroup(Text("rank     SVD   random", font=MONO, font_size=22, color=GREY_B),
                     *[Text(f"{kk:>4}   {rows[kk]['svd_err'] * 100:4.0f}%   {rows[kk]['random_err'] * 100:4.0f}%", font=MONO,
                            font_size=22, color=YELLOW if kk == 256 else WHITE) for kk in (64, 256, 512)]
                     ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.3, 0.3, 0])
        self.at("256")
        self.play(FadeIn(tbl[:3]), run_time=0.5)
        self.at("random")
        self.play(FadeIn(tbl[3]), Indicate(tbl[2]), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def compress(self):
        self.section(4)
        self.clear_stage()
        c = R["compress"]
        rows = [r_ for r_ in c["rows"] if r_["k"] <= 512]
        ax = Axes(x_range=[0, 1, 0.25], y_range=[1, 4, 1], x_length=7.0, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B}).move_to([-1.0, -0.2, 0])
        xl = VGroup(*[Text(f"{int(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(v, 1), DOWN, buff=0.1) for v in (0, 0.25, 0.5, 0.75, 1)])
        yl = VGroup(*[Text(f"{10 ** e:,}", font_size=16, color=GREY_B).next_to(ax.c2p(0, e), LEFT, buff=0.1) for e in (1, 2, 3, 4)])
        xt = Text("share of the MLP parameters kept", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        yt = Text("perplexity on Shakespeare (log)", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.15).align_to(ax, LEFT)
        self.at("shrink")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.6)
        base = DashedLine(ax.c2p(0, np.log10(c["base_ppl"])), ax.c2p(1, np.log10(c["base_ppl"])), color=GREEN_C)
        bl = Text(f"full model: {c['base_ppl']:.0f}", font_size=20, color=GREEN_B).next_to(base, UP, buff=0.08).align_to(base, RIGHT)
        dots = VGroup(*[Dot(ax.c2p(r_["params_share"], np.log10(r_["ppl"])), color=RED_C, radius=0.08) for r_ in rows])
        line = VMobject(color=RED_C, stroke_width=3).set_points_as_corners([d.get_center() for d in dots])
        labs = VGroup(*[Text(f"rank {r_['k']}: {r_['ppl']:,.0f}", font_size=16, color=RED_B).next_to(d, UR, buff=0.05)
                        for r_, d in zip(rows, dots)])
        self.at("256")
        self.play(Create(base), FadeIn(bl), FadeIn(dots), Create(line), run_time=0.8)
        self.at("2")
        self.play(FadeIn(labs[3]), Indicate(dots[3]), run_time=0.5)
        self.at("512")
        self.play(FadeIn(labs[5]), Indicate(dots[5]), run_time=0.5)
        t = Text("trained weights are not low rank", font_size=26, color=YELLOW).move_to([3.4, 2.9, 0])
        self.at("trained")
        self.play(FadeIn(t), FadeIn(VGroup(labs[0], labs[4])), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def finetune(self):
        self.section(5)
        self.clear_stage()
        full = L["rows"][0]
        h = Text("fine-tune GPT-2 on Shakespeare (150 steps)", font_size=28).to_edge(UP, buff=0.7)
        self.at("finetune")
        self.play(FadeIn(h), run_time=0.4)
        p = Text(f"all {full['trainable'] / 1e6:.0f} million weights updated", font_size=24, color=GREY_A).next_to(h, DOWN, buff=0.3)
        self.at("124")
        self.play(FadeIn(p), run_time=0.3)
        y0, sc = -2.6, 0.9
        b1 = Rectangle(width=1.6, height=full["before"] * sc, fill_color=GREY_C, fill_opacity=0.9, stroke_width=0).move_to([-1.5, y0, 0], aligned_edge=DOWN)
        b2 = Rectangle(width=1.6, height=full["after"] * sc, fill_color=BLUE_C, fill_opacity=0.9, stroke_width=0).move_to([1.5, y0, 0], aligned_edge=DOWN)
        l1 = Text(f"before\n{full['before']:.2f}", font_size=22, line_spacing=0.9).next_to(b1, UP, buff=0.1)
        l2 = Text(f"after\n{full['after']:.2f}", font_size=22, line_spacing=0.9, color=BLUE_B).next_to(b2, UP, buff=0.1)
        yl = Text("held-out loss", font_size=20, color=GREY_B).move_to([-4.5, -1.0, 0])
        self.at("loss")
        self.play(GrowFromEdge(b1, DOWN), FadeIn(l1), FadeIn(yl), run_time=0.5)
        self.at("3")
        self.play(GrowFromEdge(b2, DOWN), FadeIn(l2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def lora(self):
        self.section(6)
        self.clear_stage()
        W = VGroup(Square(side_length=2.2, color=GREY_C, fill_opacity=0.25), Text("W\nfrozen", font_size=22, line_spacing=0.9, color=GREY_B))
        plus = Text("+", font_size=40)
        A = VGroup(Rectangle(width=0.3, height=2.2, color=YELLOW, fill_opacity=0.4), Text("A", font_size=22, color=YELLOW))
        A[1].next_to(A[0], LEFT, buff=0.1)
        B = VGroup(Rectangle(width=2.2, height=0.3, color=YELLOW, fill_opacity=0.4), Text("B", font_size=22, color=YELLOW))
        B[1].next_to(B[0], UP, buff=0.1)
        diag = VGroup(W, plus, A, B).arrange(RIGHT, buff=0.35).move_to([-3.3, 1.0, 0])
        B.align_to(A, UP)
        cap = Text("rank r change: A is in × r, B is r × out", font_size=20, color=GREY_A).next_to(diag, DOWN, buff=0.3)
        self.at("freezes")
        self.play(FadeIn(W), run_time=0.4)
        self.at("thin")
        self.play(FadeIn(plus), FadeIn(A), FadeIn(B), FadeIn(cap), run_time=0.6)
        rows = {(r_["mode"], r_["r"]): r_ for r_ in L["rows"]}
        hdr = Text("            trained    loss   gain", font=MONO, font_size=22, color=GREY_B)
        full = rows[("full", None)]
        r1, r8 = rows[("lora", 1)], rows[("lora", 8)]

        def line(name, r_, col):
            n = r_["trainable"]
            ns = f"{n / 1e6:.0f}M" if n > 5e6 else f"{n / 1e3:.0f}k"
            return Text(f"{name:<10}{ns:>9}   {r_['after']:.2f}   {r_['gain_share'] * 100:3.0f}%", font=MONO, font_size=22, color=col)

        tbl = VGroup(hdr, line("full", full, BLUE_B), line("LoRA r=1", r1, YELLOW), line("LoRA r=8", r8, YELLOW)
                     ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([0.2, -2.0, 0])
        self.play(FadeIn(tbl[:2]), run_time=0.4)
        self.at("1")
        self.play(FadeIn(tbl[2]), run_time=0.4)
        self.at("8")
        self.play(FadeIn(tbl[3]), run_time=0.4)
        ps = Text(f"{r8['param_share'] * 100:.1f}% of the parameters", font_size=24, color=GREEN_B).move_to([3.6, 1.0, 0])
        self.at("half")
        self.play(FadeIn(ps), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def why(self):
        self.section(7)
        self.clear_stage()
        d = L["full_delta_h5_c_fc"]
        h = Text("share held by the top singular directions (layer-5 MLP matrix)", font_size=24).to_edge(UP, buff=0.6)
        self.at("svd")
        self.play(FadeIn(h), run_time=0.4)
        y0, H = -2.4, 4.0
        specs = [("top 8", d["top8"], d["weight_top8"], -2.6), ("top 64", d["top64"], d["weight_top64"], 2.6)]
        bars_c, bars_w = VGroup(), VGroup()
        for name, vc, vw, x in specs:
            bc = Rectangle(width=1.2, height=H * vc, fill_color=YELLOW, fill_opacity=0.9, stroke_width=0).move_to([x - 0.75, y0, 0], aligned_edge=DOWN)
            bw = Rectangle(width=1.2, height=H * vw, fill_color=GREY_C, fill_opacity=0.9, stroke_width=0).move_to([x + 0.75, y0, 0], aligned_edge=DOWN)
            bars_c.add(VGroup(bc, Text(f"{vc * 100:.0f}%", font_size=22, color=YELLOW).next_to(bc, UP, buff=0.1),
                              Text(name, font_size=20, color=GREY_B).move_to([x, y0 - 0.35, 0])))
            bars_w.add(VGroup(bw, Text(f"{vw * 100:.0f}%", font_size=22).next_to(bw, UP, buff=0.1)))
        leg = VGroup(VGroup(Square(0.25, fill_color=YELLOW, fill_opacity=0.9, stroke_width=0), Text("the fine-tune's change", font_size=20)).arrange(RIGHT, buff=0.15),
                     VGroup(Square(0.25, fill_color=GREY_C, fill_opacity=0.9, stroke_width=0), Text("the weight itself", font_size=20)).arrange(RIGHT, buff=0.15)
                     ).arrange(RIGHT, buff=0.8).next_to(h, DOWN, buff=0.35)
        self.at("eight")
        self.play(FadeIn(leg[0]), FadeIn(bars_c[0]), run_time=0.5)
        self.at("weight")
        self.play(FadeIn(leg[1]), FadeIn(bars_w[0]), run_time=0.5)
        self.at("lives")
        self.play(FadeIn(bars_c[1]), FadeIn(bars_w[1]), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("call")
        self.play(Create(hl), run_time=0.2)
        self.at("multiply")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("forward")
        self.play(highlight(hl, code, 4), run_time=0.2)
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

"""Math for Machine Learning, Properly, episode 6 — Derivatives as Linear Maps.

Render from the repo root:  ./render.sh math-ml m06
Numbers: code/m06_jacobians/results.json (jac.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m06_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 6"
R = json.loads((Path(__file__).parent / "code/m06_jacobians/results.json").read_text())
CODE = """from torch.func import vjp, jvp

loss, back = vjp(net, x)            # forward, keep a backward
grad = back(torch.tensor(1.0))[0]   # the whole gradient

_, dy = jvp(net, (x,), (d,))        # one direction d"""


def block(w, h, label, col, shape=None):
    r = Rectangle(width=w, height=h, color=col, fill_opacity=0.25)
    g = VGroup(r, Text(label, font_size=22, color=col).move_to(r))
    if shape:
        g.add(Text(shape, font=MONO, font_size=16, color=GREY_A).next_to(r, DOWN, buff=0.1))
    return g


class JacobianVideo(VoicedScene):
    VIDEO = "m06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.by_hand()     # 2
        self.layer()       # 3
        self.chain()       # 4
        self.order()       # 5
        self.measure()     # 6
        self.gpt2()        # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        fbox = block(2.2, 1.4, "f", BLUE_C)
        ins = VGroup(*[Arrow(LEFT * 1.6, ORIGIN, buff=0, stroke_width=3, color=GREY_B).shift(UP * (0.45 * i - 0.45)) for i in range(3)])
        ins.next_to(fbox, LEFT, buff=0.1)
        outs = VGroup(*[Arrow(ORIGIN, RIGHT * 1.6, buff=0, stroke_width=3, color=GREY_B).shift(UP * (0.6 * i - 0.3)) for i in range(2)])
        outs.next_to(fbox, RIGHT, buff=0.1)
        g = VGroup(ins, fbox, outs).move_to([0, 1.2, 0])
        lab = VGroup(Text("n numbers in", font_size=22, color=GREY_B).next_to(ins, LEFT, buff=0.2),
                     Text("m numbers out", font_size=22, color=GREY_B).next_to(outs, RIGHT, buff=0.2))
        self.play(FadeIn(g), FadeIn(lab), run_time=0.7)
        t1 = Text("derivative = an m × n matrix: the Jacobian", font_size=30, color=YELLOW).move_to([0, -0.8, 0])
        self.at("jacobian")
        self.play(FadeIn(t1), run_time=0.4)
        t2 = Text("backpropagation = multiplying Jacobians", font_size=26).next_to(t1, DOWN, buff=0.4)
        self.at("backpropagation")
        self.play(FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def by_hand(self):
        self.section(2)
        self.clear_stage()
        h = R["hand"]
        f = Text("f(x, y) = ( x²y ,  x + 3y )", font_size=30).move_to([0, 2.8, 0])
        self.at("f")
        self.play(FadeIn(f), run_time=0.4)
        J = h["J"]
        jt = Text(f"J at (1, 2) = [ {J[0][0]:g}  {J[0][1]:g} ]   ← gradient of x²y\n"
                  f"              [ {J[1][0]:g}  {J[1][1]:g} ]   ← gradient of x + 3y", font=MONO, font_size=24,
                  line_spacing=0.9).move_to([0, 1.3, 0])
        self.at("gradient")
        self.play(FadeIn(jt), run_time=0.6)
        s = h["step"]
        st = Text(f"step ({s[0]:g}, {s[1]:g})", font=MONO, font_size=24, color=GREY_A).move_to([0, 0.0, 0])
        self.at("step")
        self.play(FadeIn(st), run_time=0.3)
        pr = Text(f"J · step  = ({h['linear_change'][0]:.4f}, {h['linear_change'][1]:.4f})   predicted", font=MONO,
                  font_size=24, color=YELLOW).move_to([0, -1.0, 0])
        self.at("predicts")
        self.play(FadeIn(pr), run_time=0.4)
        tr = Text(f"f(p + step) − f(p) = ({h['exact_change'][0]:.4f}, {h['exact_change'][1]:.4f})   true", font=MONO,
                  font_size=24, color=GREEN_B).move_to([0, -1.8, 0])
        self.at("true")
        self.play(FadeIn(tr), run_time=0.4)
        n = Text("the Jacobian is the best linear map near the point", font_size=22, color=GREY_A).move_to([0, -2.9, 0])
        self.at("close")
        self.play(FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def layer(self):
        self.section(3)
        self.clear_stage()
        L = R["layer"]
        t = Text("y = tanh(W x + b)     4 outputs, 3 inputs", font_size=28).move_to([0, 2.8, 0])
        self.at("layer")
        self.play(FadeIn(t), run_time=0.4)
        f = Text("J = diag(1 − y²) · W", font=MONO, font_size=30, color=YELLOW).move_to([0, 1.8, 0])
        self.at("jacobian")
        self.play(FadeIn(f), run_time=0.4)
        Jf = np.array(L["J_formula"])
        grid = VGroup(*[Text(f"{v:+.3f}", font=MONO, font_size=22) for v in Jf.flatten()]).arrange_in_grid(4, 3, buff=(0.5, 0.2))
        br = VGroup(Text("[", font_size=90).next_to(grid, LEFT, buff=0.1), Text("]", font_size=90).next_to(grid, RIGHT, buff=0.1))
        VGroup(grid, br).move_to([-2.6, -0.8, 0])
        self.play(FadeIn(grid), FadeIn(br), run_time=0.5)
        c1 = Text(f"finite differences:  {L['fd_vs_formula']:.0e}", font=MONO, font_size=22, color=GREEN_B).move_to([3.2, -0.3, 0])
        c2 = Text(f"autograd:            {L['auto_vs_formula']:.0e}", font=MONO, font_size=22, color=GREEN_B).next_to(c1, DOWN, buff=0.3, aligned_edge=LEFT)
        hd = Text("largest difference from the formula", font_size=20, color=GREY_B).next_to(c1, UP, buff=0.3, aligned_edge=LEFT)
        self.at("wiggling")
        self.play(FadeIn(hd), FadeIn(c1), run_time=0.4)
        self.at("autograd")
        self.play(FadeIn(c2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def chain(self):
        self.section(4)
        self.clear_stage()
        J2 = block(2.4, 1.2, "J₂", GREEN_C, "2 × 4")
        dot = Text("·", font_size=48)
        J1 = block(1.8, 2.4, "J₁", BLUE_C, "4 × 3")
        eq = Text("=", font_size=40)
        J = block(1.8, 1.2, "J", YELLOW, "2 × 3")
        row = VGroup(J2, dot, J1, eq, J).arrange(RIGHT, buff=0.35).move_to([0, 1.2, 0])
        self.at("chain")
        self.play(FadeIn(J2), FadeIn(dot), FadeIn(J1), run_time=0.6)
        self.at("product")
        self.play(FadeIn(eq), FadeIn(J), run_time=0.5)
        chk = Text(f"product vs Jacobian of the composition: {R['chain']['product_vs_auto']:.0e}", font_size=22,
                   color=GREEN_B).next_to(row, DOWN, buff=0.5)
        self.at("three")
        self.play(FadeIn(chk), run_time=0.4)
        deep = VGroup(*[block(0.9, 0.9, f"J{i}", interpolate_color(BLUE_C, GREEN_C, (6 - i) / 5)) for i in range(6, 0, -1)]
                      ).arrange(RIGHT, buff=0.15).move_to([0, -2.0, 0])
        dl = Text("a deep network: one Jacobian per layer", font_size=22, color=GREY_A).next_to(deep, DOWN, buff=0.3)
        self.at("deep")
        self.play(FadeIn(deep, lag_ratio=0.1), FadeIn(dl), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def order(self):
        self.section(5)
        self.clear_stage()
        row = block(3.0, 0.3, " ", RED_C, "1 × 1000  (loss)")
        mats = VGroup(*[block(1.6, 1.6, f"J{i}", BLUE_C, "1000 × 1000") for i in (3, 2, 1)])
        chain = VGroup(row, *mats).arrange(RIGHT, buff=0.3).move_to([0, 1.3, 0])
        self.at("order")
        self.play(FadeIn(mats, lag_ratio=0.1), run_time=0.6)
        self.at("single")
        self.play(FadeIn(row), run_time=0.4)
        rev = Arrow(chain.get_corner(DL) + DOWN * 0.3, chain.get_corner(DR) + DOWN * 0.3, color=YELLOW, buff=0)
        rt = Text("reverse mode: row × matrix, row × matrix …  one pass", font_size=24, color=YELLOW).next_to(rev, DOWN, buff=0.15)
        self.at("backwards")
        self.play(GrowArrow(rev), run_time=0.6)
        self.at("reverse")
        self.play(FadeIn(rt), run_time=0.4)
        fw = Arrow(chain.get_corner(DR) + DOWN * 2.0, chain.get_corner(DL) + DOWN * 2.0, color=GREY_B, buff=0)
        ft = Text("forward mode: one pass per input number (1000)", font_size=24, color=GREY_B).next_to(fw, DOWN, buff=0.15)
        self.at("input")
        self.play(GrowArrow(fw), FadeIn(ft), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def measure(self):
        self.section(6)
        self.clear_stage()
        m = R["modes"]
        h = Text("full gradient of a network with 1000 inputs", font_size=28).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.4)
        W = 10.0
        x0 = -5.0
        b1 = Rectangle(width=max(W * m["reverse_s"] / m["forward_mode_s"], 0.03), height=0.7, fill_color=YELLOW, fill_opacity=0.9,
                       stroke_width=0).move_to([x0, 0.8, 0], aligned_edge=LEFT)
        b2 = Rectangle(width=W, height=0.7, fill_color=GREY_C, fill_opacity=0.9, stroke_width=0).move_to([x0, -0.8, 0], aligned_edge=LEFT)
        l1 = Text(f"reverse mode, 1 pass: {m['reverse_s'] * 1e3:.2f} ms", font_size=24, color=YELLOW).next_to(b1, UP, buff=0.15).align_to(b1, LEFT)
        l2 = Text(f"forward mode, 1000 passes: {m['forward_mode_s'] * 1e3:,.0f} ms", font_size=24).next_to(b2, UP, buff=0.15).align_to(b2, LEFT)
        self.at("half")
        self.play(FadeIn(b1), FadeIn(l1), run_time=0.4)
        self.at("forward")
        self.play(GrowFromEdge(b2, LEFT), FadeIn(l2), run_time=0.8)
        r = Text(f"{m['ratio']:,.0f}× slower · same gradient (difference {m['max_diff']:.0e})", font_size=24,
                 color=RED_B).move_to([0, -2.3, 0])
        self.at("2")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def gpt2(self):
        self.section(7)
        self.clear_stage()
        g = R["gpt2"]
        h = Text(f"GPT-2: {g['params']:,} partial derivatives", font_size=28).to_edge(UP, buff=0.8)
        self.at("124")
        self.play(FadeIn(h), run_time=0.4)
        sc = 8.0 / g["forward_backward_s"]
        x0 = -4.6
        b1 = Rectangle(width=sc * g["forward_s"], height=0.7, fill_color=BLUE_C, fill_opacity=0.9, stroke_width=0).move_to([x0, 1.0, 0], aligned_edge=LEFT)
        b2 = Rectangle(width=sc * g["forward_backward_s"], height=0.7, fill_color=YELLOW, fill_opacity=0.9, stroke_width=0).move_to([x0, -0.4, 0], aligned_edge=LEFT)
        l1 = Text(f"forward: {g['forward_s']:.2f} s", font_size=22).next_to(b1, RIGHT, buff=0.2)
        l2 = Text(f"forward + backward: {g['forward_backward_s']:.2f} s", font_size=22, color=YELLOW).next_to(b2, DOWN, buff=0.15).align_to(b2, LEFT)
        cap = Text(f"{g['tokens']} tokens", font_size=18, color=GREY_B).next_to(b1, UP, buff=0.15).align_to(b1, LEFT)
        self.at("18")
        self.play(GrowFromEdge(b1, LEFT), FadeIn(l1), FadeIn(cap), run_time=0.5)
        self.at("59")
        self.play(GrowFromEdge(b2, LEFT), FadeIn(l2), run_time=0.6)
        r = Text(f"every partial derivative for {g['ratio']:.1f}× one forward pass", font_size=24, color=GREEN_B).move_to([0, -1.9, 0])
        self.at("three")
        self.play(FadeIn(r), run_time=0.4)
        fm = Text(f"forward mode: {g['params'] / 1e6:.0f} million passes ≈ {g['forward_mode_estimate_days']:.0f} days", font_size=24,
                  color=RED_B).move_to([0, -2.8, 0])
        self.at("250")
        self.play(FadeIn(fm), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=28)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[2])
        self.at("vjp")
        self.play(Create(hl), run_time=0.2)
        self.at("call")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.at("jvp")
        self.play(highlight(hl, code, 5), run_time=0.2)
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

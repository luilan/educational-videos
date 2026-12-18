"""Train Your Own LLM, episode 8 — Scaling on a Budget.

Render from the repo root:  ./render.sh train-llm t08
Numbers: code/t08_scaling/fit.json (fit.py over the nine runs).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t08_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 8"
F = json.loads((Path(__file__).parent / "code/t08_scaling/fit.json").read_text())
RUNS = {r["name"]: r for r in F["runs"]}
WIDTHS = [256, 384, 512]
STEPS = [1000, 2000, 4000]
COLS = {256: BLUE_C, 384: GREEN_C, 512: YELLOW}
CODE = """def law(p, N, D):
    E, A, B, a, b = p
    return E + A / N**a + B / D**b

p = least_squares(lambda p: law(p, N, D) - L, x0).x
day_tokens = speed(N) * 86400
best = min(sizes, key=lambda n: law(p, n, day_tokens(n)))"""


def run(w, s):
    return RUNS[f"d{w}_s{s}"]


class ScalingVideo(VoicedScene):
    VIDEO = "t08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.grid()        # 2-3
        self.equal()       # 4
        self.law()         # 5
        self.speed()       # 6
        self.day()         # 7
        self.decision()    # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = Text("bigger model?", font_size=36, color=YELLOW).move_to([-3, 0.6, 0])
        b = Text("more data?", font_size=36, color=BLUE_B).move_to([3, 0.6, 0])
        self.at("bigger")
        self.play(FadeIn(a), run_time=0.3)
        self.at("more")
        self.play(FadeIn(b), run_time=0.3)
        t = Text("measure it: our own scaling law", font_size=28).move_to([0, -1.2, 0])
        self.at("measured")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def grid(self):
        self.section(2)
        self.clear_stage()
        h = Text("test loss after training", font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        x0, y0, dx, dy = -2.0, 1.2, 2.6, 1.1
        heads = VGroup(*[Text(f"{run(256, s)['D'] / 1e6:.1f}M tokens", font_size=20, color=GREY_B).move_to([x0 + dx * j, y0 + 0.9, 0]) for j, s in enumerate(STEPS)])
        rows = VGroup(*[Text(f"{run(w, 1000)['N'] / 1e6:.1f}M params", font_size=20, color=COLS[w]).move_to([x0 - 2.6, y0 - dy * i, 0]) for i, w in enumerate(WIDTHS)])
        cells = {}
        for i, w in enumerate(WIDTHS):
            for j, s in enumerate(STEPS):
                cells[(w, s)] = Text(f"{run(w, s)['L']:.2f}", font=MONO, font_size=30).move_to([x0 + dx * j, y0 - dy * i, 0])
        self.at("three")
        self.play(FadeIn(rows), run_time=0.4)
        self.at("budgets")
        self.play(FadeIn(heads), run_time=0.4)
        self.at("nine")
        self.play(FadeIn(VGroup(*cells.values()), lag_ratio=0.1), run_time=1.0)
        self.end_section()

        self.section(3)
        ra = Arrow([x0 + dx * 2 + 1.0, y0, 0], [x0 + dx * 2 + 1.0, y0 - 2 * dy, 0], color=GREEN_C, buff=0)
        rl = Text("bigger\n→ lower", font_size=18, color=GREEN_C, line_spacing=0.9).next_to(ra, RIGHT, buff=0.1)
        ca = Arrow([x0, y0 - 2 * dy - 0.7, 0], [x0 + 2 * dx, y0 - 2 * dy - 0.7, 0], color=BLUE_C, buff=0)
        cl = Text("more data → lower", font_size=18, color=BLUE_C).next_to(ca, DOWN, buff=0.1)
        self.at("bigger")
        self.play(GrowArrow(ra), FadeIn(rl), run_time=0.4)
        self.at("size")
        self.play(GrowArrow(ca), FadeIn(cl), run_time=0.4)
        self.at("3")
        self.play(Indicate(cells[(256, 1000)]), run_time=0.5)
        self.at("91")
        self.play(Indicate(cells[(512, 4000)], color=YELLOW), run_time=0.5)
        self.cells = cells
        self.end_section()

    # ------------------------------------------------------------------ 4
    def equal(self):
        self.section(4)
        diag = [(256, 4000), (384, 2000), (512, 1000)]
        boxes = VGroup(*[SurroundingRectangle(self.cells[k], color=RED_C, buff=0.12) for k in diag])
        t = Text("same compute ≈ 4 × 10¹⁴ operations", font_size=22, color=RED_B).to_edge(DOWN, buff=1.0)
        self.at("compute")
        self.play(Create(boxes), FadeIn(t), run_time=0.6)
        for k, cue in zip(diag, ("small", "medium", "big")):
            self.at(cue)
            self.play(Indicate(self.cells[k], color=RED_B), run_time=0.4)
        w = Text("here, more data beats more parameters", font_size=24, color=YELLOW).to_edge(DOWN, buff=0.4)
        self.at("beats")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def law(self):
        self.section(5)
        self.clear_stage()
        f = F["fit"]
        t = Text("loss = floor + A / parameters^α + B / tokens^β", font_size=30, color=YELLOW).move_to([0, 2.2, 0])
        c = Text("(the Chinchilla form, Hoffmann et al. 2022)", font_size=18, color=GREY_B).next_to(t, DOWN, buff=0.15)
        self.at("chinchilla")
        self.play(FadeIn(t), FadeIn(c), run_time=0.4)
        ax = Axes(x_range=[1.8, 3.1, 0.2], y_range=[1.8, 3.1, 0.2], x_length=4.2, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B}).move_to([-3.0, -1.2, 0])
        lab = VGroup(Text("measured", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.1),
                     Text("formula", font_size=16, color=GREY_B).rotate(PI / 2).next_to(ax, LEFT, buff=0.1))
        diag = DashedLine(ax.c2p(1.8, 1.8), ax.c2p(3.1, 3.1), color=GREY_C)
        pts = VGroup()
        for r in F["runs"]:
            pred = f["E"] + f["A"] / r["N"] ** f["alpha"] + f["B"] / r["D"] ** f["beta"]
            pts.add(Dot(ax.c2p(r["L"], pred), color=COLS[r["d"]], radius=0.07))
        self.at("matches")
        self.play(Create(ax), FadeIn(lab), Create(diag), FadeIn(pts, lag_ratio=0.1), run_time=0.8)
        e = Text(f"average error {f['rms_error']:.3f}", font_size=22).move_to([2.6, -0.2, 0])
        x = Text(f"α = {f['alpha']:.2f}   β = {f['beta']:.2f}", font=MONO, font_size=26, color=YELLOW).move_to([2.6, -1.0, 0])
        self.play(FadeIn(e), run_time=0.3)
        self.at("rate")
        self.play(FadeIn(x), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def speed(self):
        self.section(6)
        self.clear_stage()
        g = F["speed"]["exponent"]
        t = Text(f"tokens per second ∝ parameters^{g:.2f}", font=MONO, font_size=30).move_to([0, 0.8, 0])
        s = Text(f"10× bigger → {10 ** (-g):.1f}× fewer tokens per second", font_size=28, color=YELLOW).move_to([0, -0.4, 0])
        self.at("ingredient")
        self.play(FadeIn(t), run_time=0.4)
        self.at("fewer")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def day(self):
        self.section(7)
        self.clear_stage()
        day = F["one_day"]
        ax = Axes(x_range=[np.log10(2e6), np.log10(6e7), 0.5], y_range=[1.0, 1.6, 0.1], x_length=8.5, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B}).move_to([-1.0, -0.4, 0])
        xl = VGroup(*[Text(f"{v / 1e6:g}M", font_size=16, color=GREY_B).next_to(ax.c2p(np.log10(v), 1.0), DOWN, buff=0.1) for v in (2e6, 5e6, 1e7, 2e7, 5e7)])
        yl = VGroup(*[Text(f"{v:.1f}", font_size=16, color=GREY_B).next_to(ax.c2p(np.log10(2e6), v), LEFT, buff=0.1) for v in (1.0, 1.2, 1.4, 1.6)])
        xt = Text("model size (parameters)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.4)
        yt = Text("predicted test loss after one day", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.at("together")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), FadeIn(yt), run_time=0.5)
        c = VMobject(color=YELLOW, stroke_width=4).set_points_smoothly([ax.c2p(np.log10(x["N"]), x["pred_loss"]) for x in day])
        self.at("two")
        self.play(Create(c), run_time=2.0)
        b = F["best_one_day"]
        bd = Dot(ax.c2p(np.log10(b["N"]), b["pred_loss"]), color=RED_C, radius=0.1)
        bl = Text(f"best: {b['N'] / 1e6:.1f}M, {b['pred_loss']:.2f}", font_size=20, color=RED_B).next_to(bd, UP, buff=0.15)
        self.at("best")
        self.play(FadeIn(bd), FadeIn(bl), run_time=0.3)
        band = Rectangle(width=ax.c2p(np.log10(5e7), 1)[0] - ax.c2p(np.log10(2e7), 1)[0], height=4.4, fill_color=GREEN_C,
                         fill_opacity=0.12, stroke_width=0).move_to([(ax.c2p(np.log10(5e7), 1)[0] + ax.c2p(np.log10(2e7), 1)[0]) / 2, ax.get_center()[1], 0])
        self.at("flat")
        self.play(FadeIn(band), run_time=0.4)
        w = Text("extrapolated: we measured\nonly up to 16M tokens", font_size=18, color=RED_B, line_spacing=0.9).move_to([1.2, 1.4, 0])
        self.at("extrapolates")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def decision(self):
        self.section(8)
        self.clear_stage()
        rows = VGroup(Text("the big run: 22.5M parameters", font_size=36, color=YELLOW),
                      Text("640 wide × 4 layers, 10 heads", font_size=28),
                      Text("≈ 3,000 tokens/s · ~1 day · ~250M tokens", font_size=26, color=GREY_A)).arrange(DOWN, buff=0.45)
        self.at("22")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.at("640")
        self.play(FadeIn(rows[1]), run_time=0.3)
        self.at("training")
        self.play(FadeIn(rows[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[4])
        self.at("squares")
        self.play(Create(hl), run_time=0.2)
        self.at("evaluate")
        self.play(highlight(hl, code, 6), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

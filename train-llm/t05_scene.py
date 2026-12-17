"""Train Your Own LLM, episode 5 — Sizing the Model.

Render from the repo root:  ./render.sh train-llm t05
Numbers: code/t05_sizing/{sizing.json, run_<shape>.json}, code/tinyllm/encode_meta.json.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t05_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 5"
HERE = Path(__file__).parent / "code"
SZ = json.loads((HERE / "t05_sizing/sizing.json").read_text())
RUNS = {k: json.loads((HERE / f"t05_sizing/run_{k}.json").read_text()) for k in SZ}
META = json.loads((HERE / "tinyllm/encode_meta.json").read_text())
SHAPES = ["wide-shallow", "balanced", "narrow-deep"]
COLS = {"wide-shallow": YELLOW, "balanced": BLUE_C, "narrow-deep": GREEN_C}
PART_COLS = {"MLP": BLUE_C, "attention": GREEN_C, "vocabulary table": GOLD, "positions": GREY_B, "norms": RED_C}
CODE = """n = lambda m: sum(p.numel() for p in m.parameters())
attention = sum(n(b.qkv) + n(b.proj) for b in blocks)
mlp = sum(n(b.fc) + n(b.out) for b in blocks)
vocabulary = n(model.tok)
train_bytes = 16 * n(model)"""


def loss_at(k, step):
    return min(RUNS[k]["curve"], key=lambda c: abs(c["step"] - step))["valid_loss"]


class SizingVideo(VoicedScene):
    VIDEO = "t05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.anatomy()     # 2
        self.memory()      # 3
        self.speed()       # 4
        self.race()        # 5-7
        self.context()     # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def stack(self, k, x, w, h_layer, n):
        return VGroup(*[Rectangle(width=w, height=h_layer, color=COLS[k], fill_opacity=0.3, stroke_width=2) for _ in range(n)]
                      ).arrange(UP, buff=0.05).move_to([x, 0, 0], aligned_edge=DOWN).shift(DOWN * 1.6)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        w = self.stack("wide-shallow", -3, 3.0, 0.45, 4)
        d = self.stack("narrow-deep", 3, 1.5, 0.18, 16)
        self.at("wide")
        self.play(FadeIn(w, lag_ratio=0.1), run_time=0.6)
        self.at("narrow")
        self.play(FadeIn(d, lag_ratio=0.05), run_time=0.6)
        t = Text("~15 million parameters: how to spend them?", font_size=28, color=YELLOW).to_edge(UP, buff=0.8)
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def anatomy(self):
        self.section(2)
        self.clear_stage()
        cues = ["512", "384", "256"]
        for i, (k, cue) in enumerate(zip(SHAPES, cues)):
            r = SZ[k]
            y = 1.6 - 1.5 * i
            x = -3.4
            bar = VGroup()
            for part in ("MLP", "attention", "vocabulary table", "positions", "norms"):
                wdt = 8.0 * r["parts"][part] / 16e6
                if wdt < 0.01:
                    continue
                rect = Rectangle(width=wdt, height=0.55, fill_color=PART_COLS[part], fill_opacity=0.85, stroke_width=0).move_to([x, y, 0], aligned_edge=LEFT)
                bar.add(rect)
                x += wdt
            c = r["config"]
            lab = Text(f"{k}: {c['d']} wide × {c['layers']} layers, {r['params'] / 1e6:.1f}M", font_size=20, color=COLS[k]).next_to([-3.4, y, 0], UP, buff=0.35).align_to([-3.4, 0, 0], LEFT)
            self.at(cue)
            self.play(FadeIn(bar), FadeIn(lab), run_time=0.4)
        leg = VGroup(*[VGroup(Square(0.22, fill_color=PART_COLS[p], fill_opacity=0.85, stroke_width=0), Text(p, font_size=18)).arrange(RIGHT, buff=0.1)
                       for p in ("MLP", "attention", "vocabulary table")]).arrange(RIGHT, buff=0.5).to_edge(DOWN, buff=0.5)
        sh = Text(f"MLP {SZ['balanced']['parts']['MLP'] / SZ['balanced']['params'] * 100:.0f}% · attention "
                  f"{SZ['balanced']['parts']['attention'] / SZ['balanced']['params'] * 100:.0f}% (balanced)", font_size=20, color=GREY_A).next_to(leg, UP, buff=0.2)
        self.at("mlps")
        self.play(FadeIn(leg), FadeIn(sh), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def memory(self):
        self.section(3)
        self.clear_stage()
        h = Text("training memory", font_size=28).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        four = Text("per parameter: weight + gradient + Adam's 2 averages = 4 × 4 bytes", font_size=22, color=GREY_A).move_to([0, 2.1, 0])
        self.at("four")
        self.play(FadeIn(four), run_time=0.3)
        top = max(SZ[k]["peak_mb"] for k in SHAPES)
        for i, k in enumerate(SHAPES):
            r = SZ[k]
            y = 0.9 - 1.0 * i
            a = Rectangle(width=7.5 * r["weights_grads_adam_mb"] / top, height=0.55, fill_color=GREY_C, fill_opacity=0.9, stroke_width=0).move_to([-2.6, y, 0], aligned_edge=LEFT)
            b = Rectangle(width=7.5 * (r["peak_mb"] - r["weights_grads_adam_mb"]) / top, height=0.55, fill_color=COLS[k], fill_opacity=0.75, stroke_width=0).next_to(a, RIGHT, buff=0)
            g = VGroup(a, b, Text(k, font_size=20, color=COLS[k]).next_to([-2.6, y, 0], LEFT, buff=0.25),
                       Text(f"{r['peak_mb'] / 1000:.1f} GB", font_size=20).next_to(b, RIGHT, buff=0.15))
            if i == 0:
                self.at("240")
                self.play(FadeIn(a), FadeIn(g[2]), run_time=0.3)
                self.at("peaks")
                self.play(GrowFromEdge(b, LEFT), FadeIn(g[3]), run_time=0.4)
            else:
                self.play(FadeIn(g), run_time=0.3)
        leg = VGroup(VGroup(Square(0.22, fill_color=GREY_C, fill_opacity=0.9, stroke_width=0), Text("weights, gradients, Adam", font_size=18)).arrange(RIGHT, buff=0.1),
                     VGroup(Square(0.22, fill_color=BLUE_C, fill_opacity=0.75, stroke_width=0), Text("activations and the rest", font_size=18)).arrange(RIGHT, buff=0.1)
                     ).arrange(RIGHT, buff=0.6).to_edge(DOWN, buff=0.6)
        self.at("activations")
        self.play(FadeIn(leg), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def speed(self):
        self.section(4)
        self.clear_stage()
        h = Text("training speed (8 threads)", font_size=28).to_edge(UP, buff=0.7)
        self.play(FadeIn(h), run_time=0.3)
        cues = ["4", "700", "400"]
        top = max(SZ[k]["tokens_per_s"] for k in SHAPES)
        for i, (k, cue) in enumerate(zip(SHAPES, cues)):
            v = SZ[k]["tokens_per_s"]
            y = 1.0 - 1.0 * i
            r = Rectangle(width=7.0 * v / top, height=0.55, fill_color=COLS[k], fill_opacity=0.85, stroke_width=0).move_to([-2.6, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(k, font_size=20, color=COLS[k]).next_to([-2.6, y, 0], LEFT, buff=0.25), Text(f"{v:,.0f} tokens/s", font_size=20).next_to(r, RIGHT, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-7
    def race(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 1800, 300], y_range=[2, 4, 0.5], x_length=7, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.6, -0.4, 0])
        xl = VGroup(*[Text(f"{v // 60} min", font_size=16, color=GREY_B).next_to(ax.c2p(v, 2), DOWN, buff=0.1) for v in (0, 600, 1200, 1800)])
        yl = VGroup(*[Text(f"{v:.1f}", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (2, 3, 4)])
        yt = Text("test loss per token", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.at("30")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(yt), run_time=0.5)
        curves, labs = {}, {}
        for i, k in enumerate(SHAPES):
            pts = [(c["time_s"], min(c["valid_loss"], 4.0)) for c in RUNS[k]["curve"] if c["step"] > 0]
            curves[k] = VMobject(color=COLS[k], stroke_width=4).set_points_as_corners([ax.c2p(t, l) for t, l in pts])
            labs[k] = Text(f"{k}: {RUNS[k]['curve'][-1]['valid_loss']:.2f}", font_size=22, color=COLS[k]).move_to([4.2, 1.6 - 0.55 * i, 0])
        self.at("wide")
        self.play(Create(curves["wide-shallow"]), FadeIn(labs["wide-shallow"]), run_time=0.8)
        self.at("balanced")
        self.play(Create(curves["balanced"]), FadeIn(labs["balanced"]), run_time=0.6)
        self.at("deep")
        self.play(Create(curves["narrow-deep"]), FadeIn(labs["narrow-deep"]), run_time=0.6)
        self.end_section()

        self.section(6)
        t = Text("after 400 steps: " + " · ".join(f"{loss_at(k, 400):.2f}" for k in SHAPES), font_size=20, color=GREY_A).move_to([4.2, -0.2, 0])
        self.at("400")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

        self.section(7)
        tok = RUNS["wide-shallow"]["curve"][-1]["tokens"]
        c = Text(f"short race: {tok / 1e6:.0f}M tokens\ndeep models may catch up later\n→ checked at scale in episode 8", font_size=20,
                 color=RED_B, line_spacing=0.9).move_to([4.2, -1.6, 0])
        self.at("short")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def context(self):
        self.section(8)
        self.clear_stage()
        avg = META["valid"]["tokens"] / META["valid"]["stories"]
        bar = Rectangle(width=10, height=0.6, color=GREY_B).move_to([0, 0.4, 0])
        fill = Rectangle(width=10 * avg / 256, height=0.6, fill_color=YELLOW, fill_opacity=0.6, stroke_width=0).move_to(bar.get_left(), aligned_edge=LEFT)
        l1 = Text("context: 256 tokens", font_size=24).next_to(bar, UP, buff=0.2)
        l2 = Text(f"average story: {avg:.0f} tokens", font_size=24, color=YELLOW).next_to(bar, DOWN, buff=0.25)
        self.at("context")
        self.play(Create(bar), FadeIn(l1), run_time=0.4)
        self.at("200")
        self.play(GrowFromEdge(fill, LEFT), FadeIn(l2), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=28)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("count")
        self.play(Create(hl), run_time=0.2)
        self.at("16")
        self.play(highlight(hl, code, 4), run_time=0.2)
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

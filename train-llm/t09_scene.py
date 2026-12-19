"""Train Your Own LLM, episode 9 — The Big Run.

Render from the repo root:  ./render.sh train-llm t09
Numbers: code/t09_big_run/run_big.json, code/t06_first_run/run_first.json, code/t08_scaling/fit.json.
"""
import json
import textwrap
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t09_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 9"
HERE = Path(__file__).parent / "code"
BIG = json.loads((HERE / "t09_big_run/run_big.json").read_text())
FIRST = json.loads((HERE / "t06_first_run/run_first.json").read_text())
FIT = json.loads((HERE / "t08_scaling/fit.json").read_text())["fit"]
CURVE = BIG["curve"]
SAMPLES = {s["step"]: s["text"] for s in BIG["samples"]}
N, D = BIG["params"], CURVE[-1]["tokens"]
PRED = FIT["E"] + FIT["A"] / N ** FIT["alpha"] + FIT["B"] / D ** FIT["beta"]
RATES = [(CURVE[i]["step"], (CURVE[i]["time_s"] - CURVE[i - 1]["time_s"]) / (CURVE[i]["step"] - CURVE[i - 1]["step"])) for i in range(1, len(CURVE))]
CODE = """if step % 1000 == 0:
    torch.save({"model": m.state_dict(), "opt": opt.state_dict(),
                "rng": rng.bit_generator.state, "step": step}, "checkpoint.pt")
# after a crash:
ck = torch.load("checkpoint.pt")
m.load_state_dict(ck["model"]); opt.load_state_dict(ck["opt"])
start = ck["step"]"""


def sample(step, width=64):
    t = SAMPLES[step].replace("\n", " ")
    t = "".join(ch if ord(ch) < 0x2000 and ch != "�" else "?" for ch in t)
    return "\n".join(textwrap.wrap(t, width)[:4])


def loss_at(step):
    return min(CURVE, key=lambda c: abs(c["step"] - step))["valid_loss"]


def r2(x):
    """Round half up via 3 decimals, as the narration reads it (1.925 -> 1.93)."""
    from decimal import Decimal, ROUND_HALF_UP
    return str(Decimal(str(round(x, 3))).quantize(Decimal("0.01"), ROUND_HALF_UP))


class BigRunVideo(VoicedScene):
    VIDEO = "t09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_run()   # 2
        self.monitor()     # 3
        self.curve()       # 4
        self.samples()     # 5-6
        self.compare()     # 7-8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t = Text(f"{N / 1e6:.1f}M parameters · {BIG['seconds'] / 3600:.0f} hours", font_size=40, color=YELLOW)
        self.at("real")
        self.play(FadeIn(t), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def setup_run(self):
        self.section(2)
        self.clear_stage()
        rows = VGroup(Text(f"62,000 steps × 4,096 tokens = {D / 1e6:.0f}M tokens", font_size=28),
                      Text(f"≈ 47% of our data · {D / N:.0f} tokens per parameter", font_size=24, color=GREY_A)).arrange(DOWN, buff=0.3).move_to([0, 2.3, 0])
        self.at("62")
        self.play(FadeIn(rows[0]), run_time=0.4)
        self.at("half")
        self.play(FadeIn(rows[1]), run_time=0.3)
        ax = Axes(x_range=[0, 62000, 10000], y_range=[0, 6.6e-4, 2e-4], x_length=8, y_length=2.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to([-0.6, -0.5, 0])
        pts = [(t["step"], t["lr"]) for t in BIG["train"]]
        lr = VMobject(color=BLUE_C, stroke_width=4).set_points_as_corners([ax.c2p(s, v) for s, v in pts])
        lab = Text("learning rate: 1,000 warmup steps, then cosine decay", font_size=18, color=BLUE_B).next_to(ax, UP, buff=0.1)
        self.at("warm")
        self.play(Create(ax), Create(lr), FadeIn(lab), run_time=1.0)
        ck = VGroup(*[Line(ax.c2p(s, 0), ax.c2p(s, 0.6e-4), color=GREEN_C, stroke_width=1) for s in range(1000, 62001, 1000)])
        cl = Text("a checkpoint every 1,000 steps (~23 minutes)", font_size=18, color=GREEN_B).next_to(ax, DOWN, buff=0.25)
        self.at("checkpoint")
        self.play(FadeIn(ck, lag_ratio=0.01), FadeIn(cl), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def monitor(self):
        self.section(3)
        self.clear_stage()
        h = Text("seconds per step", font_size=26).to_edge(UP, buff=0.8)
        self.at("speed")
        self.play(FadeIn(h), run_time=0.3)
        alone = float(np.median([r for _, r in RATES[3:]]))
        shared = max(r for _, r in RATES[:2])
        for i, (lab, v, c, cue) in enumerate((("alone on the machine (median)", alone, GREEN_C, "alone"),
                                               ("with my other jobs running", shared, RED_C, "ran"))):
            y = 0.8 - 1.2 * i
            r = Rectangle(width=3.0 * v, height=0.6, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-1.0, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(lab, font_size=22, color=c).next_to([-1.0, y, 0], LEFT, buff=0.25), Text(f"{v:.2f} s", font_size=24).next_to(r, RIGHT, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        t = Text("shared machines are slow machines", font_size=24, color=YELLOW).move_to([0, -2.4, 0])
        self.at("shared")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def curve(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, 62000, 10000], y_range=[1, 9, 1], x_length=9.5, y_length=4.8, tips=False,
                  axis_config={"color": GREY_B}).move_to([-0.4, -0.3, 0])
        xl = VGroup(*[Text(f"{v // 1000}k", font_size=16, color=GREY_B).next_to(ax.c2p(v, 1), DOWN, buff=0.1) for v in range(0, 62001, 10000)])
        yl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (1, 3, 5, 7, 9)])
        yt = Text("test loss", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT)
        self.at("test")
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(yt), run_time=0.4)
        c = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([ax.c2p(p["step"], p["valid_loss"]) for p in CURVE])
        self.play(Create(c), run_time=2.0)
        marks = VGroup()
        for s, cue in ((0, "44"), (5000, "93"), (20000, "63"), (62000, "36")):
            l = loss_at(s)
            d = VGroup(Dot(ax.c2p(s, l), color=YELLOW), Text(r2(l), font_size=20, color=YELLOW).next_to(ax.c2p(s, l), RIGHT if s == 0 else UP, buff=0.15))
            self.at(cue)
            self.play(FadeIn(d), run_time=0.25)
        t = Text("still falling", font_size=22, color=GREEN_B).move_to(ax.c2p(52000, 2.6))
        self.at("falling")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def samples(self):
        self.section(5)
        self.clear_stage()
        h = Text("samples, prompt “Once upon a time”", font_size=24).to_edge(UP, buff=0.4)
        self.play(FadeIn(h), run_time=0.3)
        for i, (s, cue) in enumerate(((0, "zero"), (5000, "5"))):
            y = 1.6 - 2.0 * i
            lab = Text(f"step {s:,}", font_size=20, color=YELLOW).move_to([-5.95, y, 0])
            t = Text(sample(s), font=MONO, font_size=17, line_spacing=0.85).next_to([-5.05, y, 0], RIGHT, buff=0)
            self.at(cue)
            self.play(FadeIn(lab), FadeIn(t), run_time=0.4)
        self.end_section()

        self.section(6)
        self.clear_stage()
        for i, (s, cue) in enumerate(((45000, "45"), (62000, "end"))):
            y = 1.6 - 2.2 * i
            lab = Text(f"step {s:,}", font_size=20, color=YELLOW).move_to([-5.95, y, 0])
            t = Text(sample(s), font=MONO, font_size=17, line_spacing=0.85).next_to([-5.05, y, 0], RIGHT, buff=0)
            self.at(cue)
            self.play(FadeIn(lab), FadeIn(t), run_time=0.4)
        n = Text("two characters named Ben: steadier, not perfect", font_size=20, color=RED_B).move_to([0, -3.1, 0])
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def compare(self):
        self.section(7)
        self.clear_stage()
        rows = [("44 minutes (episode 6)", FIRST["curve"][-1]["valid_loss"], GREY_A, "44"),
                ("one day (this run)", CURVE[-1]["valid_loss"], YELLOW, "day")]
        for i, (lab, v, c, cue) in enumerate(rows):
            y = 1.2 - 1.1 * i
            r = Rectangle(width=3.0 * v, height=0.6, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-1.0, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(lab, font_size=22, color=c).next_to([-1.0, y, 0], LEFT, buff=0.25), Text(f"{v:.2f}", font_size=24).next_to(r, RIGHT, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        self.end_section()

        self.section(8)
        y = -1.0
        r = Rectangle(width=3.0 * PRED, height=0.6, fill_color=BLUE_C, fill_opacity=0.5, stroke_width=2, stroke_color=BLUE_C).move_to([-1.0, y, 0], aligned_edge=LEFT)
        g = VGroup(r, Text("predicted by episode 8's law", font_size=22, color=BLUE_C).next_to([-1.0, y, 0], LEFT, buff=0.25),
                   Text(f"{PRED:.2f}", font_size=24).next_to(r, RIGHT, buff=0.15))
        self.at("predicted")
        self.play(FadeIn(g), run_time=0.4)
        t = Text("extrapolating 15× beyond the data was optimistic", font_size=22, color=RED_B).move_to([0, -2.4, 0])
        self.at("extrapolating")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("save")
        self.play(Create(hl), run_time=0.2)
        self.at("restart")
        self.play(highlight(hl, code, 5), run_time=0.2)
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

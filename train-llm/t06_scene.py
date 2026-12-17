"""Train Your Own LLM, episode 6 — The First Training Run.

Render from the repo root:  ./render.sh train-llm t06
Numbers: code/t06_first_run/{run_overfit.json, run_first.json}.
"""
import json
import textwrap
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t06_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 6"
HERE = Path(__file__).parent / "code/t06_first_run"
OV = json.loads((HERE / "run_overfit.json").read_text())
FR = json.loads((HERE / "run_first.json").read_text())
SAMPLES = {s["step"]: s["text"] for s in FR["samples"]}
CODE = """x = next_batch()
for g in opt.param_groups: g["lr"] = lr_at(step)
_, loss = model(x[:, :-1], x[:, 1:])
opt.zero_grad(); loss.backward()
clip_grad_norm_(model.parameters(), 1.0)
opt.step()"""


def sample_text(step, width=64):
    t = SAMPLES[step].replace("\n", " ")
    t = "".join(ch if ord(ch) < 0x2000 and ch != "�" else "?" for ch in t)
    return "\n".join(textwrap.wrap(t, width))


class FirstRunVideo(VoicedScene):
    VIDEO = "t06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.start_loss()  # 2
        self.overfit()     # 3
        self.setup_run()   # 4
        self.curve()       # 5
        self.samples()     # 6-7
        self.gradnorm()    # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        rows = VGroup(*[Text(t, font_size=28, color=c) for t, c in (("1. the starting loss", BLUE_B), ("2. overfit one batch", GREEN_B),
                                                                      ("3. watch the gradients", GOLD), ("then: the real run", YELLOW))]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        self.at("prove")
        self.play(FadeIn(rows[:3], lag_ratio=0.2), run_time=0.8)
        self.at("real")
        self.play(FadeIn(rows[3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def start_loss(self):
        self.section(2)
        self.clear_stage()
        f = Text("random guessing over 4,096 tokens: loss = ln 4096 = 8.32", font_size=30).move_to([0, 1.0, 0])
        self.at("evenly")
        self.play(FadeIn(f), run_time=0.4)
        o = Text(f"ours at step 0: {FR['curve'][0]['valid_loss']:.2f}  ✓", font_size=32, color=GREEN_B).move_to([0, -0.3, 0])
        self.at("starts")
        self.play(FadeIn(o), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def overfit(self):
        self.section(3)
        self.clear_stage()
        ax = Axes(x_range=[0, 300, 50], y_range=[-4, 1, 1], x_length=7.5, y_length=4.2, tips=False,
                  axis_config={"color": GREY_B}).move_to([-2.0, -0.4, 0])
        yl = VGroup(*[Text(lab, font_size=16, color=GREY_B).next_to(ax.c2p(0, e), LEFT, buff=0.1)
                      for e, lab in ((-4, "0.0001"), (-2, "0.01"), (0, "1"), (1, "10"))])
        xt = Text("step (always the same 16 pieces of text)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.3)
        h = Text("check 2: overfit one batch (log scale)", font_size=24).to_edge(UP, buff=0.5)
        self.at("single")
        self.play(FadeIn(h), Create(ax), FadeIn(yl), FadeIn(xt), run_time=0.5)
        tr = [(t["step"], np.log10(max(t["loss"], 1e-4))) for t in OV["train"]]
        c = VMobject(color=GREEN_C, stroke_width=4).set_points_as_corners([ax.c2p(s, l) for s, l in tr])
        l1 = Text(f"loss on that batch: {OV['train'][-1]['loss']:.4f}", font_size=22, color=GREEN_B).move_to([4.2, 0.6, 0])
        self.at("almost")
        self.play(Create(c), run_time=1.5)
        self.at("0004")
        self.play(FadeIn(l1), run_time=0.3)
        vc = [(cv["step"], np.log10(cv["valid_loss"])) for cv in OV["curve"]]
        v = VMobject(color=RED_C, stroke_width=4).set_points_as_corners([ax.c2p(s, l) for s, l in vc])
        l2 = Text(f"test loss: {OV['curve'][0]['valid_loss']:.1f} → {OV['curve'][-1]['valid_loss']:.1f}", font_size=22, color=RED_B).move_to([4.2, -0.2, 0])
        self.at("test")
        self.play(Create(v), FadeIn(l2), run_time=0.8)
        m = Text("memorising ≠ learning", font_size=24, color=YELLOW).move_to([4.2, -1.1, 0])
        self.at("memorizing")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def setup_run(self):
        self.section(4)
        self.clear_stage()
        c = FR["config"]
        rows = VGroup(Text(f"{FR['params'] / 1e6:.1f}M parameters: {c['d']} wide × {c['layers']} layers", font_size=28),
                      Text("AdamW · warmup 100 steps · cosine decay · clip gradients at 1", font_size=24, color=GREY_A),
                      Text(f"3,000 steps · {FR['curve'][-1]['tokens'] / 1e6:.1f}M tokens · {FR['seconds'] / 60:.0f} minutes", font_size=28, color=YELLOW)
                      ).arrange(DOWN, buff=0.5)
        self.at("12")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.at("adamw")
        self.play(FadeIn(rows[1]), run_time=0.3)
        self.at("3")
        self.play(FadeIn(rows[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def curve(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 3000, 500], y_range=[2, 8.5, 1], x_length=9, y_length=4.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([-0.6, -0.4, 0])
        xl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(v, 2), DOWN, buff=0.1) for v in (0, 1000, 2000, 3000)])
        yl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (2, 4, 6, 8)])
        yt = Text("test loss", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, RIGHT)
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(yt), run_time=0.4)
        pts = [(cv["step"], cv["valid_loss"]) for cv in FR["curve"]]
        c = VMobject(color=YELLOW, stroke_width=4).set_points_as_corners([ax.c2p(s, l) for s, l in pts])
        self.at("fast")
        self.play(Create(c), run_time=2.0)
        marks = VGroup()
        for s in (0, 500, 1000, 3000):
            l = min(FR["curve"], key=lambda cv: abs(cv["step"] - s))["valid_loss"]
            marks.add(VGroup(Dot(ax.c2p(s, l), color=YELLOW), Text(f"{l:.2f}", font_size=20, color=YELLOW).next_to(ax.c2p(s, l), UR, buff=0.08)))
        self.at("start")
        self.play(FadeIn(marks, lag_ratio=0.3), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def samples(self):
        self.section(6)
        self.clear_stage()
        h = Text("samples, prompt “Once upon a time”", font_size=24).to_edge(UP, buff=0.4)
        self.play(FadeIn(h), run_time=0.3)
        ys = {0: 2.0, 250: 0.6, 500: -0.8}
        for step, cue in ((0, "zero"), (250, "250"), (500, "500")):
            lab = Text(f"step {step}", font_size=20, color=YELLOW).move_to([-5.6, ys[step], 0])
            t = Text(sample_text(step, 70), font=MONO, font_size=16, line_spacing=0.8).next_to([-4.8, ys[step], 0], RIGHT, buff=0)
            self.at(cue)
            self.play(FadeIn(lab), FadeIn(t), run_time=0.4)
        self.end_section()

        self.section(7)
        self.clear_stage()
        lab = Text("step 3,000", font_size=24, color=YELLOW).move_to([0, 2.4, 0])
        t = Text(sample_text(3000, 56), font=MONO, font_size=22, line_spacing=0.9).move_to([0, 0.6, 0])
        self.at("3")
        self.play(FadeIn(lab), FadeIn(t), run_time=0.6)
        n = Text("a real story, with small slips", font_size=24, color=GREEN_B).move_to([0, -1.7, 0])
        self.at("slips")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def gradnorm(self):
        self.section(8)
        self.clear_stage()
        ax = Axes(x_range=[0, 3000, 500], y_range=[0, 3, 1], x_length=9, y_length=3.8, tips=False,
                  axis_config={"color": GREY_B}).move_to([-0.6, -0.4, 0])
        yl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 1, 2, 3)])
        yt = Text("gradient size before clipping (every 50 steps)", font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        self.at("gradient")
        self.play(Create(ax), FadeIn(yl), FadeIn(yt), run_time=0.4)
        pts = [(t["step"], min(t["grad_norm"], 3)) for t in FR["train"]]
        c = VMobject(color=GOLD, stroke_width=3).set_points_as_corners([ax.c2p(s, g) for s, g in pts])
        clip = DashedLine(ax.c2p(0, 1), ax.c2p(3000, 1), color=RED_C)
        cl = Text("clip at 1", font_size=18, color=RED_B).next_to(clip, RIGHT, buff=0.1)
        self.play(Create(c), run_time=1.0)
        self.at("clipping")
        self.play(Create(clip), FadeIn(cl), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=30)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("batch")
        self.play(Create(hl), run_time=0.2)
        self.at("forward")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("backward")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.at("clipping")
        self.play(highlight(hl, code, 4), run_time=0.2)
        self.at("rate")
        self.play(highlight(hl, code, 1), run_time=0.2)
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

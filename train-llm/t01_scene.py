"""Train Your Own LLM, episode 1 — The Plan and the Budget.

Render from the repo root:  ./render.sh train-llm t01
Numbers: code/t01_the_plan_and_the_budget/results.json (budget.py). GPT-3: Brown et al. 2020.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t01_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 1"
R = json.loads((Path(__file__).parent / "code/t01_the_plan_and_the_budget/results.json").read_text())
S = R["sizes"]
ORDER = ["tiny", "small", "medium", "large"]
COLS = [BLUE_C, GREEN_C, YELLOW, RED_C]
CODE = """t0 = time.perf_counter()
_, loss = model(x, y); loss.backward(); opt.step()
step = time.perf_counter() - t0
tokens_per_s = batch * context / step
flops_per_s = 6 * n_params * tokens_per_s"""


def label(k):
    return f"{S[k]['params_total'] / 1e6:.1f}M"


class BudgetVideo(VoicedScene):
    VIDEO = "t01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.rule()        # 2
        self.speed()       # 3
        self.efficiency()  # 4
        self.day()         # 5
        self.chinchilla()  # 6
        self.plan()        # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def bars(self, key, fmt, cues, title, scale, y0=1.6, dy=1.05):
        h = Text(title, font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        top = max(S[k][key] for k in ORDER)
        out = VGroup()
        for i, (k, cue) in enumerate(zip(ORDER, cues)):
            v = S[k][key]
            r = Rectangle(width=max(scale * v / top, 0.04), height=0.55, fill_color=COLS[i], fill_opacity=0.85, stroke_width=0)
            r.move_to([-3.0, y0 - dy * i, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(f"{label(k)} params", font_size=22, color=COLS[i]).next_to([-3.0, y0 - dy * i, 0], LEFT, buff=0.25),
                       Text(fmt(v), font_size=22).next_to(r, RIGHT, buff=0.15))
            out.add(g)
            if cue:
                self.at(cue)
            self.play(FadeIn(g), run_time=0.35)
        return out

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        steps = ["data", "tokenizer", "model", "training", "evaluation", "chatbot"]
        boxes = VGroup()
        for s in steps:
            t = Text(s, font_size=22)
            boxes.add(VGroup(RoundedRectangle(width=t.width + 0.4, height=0.7, corner_radius=0.12, color=BLUE_B), t))
        boxes.arrange(RIGHT, buff=0.45).move_to([0, 0.6, 0])
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05, stroke_width=3) for i in range(5)])
        self.at("series")
        self.play(LaggedStart(*[FadeIn(b) for b in boxes], lag_ratio=0.25), Create(arrows), run_time=2.0)
        t = Text("one server · no GPU", font_size=28, color=YELLOW).move_to([0, -0.8, 0])
        self.at("graphics")
        self.play(FadeIn(t), run_time=0.3)
        q = Text("what can we afford?", font_size=30).move_to([0, -2.0, 0])
        self.at("afford")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def rule(self):
        self.section(2)
        self.clear_stage()
        f = Text("compute ≈ 6 × parameters × tokens", font_size=36, color=YELLOW).move_to([0, 1.6, 0])
        self.at("6")
        self.play(FadeIn(f), run_time=0.5)
        g = Text("GPT-3:  6 × 175 billion × 300 billion ≈ 3 × 10²³ operations", font_size=28).move_to([0, 0.0, 0])
        self.at("gpt")
        self.play(FadeIn(g), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def speed(self):
        self.section(3)
        self.clear_stage()
        self.bars("tokens_per_s", lambda v: f"{v:,.0f} tokens/s", ["21", "8", "16", "34"],
                  "training speed on 8 of our 16 CPU threads (batch 16 × 256 tokens)", 6.0)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def efficiency(self):
        self.section(4)
        self.clear_stage()
        self.bars("achieved_gflops", lambda v: f"{v:.0f} billion ops/s", [None, None, "170", "400"],
                  "how hard the processor works: operations per second", 6.0)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def day(self):
        self.section(5)
        self.clear_stage()
        self.bars("tokens_per_day", lambda v: f"{v / 1e6:,.0f} million tokens", ["smallest", None, "350", "largest"],
                  "tokens read in one day of training", 5.6)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def chinchilla(self):
        self.section(6)
        self.clear_stage()
        h = Text("tokens per parameter after one day (log scale)", font_size=26).to_edge(UP, buff=0.6)
        self.at("chinchilla")
        self.play(FadeIn(h), run_time=0.3)
        x0, scale = -3.0, 2.2                     # bar length = scale * log10(value)
        line = DashedLine([x0 + scale * np.log10(20), 2.2, 0], [x0 + scale * np.log10(20), -2.4, 0], color=GREEN_C)
        ll = Text("≈ 20 tokens per parameter:\ncompute-optimal (Chinchilla)", font_size=18, color=GREEN_C, line_spacing=0.9).next_to(line, DOWN, buff=0.1)
        self.at("20")
        self.play(Create(line), FadeIn(ll), run_time=0.5)
        for i, k in enumerate(ORDER):
            v = S[k]["tokens_per_param_per_day"]
            y = 1.4 - 1.05 * i
            r = Rectangle(width=max(scale * np.log10(v), 0.05), height=0.55, fill_color=COLS[i], fill_opacity=0.85, stroke_width=0).move_to([x0, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(f"{label(k)} params", font_size=22, color=COLS[i]).next_to([x0, y, 0], LEFT, buff=0.25),
                       Text(f"{v:,.0f}", font_size=22).next_to(r, RIGHT, buff=0.15))
            self.play(FadeIn(g), run_time=0.3)
            if k == "medium":
                self.at("22")
                self.play(Indicate(g), run_time=0.5)
        f = Text(f"34M params would need {S['large']['hours_to_chinchilla'] / 24:.0f} days", font_size=22, color=RED_B).move_to([-3.6, -3.1, 0])
        self.at("four")
        self.play(FadeIn(f), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def plan(self):
        self.section(7)
        self.clear_stage()
        m = S["medium"]
        ours = 6 * m["params_total"] * m["tokens_per_day"]
        rows = VGroup(Text(f"model: ~{m['params_total'] / 1e6:.0f} million parameters", font_size=30),
                      Text("training: about one day", font_size=30),
                      Text(f"compute ≈ {ours / 10 ** int(np.log10(ours)):.1f} × 10{str(int(np.log10(ours))).translate(str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹"))} operations: {3.15e23 / ours / 1e6:.0f} million times less than GPT-3", font_size=24, color=GREY_A),
                      Text("data: TinyStories (simple English short stories)", font_size=30, color=YELLOW)).arrange(DOWN, buff=0.45)
        self.at("plan")
        self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.5)
        self.at("10")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.at("tiny")
        self.play(FadeIn(rows[3]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=28)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[1])
        self.at("time")
        self.play(Create(hl), run_time=0.2)
        self.at("tokens")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.at("operations")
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

"""Math for Machine Learning, Properly, episode 14 — High Dimensions.

Render from the repo root:  ./render.sh math-ml m14
Numbers: code/m14_high_dimensions/results.json (hd.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m14_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 14"
R = json.loads((Path(__file__).parent / "code/m14_high_dimensions/results.json").read_text())
CODE = """U = E / np.linalg.norm(E, axis=1, keepdims=True)
cos = U @ U.T          # every pair at once"""


def histogram(hist, center, width=8.0, height=2.8, color=BLUE_C, top=None):
    top = top or max(hist)
    bw = width / len(hist)
    bars = VGroup()
    for i, v in enumerate(hist):
        h = max(height * v / top, 0.001)
        bars.add(Rectangle(width=bw * 0.9, height=h, stroke_width=0, fill_color=color, fill_opacity=0.85)
                 .move_to([center[0] - width / 2 + bw * (i + 0.5), center[1], 0], aligned_edge=DOWN))
    base = Line([center[0] - width / 2, center[1], 0], [center[0] + width / 2, center[1], 0], color=GREY_B)
    labs = VGroup(*[Text(t, font_size=18, color=GREY_B).next_to([center[0] + width / 2 * x, center[1], 0], DOWN, buff=0.1)
                    for x, t in ((-1, "−1"), (0, "0"), (1, "1"))])
    return VGroup(base, bars, labs)


class HighDimVideo(VoicedScene):
    VIDEO = "m14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.angles()      # 2
        self.lengths()     # 3
        self.gpt2()        # 4
        self.named()       # 5
        self.packing()     # 6
        self.superpos()    # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t1 = Text("intuition: 2 and 3 dimensions", font_size=30).move_to([0, 0.8, 0])
        t2 = Text("language models: 768 dimensions", font_size=30, color=YELLOW).move_to([0, -0.2, 0])
        self.play(FadeIn(t1), run_time=0.4)
        self.at("768")
        self.play(FadeIn(t2), run_time=0.4)
        t3 = Text("three surprises", font_size=26, color=GREY_A).move_to([0, -1.3, 0])
        self.at("surprises")
        self.play(FadeIn(t3), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def angles(self):
        self.section(2)
        self.clear_stage()
        rows = {r["d"]: r for r in R["random"]}
        h = Text("cosine between two random directions", font_size=28).to_edge(UP, buff=0.5)
        self.at("random")
        self.play(FadeIn(h), run_time=0.4)
        top = max(rows[768]["hist"])
        h2 = histogram(rows[2]["hist"], [0, -1.8], top=top, color=BLUE_C)
        l2 = Text(f"2 dimensions: spread {rows[2]['cos_std']:.2f}", font_size=24, color=BLUE_C).move_to([0, 2.2, 0])
        self.at("two")
        self.play(FadeIn(h2), FadeIn(l2), run_time=0.6)
        h768 = histogram(rows[768]["hist"], [0, -1.8], top=top, color=YELLOW)
        l768 = Text(f"768 dimensions: spread {rows[768]['cos_std']:.3f}", font_size=24, color=YELLOW).move_to([0, 2.2, 0])
        self.at("768")
        self.play(Transform(h2, h768), Transform(l2, l768), run_time=1.2)
        w = Text(f"{rows[768]['within_0.1'] * 100:.1f}% of pairs: |cosine| < 0.1  (84° to 96°)", font_size=22, color=GREEN_B).move_to([0, 1.5, 0])
        self.at("99")
        self.play(FadeIn(w), run_time=0.4)
        f = Text("spread ≈ 1 / √d", font=MONO, font_size=26).move_to([4.2, 0.4, 0])
        self.at("root")
        self.play(FadeIn(f), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def lengths(self):
        self.section(3)
        self.clear_stage()
        h = Text("length of a random vector ÷ √d", font_size=28).to_edge(UP, buff=0.6)
        self.at("concentrate")
        self.play(FadeIn(h), run_time=0.4)
        rows = R["random"]
        tbl = VGroup(*[Text(f"d = {r['d']:>5}:   {r['len_mean']:.3f} ± {r['len_std']:.3f}", font=MONO, font_size=26,
                            color=YELLOW if r["d"] == 768 else WHITE) for r in rows]).arrange(DOWN, buff=0.3, aligned_edge=LEFT).move_to([-2.6, -0.3, 0])
        self.at("wildly")
        self.play(FadeIn(tbl[0]), run_time=0.3)
        self.at("999")
        self.play(FadeIn(tbl[1:], lag_ratio=0.2), run_time=0.8)
        sh = R["shell_99"]
        st = VGroup(Text("volume in the outer 1% shell of a ball", font_size=22, color=GREY_A),
                    *[Text(f"d = {d:>3}: {sh[d] * 100:6.2f}%", font=MONO, font_size=24, color=GREEN_B if d == "768" else WHITE)
                      for d in ("2", "10", "100", "768")]).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([3.6, -0.3, 0])
        self.at("volume")
        self.play(FadeIn(st, lag_ratio=0.15), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def gpt2(self):
        self.section(4)
        self.clear_stage()
        g = R["gpt2"]
        h = Text("cosine between random pairs of GPT-2 tokens", font_size=28).to_edge(UP, buff=0.5)
        self.at("embeddings")
        self.play(FadeIn(h), run_time=0.4)
        top = max(g["hist_centred"])
        hr = histogram(g["hist_raw"], [0, -1.8], top=top, color=RED_C)
        lr = Text(f"raw: average {g['raw_mean']:.2f}  (the shared offset)", font_size=24, color=RED_C).move_to([0, 2.2, 0])
        self.at("27")
        self.play(FadeIn(hr), FadeIn(lr), run_time=0.6)
        hc = histogram(g["hist_centred"], [0, -1.8], top=top, color=YELLOW)
        lc = Text(f"average removed: {g['centred_mean']:.2f} ± {g['centred_std']:.3f}   (random: ± {g['random_768_std']:.3f})",
                  font_size=24, color=YELLOW).move_to([0, 2.2, 0])
        self.at("remove")
        self.play(Transform(hr, hc), Transform(lr, lc), run_time=1.2)
        t = Text("most tokens: nearly at right angles", font_size=24, color=GREEN_B).move_to([0, 1.5, 0])
        self.at("most")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def named(self):
        self.section(5)
        self.clear_stage()
        nm = R["gpt2"]["named"][:4]
        h = Text("cosine after removing the average", font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        cues = ["dog", "queen", "tuesday", "but"]
        bars = VGroup()
        for i, (n, cue) in enumerate(zip(nm, cues)):
            y = 1.6 - 1.15 * i
            col = YELLOW if n["centred"] > 0.3 else GREY_B
            r = Rectangle(width=max(7.0 * n["centred"], 0.05), height=0.55, fill_color=col, fill_opacity=0.85, stroke_width=0).move_to([-1.0, y, 0], aligned_edge=LEFT)
            lab = Text(f"{n['a'].strip()} · {n['b'].strip()}", font_size=24).next_to([-1.0, y, 0], LEFT, buff=0.3)
            v = Text(f"{n['centred']:.2f}", font_size=24, color=col).next_to(r, RIGHT, buff=0.15)
            bars.add(VGroup(r, lab, v))
        for b, cue in zip(bars, cues):
            self.at(cue)
            self.play(FadeIn(b), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def packing(self):
        self.section(6)
        self.clear_stage()
        p = R["packing"]
        t1 = Text("exactly perpendicular directions in 768-d: only 768", font_size=26).move_to([0, 2.2, 0])
        self.at("exactly")
        self.play(FadeIn(t1), run_time=0.4)
        h = Text("random directions      closest pair", font=MONO, font_size=24, color=GREY_B).move_to([0, 1.0, 0])
        rows = VGroup(*[Text(f"{r['N']:>9,}          {r['angle_deg']:.1f}° apart", font=MONO, font_size=26,
                             color=YELLOW if r["N"] == 50257 else WHITE) for r in p]).arrange(DOWN, buff=0.3).next_to(h, DOWN, buff=0.35)
        self.play(FadeIn(h), FadeIn(rows[:2]), run_time=0.5)
        self.at("50")
        self.play(FadeIn(rows[2]), run_time=0.4)
        n = Text(f"largest |cosine| among 50,257: {p[-1]['max_abs_cos']:.2f}", font_size=22, color=GREY_A).next_to(rows, DOWN, buff=0.4)
        self.at("77")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def superpos(self):
        self.section(7)
        self.clear_stage()
        rng = np.random.default_rng(2)
        fan = VGroup(*[Line(ORIGIN, 2.2 * np.array([np.cos(a), np.sin(a), 0]), color=interpolate_color(BLUE_C, GOLD, k / 29), stroke_width=3)
                       for k, a in enumerate(np.sort(rng.uniform(0, 2 * np.pi, 30)))]).move_to([-3.4, 0, 0])
        cap = Text("(a 2-D cartoon: in 768-d they barely overlap)", font_size=18, color=GREY_B).next_to(fan, DOWN, buff=0.3)
        self.at("features")
        self.play(Create(fan, lag_ratio=0.05), FadeIn(cap), run_time=1.2)
        t1 = Text("more features than dimensions", font_size=28).move_to([3.0, 1.0, 0])
        t2 = Text("each: an almost perpendicular direction", font_size=22, color=GREY_A).next_to(t1, DOWN, buff=0.3)
        self.play(FadeIn(t1), run_time=0.3)
        self.at("perpendicular")
        self.play(FadeIn(t2), run_time=0.3)
        t3 = Text("superposition", font_size=34, color=YELLOW).next_to(t2, DOWN, buff=0.6)
        self.at("superposition")
        self.play(FadeIn(t3), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=30)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("normalize")
        self.play(Create(hl), run_time=0.2)
        self.at("matrix")
        self.play(highlight(hl, code, 1), run_time=0.2)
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

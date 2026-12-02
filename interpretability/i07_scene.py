"""Interpretability, Hands-On, episode 7 — Training a Sparse Autoencoder.

Render from the repo root:  ./render.sh interpretability i07
Numbers come from code/i07_sparse_autoencoder (sae.json, features.json).
"""
import json
import random

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i07_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 7"
D = "code/i07_sparse_autoencoder"
S = json.load(open(f"{D}/sae.json"))
RUNS = {r["lambda"]: r for r in S["runs"]}
FE = {f["feature"]: f for f in json.load(open(f"{D}/features.json"))["features"]}
SHOW = [1321, 2050, 3366, 2640]
CODE = """f = relu((x - b_dec) @ W_enc.T + b_enc)      # sparse feature activations
x_hat = f @ W_dec.T + b_dec                   # columns of W_dec have unit length
loss = ((x - x_hat) ** 2).sum(-1).mean() + lam * f.sum(-1).mean()"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class SAEVideo(VoicedScene):
    VIDEO = "i07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_()      # 2
        self.tradeoff()    # 3
        self.splice()      # 4
        self.toogood()     # 5
        self.features()    # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        rng = random.Random(1)
        x = VGroup(*[Square(0.22, stroke_width=0.5, fill_color=MODEL_C, fill_opacity=0.2 + 0.7 * rng.random()) for _ in range(16)]).arrange(DOWN, buff=0).move_to([-4.6, 0.2, 0])
        xl = Text("activation\n(dense)", font_size=18, color=MODEL_C, line_spacing=0.8).next_to(x, DOWN, buff=0.2)
        grid = VGroup(*[Square(0.16, stroke_width=0.3, stroke_color=GREY_D, fill_color=FEAT_C, fill_opacity=0.9 if i in (7, 44, 103, 150) else 0.05) for i in range(16 * 12)]).arrange_in_grid(rows=12, cols=16, buff=0.03).move_to([1.6, 0.2, 0])
        gl = Text("dictionary of features: only a few fire", font_size=18, color=FEAT_C).next_to(grid, DOWN, buff=0.2)
        a = Arrow(x.get_right(), grid.get_left(), buff=0.3, color=GREY_B)
        al = Text("sparse autoencoder", font_size=18, color=GREY_B).next_to(a, UP, buff=0.1)
        self.at("superposition")
        self.play(FadeIn(x), FadeIn(xl), run_time=0.4)
        self.at("unpack")
        self.play(GrowArrow(a), FadeIn(al), run_time=0.4)
        self.at("dictionary")
        self.play(FadeIn(grid), run_time=0.5)
        self.at("few")
        self.play(FadeIn(gl), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_(self):
        self.section(2)
        self.clear_stage()
        rows = VGroup(Text("Qwen2.5-0.5B, residual stream after layer 12: 896 numbers per token", font_size=24, color=MODEL_C),
                      Text(f"about {round(S['train_tokens'], -3):,} training tokens of our own narration and study guides", font_size=24),
                      Text(f"{S['features']:,} features", font_size=24, color=FEAT_C),
                      Text("loss = ‖x − x̂‖²  +  λ · Σ feature activations", font=MONO, font_size=26, color=PROBE_C)).arrange(DOWN, buff=0.4).move_to([0, 0.3, 0])
        for r, cue in zip(rows, ("record", "144", "autoencoder", "loss")):
            self.at(cue)
            self.play(FadeIn(r), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 3. trade-off
    def tradeoff(self):
        self.section(3)
        self.clear_stage()
        h = Text("the penalty λ sets the trade-off (held-out tokens)", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        cards = VGroup()
        for lam, name, cue in ((1.0, "small λ", "small"), (3.0, "middle λ", "middle"), (8.0, "large λ", "large")):
            r = RUNS[lam]
            t = VGroup(Text(name, font_size=26, color=PROBE_C),
                       Text(f"{r['L0']:.0f} features per token" if r["L0"] >= 10 else f"{r['L0']:.1f} features per token", font_size=20),
                       Text(f"variance explained {pct(r['variance_explained'])}", font_size=20),
                       Text(f"never fire: {r['dead']:,}", font_size=20, color=BAD if r["dead"] > 100 else GREY_B)).arrange(DOWN, buff=0.22)
            box = RoundedRectangle(corner_radius=0.15, width=3.9, height=t.height + 0.6, color=PROBE_C)
            cards.add(VGroup(box, t.move_to(box)))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.0, 0])
        for c, cue in zip(cards, ("small", "middle", "large")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ bars of next-token loss
    def loss_bars(self, items, y0=1.4):
        g = VGroup()
        for i, (lab, v, col) in enumerate(items):
            y = y0 - i * 0.9
            bar = Rectangle(width=v * 0.95, height=0.5, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([-3.2, y, 0], aligned_edge=LEFT)
            g.add(VGroup(Text(lab, font_size=20, color=col).next_to([-3.4, y, 0], LEFT, buff=0.1), bar, Text(f"{v:.2f}", font_size=20, color=col).next_to(bar, RIGHT, buff=0.12)))
        return g

    # ------------------------------------------------------------------ 4. splice
    def splice(self):
        self.section(4)
        self.clear_stage()
        h = Text("next-token loss on held-out text, layer 12 replaced by …", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("reconstruction", "measure")
        self.play(FadeIn(h), run_time=0.3)
        b = self.loss_bars([("nothing (original)", S["ce_original"], GOOD), ("its average", S["ce_mean_ablation"], BAD),
                            ("the middle SAE", RUNS[3.0]["ce_sae"], FEAT_C)])
        for g, cue in zip(b, ("original", "average", "middle")):
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        t = Text(f"closes {pct(RUNS[3.0]['loss_recovered'])} of the gap", font_size=28, color=FEAT_C).move_to([0, -2.4, 0])
        self.at("99", "closes")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. too good
    def toogood(self):
        self.section(5)
        self.clear_stage()
        h = Text("next-token loss on held-out text", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        b = self.loss_bars([("nothing (original)", S["ce_original"], GOOD), ("the small-λ SAE", RUNS[1.0]["ce_sae"], PROBE_C)], y0=1.0)
        self.at("small")
        self.play(FadeIn(b), run_time=0.5)
        w = Text(f"“loss recovered” {pct(RUNS[1.0]['loss_recovered'], 1)}: a warning sign, not a win", font_size=26, color=BAD).move_to([0, -1.6, 0])
        self.at("warning")
        self.play(FadeIn(w), run_time=0.3)
        n = Text("the SAE was trained on this kind of text", font_size=20, color=GREY_B).move_to([0, -2.3, 0])
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. features
    def card(self, k, label):
        f = FE[k]
        rows = VGroup(Text(f"feature {k} · {label}", font_size=20, color=FEAT_C))
        for t in f["top"][:3]:
            left = t["left"][-20:].replace("\n", " ")
            rows.add(VGroup(Text(left, font=MONO, font_size=16, color=GREY_B), Text(t["token"].replace("\n", " "), font=MONO, font_size=16, color=FEAT_C, weight=BOLD)).arrange(RIGHT, buff=0.05))
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        box = RoundedRectangle(corner_radius=0.12, width=6.4, height=rows.height + 0.4, color=FEAT_C, stroke_width=1.5)
        return VGroup(box, rows.move_to(box))

    def features(self):
        self.section(6)
        self.clear_stage()
        labels = {1321: "“-digit”", 2050: "“input”", 3366: "large counts", 2640: "“=” after a symbol"}
        cards = VGroup(*[self.card(k, labels[k]) for k in SHOW]).arrange_in_grid(rows=2, cols=2, buff=(0.3, 0.3)).move_to([0, 0.4, 0])
        for c, cue in zip(cards, ("digit", "input", "dozens", "equals")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.35)
        a = Text(f"{4096 - RUNS[3.0]['dead']:,} of 4,096 features fire somewhere", font_size=22, color=GREY_A).move_to([0, -2.6, 0])
        self.at("somewhere")
        self.play(FadeIn(a), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("an SAE turns activations into a sparse list of candidate features", font_size=26, color=FEAT_C),
                       Text("choose λ by the trade-off", font_size=26),
                       Text("test it inside the model (next-token loss)", font_size=26, color=GOOD),
                       Text("our text is narrow, so are the features", font_size=26, color=BAD)).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("candidate", "choose", "test", "narrow")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("re")
        self.play(Create(hl), run_time=0.2)
        self.at("decode")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("penalty")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. outro
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

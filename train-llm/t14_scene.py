"""Train Your Own LLM, episode 14 — Shipping It (series finale).

Render from the repo root:  ./render.sh train-llm t14
Numbers: code/t14_shipping/{ship.json, check_cache.txt, chat_samples.txt}, code/t13_preference_tuning/eval_dpo.json.
"""
import importlib
import json
import textwrap
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from t14_script import TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 14"
C = Path(__file__).parent / "code"
S = json.loads((C / "t14_shipping/ship.json").read_text())
DPO = json.loads((C / "t13_preference_tuning/eval_dpo.json").read_text())
CHAT = (C / "t14_shipping/chat_samples.txt").read_text().split("== ")[1]      # dragon cookie brave, seed 1
CHAT_CMD, CHAT_OUT = CHAT.split("\n", 1)
TITLES = [importlib.import_module(f"t{i:02d}_script").TITLE for i in range(1, 15)]
CODE = """q = torch.ao.quantization.quantize_dynamic(
        model, {torch.nn.Linear}, dtype=torch.qint8)   # int8 weights + a scale

# KV cache, in each layer: keep keys and values, add one position
k = torch.cat([cache[i][0], k_new], dim=2)
v = torch.cat([cache[i][1], v_new], dim=2)
cache[i] = (k, v)"""


class ShipVideo(VoicedScene):
    VIDEO = "t14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.sizes()       # 2-3
        self.cache()       # 4-6
        self.chat()        # 7
        self.journey()     # 8-9
        self.code()        # 10
        self.end()         # 11

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def bar(self, lab, v, c, y, scale, txt, x0=-1.0):
        r = Rectangle(width=scale * v, height=0.6, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(lab, font_size=22, color=c).next_to([x0, y, 0], LEFT, buff=0.25), Text(txt, font_size=24).next_to(r, RIGHT, buff=0.15))

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        a = Text("a budget and a CPU", font_size=32, color=GREY_A).move_to([-3.5, 0.6, 0])
        b = Text("a model that writes\nstories on request", font_size=32, color=YELLOW).move_to([3.3, 0.6, 0])
        ar = Arrow(a.get_right(), b.get_left(), buff=0.3, color=GREY_B)
        self.at("budget")
        self.play(FadeIn(a), run_time=0.4)
        self.at("request")
        self.play(GrowArrow(ar), FadeIn(b), run_time=0.5)
        t = Text("last step: small and fast enough to hand to anyone", font_size=26, color=GREEN_B).move_to([0, -1.6, 0])
        self.at("small")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def sizes(self):
        self.section(2)
        self.clear_stage()
        h = Text("model file size", font_size=26).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.3)
        mb = {k: v / 1e6 for k, v in S["bytes"].items()}
        g1 = self.bar("float32 (4 bytes)", mb["float32"], GREY_A, 1.0, 0.065, f"{mb['float32']:.0f} MB")
        self.at("90")
        self.play(FadeIn(g1), run_time=0.4)
        g2 = self.bar("int8 linear layers", mb["int8"], YELLOW, -0.2, 0.065, f"{mb['int8']:.0f} MB")
        self.at("34")
        self.play(FadeIn(g2), run_time=0.4)
        emb = 4096 * 640 * 4 / 1e6 + 256 * 640 * 4 / 1e6
        e = Rectangle(width=0.065 * emb, height=0.6, stroke_color=BLUE_B, stroke_width=3).move_to([-1.0 + 0.065 * (mb["int8"] - emb), -0.2, 0], aligned_edge=LEFT)
        el = Text(f"embeddings kept in float32 (~{emb:.0f} MB)", font_size=20, color=BLUE_B).next_to(e, DOWN, buff=0.2)
        self.at("embeddings")
        self.play(Create(e), FadeIn(el), run_time=0.4)
        self.end_section()

        self.section(3)
        self.clear_stage()
        rows = [("", "float32", "int8"),
                ("loss per character", f"{S['loss_per_char']['float32']:.3f}", f"{S['loss_per_char']['int8']:.3f}  (+{100 * (S['loss_per_char']['int8'] / S['loss_per_char']['float32'] - 1):.0f}%)"),
                ("requested words used", f"{100 * DPO['word_share']:.0f}%", f"{100 * S['int8_follow']['word_share']:.0f}%"),
                ("all three words", f"{round(DPO['all_three'] * 300)} of 300", f"{round(S['int8_follow']['all_three'] * 300)} of 300")]
        tab = VGroup()
        for i, r in enumerate(rows):
            y = 1.6 - 0.8 * i
            tab.add(VGroup(*[Text(t, font_size=24, color=(GREY_B if i == 0 else (YELLOW if j == 2 else WHITE)))
                             .move_to([x, y, 0]) for j, (t, x) in enumerate(zip(r, (-3.2, 1.0, 4.0)))]))
        self.play(FadeIn(tab[0]), run_time=0.3)
        self.at("character")
        self.play(FadeIn(tab[1]), run_time=0.4)
        self.at("requested")
        self.play(FadeIn(tab[2]), FadeIn(tab[3]), run_time=0.4)
        t = Text("small, but not free", font_size=28, color=RED_B).move_to([0, -2.2, 0])
        self.at("free")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def row(self, n, y, color, new=None):
        g = VGroup(*[Square(0.42, stroke_width=1.5, stroke_color=color, fill_color=color, fill_opacity=0.35) for _ in range(n)])
        g.arrange(RIGHT, buff=0.06).move_to([0.6, y, 0], aligned_edge=LEFT)
        if new is not None:
            g[-1].set_fill(new, 0.9).set_stroke(new)
        return g

    def cache(self):
        self.section(4)
        self.clear_stage()
        l1 = Text("no cache: every step recomputes everything", font_size=20, color=RED_B).move_to([-3.6, 2.4, 0])
        self.at("without")
        self.play(FadeIn(l1), run_time=0.3)
        rows = VGroup(*[self.row(n, 1.8 - 0.5 * (n - 1), RED_C) for n in range(1, 5)])
        rows.shift(LEFT * 5.8)
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), run_time=1.0)
        l2 = Text("with a cache: one new position per step", font_size=20, color=GREEN_B).move_to([3.6, 2.4, 0])
        self.at("each")
        self.play(FadeIn(l2), run_time=0.3)
        rows2 = VGroup(*[self.row(n, 1.8 - 0.5 * (n - 1), GREY_D, new=GREEN_C) for n in range(1, 5)])
        self.play(LaggedStart(*[FadeIn(r) for r in rows2], lag_ratio=0.3), run_time=1.0)
        k = Text("grey = keys and values kept from earlier steps", font_size=20, color=GREY_A).move_to([3.4, -0.6, 0])
        self.at("keys")
        self.play(FadeIn(k), run_time=0.3)
        self.end_section()

        self.section(5)
        self.clear_stage()
        h = Text("tokens per second, 4 threads (laptop-like), median of 3 runs", font_size=24).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.3)
        sp = S["speed_4_threads"]
        for lab, v, c, cue, y in (("float32, no cache", sp["float32"]["no_cache_tok_s"], GREY_A, "41", 1.2),
                                  ("float32 + cache", sp["float32"]["cache_tok_s"], BLUE_C, "162", 0.1),
                                  ("int8 + cache", sp["int8"]["cache_tok_s"], YELLOW, "550", -1.0)):
            g = self.bar(lab, v, c, y, 0.011, f"{v:.0f}")
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        x = sp["int8"]["cache_tok_s"] / sp["float32"]["no_cache_tok_s"]
        t = Text(f"{x:.0f}× faster", font_size=30, color=GREEN_B).move_to([0, -2.4, 0])
        self.at("13")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

        self.section(6)
        self.clear_stage()
        lines = [l for l in (C / "t14_shipping/check_cache.txt").read_text().splitlines() if l.strip()]
        g = VGroup(Text("greedy, 200 tokens: cache vs no cache", font_size=26),
                   *[Text(("✓ " if l.endswith("True") else "✗ ") + l.split(":")[0].strip("'") + "…  identical", font=MONO, font_size=20,
                          color=GREEN_B if l.endswith("True") else RED_B) for l in lines]).arrange(DOWN, buff=0.35)
        self.at("checked")
        self.play(FadeIn(g, lag_ratio=0.2), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def chat(self):
        self.section(7)
        self.clear_stage()
        cmd = Text("$ python chat.py --model model.pt " + CHAT_CMD.split("--seed")[0].strip(), font=MONO, font_size=20, color=GREEN_B)
        out = Text("\n".join(textwrap.wrap(" ".join(CHAT_OUT.split()), 70)[:6]) + " …", font=MONO, font_size=19, line_spacing=0.9,
                   t2c={"dragon": YELLOW, "cookie": YELLOW, "brave": YELLOW})
        box = VGroup(cmd, out).arrange(DOWN, aligned_edge=LEFT, buff=0.35)
        frame = SurroundingRectangle(box, color=GREY_B, buff=0.3, corner_radius=0.1)
        VGroup(box, frame).move_to([0, 0.5, 0])
        self.at("script")
        self.play(Create(frame), FadeIn(cmd), run_time=0.4)
        self.at("dragon")
        self.play(FadeIn(out), run_time=0.5)
        t = Text("familiar words are easy · rarer ones still trip it up", font_size=24, color=GREY_A).move_to([0, -2.6, 0])
        self.at("familiar")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-9
    def journey(self):
        self.section(8)
        self.clear_stage()
        dots = VGroup()
        for i, t in enumerate(TITLES):
            col, rr = i % 2, i // 2
            x = -6.2 + 1.8 * rr
            y = 1.0 if col == 0 else -0.6
            d = VGroup(Circle(0.22, color=YELLOW, fill_opacity=0.3).move_to([x, y, 0]),
                       Text(str(i + 1), font_size=16).move_to([x, y, 0]),
                       Text("\n".join(textwrap.wrap(t, 14)), font_size=13, color=GREY_A, line_spacing=0.8).next_to([x, y, 0], UP if col == 0 else DOWN, buff=0.3))
            dots.add(d)
        path = VMobject(color=GREY_C, stroke_width=2).set_points_as_corners([d[0].get_center() for d in dots])
        self.at("journey")
        self.play(Create(path), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.15), run_time=3.0)
        self.end_section()

        self.section(9)
        self.clear_stage()
        a = VGroup(Text("ours", font_size=30, color=YELLOW), Text("22.5 million parameters", font_size=24),
                   Text("children's stories", font_size=24)).arrange(DOWN, buff=0.25).move_to([-3.3, 0.8, 0])
        b = VGroup(Text("real chatbots", font_size=30, color=GREY_A), Text("thousands of times more parameters", font_size=24),
                   Text("a large slice of everything written", font_size=24)).arrange(DOWN, buff=0.25).move_to([3.3, 0.8, 0])
        self.at("tiny")
        self.play(FadeIn(a), FadeIn(b), run_time=0.5)
        t = Text("data · tokenizer · pretraining · instruction tuning · preference tuning · shipping", font_size=22, color=GREEN_B).move_to([0, -1.6, 0])
        r = Text("the same recipe", font_size=30, color=GREEN_B).next_to(t, DOWN, buff=0.3)
        self.at("recipe")
        self.play(FadeIn(t), FadeIn(r), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("quantize")
        self.play(Create(hl), run_time=0.2)
        self.at("cache")
        self.play(highlight(hl, code, 6), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def end(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        e = Text("Train Your Own LLM · 14 episodes", font_size=36).move_to([0, 1.4, 0])
        self.at("end")
        self.play(FadeIn(e), run_time=0.4)
        g = Text("github.com/luilan/educational-videos  ·  train-llm/code", font=MONO, font_size=22, color=BLUE_B).move_to([0, 0.2, 0])
        self.at("github")
        self.play(FadeIn(g), run_time=0.4)
        t = Text("Thanks for building it with me", font_size=40).move_to([0, -1.2, 0])
        self.at("thanks")
        self.play(FadeIn(t), run_time=0.5)
        self.end_section()
        finish(self, hold=2.0)

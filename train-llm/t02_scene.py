"""Train Your Own LLM, episode 2 — Getting the Data.

Render from the repo root:  ./render.sh train-llm t02
Numbers: code/t02_getting_the_data/results.json (data.py).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t02_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 2"
R = json.loads((Path(__file__).parent / "code/t02_getting_the_data/results.json").read_text())
T, V = R["train"], R["valid"]
CODE = """for story in open(path).read().split("<|endoftext|>"):
    words = re.findall(r"[a-zA-Z']+", story)
    lengths.append(len(words))
    counts.update(w.lower() for w in words)
    openings[" ".join(words[:4])] += 1"""


class DataVideo(VoicedScene):
    VIDEO = "t02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.origin()      # 2
        self.size()        # 3
        self.lengths()     # 4
        self.vocab()       # 5
        self.repeat()      # 6
        self.clean()       # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        import textwrap
        story = "\n".join(textwrap.fill(p, 62) for p in R["example_story"].split("\n"))
        t = Text(story, font=MONO, font_size=20, line_spacing=0.9)
        t.scale_to_fit_width(min(t.width, 12.5)).move_to([0, 0.2, 0])
        self.at("data")
        self.play(FadeIn(t, lag_ratio=0.002), run_time=1.5)
        c = Text("one of 2.7 million stories", font_size=22, color=GREY_B).to_edge(DOWN, buff=0.5)
        self.at("inside")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def origin(self):
        self.section(2)
        self.clear_stage()
        rows = VGroup(Text("TinyStories", font_size=44, color=YELLOW),
                      Text("Eldan & Li (Microsoft Research), 2023", font_size=24, color=GREY_A),
                      Text("GPT-4 wrote millions of short stories", font_size=28),
                      Text("using only words a small child would know", font_size=28),
                      Text("question: how small can a model be and still write fluent English?", font_size=24, color=GREEN_B)
                      ).arrange(DOWN, buff=0.35)
        self.at("tiny")
        self.play(FadeIn(rows[:2]), run_time=0.4)
        self.at("gpt")
        self.play(FadeIn(rows[2]), run_time=0.3)
        self.at("child")
        self.play(FadeIn(rows[3]), run_time=0.3)
        self.at("small")
        self.play(FadeIn(rows[4]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def size(self):
        self.section(3)
        self.clear_stage()
        rows = VGroup(Text(f"training file: {T['bytes'] / 1e9:.1f} GB", font_size=32),
                      Text(f"{T['stories'] / 1e6:.1f} million stories · {T['words'] / 1e6:.0f} million words", font_size=32, color=YELLOW),
                      Text(f"test set: {V['stories']:,} stories, never used for training", font_size=28, color=GREEN_B)).arrange(DOWN, buff=0.55)
        self.at("training")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.at("million")
        self.play(FadeIn(rows[1]), run_time=0.3)
        self.at("separate")
        self.play(FadeIn(rows[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def lengths(self):
        self.section(4)
        self.clear_stage()
        h = Text("story length in words (training set)", font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        hist = T["len_hist"]
        top = max(hist)
        x0, W, y0, H = -5.5, 11.0, -2.4, 4.2
        bw = W / len(hist)
        bars = VGroup(*[Rectangle(width=bw * 0.9, height=max(H * v / top, 0.005), stroke_width=0, fill_color=BLUE_C, fill_opacity=0.85)
                        .move_to([x0 + bw * (i + 0.5), y0, 0], aligned_edge=DOWN) for i, v in enumerate(hist)])
        xl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to([x0 + W * v / 800, y0, 0], DOWN, buff=0.1) for v in (0, 200, 400, 600, 800)])
        self.at("typical")
        self.play(FadeIn(bars, lag_ratio=0.02), FadeIn(xl), run_time=0.9)
        med = DashedLine([x0 + W * T["len_median"] / 800, y0, 0], [x0 + W * T["len_median"] / 800, y0 + H + 0.1, 0], color=YELLOW)
        ml = Text(f"median {T['len_median']:.0f}", font_size=20, color=YELLOW).next_to(med, UP, buff=0.05)
        self.play(Create(med), FadeIn(ml), run_time=0.4)
        band = Rectangle(width=W * (T["len_p95"] - T["len_p5"]) / 800, height=0.15, fill_color=GREEN_C, fill_opacity=0.6, stroke_width=0)
        band.move_to([x0 + W * (T["len_p5"] + T["len_p95"]) / 1600, y0 - 0.55, 0])
        bl = Text(f"90% of stories: {T['len_p5']:.0f}–{T['len_p95']:.0f} words", font_size=20, color=GREEN_B).next_to(band, RIGHT, buff=0.2)
        self.at("90")
        self.play(FadeIn(band), FadeIn(bl), run_time=0.4)
        mx = Text(f"longest: {T['len_max']}", font_size=20, color=GREY_A).move_to([4.2, 1.4, 0])
        self.at("longest")
        self.play(FadeIn(mx), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def vocab(self):
        self.section(5)
        self.clear_stage()
        h = Text(f"{T['vocab']:,} different words, very unevenly used", font_size=28).to_edge(UP, buff=0.6)
        self.at("different")
        self.play(FadeIn(h), run_time=0.3)
        rows = [("top 10 words", T["cover"]["10"], "10"), ("top 100", T["cover"]["100"], None), ("top 1,000", T["cover"]["1000"], "1"),
                ("top 10,000", T["cover"]["10000"], None)]
        bars = VGroup()
        for i, (n, v, cue) in enumerate(rows):
            y = 1.5 - 0.85 * i
            r = Rectangle(width=6.2 * v, height=0.5, fill_color=YELLOW if n == "top 1,000" else BLUE_C, fill_opacity=0.85, stroke_width=0).move_to([-3.0, y, 0], aligned_edge=LEFT)
            bars.add(VGroup(r, Text(n, font_size=22).next_to([-3.0, y, 0], LEFT, buff=0.25), Text(f"{v * 100:.1f}% of the text", font_size=20).next_to(r, RIGHT, buff=0.15)))
        self.at("10")
        self.play(FadeIn(bars[0]), FadeIn(bars[1]), run_time=0.4)
        self.at("92")
        self.play(FadeIn(bars[2]), FadeIn(bars[3]), run_time=0.4)
        tw = ", ".join(w for w, _ in T["top_words"][:10])
        t1 = Text(f"most common: {tw}", font_size=20, color=GREY_A).move_to([0, -2.0, 0])
        t2 = Text(f"{T['seen_once']:,} words appear only once", font_size=22, color=RED_B).move_to([0, -2.7, 0])
        self.play(FadeIn(t1), run_time=0.3)
        self.at("once")
        self.play(FadeIn(t2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def repeat(self):
        self.section(6)
        self.clear_stage()
        h = Text("how stories begin (first four words)", font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        ops = T["top_openings"][:5]
        n = T["stories"]
        bars = VGroup()
        for i, (o, c) in enumerate(ops):
            y = 1.5 - 0.85 * i
            r = Rectangle(width=max(9.0 * c / n, 0.05), height=0.5, fill_color=YELLOW if i == 0 else BLUE_C, fill_opacity=0.85, stroke_width=0).move_to([-1.6, y, 0], aligned_edge=LEFT)
            bars.add(VGroup(r, Text(f"“{o}”", font_size=22).next_to([-1.6, y, 0], LEFT, buff=0.25), Text(f"{c / n * 100:.1f}%", font_size=20).next_to(r, RIGHT, buff=0.15)))
        self.at("60")
        self.play(FadeIn(bars[0]), run_time=0.4)
        self.at("9")
        self.play(FadeIn(bars[1:]), run_time=0.5)
        t = Text("the model will learn these first", font_size=24, color=GREY_A).move_to([0, -2.8, 0])
        self.at("learn")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def clean(self):
        self.section(7)
        self.clear_stage()
        frac = T["nonascii_chars"] / T["chars"]
        t1 = Text(f"characters outside plain ASCII: {frac * 100:.3f}%", font_size=30).move_to([0, 1.6, 0])
        top = "   ".join(f"{c}  {n:,}" for c, n in T["nonascii_top"][:5])
        t2 = Text(top, font_size=26, color=GREY_A).move_to([0, 0.5, 0])
        self.at("plain")
        self.play(FadeIn(t1), run_time=0.4)
        self.at("curly")
        self.play(FadeIn(t2), run_time=0.4)
        q = Text("duplicates?", font_size=36, color=YELLOW).move_to([0, -1.2, 0])
        self.at("duplicated")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("split")
        self.play(Create(hl), run_time=0.2)
        self.at("count")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

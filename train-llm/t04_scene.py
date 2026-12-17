"""Train Your Own LLM, episode 4 — Training a Tokenizer.

Render from the repo root:  ./render.sh train-llm t04
Numbers: code/t04_tokenizer/{tok.json, eval.json, equal_time.json}.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t04_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 4"
HERE = Path(__file__).parent / "code/t04_tokenizer"
TK = json.loads((HERE / "tok.json").read_text())["sizes"]
EV = json.loads((HERE / "eval.json").read_text())
EQ = json.loads((HERE / "equal_time.json").read_text())["750"]
KEYS = ["256 (bytes)", "1024", "4096", "8192", "16384"]
NAMES = {"256 (bytes)": "bytes", "1024": "1k", "4096": "4k", "8192": "8k", "16384": "16k"}
COLS = {"256 (bytes)": GREY_A, "1024": BLUE_C, "4096": YELLOW, "8192": GREEN_C, "16384": RED_C}
CODE = """tok = Tokenizer(models.BPE())
tok.pre_tokenizer = pre_tokenizers.ByteLevel()
trainer = trainers.BpeTrainer(vocab_size=4096)
tok.train_from_iterator(stories, trainer=trainer)
ids = np.array(tok.encode(text).ids, dtype=np.uint16)"""


class TokenizerVideo(VoicedScene):
    VIDEO = "t04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.bpe()         # 2
        self.sizes()       # 3
        self.cost()        # 4
        self.fair()        # 5
        self.step_time()   # 6
        self.equal()       # 7
        self.decision()    # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def pieces(self, toks, y, col=BLUE_C, size=24):
        g = VGroup()
        for t in toks:
            tx = Text(t.replace(" ", "␣"), font=MONO, font_size=size)
            g.add(VGroup(SurroundingRectangle(tx, buff=0.06, color=col, stroke_width=2), tx))
        return g.arrange(RIGHT, buff=0.08).move_to([0, y, 0])

    def hbars(self, vals, fmt, title, scale, cues):
        h = Text(title, font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        top = max(vals[k] for k in KEYS)
        out = VGroup()
        for i, k in enumerate(KEYS):
            y = 1.8 - 0.9 * i
            r = Rectangle(width=max(scale * vals[k] / top, 0.04), height=0.5, fill_color=COLS[k], fill_opacity=0.85, stroke_width=0).move_to([-2.2, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(NAMES[k], font_size=22, color=COLS[k]).next_to([-2.2, y, 0], LEFT, buff=0.25), Text(fmt(vals[k]), font_size=22).next_to(r, RIGHT, buff=0.15))
            out.add(g)
            if cues[i]:
                self.at(cues[i])
            self.play(FadeIn(g), run_time=0.3)
        return out

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        t = Text("Once upon a time", font_size=40).move_to([0, 1.4, 0])
        self.play(FadeIn(t), run_time=0.4)
        p = self.pieces(["Once", " upon", " a", " time"], 0.2, size=32)
        ids = VGroup(*[Text(str(n), font=MONO, font_size=26, color=YELLOW).next_to(p[i], DOWN, buff=0.3) for i, n in enumerate([1092, 1236, 264, 711])])
        self.at("chops")
        self.play(FadeIn(p, lag_ratio=0.2), run_time=0.6)
        self.at("numbers")
        self.play(FadeIn(ids, lag_ratio=0.2), run_time=0.5)
        n = Text("(numbers for illustration)", font_size=16, color=GREY_B).next_to(ids, DOWN, buff=0.2)
        q = Text("how many different pieces?", font_size=30, color=YELLOW).move_to([0, -2.4, 0])
        self.at("decision")
        self.play(FadeIn(q), FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def bpe(self):
        self.section(2)
        self.clear_stage()
        rows = [["s", "u", "n", "s", "h", "i", "n", "e"], ["s", "u", "n", "s", "h", "in", "e"], ["sun", "s", "h", "ine"],
                ["sunshine"]]
        h = Text("byte-pair encoding: merge the most common neighbouring pair, repeat", font_size=24).to_edge(UP, buff=0.6)
        self.at("byte")
        self.play(FadeIn(h), run_time=0.4)
        cur = self.pieces(rows[0], 0.8)
        self.at("256")
        self.play(FadeIn(cur), run_time=0.4)
        cues = ["pair", "merge", "repeat"]
        for r, cue in zip(rows[1:], cues):
            nxt = self.pieces(r, 0.8)
            self.at(cue)
            self.play(Transform(cur, nxt), run_time=0.6)
        n = Text("(merge order illustrative)", font_size=16, color=GREY_B).next_to(cur, DOWN, buff=0.3)
        t = Text("trained on our 300,000 cleaned stories", font_size=24, color=GREY_A).move_to([0, -1.6, 0])
        self.at("trained")
        self.play(FadeIn(t), FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def sizes(self):
        self.section(3)
        self.clear_stage()
        h = Text("the same sentence, two vocabularies", font_size=24).to_edge(UP, buff=0.5)
        self.play(FadeIn(h), run_time=0.3)
        l1 = Text(f"1,024 pieces: {TK['1024']['chars_per_token']:.1f} characters per piece", font_size=22, color=BLUE_C).move_to([0, 2.0, 0])
        p1 = self.pieces(TK["1024"]["sample_tokens"][14:], 1.2, BLUE_C, 22)
        self.at("thousand")
        self.play(FadeIn(l1), FadeIn(p1), run_time=0.5)
        l2 = Text(f"4,096 pieces: {TK['4096']['chars_per_token']:.1f} characters per piece", font_size=22, color=YELLOW).move_to([0, 0.0, 0])
        p2 = self.pieces(TK["4096"]["sample_tokens"][14:], -0.8, YELLOW, 22)
        self.at("4")
        self.play(FadeIn(l2), FadeIn(p2), run_time=0.5)
        t = Text(f"8,192: {TK['8192']['chars_per_token']:.2f}   ·   16,384: {TK['16384']['chars_per_token']:.2f} characters per piece", font_size=24, color=GREY_A).move_to([0, -2.3, 0])
        self.at("8")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def cost(self):
        self.section(4)
        self.clear_stage()
        h = Text("parameters at width 128", font_size=26).to_edge(UP, buff=0.6)
        self.at("row")
        self.play(FadeIn(h), run_time=0.3)
        body = EV["1024"]["params"] - 1024 * 128 - 256 * 128
        rows = [("rest of the model", body, GREY_A)] + [(f"{NAMES[k]} vocabulary table", TK[k]["embedding_params_d128"], COLS[k]) for k in ("1024", "4096", "16384")]
        top = max(r[1] for r in rows)
        for i, (n, v, c) in enumerate(rows):
            y = 1.6 - 0.95 * i
            r = Rectangle(width=6.0 * v / top, height=0.55, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-1.6, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(n, font_size=22, color=c).next_to([-1.6, y, 0], LEFT, buff=0.25), Text(f"{v / 1e6:.2f}M", font_size=22).next_to(r, RIGHT, buff=0.15))
            if i == 3:
                self.at("2")
            self.play(FadeIn(g), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def fair(self):
        self.section(5)
        self.clear_stage()
        bpc = {k: EV[k]["bits_per_char"] for k in KEYS}
        self.hbars(bpc, lambda v: f"{v:.2f} bits", "loss per character, same model, same 7,000 steps", 6.5,
                   ["bytes", "1000", "4000", None, "16000"])
        t = Text("bigger looks better", font_size=24, color=GREEN_B).move_to([0, -2.9, 0])
        self.at("bigger")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def step_time(self):
        self.section(6)
        self.clear_stage()
        ms = {k: EV[k]["step_s"] * 1000 for k in KEYS}
        self.hbars(ms, lambda v: f"{v:.0f} ms per step", "time per training step (the output layer scores every piece)", 6.5,
                   ["92", None, "190", None, "535"])
        self.end_section()

    # ------------------------------------------------------------------ 7
    def equal(self):
        self.section(7)
        self.clear_stage()
        lc = {k: EQ[k]["loss_per_char"] for k in KEYS}
        h = Text("the same 12.5 minutes of training: loss per character (lower is better)", font_size=24).to_edge(UP, buff=0.6)
        self.at("same")
        self.play(FadeIn(h), run_time=0.3)
        top = max(lc.values())
        for i, k in enumerate(KEYS):
            y = 1.8 - 0.9 * i
            r = Rectangle(width=5.4 * lc[k] / top, height=0.5, fill_color=COLS[k], fill_opacity=0.85, stroke_width=0).move_to([-2.2, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(NAMES[k], font_size=22, color=COLS[k]).next_to([-2.2, y, 0], LEFT, buff=0.25),
                       Text(f"{lc[k]:.3f}  (step {EQ[k]['step']:,})", font_size=20).next_to(r, RIGHT, buff=0.15))
            self.play(FadeIn(g), run_time=0.25)
        w = Text("4k wins · 16k last", font_size=26, color=YELLOW).move_to([0, -2.9, 0])
        self.at("wins")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def decision(self):
        self.section(8)
        self.clear_stage()
        t = Text("our big model: 4,096 pieces", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        self.at("096")
        self.play(FadeIn(t), run_time=0.5)
        s = Text("wider models spend a smaller share on the output layer\n→ bigger models can afford bigger vocabularies",
                 font_size=24, color=GREY_A, line_spacing=0.9).move_to([0, -0.6, 0])
        self.at("wider")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("byte")
        self.play(Create(hl), run_time=0.2)
        self.at("vocabulary")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("stories")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.at("numbers")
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

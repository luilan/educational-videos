"""Train Your Own LLM, episode 10 — Measuring It Honestly.

Render from the repo root:  ./render.sh train-llm t10
Numbers: code/t10_measuring/{measure.json, measure_t06model.json, details.json}.
"""
import json
import math
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t10_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 10"
HERE = Path(__file__).parent / "code/t10_measuring"
M = json.loads((HERE / "measure.json").read_text())
M6 = json.loads((HERE / "measure_t06model.json").read_text())
DET = json.loads((HERE / "details.json").read_text())
SENT = "The curious octopus whispered to the lighthouse."
# tok_4096.json and GPT-2's tokenizer on SENT (printed with tokenizers / transformers, 19 Dec 2026)
OURS_TOK = ["The", " curious", " octopus", " whispered", " to", " the", " light", "h", "ouse", "."]
GPT2_TOK = ["The", " curious", " oct", "opus", " whispered", " to", " the", " lighthouse", "."]
KINDS = ["agreement", "pronoun", "a/an", "past tense"]
CODE = """def score(text):                      # total loss of a sentence
    x = torch.tensor([[EOT] + tk.encode(text).ids])
    logits, _ = model(x[:, :-1])
    return F.cross_entropy(logits[0], x[0, 1:], reduction="sum")

passed = score(good) < score(bad)    # prefers the correct one?"""


def pct(x):
    return f"{100 * x:.0f}%"


class MeasuringVideo(VoicedScene):
    VIDEO = "t10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        self.hook()          # 1
        self.perplexity()    # 2
        self.per_char()      # 3
        self.result()        # 4-5
        self.grammar()       # 6-7
        self.failures()      # 8
        self.error_bars()    # 9
        self.code()          # 10
        self.outro()         # 11

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        n = Text("test loss 1.36", font_size=56, color=YELLOW)
        self.at("36")
        self.play(FadeIn(n), run_time=0.4)
        q = Text("good?", font_size=40, color=GREY_A).next_to(n, DOWN, buff=0.4)
        self.at("good")
        self.play(FadeIn(q), run_time=0.3)
        r = VGroup(Text("1. compare with a real model", font_size=26), Text("2. test what the loss cannot show", font_size=26)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.25).next_to(q, DOWN, buff=0.7)
        self.at("compare")
        self.play(FadeIn(r[0]), run_time=0.3)
        self.at("test")
        self.play(FadeIn(r[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def perplexity(self):
        self.section(2)
        self.clear_stage()
        lpt = DET["our_loss_per_token"]
        f = Text("perplexity = e ^ (loss per token)", font_size=40).move_to([0, 2.0, 0])
        self.at("raise")
        self.play(Write(f), run_time=0.8)
        v = Text(f"e ^ {lpt:.2f} = {math.exp(lpt):.1f}", font_size=44, color=YELLOW).next_to(f, DOWN, buff=0.5)
        note = Text("300 test stories, whole stories", font_size=20, color=GREY_B).next_to(v, DOWN, buff=0.2)
        self.at("300")
        self.play(FadeIn(v), FadeIn(note), run_time=0.4)
        boxes = VGroup(*[VGroup(RoundedRectangle(width=1.6, height=0.8, corner_radius=0.1, color=BLUE_C),
                                Text(w, font_size=24)) for w in ("girl", "boy", "dog")]).arrange(RIGHT, buff=0.4).move_to([0, -2.2, 0])
        for b in boxes:
            b[1].move_to(b[0])
        cap = Text("“as unsure as choosing between about three tokens”", font_size=20, color=GREY_A).next_to(boxes, DOWN, buff=0.25)
        self.at("choosing")
        self.play(FadeIn(boxes, lag_ratio=0.2), FadeIn(cap), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def tokens_row(self, toks, color, y):
        boxes = VGroup()
        for t in toks:
            lab = Text(t.replace(" ", "␣"), font=MONO, font_size=20)
            box = SurroundingRectangle(lab, buff=0.08, color=color, stroke_width=2)
            boxes.add(VGroup(box, lab))
        boxes.arrange(RIGHT, buff=0.06).move_to([-0.9, y, 0])
        return boxes

    def per_char(self):
        self.section(3)
        self.clear_stage()
        s = Text(SENT, font_size=28).move_to([0, 2.6, 0])
        self.play(FadeIn(s), run_time=0.3)
        rows = []
        for lab, toks, c, cue, y in (("GPT-2 (50,257 pieces)", GPT2_TOK, ORANGE, "gpt", 1.2), ("ours (4,096 pieces)", OURS_TOK, BLUE_C, "4", 0.0)):
            r = self.tokens_row(toks, c, y)
            l = Text(lab, font_size=20, color=c).next_to(r, UP, buff=0.12).align_to(r, LEFT)
            n = Text(f"{len(toks)} tokens", font_size=20, color=c).next_to(r, RIGHT, buff=0.2)
            self.at(cue)
            self.play(FadeIn(r, lag_ratio=0.05), FadeIn(l), FadeIn(n), run_time=0.5)
            rows.append(VGroup(r, l, n))
        f = Text("loss per character = total loss of the story ÷ number of characters", font_size=28).move_to([0, -1.9, 0])
        self.at("divide")
        self.play(Write(f), run_time=0.8)
        c = Text(f"same text → same denominator ({len(SENT)} characters here)", font_size=20, color=GREEN_B).next_to(f, DOWN, buff=0.3)
        self.at("same")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def bar(self, lab, v, c, y, scale=6.0, fmt="{:.2f}"):
        r = Rectangle(width=scale * v, height=0.6, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-0.6, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(lab, font_size=22, color=c).next_to([-0.6, y, 0], LEFT, buff=0.25), Text(fmt.format(v), font_size=24).next_to(r, RIGHT, buff=0.15))

    def result(self):
        self.section(4)
        self.clear_stage()
        h = Text("bits per character on 300 unseen test stories (lower is better)", font_size=24).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.3)
        rows = [("ours, one day (22.5M)", M["ours"]["bits_per_char"], YELLOW, "43", 1.2),
                ("GPT-2 small (124M)", M["gpt2"]["bits_per_char"], ORANGE, "87", 0.0),
                ("ours, 44 minutes (episode 6)", M6["ours"]["bits_per_char"], GREY_A, "69", -1.2)]
        for lab, v, c, cue, y in rows:
            g = self.bar(lab, v, c, y)
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        self.end_section()

        self.section(5)
        self.clear_stage()
        cols = VGroup(
            VGroup(Text("GPT-2", font_size=30, color=ORANGE), Text("trained on web pages", font_size=22),
                   Text("never saw TinyStories", font_size=22)).arrange(DOWN, buff=0.25),
            VGroup(Text("ours", font_size=30, color=YELLOW), Text("trained on TinyStories", font_size=22),
                   Text("tested on more of the same", font_size=22)).arrange(DOWN, buff=0.25)).arrange(RIGHT, buff=2.0).move_to([0, 0.6, 0])
        self.at("no")
        self.play(FadeIn(cols[0]), run_time=0.4)
        self.at("trained")
        self.play(FadeIn(cols[1]), run_time=0.4)
        t = Text("a specialist wins at home", font_size=32, color=GREEN_B).move_to([0, -1.8, 0])
        self.at("specialist")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def grammar(self):
        self.section(6)
        self.clear_stage()
        h = Text("240 minimal pairs: which sentence gets the higher probability?", font_size=24).to_edge(UP, buff=0.6)
        self.at("240")
        self.play(FadeIn(h), run_time=0.3)
        ex = [("agreement", "The little bird plays in the park.", "The little bird play in the park.", "agreement"),
              ("pronoun", "Lily was a happy girl. She liked to play.", "Lily was a happy girl. He liked to play.", "pronouns"),
              ("a/an", "Tom saw an apple on the table.", "Tom saw a apple on the table.", "apple"),
              ("past tense", "Yesterday, Mia played with a friend.", "Yesterday, Mia play with a friend.", "past")]
        for i, (k, good, bad, cue) in enumerate(ex):
            y = 1.7 - 1.15 * i
            g = VGroup(Text(k, font_size=20, color=YELLOW).move_to([-5.4, y, 0]),
                       Text("✓ " + good, font_size=20, color=GREEN_B).move_to([-4.3, y + 0.22, 0], aligned_edge=LEFT),
                       Text("✗ " + bad, font_size=20, color=RED_B).move_to([-4.3, y - 0.22, 0], aligned_edge=LEFT))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.35)
        self.end_section()

        self.section(7)
        self.clear_stage()
        ax_x = [-4.5, -1.5, 1.5, 4.5]
        base = -1.8
        hgt = 3.6
        title = Text("grammar test: share of pairs right", font_size=24).to_edge(UP, buff=0.6)
        legend = VGroup(Square(0.25, fill_color=ORANGE, fill_opacity=0.9, stroke_width=0), Text("GPT-2", font_size=18),
                        Square(0.25, fill_color=YELLOW, fill_opacity=0.9, stroke_width=0), Text("ours", font_size=18),
                        Square(0.25, fill_color=GREY_B, fill_opacity=0.9, stroke_width=0), Text("episode 6 model", font_size=18)
                        ).arrange(RIGHT, buff=0.15).next_to(title, DOWN, buff=0.2)
        self.play(FadeIn(title), FadeIn(legend), run_time=0.3)
        g2, ours, old = VGroup(), VGroup(), VGroup()
        for x, k in zip(ax_x, KINDS):
            for grp, src, c, dx in ((g2, M["grammar"]["gpt2"], ORANGE, -0.75), (ours, M["grammar"]["ours"], YELLOW, 0.0),
                                    (old, M6["grammar"]["ours"], GREY_B, 0.75)):
                v = src[k]
                r = Rectangle(width=0.6, height=hgt * v, fill_color=c, fill_opacity=0.9, stroke_width=0).move_to([x + dx, base, 0], aligned_edge=DOWN)
                grp.add(VGroup(r, Text(pct(v), font_size=15).next_to(r, UP, buff=0.08)))
        labels = VGroup(*[Text(k, font_size=20).move_to([x, base - 0.35, 0]) for x, k in zip(ax_x, KINDS)])
        self.play(FadeIn(labels), run_time=0.2)
        self.at("gpt")
        self.play(FadeIn(g2, lag_ratio=0.1), run_time=0.5)
        tot = Text(f"ours, all pairs: {pct(M['grammar']['ours']['all'])}", font_size=22, color=YELLOW).move_to([0, -3.0, 0])
        self.at("96")
        self.play(FadeIn(ours, lag_ratio=0.1), FadeIn(tot), run_time=0.6)
        self.at("70")
        self.play(FadeIn(old, lag_ratio=0.1), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def failures(self):
        self.section(8)
        self.clear_stage()
        h = Text("where our model goes wrong (prefers the red one)", font_size=24).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.3)
        fails = {(k, g, b) for k, g, b in DET["unique_failures"]}
        show = [("Amy saw an owl on the table.", "Amy saw a owl on the table.", "prefer"),
                ("Lily saw an umbrella on the table.", "Lily saw a umbrella on the table.", "umbrella"),
                ("The little cats sing in the park.", "The little cats sings in the park.", "cat")]
        for i, (good, bad, cue) in enumerate(show):
            assert any(g == good and b == bad for _, g, b in fails), good
            y = 1.4 - 1.2 * i
            g = VGroup(Text("✗ " + bad, font_size=24, color=RED_B), Text("✓ " + good, font_size=20, color=GREY_B)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([-4.8, y, 0], aligned_edge=LEFT)
            self.at(cue)
            self.play(FadeIn(g), run_time=0.35)
        t = Text("rare words · plural subjects", font_size=26, color=YELLOW).move_to([0, -2.4, 0])
        self.at("rare")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def error_bars(self):
        self.section(9)
        self.clear_stage()
        h = Text("60 pairs per kind: ± one standard error", font_size=24).to_edge(UP, buff=0.8)
        self.at("60")
        self.play(FadeIn(h), run_time=0.3)
        ax = NumberLine(x_range=[50, 100, 10], length=8, include_numbers=False, color=GREY_B).move_to([1.4, -2.0, 0])
        nums = VGroup(*[Text(str(v), font_size=18, color=GREY_B).next_to(ax.n2p(v), DOWN, buff=0.15) for v in range(50, 101, 10)])
        self.play(Create(ax), FadeIn(nums), run_time=0.3)
        rows = [("ours, agreement", M["grammar"]["ours"]["agreement"], YELLOW, 1.2),
                ("ours, a/an", M["grammar"]["ours"]["a/an"], YELLOW, 0.3),
                ("episode 6, agreement", M6["grammar"]["ours"]["agreement"], GREY_B, -0.9)]
        grps = []
        for lab, p, c, y in rows:
            se = 100 * math.sqrt(p * (1 - p) / 60)
            x = ax.n2p(100 * p)[0]
            seg = Line([ax.n2p(100 * p - se)[0], y, 0], [ax.n2p(min(100, 100 * p + se))[0], y, 0], color=c, stroke_width=4)
            grps.append(VGroup(seg, Dot([x, y, 0], color=c), Text(lab, font_size=20, color=c).next_to([ax.n2p(50)[0], y, 0], LEFT, buff=0.2),
                               Text(f"{100 * p:.0f} ± {se:.0f}", font_size=18).next_to([x, y, 0], UP, buff=0.15)))
        self.play(FadeIn(grps[0]), FadeIn(grps[1]), run_time=0.4)
        t1 = Text("overlap: no real difference", font_size=20, color=GREY_A).move_to([ax.n2p(72)[0], 0.75, 0])
        self.at("nothing")
        self.play(FadeIn(t1), run_time=0.3)
        t2 = Text("far apart: real", font_size=20, color=GREEN_B).next_to(grps[2], RIGHT, buff=0.4)
        self.at("real")
        self.play(FadeIn(grps[2]), FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[3])
        self.at("score")
        self.play(Create(hl), run_time=0.2)
        self.at("compare")
        self.play(highlight(hl, code, 5), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

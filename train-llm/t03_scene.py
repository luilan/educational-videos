"""Train Your Own LLM, episode 3 — Cleaning and Deduplication.

Render from the repo root:  ./render.sh train-llm t03
Numbers: code/t03_cleaning/{scan.json, flags_check.json, build.json, memo.json}.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t03_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 3"
HERE = Path(__file__).parent / "code/t03_cleaning"
SC = json.loads((HERE / "scan.json").read_text())
FC = json.loads((HERE / "flags_check.json").read_text())
M = json.loads((HERE / "memo.json").read_text())
CODE = """key = hash(re.sub(r"[^a-z0-9]+", " ", story.lower()))   # copies
sig = minhash(shingles(story, 5))                        # near copies
# compare datasets with 2+ seeds: the seed alone moved loss 0.013"""
COL = {"raw": GREY_A, "clean": GREEN_C, "dirty": GOLD, "dirty_heavy": RED_C}


class CleanVideo(VoicedScene):
    VIDEO = "t03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.dups()        # 2
        self.quality()     # 3
        self.experiment()  # 4-7
        self.memo()        # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        items = VGroup(*[Text(t, font_size=28, color=c) for t, c in (("duplicates", GOLD), ("broken text", RED_B),
                                                                       ("test questions leaking in", BLUE_B))]).arrange(DOWN, buff=0.4).move_to([0, 0.8, 0])
        self.at("messy")
        self.play(FadeIn(items, lag_ratio=0.3), run_time=1.0)
        q = Text("does cleaning make a better model?", font_size=30, color=YELLOW).move_to([0, -1.4, 0])
        self.at("actually")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def dups(self):
        self.section(2)
        self.clear_stage()
        rows = VGroup(Text(f"{SC['stories']:,} stories fingerprinted", font_size=28),
                      Text(f"exact or near-exact copies: {SC['norm_dups']}", font_size=28, color=YELLOW),
                      Text(f"similar-story search (MinHash): {SC['candidate_pairs']:,} candidate pairs → {SC['near_dups']} real copy", font_size=26, color=YELLOW),
                      Text(f"overlap with the test set: {SC['test_overlap']}", font_size=28, color=GREEN_B)).arrange(DOWN, buff=0.45).move_to([0, 0.4, 0])
        self.at("fingerprinted")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.at("one")
        self.play(FadeIn(rows[1]), run_time=0.3)
        self.at("suspicious")
        self.play(FadeIn(rows[2]), run_time=0.4)
        self.at("overlap")
        self.play(FadeIn(rows[3]), run_time=0.3)
        t = Text("already deduplicated", font_size=26, color=GREY_A).move_to([0, -2.4, 0])
        self.at("already")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def quality(self):
        self.section(3)
        self.clear_stage()
        f = SC["flags"]
        rows = [("cut off mid-sentence", FC["really_unfinished"], RED_C, "mid"), ("repeats a sentence 3+ times", f["repeats"], GOLD, "repeat"),
                ("odd characters", f["odd_chars"], BLUE_C, "odd"), ("very short", f["short"], GREY_A, None)]
        top = max(r[1] for r in rows)
        bars = VGroup()
        for i, (n, v, c, cue) in enumerate(rows):
            y = 2.2 - 0.75 * i
            r = Rectangle(width=max(5.0 * v / top, 0.04), height=0.45, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-0.4, y, 0], aligned_edge=LEFT)
            g = VGroup(r, Text(n, font_size=20, color=c).next_to([-0.4, y, 0], LEFT, buff=0.25), Text(f"{v:,}", font_size=20).next_to(r, RIGHT, buff=0.15))
            bars.add(g)
            if cue:
                self.at(cue)
            self.play(FadeIn(g), run_time=0.3)
        tot = Text(f"{SC['flagged_any'] / SC['stories'] * 100:.1f}% of stories in total", font_size=24, color=YELLOW).move_to([0, -0.8, 0])
        self.at("total")
        self.play(FadeIn(tot), run_time=0.3)
        ex = FC["examples"]["unfinished_the_end"].replace("\n", " / ")
        m = Text(f"{FC['ending_the_end']:,} flagged as unfinished just end with “The End”:", font_size=22, color=RED_B).move_to([0, -1.9, 0])
        e = Text(f"“…{ex[-70:]}”", font=MONO, font_size=18, color=GREY_A).move_to([0, -2.6, 0])
        self.at("mistakes")
        self.play(FadeIn(m), FadeIn(e), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4-7
    def bar(self, ax, x, v, col, lab):
        r = Rectangle(width=0.75, height=ax.c2p(0, v)[1] - ax.c2p(0, 0.83)[1], fill_color=col, fill_opacity=0.85, stroke_width=0)
        r.move_to(ax.c2p(x, 0.83), aligned_edge=DOWN)
        return VGroup(r, Text(f"{v:.3f}", font_size=18).next_to(r, UP, buff=0.06),
                      Text(lab, font_size=16, color=GREY_B, line_spacing=0.85).next_to(ax.c2p(x, 0.83), DOWN, buff=0.12))

    def experiment(self):
        self.section(4)
        self.clear_stage()
        boxes = VGroup(*[VGroup(RoundedRectangle(width=3.4, height=1.0, corner_radius=0.15, color=c),
                                Text(t, font_size=22, color=c)) for t, c in (("as they are", GREY_A), ("cleaned (−0.6%)", GREEN_C),
                                                                            ("30% copies of\n1,000 favourites", GOLD))]).arrange(RIGHT, buff=0.5).move_to([0, 0.8, 0])
        for b in boxes:
            b[1].move_to(b[0])
        m = Text("same 1.4M-parameter model · same budget (29M characters) · 300,000 stories", font_size=22, color=GREY_B).move_to([0, -0.6, 0])
        self.at("small")
        self.play(FadeIn(m), run_time=0.3)
        self.at("three")
        self.play(FadeIn(boxes, lag_ratio=0.3), run_time=1.0)
        self.end_section()

        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 8, 1], y_range=[0.83, 0.88, 0.01], x_length=10, y_length=4.4, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False}).move_to([0, -0.5, 0])
        yl = VGroup(*[Text(f"{v:.2f}", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0.83, 0.85, 0.87)])
        yt = Text("test loss per character (lower is better)", font_size=20, color=GREY_B).next_to(ax, UP, buff=0.15).align_to(ax, LEFT)
        self.play(Create(ax), FadeIn(yl), FadeIn(yt), run_time=0.4)
        L = lambda k: M[k]["test_loss"]["mean"]
        s0 = [self.bar(ax, 1, L("raw"), COL["raw"], "as they are\nseed 0"), self.bar(ax, 2, L("clean"), COL["clean"], "cleaned\nseed 0"),
              self.bar(ax, 3, L("dirty"), COL["dirty"], "dirty\nseed 0")]
        for b, cue in zip(s0, ("853", "859", "847")):
            self.at(cue)
            self.play(FadeIn(b), run_time=0.3)
        q = Text("dirty data wins?", font_size=24, color=GOLD).move_to([3.0, 2.9, 0])
        self.at("wins")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

        self.section(6)
        s1 = [self.bar(ax, 4.5, L("raw_s1"), COL["raw"], "as they are\nseed 1"), self.bar(ax, 5.5, L("clean_s1"), COL["clean"], "cleaned\nseed 1"),
              self.bar(ax, 6.5, L("dirty_s1"), COL["dirty"], "dirty\nseed 1")]
        self.at("seed")
        self.play(FadeOut(q), FadeIn(s1[0]), run_time=0.4)
        n = Text(f"same data, other seed: +{M['raw_s1_minus_raw']['mean']:.3f}", font_size=22, color=RED_B).move_to([3.0, 2.9, 0])
        self.at("013")
        self.play(FadeIn(n), run_time=0.3)
        self.at("second")
        self.play(FadeIn(s1[1]), FadeIn(s1[2]), run_time=0.4)
        c = Text("no consistent effect", font_size=24, color=YELLOW).move_to([-2.6, 2.9, 0])
        self.at("consistent")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

        self.section(7)
        h = self.bar(ax, 7.7, L("dirty_heavy"), COL["dirty_heavy"], "100 stories\n×900, seed 0")
        self.at("extreme")
        self.play(FadeIn(h), FadeOut(n), FadeOut(c), run_time=0.5)
        t = Text("worse than all four runs without duplication", font_size=22, color=RED_B).move_to([0, 2.9, 0])
        self.at("worse")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def memo(self):
        self.section(8)
        self.clear_stage()
        h = Text("give 100 characters of a story; how many more does it get exactly right?", font_size=24).to_edge(UP, buff=0.7)
        self.at("heart")
        self.play(FadeIn(h), run_time=0.4)
        d = M["dirty_heavy"]
        rows = VGroup(Text(f"stories seen ~900× in training: {d['favourites_x900']['mean_prefix']:.1f} characters", font_size=28, color=RED_B),
                      Text(f"ordinary stories:                 {d['others']['mean_prefix']:.1f} characters", font_size=28, color=GREY_A),
                      Text("recited word for word: 0 of 300", font_size=28, color=YELLOW)).arrange(DOWN, buff=0.45, aligned_edge=LEFT).move_to([0, 0.2, 0])
        self.at("matched")
        self.play(FadeIn(rows, lag_ratio=0.3), run_time=0.9)
        t = Text("too small to memorise: the big model gets tested in episode 11", font_size=22, color=GREY_A).move_to([0, -2.2, 0])
        self.at("small")
        self.play(FadeIn(t), run_time=0.3)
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
        self.at("hash")
        self.play(Create(hl), run_time=0.2)
        self.at("min")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("seeds")
        self.play(highlight(hl, code, 2), run_time=0.2)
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

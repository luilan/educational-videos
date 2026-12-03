"""Interpretability, Hands-On, episode 14 — Do We Understand It? (series finale).

Render from the repo root:  ./render.sh interpretability i14
Numbers come from code/i14_do_we_understand_it (understand.json, midlayer.json) and code/i11_circuit_for_addition.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from i14_script import TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 14"
U = json.load(open("code/i14_do_we_understand_it/understand.json"))
M = json.load(open("code/i14_do_we_understand_it/midlayer.json"))
C11 = json.load(open("code/i11_circuit_for_addition/mask.json"))
RUN = [r for r in C11["runs"] if r["lam"] == 0.05][0]
CODE = """d = mid[carry].mean(0) - mid[~carry].mean(0)   # after layer 2's attention, at "="
x[:, eq] += d                                    # no carry -> carry
x[:, eq] -= d                                    # carry -> no carry"""
RECAP = [("2", "probes", "a control task"), ("3", "logit lens", "the tuned lens"), ("4", "patching", "positions that can't matter"),
         ("5", "attribution", "real patching"), ("6", "superposition", "sparsity sweep"), ("7", "sparse autoencoder", "loss when spliced in"),
         ("8", "feature labels", "simulation vs control"), ("9", "steering", "a random vector"), ("10", "induction heads", "ablation, 1-layer model"),
         ("11", "circuits", "random circuits, new sums"), ("12", "fact editing", "the neighbours"), ("13", "illusions", "delete, remove together, new data")]


def pct(x):
    return f"{100 * x:.0f}%"


class UnderstandVideo(VoicedScene):
    VIDEO = "i14"

    def construct(self):
        play_token_intro(self, TITLE, 14, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.predict()     # 2
        self.fail()        # 3
        self.works()       # 4
        self.compress()    # 5
        self.score()       # 6
        self.recap()       # 7
        self.lesson()      # 8
        self.code()        # 9
        self.thanks()      # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def cards(self):
        out = VGroup()
        for name, q, col in (("PREDICT", "does it say what\nthe model computes?", PROBE_C), ("CONTROL", "can we change the\nbehaviour with it?", CAUSE_C),
                             ("COMPRESS", "how small is\nthe working part?", FEAT_C)):
            box = RoundedRectangle(width=3.8, height=2.2, corner_radius=0.15, color=col, fill_color=col, fill_opacity=0.08)
            t = VGroup(Text(name, font_size=28, color=col), Text(q, font_size=18, color=GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.25)
            out.add(VGroup(box, t.move_to(box)))
        return out.arrange(RIGHT, buff=0.4)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        t = Text("13 episodes of tools. Do we understand the adder?", font_size=28, color=GREY_A).move_to([0, 2.2, 0])
        self.at("13")
        self.play(FadeIn(t), run_time=0.4)
        c = self.cards().move_to([0, -0.4, 0])
        for card, cue in zip(c, ("predict", "control", "compress")):
            self.at(cue)
            self.play(FadeIn(card, shift=0.2 * UP), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 2. predict
    def predict(self):
        self.section(2)
        self.clear_stage()
        t = Text('PREDICT: variance of the activation at "=" explained by our variables (new sums)', font_size=21, color=PROBE_C).to_edge(UP, buff=0.5)
        self.at("story")
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -2.0, 3.6
        cols = [("the four\ndigits", GREY_B), ("+ the\ncarry", CAUSE_C), ("+ the answer\ndigits", GOOD)]
        groups = VGroup()
        for gi, stage in enumerate(("after layer 1", "after layer 2")):
            g = VGroup()
            for i, ((lab, col), (k, v)) in enumerate(zip(cols, U["predict_r2"][stage].items())):
                x = -5.2 + gi * 6.2 + i * 1.6
                r = Rectangle(width=1.0, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(pct(v), font_size=20, color=col).next_to(r, UP, buff=0.06),
                             Text(lab, font_size=15, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.12)))
            hd = Text(stage, font_size=20, color=GREY_A).move_to([-3.6 + gi * 6.2, 2.1, 0])
            ln = Line([-6.0 + gi * 6.2, base_y, 0], [-1.6 + gi * 6.2, base_y, 0], color=GREY_C)
            groups.add(VGroup(hd, ln, g))
        self.at("digits")
        self.play(FadeIn(groups[0][:2]), FadeIn(groups[1][:2]), FadeIn(groups[0][2][0]), FadeIn(groups[1][2][0]), run_time=0.5)
        self.play(FadeIn(groups[0][2][1]), FadeIn(groups[1][2][1]), run_time=0.4)
        self.at("98")
        self.play(FadeIn(groups[0][2][2]), run_time=0.3)
        self.at("95")
        self.play(FadeIn(groups[1][2][2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. control fails
    def fail(self):
        self.section(3)
        self.clear_stage()
        t = Text("CONTROL, first try", font_size=26, color=CAUSE_C).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        toks = VGroup()
        for s, col in zip("23+45=", [GREY_B] * 5 + [CAUSE_C]):
            sq = Square(0.7, stroke_color=col, stroke_width=2)
            toks.add(VGroup(sq, Text(s, font=MONO, font_size=28, color=col).move_to(sq)))
        toks.arrange(RIGHT, buff=0.08).move_to([-3.0, 1.0, 0])
        src = VGroup()
        for s, col in zip("28+45=", [GREY_B] * 5 + [CAUSE_C]):
            sq = Square(0.7, stroke_color=col, stroke_width=2)
            src.add(VGroup(sq, Text(s, font=MONO, font_size=28, color=col).move_to(sq)))
        src.arrange(RIGHT, buff=0.08).move_to([3.0, 1.0, 0])
        l1 = Text("no carry: 68", font_size=18, color=GREY_A).next_to(toks, DOWN, buff=0.2)
        l2 = Text("carry: 73", font_size=18, color=GREY_A).next_to(src, DOWN, buff=0.2)
        self.at("probes")
        self.play(FadeIn(toks), FadeIn(src), FadeIn(l1), FadeIn(l2), run_time=0.4)
        arr = CurvedArrow(src[5].get_top() + 0.1 * UP, toks[5].get_top() + 0.1 * UP, angle=TAU / 6, color=CAUSE_C)
        al = Text('copy the whole activation after layer 1 at "="', font_size=18, color=CAUSE_C).move_to([0, 2.5, 0])
        self.at("copy")
        self.play(Create(arr), FadeIn(al), run_time=0.6)
        w = U["control"]["="]["whole_stream"]
        r = VGroup(Text(f"answers that change as predicted: {100 * w['moved']:.1f}%", font_size=24, color=BAD),
                   Text(f"answers unchanged: {pct(w['unchanged'])}   ({U['control']['pairs']} test sums)", font_size=20, color=GREY_A)).arrange(DOWN, buff=0.2).move_to([0, -1.5, 0])
        self.at("almost")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. control works
    def works(self):
        self.section(4)
        self.clear_stage()
        t = Text("CONTROL, at the right place: after layer 2's attention, at \"=\"", font_size=22, color=CAUSE_C).to_edge(UP, buff=0.5)
        n = Text("layer 2's heads read the digits again (episode 11) and recompute the carry", font_size=18, color=GREY_A).next_to(t, DOWN, buff=0.15)
        self.at("reads")
        self.play(FadeIn(t), FadeIn(n), run_time=0.4)
        S = M["steer"]["after layer 2 attention"]["by_alpha"]
        L1 = M["steer"]["after layer 1"]["by_alpha"]
        base_y, unit = -2.1, 3.3
        bars = VGroup()
        for i, row in enumerate(S):
            x = -5.4 + i * 1.5
            for j, (v, col) in enumerate(((row["moved"], CAUSE_C), (row["random_moved_mean"], CTRL_C))):
                r = Rectangle(width=0.5, height=max(0.03, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x - 0.27 + 0.54 * j, base_y, 0], aligned_edge=DOWN)
                bars.add(VGroup(r, Text(pct(v), font_size=14, color=col).next_to(r, UP, buff=0.05)))
            bars.add(Text(f"×{row['alpha']:g}", font_size=16, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12))
        bl = Line([-6.2, base_y, 0], [-0.2, base_y, 0], color=GREY_C)
        xt = Text("push = average carry difference ×", font_size=15, color=GREY_B).move_to([-3.2, base_y - 0.75, 0])
        leg = VGroup(Text("tens digit moves by exactly one", font_size=16, color=CAUSE_C), Text("random push of the same size (20 draws)", font_size=16, color=CTRL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([3.4, -2.2, 0])
        self.at("push")
        self.play(Create(bl), FadeIn(xt), FadeIn(leg[0]), *[FadeIn(b) for k, b in enumerate(bars) if k % 3 != 1], run_time=0.8)
        big = Text(f"×1: {round(S[1]['moved'] * M['steer']['sums'])} of {M['steer']['sums']} test sums", font_size=26, color=CAUSE_C).move_to([3.4, 0.6, 0])
        ex = Text("23+45 = 68  →  78", font=MONO, font_size=26, color=GREY_A).next_to(big, DOWN, buff=0.3)
        self.at("tens")
        self.play(FadeIn(big), FadeIn(ex), run_time=0.4)
        l1 = Text(f"the same push after layer 1: {pct(L1[1]['moved'])}", font_size=20, color=GREY_A).next_to(ex, DOWN, buff=0.5)
        self.at("random")
        self.play(FadeIn(leg[1]), *[FadeIn(b) for k, b in enumerate(bars) if k % 3 == 1], FadeIn(l1), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 5. compress
    def compress(self):
        self.section(5)
        self.clear_stage()
        t = Text("COMPRESS: the smallest part that still adds (episode 11)", font_size=24, color=FEAT_C).to_edge(UP, buff=0.5)
        self.at("compress")
        self.play(FadeIn(t), run_time=0.3)
        heads = VGroup(*[Square(0.5, color=PROBE_C, fill_color=PROBE_C, fill_opacity=0.8) for _ in range(8)]).arrange_in_grid(2, 4, buff=0.12)
        hl = Text("8 of 8 heads", font_size=22, color=PROBE_C).next_to(heads, DOWN, buff=0.2)
        kept = sum(RUN["neurons_kept"])
        neu = VGroup(*[Square(0.11, stroke_width=0, fill_color=(MODEL_C if i < kept else GREY_E), fill_opacity=0.9) for i in range(512)]).arrange_in_grid(16, 32, buff=0.03)
        nl = Text(f"{kept} of 512 neurons", font_size=22, color=MODEL_C).next_to(neu, DOWN, buff=0.2)
        row = VGroup(VGroup(heads, hl), VGroup(neu, nl)).arrange(RIGHT, buff=1.2).move_to([0, 0.4, 0])
        self.at("218")
        self.play(FadeIn(row), run_time=0.6)
        r = Text(f"keep {pct(RUN['accuracy_test'])} of new sums  (random {kept} neurons: {pct(RUN['random_test_mean'])})", font_size=22, color=GOOD).move_to([0, -1.6, 0])
        self.play(FadeIn(r), run_time=0.3)
        s = Text("the heads tell a clean story; the neurons don't", font_size=22, color=GREY_A).move_to([0, -2.5, 0])
        self.at("heads")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. scoreboard
    def score(self):
        self.section(6)
        self.clear_stage()
        L2 = M["steer"]["after layer 2 attention"]["by_alpha"][1]["moved"]
        rows = [("PREDICT", "yes", f"our variables explain {pct(U['predict_r2']['after layer 2']['+ the answer digits'])}–{pct(U['predict_r2']['after layer 1']['+ the answer digits'])} of the activations", PROBE_C, GOOD),
                ("CONTROL", "yes, at the right place", f"{pct(L2)} after layer 2's attention; 0% where the probes pointed", CAUSE_C, GOOD),
                ("COMPRESS", "partly", f"all heads, but {sum(RUN['neurons_kept'])} of 512 neurons", FEAT_C, PROBE_C)]
        tbl = VGroup()
        for name, verdict, detail, col, vcol in rows:
            head = VGroup(Text(name, font_size=26, color=col), Text(verdict, font_size=26, color=vcol, weight=BOLD)).arrange(RIGHT, buff=0.4)
            tbl.add(VGroup(head, Text(detail, font_size=18, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.12))
        tbl.arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.5, 0])
        for r, cue in zip(tbl, ("prediction", "control", "compression")):
            self.at(cue)
            self.play(FadeIn(r), run_time=0.35)
        f = Text("our own explanation failed a test first, and the failure showed where the carry lives", font_size=20, color=CAUSE_C).move_to([0, -2.2, 0])
        self.at("failed")
        self.play(FadeIn(f), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. series recap
    def recap(self):
        self.section(7)
        self.clear_stage()
        t = Text("every method came with a test that could prove it wrong", font_size=24, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("every")
        self.play(FadeIn(t), run_time=0.3)
        cards = VGroup()
        for ep, meth, check in RECAP:
            box = RoundedRectangle(width=3.3, height=1.15, corner_radius=0.1, color=GREY_D)
            txt = VGroup(Text(f"{ep}  {meth}", font_size=17, color=MODEL_C), Text("✓ " + check, font_size=14, color=GOOD)).arrange(DOWN, buff=0.1)
            for line in txt:
                line.scale_to_fit_width(min(line.width, 3.1))
            cards.add(VGroup(box, txt.move_to(box)))
        cards.arrange_in_grid(3, 4, buff=(0.2, 0.25)).move_to([0, -0.3, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=0.1 * UP) for c in cards], lag_ratio=0.12), run_time=2.0)
        for idx, cue in ((0, "probes"), (7, "steering"), (9, "circuits"), (10, "neighbors")):
            self.at(cue)
            self.play(Indicate(cards[idx][0], color=GOOD, scale_factor=1.04), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        a = Text("understanding is not one picture", font_size=32, color=GREY_A).move_to([0, 1.4, 0])
        b = Text("an explanation that predicts, controls and compresses", font_size=28, color=GOOD).move_to([0, 0.2, 0])
        c = Text("and survives the checks that could break it", font_size=28, color=CAUSE_C).move_to([0, -0.8, 0])
        self.at("understanding")
        self.play(FadeIn(a), run_time=0.3)
        self.at("explanation")
        self.play(FadeIn(b), run_time=0.3)
        self.at("survives")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("push")
        self.play(Create(hl), run_time=0.2)
        self.at("place")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10. thanks
    def thanks(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        parts = [("Part 1", "looking inside", "probes · lenses · patching · attribution", PROBE_C),
                 ("Part 2", "features", "superposition · SAEs · labels · steering", FEAT_C),
                 ("Part 3", "circuits and editing", "induction · addition · ROME · illusions", CAUSE_C)]
        cards = VGroup()
        for a, b, c, col in parts:
            box = RoundedRectangle(width=4.1, height=1.8, corner_radius=0.15, color=col, fill_color=col, fill_opacity=0.08)
            t = VGroup(Text(a, font_size=18, color=col), Text(b, font_size=24), Text(c, font_size=14, color=GREY_B)).arrange(DOWN, buff=0.16)
            for line in t[1:]:
                line.scale_to_fit_width(min(line.width, 3.8))
            cards.add(VGroup(box, t.move_to(box)))
        cards.arrange(RIGHT, buff=0.3).move_to([0, 1.0, 0])
        self.at("completes")
        self.play(LaggedStart(*[FadeIn(c, shift=0.2 * UP) for c in cards], lag_ratio=0.3), run_time=1.0)
        t = Text("Thanks for watching", font_size=40).move_to([0, -1.3, 0])
        self.at("thanks")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=2.0)

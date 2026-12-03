"""Interpretability, Hands-On, episode 11 — A Circuit for Addition.

Render from the repo root:  ./render.sh interpretability i11
Numbers come from code/i11_circuit_for_addition (circuit.json, mask.json, carry.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i11_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 11"
CJ = json.load(open("code/i11_circuit_for_addition/circuit.json"))
MJ = json.load(open("code/i11_circuit_for_addition/mask.json"))
KJ = json.load(open("code/i11_circuit_for_addition/carry.json"))
RUN = [r for r in MJ["runs"] if r["lam"] == 0.05][0]
HEADS = [f"L{l}H{h}" for l in (1, 2) for h in range(4)]
CODE = """gate = torch.sigmoid(logits)                 # one per neuron, 0 = off
n = mean + gate * (n - mean)                  # off = replaced by its average
loss = cross_entropy + lam * gate.mean()      # pay for every open gate"""


def pct(x):
    return f"{100 * x:.0f}%"


class CircuitVideo(VoicedScene):
    VIDEO = "i11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.mean_abl()    # 2
        self.heads()       # 3
        self.neurons()     # 4
        self.greedy()      # 5
        self.mask()        # 6
        self.carry()       # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def grid(self, kept):
        """Two 16x16 blocks of squares, one per MLP layer; kept neurons lit."""
        blocks = VGroup()
        for l in (1, 2):
            g = VGroup(*[Square(0.17, stroke_width=0.5, stroke_color=GREY_D,
                                fill_color=(MODEL_C if n in kept[l] else GREY_E), fill_opacity=(0.95 if n in kept[l] else 0.6))
                         for n in range(256)]).arrange_in_grid(16, 16, buff=0.03)
            lab = Text(f"layer {l} · {len(kept[l])} of 256", font_size=18, color=GREY_A).next_to(g, UP, buff=0.12)
            blocks.add(VGroup(g, lab))
        return blocks.arrange(RIGHT, buff=0.8)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        q = Text("47+38=85.", font=MONO, font_size=44, color=MODEL_C).move_to([0, 1.6, 0])
        s = Text(f"held-out sums right: {round(CJ['baseline']['test'] * CJ['test_sums']):,} of {CJ['test_sums']:,}", font_size=28, color=GOOD).move_to([0, 0.5, 0])
        self.at("adder")
        self.play(FadeIn(q), run_time=0.4)
        self.at("1000")
        self.play(FadeIn(s), run_time=0.3)
        m = Text("2 layers · 8 attention heads · 512 MLP neurons", font_size=24, color=GREY_A).move_to([0, -0.5, 0])
        self.at("parts")
        self.play(FadeIn(m), run_time=0.3)
        c = Text("a circuit: the smallest piece of the model that still does the job", font_size=26, color=CAUSE_C).move_to([0, -1.8, 0])
        self.at("circuit")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. mean ablation
    def mean_abl(self):
        self.section(2)
        self.clear_stage()
        t = Text("removing a part = mean ablation", font_size=30, color=CAUSE_C).to_edge(UP, buff=0.7)
        self.play(FadeIn(t), run_time=0.3)
        a = VGroup(RoundedRectangle(width=4.2, height=1.1, corner_radius=0.15, color=MODEL_C),
                   Text("its output for this sum", font_size=22, color=MODEL_C)).move_to([-3.2, 0.3, 0])
        a[1].move_to(a[0])
        b = VGroup(RoundedRectangle(width=4.8, height=1.1, corner_radius=0.15, color=CTRL_C),
                   Text("its average over 7,100 sums", font_size=22, color=CTRL_C)).move_to([3.2, 0.3, 0])
        b[1].move_to(b[0])
        arr = Arrow(a.get_right(), b.get_left(), color=CAUSE_C, buff=0.15)
        self.at("replace")
        self.play(FadeIn(a), run_time=0.3)
        self.play(GrowArrow(arr), FadeIn(b), run_time=0.5)
        n1 = Text("it no longer knows which sum it sees", font_size=22, color=GREY_A).move_to([0, -1.3, 0])
        n2 = Text("the rest of the model still gets a signal of the usual size", font_size=22, color=GREY_A).move_to([0, -2.0, 0])
        self.at("stops")
        self.play(FadeIn(n1), run_time=0.3)
        self.at("rest")
        self.play(FadeIn(n2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. heads
    def heads(self):
        self.section(3)
        self.clear_stage()
        h = Text("accuracy with one head removed", font_size=22, color=GREY_A).move_to([-3.3, 2.9, 0])
        base_y, unit = -2.2, 4.2
        bars = VGroup()
        for i, name in enumerate(HEADS):
            v = CJ["single_heads"][name]
            x = -6.0 + i * 0.75
            col = CTRL_C if v > 0.9 else CAUSE_C
            r = Rectangle(width=0.55, height=max(0.03, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(pct(v), font_size=15, color=col).next_to(r, UP, buff=0.06),
                            Text(name, font_size=13, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
        line = Line([-6.4, base_y, 0], [-0.6, base_y, 0], color=GREY_C)
        full = DashedLine([-6.4, base_y + unit, 0], [-0.6, base_y + unit, 0], color=GOOD, stroke_width=2)
        fl = Text("intact 100%", font_size=14, color=GOOD).next_to(full, UP, buff=0.05).align_to(full, LEFT)
        self.play(FadeIn(h), Create(line), FadeIn(full), FadeIn(fl), run_time=0.4)
        self.at("seven")
        self.play(LaggedStart(*[FadeIn(b, shift=0.1 * UP) for b in bars], lag_ratio=0.1), run_time=1.2)
        self.at("17")
        lo = [bars[HEADS.index(k)][0] for k in HEADS if CJ["single_heads"][k] < 0.9]
        self.play(*[Indicate(r, color=CAUSE_C, scale_factor=1.05) for r in lo], run_time=0.6)
        # attention heatmap from "="
        pos = CJ["attention_at_eq"]["positions"]
        cells = VGroup()
        x0, y0, cw, ch = 1.6, 1.5, 0.85, 0.44
        hdr = VGroup(*[Text(p.replace("a ", "a\n").replace("b ", "b\n"), font_size=17, color=GREY_A, line_spacing=0.6).move_to([x0 + j * cw, y0 + 0.62, 0]) for j, p in enumerate(pos)])
        for i, name in enumerate(HEADS):
            row = CJ["attention_at_eq"]["heads"][name]
            for j, w in enumerate(row):
                c = Square(ch - 0.04, stroke_width=0.5, stroke_color=GREY_D, fill_color=PROBE_C, fill_opacity=min(1, w * 1.9)).move_to([x0 + j * cw, y0 - i * ch, 0])
                cells.add(c)
        rl = VGroup(*[Text(n, font_size=13, color=GREY_B).move_to([x0 - 0.75, y0 - i * ch, 0]) for i, n in enumerate(HEADS)])
        ht = Text('where each head looks from "="', font_size=20, color=PROBE_C).move_to([x0 + 2.5 * cw, y0 + 1.4, 0])
        self.at("equal")
        self.play(FadeIn(ht), FadeIn(hdr), FadeIn(rl), FadeIn(cells), run_time=0.6)
        units = SurroundingRectangle(VGroup(hdr[1], hdr[4]), color=PROBE_C, buff=0.06)
        tens = SurroundingRectangle(VGroup(hdr[0], hdr[3]), color=PROBE_C, buff=0.06)
        self.at("units")
        self.play(Create(units), Create(tens), run_time=0.4)
        cap = Text("units with units, tens with tens: the columns", font_size=20, color=GREY_A).move_to([x0 + 2.3 * cw, -2.75, 0])
        self.at("columns")
        self.play(FadeIn(cap), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. neurons
    def neurons(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, 512, 128], y_range=[0, 1, 0.5], x_length=7.0, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([-2.2, -0.3, 0])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        t = Text("accuracy with one neuron removed (512 neurons, sorted)", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.2)
        self.play(FadeIn(VGroup(ax, yl, t)), run_time=0.4)
        worst = [v for _, v in CJ["single_neurons_sorted"]]
        vals = sorted(worst + [1.0] * (512 - len(worst)))
        dots = VGroup(*[Dot(ax.c2p(i, v), radius=0.025, color=MODEL_C) for i, v in enumerate(vals)])
        self.at("512")
        self.play(FadeIn(dots, lag_ratio=0.002), run_time=1.0)
        w = Text(f"worst: {pct(vals[0])[:-1] if False else f'{100 * vals[0]:.1f}%'}", font_size=20, color=MODEL_C).next_to(ax.c2p(0, vals[0]), DOWN + RIGHT, buff=0.25)
        self.at("worst")
        self.play(FadeIn(w), run_time=0.3)
        base_y, unit = -2.1, 3.6
        items = [("whole layer 1\nMLP removed", CJ and MJ["whole_mlp_ablated"]["layer1"]), ("whole layer 2\nMLP removed", MJ["whole_mlp_ablated"]["layer2"])]
        bars = VGroup()
        for i, (lab, v) in enumerate(items):
            x = 3.2 + i * 1.9
            r = Rectangle(width=1.0, height=max(0.04, v * unit), stroke_width=0, fill_color=BAD, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(pct(v), font_size=20, color=BAD).next_to(r, UP, buff=0.08),
                            Text(lab, font_size=15, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        bl = Line([2.4, base_y, 0], [5.9, base_y, 0], color=GREY_C)
        self.at("whole")
        self.play(Create(bl), FadeIn(bars), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. greedy
    def greedy(self):
        self.section(5)
        self.clear_stage()
        t = Text("greedy: switch neurons off one by one, keep accuracy ≥ 95%", font_size=24, color=CAUSE_C).to_edge(UP, buff=0.5)
        self.at("greedily")
        self.play(FadeIn(t), run_time=0.3)
        kept = {1: set(), 2: set()}
        for k in CJ["circuit"]["kept"]:
            if "N" in k:
                l, n = k[1:].split("N")
                kept[int(l)].add(int(n))
        g = self.grid(kept).move_to([0, -0.2, 0])
        self.at("keeps")
        self.play(FadeIn(g), run_time=0.6)
        r = Text(f"{sum(len(v) for v in kept.values())} neurons + all 8 heads · {pct(CJ['circuit']['accuracy_test'])} on new sums", font_size=24, color=MODEL_C).to_edge(DOWN, buff=0.5)
        self.at("92")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. mask
    def mask(self):
        self.section(6)
        self.clear_stage()
        t = Text("learned: a trained on/off dial for every neuron", font_size=24, color=CAUSE_C).to_edge(UP, buff=0.5)
        self.at("dial")
        self.play(FadeIn(t), run_time=0.3)
        kept = {int(l): set(v) for l, v in RUN["kept"].items()}
        g = self.grid(kept).scale(0.8).move_to([-2.6, -0.3, 0])
        self.at("eighteen")
        self.play(FadeIn(g), run_time=0.6)
        base_y, unit = -2.3, 3.6
        items = [("greedy\n333 neurons", CJ["circuit"]["accuracy_test"], MODEL_C), (f"learned\n{sum(RUN['neurons_kept'])} neurons", RUN["accuracy_test"], GOOD),
                 (f"random\n{sum(RUN['neurons_kept'])} neurons", RUN["random_test_mean"], CTRL_C)]
        bars = VGroup()
        for i, (lab, v, col) in enumerate(items):
            x = 2.6 + i * 1.6
            r = Rectangle(width=0.95, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(pct(v), font_size=20, color=col).next_to(r, UP, buff=0.08),
                            Text(lab, font_size=15, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        bl = Line([1.8, base_y, 0], [6.6, base_y, 0], color=GREY_C)
        bt = Text("accuracy on new sums", font_size=18, color=GREY_A).move_to([4.2, 2.0, 0])
        self.at("ninety")
        self.play(Create(bl), FadeIn(bt), FadeIn(bars[:2]), run_time=0.5)
        self.at("random")
        self.play(FadeIn(bars[2]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. carry
    def carry(self):
        self.section(7)
        self.clear_stage()
        ax = Axes(x_range=[0, 8, 1], y_range=[0.5, 1.0, 0.1], x_length=8.0, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([-0.6, -0.4, 0])
        ks = [r["k"] for r in KJ["by_k"]]
        yl = VGroup(*[Text(f"{int(round(v * 100))}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0.5, 0.6, 0.7, 0.8, 0.9, 1.0)])
        xl = VGroup(*[Text(str(k), font_size=15, color=GREY_B).next_to(ax.c2p(i + 0.5, 0.5), DOWN, buff=0.08) for i, k in enumerate(ks)])
        xt = Text("number of layer-1 neurons the probe may read", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.12)
        t = Text('reading the carry at "=" from neurons (held-out sums)', font_size=20, color=GREY_A).next_to(ax, UP, buff=0.2)
        maj = DashedLine(ax.c2p(0, KJ["majority"]), ax.c2p(8, KJ["majority"]), color=CTRL_C)
        ml = Text("always guess “no carry”", font_size=14, color=CTRL_C).next_to(ax.c2p(8, KJ["majority"]), UP + LEFT, buff=0.08)
        self.play(FadeIn(VGroup(ax, yl, xl, xt, t, maj, ml)), run_time=0.4)
        top = VMobject(color=PROBE_C, stroke_width=4).set_points_as_corners([ax.c2p(i + 0.5, r["top"]) for i, r in enumerate(KJ["by_k"])])
        rnd = VMobject(color=FEAT_C, stroke_width=4).set_points_as_corners([ax.c2p(i + 0.5, r["random_mean"]) for i, r in enumerate(KJ["by_k"])])
        d1 = Dot(ax.c2p(0.5, KJ["by_k"][0]["top"]), color=PROBE_C, radius=0.08)
        l1 = VGroup(Dot(radius=0.07, color=PROBE_C), Text(f"best single neuron: {100 * KJ['by_k'][0]['top']:.0f}%", font_size=18, color=PROBE_C)).arrange(RIGHT, buff=0.15)
        l1.move_to(ax.c2p(4.0, 0.80), aligned_edge=LEFT)
        self.at("best")
        self.play(FadeIn(d1), FadeIn(l1), run_time=0.4)
        ab = Text("removing it: still 100% right", font_size=16, color=GREY_A).next_to(l1, DOWN, buff=0.08, aligned_edge=LEFT).shift(0.3 * RIGHT)
        self.at("removing")
        self.play(FadeIn(ab), run_time=0.3)
        r10 = KJ["by_k"][3]
        d2 = Dot(ax.c2p(3.5, r10["random_mean"]), color=FEAT_C, radius=0.08)
        l2 = VGroup(Dot(radius=0.07, color=FEAT_C), Text(f"10 random neurons: {100 * r10['random_mean']:.0f}%", font_size=18, color=FEAT_C)).arrange(RIGHT, buff=0.15)
        l2.move_to(ax.c2p(4.0, 0.68), aligned_edge=LEFT)
        lg = VGroup(Text("probe on the best neurons", font_size=16, color=PROBE_C), Text("probe on random neurons", font_size=16, color=FEAT_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        lg.move_to(ax.c2p(8, 1.0) + 0.2 * RIGHT, aligned_edge=UL)
        self.at("ten")
        self.play(Create(top), Create(rnd), FadeIn(lg), run_time=0.8)
        self.play(FadeIn(d2), FadeIn(l2), run_time=0.3)
        s = Text("the carry is spread across many neurons", font_size=24, color=FEAT_C).to_edge(UP, buff=0.3)
        self.at("spread")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        a = Text("heads: a clean circuit, one job each", font_size=30, color=PROBE_C).move_to([0, 1.3, 0])
        b = Text("neurons: spread across hundreds", font_size=30, color=MODEL_C).move_to([0, 0.2, 0])
        c = Text("a circuit can be real and still not small", font_size=30, color=CAUSE_C).move_to([0, -1.2, 0])
        self.at("heads")
        self.play(FadeIn(a), run_time=0.3)
        self.at("neurons")
        self.play(FadeIn(b), run_time=0.3)
        self.at("real")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("gate")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("penalty")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10. outro
    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

"""Interpretability, Hands-On, episode 13 — Interpretability Illusions.

Render from the repo root:  ./render.sh interpretability i13
Numbers come from code/i13_illusions (decodable.json, lookalike.json, neurons.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i13_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 13"
DJ = json.load(open("code/i13_illusions/decodable.json"))
LJ = json.load(open("code/i13_illusions/lookalike.json"))
NJ = json.load(open("code/i13_illusions/neurons.json"))
SHOW = [r for r in NJ["neurons"] if r["neuron"] == 2554][0]
CODE = """w = probe.weight / probe.weight.norm()     # the direction the probe reads
P = torch.eye(64) - torch.outer(w, w)      # a projection that removes it
resid1 = resid1 @ P                        # ...from the residual stream"""


def pct(x):
    return f"{100 * x:.0f}%"


def bar_group(items, x0, base_y, unit, width=0.8, gap=1.2, fs=18, label_fs=15):
    g = VGroup()
    for i, (lab, v, col, txt) in enumerate(items):
        x = x0 + i * gap
        r = Rectangle(width=width, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
        g.add(VGroup(r, Text(txt, font_size=fs, color=col).next_to(r, UP, buff=0.06),
                     Text(lab, font_size=label_fs, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.12)))
    return g


class IllusionsVideo(VoicedScene):
    VIDEO = "i13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        self.hook()          # 1
        self.decodable()     # 2
        self.carry()         # 3
        self.lookalike()     # 4
        self.nonadditive()   # 5
        self.dataset()       # 6
        self.across()        # 7
        self.lesson()        # 8
        self.code()          # 9
        self.outro()         # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def tag(self, n, text, col):
        return Text(f"illusion {n}: {text}", font_size=26, color=col).to_edge(UP, buff=0.4)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        items = VGroup(Text("1  readable is not the same as used", font_size=28, color=PROBE_C),
                       Text("2  removing parts one at a time doesn't add up", font_size=28, color=CAUSE_C),
                       Text("3  what a neuron means depends on the text", font_size=28, color=FEAT_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.3, 0])
        self.at("explanation")
        self.play(FadeIn(Text("an explanation can look right and still be wrong", font_size=26, color=GREY_A).to_edge(UP, buff=0.8)), run_time=0.4)
        self.at("three")
        self.play(LaggedStart(*[FadeIn(i) for i in items], lag_ratio=0.3), run_time=1.2)
        self.at("check")
        self.play(FadeIn(Text("each with the check that exposes it", font_size=24, color=GOOD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. decodable
    def decodable(self):
        self.section(2)
        self.clear_stage()
        t = self.tag(1, "decodable ≠ used", PROBE_C)
        self.at("first")
        self.play(FadeIn(t), run_time=0.3)
        P = DJ["properties"]["a > b"]
        s0, s1 = P["steps"][0], P["steps"][1]
        q = Text('the adder, after layer 1, at "=":  is the first number larger than the second?', font_size=20, color=GREY_A).move_to([0, 2.75, 0])
        self.play(FadeIn(q), run_time=0.3)
        base_y, unit = -2.2, 2.9
        chance = DashedLine([-6.0, base_y + P["majority"] * unit, 0], [-1.0, base_y + P["majority"] * unit, 0], color=CTRL_C)
        cl = Text("guessing", font_size=14, color=CTRL_C).next_to(chance, LEFT, buff=0.1)
        bl = Line([-6.0, base_y, 0], [-1.0, base_y, 0], color=GREY_C)
        pb = bar_group([("probe", s0["probe_accuracy"], PROBE_C, pct(s0["probe_accuracy"])),
                        ("probe, direction\ndeleted", s1["probe_accuracy"], PROBE_C, pct(s1["probe_accuracy"]))], -4.6, base_y, unit, gap=2.0)
        h1 = Text("can a probe read it?", font_size=20, color=PROBE_C).move_to([-3.5, 2.05, 0])
        self.at("74")
        self.play(Create(bl), FadeIn(h1), FadeIn(pb[0]), FadeIn(chance), FadeIn(cl), run_time=0.5)
        self.at("delete")
        self.play(FadeIn(pb[1]), run_time=0.4)
        bl2 = Line([1.0, base_y, 0], [6.0, base_y, 0], color=GREY_C)
        ab = bar_group([("adder", s0["adder_accuracy"], GOOD, pct(s0["adder_accuracy"])),
                        ("adder, direction\ndeleted", s1["adder_accuracy"], GOOD, pct(s1["adder_accuracy"]))], 2.4, base_y, unit, gap=2.0)
        h2 = Text("does the adder still add?", font_size=20, color=GOOD).move_to([3.5, 2.05, 0])
        self.at("still")
        self.play(Create(bl2), FadeIn(h2), FadeIn(ab), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. carry vs random
    def carry(self):
        self.section(3)
        self.clear_stage()
        ax = Axes(x_range=[0, 6, 1], y_range=[0.4, 1.0, 0.1], x_length=7.4, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([-1.0, -0.3, 0])
        xl = VGroup(*[Text(str(k), font_size=15, color=GREY_B).next_to(ax.c2p(k, 0.4), DOWN, buff=0.08) for k in range(7)])
        yl = VGroup(*[Text(f"{int(round(v * 100))}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0.4, 0.6, 0.8, 1.0)])
        xt = Text("directions deleted after layer 1", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.12)
        t = Text("adder accuracy on 1,000 held-out sums", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.2)
        self.play(FadeIn(VGroup(ax, xl, yl, xt, t)), run_time=0.4)

        def curve(ys, col):
            pts = [ax.c2p(k, y) for k, y in enumerate(ys)]
            return VGroup(VMobject(color=col, stroke_width=4).set_points_as_corners(pts), *[Dot(p, color=col, radius=0.05) for p in pts])
        car = curve([s["adder_accuracy"] for s in DJ["properties"]["carry"]["steps"]], CAUSE_C)
        rnd_ys = [DJ["baseline_accuracy"]] + [DJ["random_directions_adder_accuracy"][str(k)]["mean"] for k in range(1, 7)]
        rnd = curve(rnd_ys, CTRL_C)
        leg = VGroup(Text("the carry's directions", font_size=17, color=CAUSE_C), Text("random directions (mean of 20)", font_size=17, color=CTRL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.7, 1.2, 0])
        self.at("carry")
        self.play(Create(car), FadeIn(leg[0]), run_time=0.8)
        k3 = DJ["properties"]["carry"]["steps"][3]["adder_accuracy"]
        l1 = Text(pct(k3), font_size=18, color=CAUSE_C).next_to(ax.c2p(3, k3), DOWN + LEFT, buff=0.1)
        self.at("69")
        self.play(FadeIn(l1), run_time=0.3)
        l2 = Text(pct(rnd_ys[3]), font_size=18, color=CTRL_C).next_to(ax.c2p(3, rnd_ys[3]), UP + RIGHT, buff=0.1)
        self.at("random")
        self.play(Create(rnd), FadeIn(leg[1]), run_time=0.6)
        self.play(FadeIn(l2), run_time=0.3)
        n = Text("being readable is not being used: deleting tells you", font_size=22, color=GOOD).to_edge(DOWN, buff=0.25)
        self.at("readable")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. lookalike head
    def lookalike(self):
        self.section(4)
        self.clear_stage()
        t = self.tag(2, "removing parts one at a time", CAUSE_C)
        self.at("second")
        self.play(FadeIn(t), run_time=0.3)
        names = list(LJ["induction_score"])
        base_y, unit = -1.8, 3.2
        bl = Line([-6.2, base_y, 0], [-1.0, base_y, 0], color=GREY_C)
        sc = bar_group([(n, LJ["induction_score"][n], FEAT_C if n != "L2H1" else PROBE_C, pct(LJ["induction_score"][n])) for n in names], -5.4, base_y, unit, width=0.7, gap=1.2)
        h1 = Text("induction score (episode 10's model)", font_size=19, color=FEAT_C).move_to([-3.6, 2.2, 0])
        self.at("looks")
        self.play(Create(bl), FadeIn(h1), FadeIn(sc), run_time=0.6)
        self.play(Indicate(sc[0], color=PROBE_C), run_time=0.5)
        bl2 = Line([1.0, base_y, 0], [6.0, base_y, 0], color=GREY_C)
        lu = 1.4
        lb = bar_group([("intact", LJ["intact"], GOOD, f"{LJ['intact']:.2f}"), ("without L2H1", LJ["removed"]["L2H1"], PROBE_C, f"{LJ['removed']['L2H1']:.2f}")], 2.4, base_y, lu, gap=2.0)
        h2 = Text("loss on predictable tokens", font_size=19, color=GREY_A).move_to([3.5, 2.2, 0])
        self.at("remove")
        self.play(Create(bl2), FadeIn(h2), FadeIn(lb), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. non-additive
    def nonadditive(self):
        self.section(5)
        self.clear_stage()
        t = Text("loss on predictable tokens with heads removed (intact 0.17)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -1.9, 1.6
        M, Z = LJ["removed_mean"], LJ["removed"]
        keys = [("L2H2", "without\nL2H2"), ("L2H3", "without\nL2H3"), ("L2H2+L2H3", "without\nboth")]
        mean_g = bar_group([(lab, M[k], CAUSE_C, f"{M[k]:.2f}") for k, lab in keys], -5.0, base_y, unit, width=0.9, gap=1.5)
        zero_g = bar_group([(lab, Z[k], BAD, f"{Z[k]:.2f}") for k, lab in keys], 1.8, base_y, unit, width=0.9, gap=1.5)
        h1 = Text("removed = replaced by its average", font_size=19, color=CAUSE_C).move_to([-3.5, 2.2, 0])
        h2 = Text("removed = set to zero", font_size=19, color=BAD).move_to([3.3, 2.2, 0])
        lines = VGroup(Line([-5.8, base_y, 0], [-1.2, base_y, 0], color=GREY_C), Line([1.0, base_y, 0], [5.6, base_y, 0], color=GREY_C))
        self.at("essential")
        self.play(Create(lines[0]), FadeIn(h1), FadeIn(mean_g[:2]), run_time=0.6)
        self.at("both")
        self.play(FadeIn(mean_g[2]), run_time=0.4)
        self.play(Indicate(mean_g[2], color=CAUSE_C), run_time=0.5)
        self.at("zeroing")
        self.play(Create(lines[1]), FadeIn(h2), FadeIn(zero_g), run_time=0.6)
        n = Text("single removals don't add up, and the method changes the answer", font_size=22, color=GOOD).to_edge(DOWN, buff=0.25)
        self.at("single")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. dataset
    def dataset(self):
        self.section(6)
        self.clear_stage()
        t = self.tag(3, "the meaning depends on the data", FEAT_C)
        self.at("third")
        self.play(FadeIn(t), run_time=0.3)
        sub = Text(f"Qwen2.5-0.5B, layer {NJ['layer']}, neuron {SHOW['neuron']}: where it fires most", font_size=20, color=GREY_A).move_to([0, 2.5, 0])
        self.play(FadeIn(sub), run_time=0.3)

        def col(title, ex, color, x):
            rows = VGroup(Text(title, font_size=24, color=color))
            for a, w, ctx in ex[:4]:
                pre, rest = ctx.split("[[", 1)
                word, post = rest.split("]]", 1)
                pre = pre.replace("\n", " ")[-18:]
                line = VGroup(Text("…" + pre.strip(), font_size=19, color=GREY_B), Text(word.strip(), font_size=22, color=color, weight=BOLD),
                              Text(" ".join(post.replace("\n", " ").split()[:2]) + "…", font_size=19, color=GREY_B)).arrange(RIGHT, buff=0.12)
                rows.add(VGroup(line, Text(f"{a:.2f}", font_size=18, color=color).next_to(line, RIGHT, buff=0.3)))
            rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([x, 0.0, 0])
            return rows
        A = col("our texts (about AI)", SHOW["A1"], PROBE_C, -3.5)
        B = col("everyday text", SHOW["B"], CAUSE_C, 3.5)
        self.at("own")
        self.play(FadeIn(A, lag_ratio=0.2), run_time=0.8)
        self.at("everyday")
        self.play(FadeIn(B, lag_ratio=0.2), run_time=0.8)
        n = Text(f"top activation {SHOW['A1'][0][0]:.2f} on our texts, {SHOW['B'][0][0]:.2f} on everyday text", font_size=20, color=GREY_A).to_edge(DOWN, buff=0.5)
        self.at("twice")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. across neurons
    def across(self):
        self.section(7)
        self.clear_stage()
        t = Text(f"200 random neurons of layer {NJ['layer']}: their 10 top words, compared", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -1.9, 4.0
        g1 = bar_group([("two halves of\nour texts", NJ["mean_A1_vs_A2"], PROBE_C, pct(NJ["mean_A1_vs_A2"])),
                        ("our texts vs\neveryday text", NJ["mean_A1_vs_B"], CAUSE_C, pct(NJ["mean_A1_vs_B"]))], -4.6, base_y, unit, width=1.1, gap=2.2, fs=20)
        g2 = bar_group([("two halves of\nour texts", NJ["share_no_overlap_A1_A2"], PROBE_C, pct(NJ["share_no_overlap_A1_A2"])),
                        ("our texts vs\neveryday text", NJ["share_no_overlap_A1_B"], CAUSE_C, pct(NJ["share_no_overlap_A1_B"]))], 2.4, base_y, unit, width=1.1, gap=2.2, fs=20)
        h1 = Text("top words shared", font_size=20, color=GREY_A).move_to([-3.5, 1.6, 0])
        h2 = Text("neurons with no top word in common", font_size=20, color=GREY_A).move_to([3.5, 1.6, 0])
        lines = VGroup(Line([-5.8, base_y, 0], [-1.2, base_y, 0], color=GREY_C), Line([1.2, base_y, 0], [5.8, base_y, 0], color=GREY_C))
        self.at("26")
        self.play(Create(lines[0]), FadeIn(h1), FadeIn(g1[0]), run_time=0.5)
        self.at("12")
        self.play(FadeIn(g1[1]), run_time=0.4)
        self.at("half")
        self.play(Create(lines[1]), FadeIn(h2), FadeIn(g2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        rows = VGroup(Text("readable?  →  delete what the probe reads", font_size=28, color=PROBE_C),
                      Text("one part at a time?  →  remove parts together", font_size=28, color=CAUSE_C),
                      Text("top examples?  →  look at more than one dataset", font_size=28, color=FEAT_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.2, 0])
        for r, cue in zip(rows, ("delete", "remove", "look")):
            self.at(cue)
            self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("direction")
        self.play(Create(hl), run_time=0.2)
        self.at("projecting")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("residual")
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

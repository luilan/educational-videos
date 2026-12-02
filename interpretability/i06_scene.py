"""Interpretability, Hands-On, episode 6 — Superposition in a Toy Model.

Render from the repo root:  ./render.sh interpretability i06
Numbers come from code/i06_superposition/toy.json.
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i06_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 6"
J = json.load(open("code/i06_superposition/toy.json"))
FIVE = {r["sparsity"]: r for r in J["five_in_two"]}
TWENTY = J["twenty_in_five"]
COLS = [interpolate_color(PURPLE_A, PURPLE_E, i / 4) for i in range(5)]
CODE = """h = x @ W.T                       # 5 features -> 2 numbers
x_hat = relu(h @ W + b)           # back to 5 features
loss = (importance * (x - x_hat) ** 2).sum(-1).mean()"""


class SuperpositionVideo(VoicedScene):
    VIDEO = "i06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.model_()      # 2
        self.plane = None
        self.state(3, 0.0, "dense", "right")                                    # 3
        self.state(4, 0.7, "sparsity", "re")                                     # 4
        self.state(5, 0.97, "97", "biases")                                     # 5
        self.twenty()      # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        n = Circle(radius=0.6, color=MODEL_C, fill_opacity=0.2).move_to([-3, 0.5, 0])
        labels = VGroup(*[Text(t, font_size=22, color=GREY_A) for t in ("“dogs”", "“French”", "“the number 7”")]).arrange(DOWN, buff=0.3).move_to([0.5, 0.5, 0])
        arrows = VGroup(*[Arrow(n.get_right(), l.get_left(), buff=0.1, stroke_width=2, color=GREY_B) for l in labels])
        self.at("neurons")
        self.play(FadeIn(n), FadeIn(Text("one neuron", font_size=18, color=MODEL_C).next_to(n, DOWN)), run_time=0.3)
        self.at("several")
        self.play(LaggedStart(*[AnimationGroup(GrowArrow(a), FadeIn(l)) for a, l in zip(arrows, labels)], lag_ratio=0.2), run_time=0.8)
        s = Text("superposition: more features than dimensions, if features are rarely active together", font_size=22, color=FEAT_C).move_to([0, -2.2, 0])
        self.at("superposition")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. the toy model
    def model_(self):
        self.section(2)
        self.clear_stage()
        card = VGroup(Text("Toy Models of Superposition", font_size=24), Text("Elhage et al. · Anthropic · arXiv 2209.10652 · Sept 2022", font_size=16, color=GREY_B)).arrange(DOWN, buff=0.1).to_edge(UP, buff=0.4)
        self.at("anthropic")
        self.play(FadeIn(card), run_time=0.4)
        def col(n, c, h=0.42):
            return VGroup(*[Square(h, stroke_width=1, stroke_color=GREY_C, fill_color=c, fill_opacity=0.5) for _ in range(n)]).arrange(DOWN, buff=0.04)
        x = col(5, FEAT_C).move_to([-4.5, -0.2, 0])
        h = col(2, MODEL_C).move_to([-1.2, -0.2, 0])
        xh = col(5, FEAT_C).move_to([3.0, -0.2, 0])
        a1 = Arrow(x.get_right(), h.get_left(), buff=0.15)
        a2 = Arrow(h.get_right(), xh.get_left(), buff=0.15)
        l1 = Text("W", font=MONO, font_size=24).next_to(a1, UP, buff=0.05)
        l2 = Text("ReLU(Wᵀ h + b)", font=MONO, font_size=20).next_to(a2, UP, buff=0.05)
        labs = VGroup(Text("5 features", font_size=18, color=GREY_B).next_to(x, DOWN, buff=0.15), Text("2 numbers", font_size=18, color=GREY_B).next_to(h, DOWN, buff=0.15),
                      Text("5 features", font_size=18, color=GREY_B).next_to(xh, DOWN, buff=0.15))
        self.at("five")
        self.play(FadeIn(x), FadeIn(labs[0]), run_time=0.3)
        self.at("matrix")
        self.play(GrowArrow(a1), FadeIn(l1), FadeIn(h), FadeIn(labs[1]), run_time=0.4)
        self.at("transpose")
        self.play(GrowArrow(a2), FadeIn(l2), FadeIn(xh), FadeIn(labs[2]), run_time=0.4)
        imp = VGroup(*[Rectangle(width=0.3, height=1.6 * 0.7 ** i, stroke_width=0, fill_color=COLS[i], fill_opacity=0.9) for i in range(5)]).arrange(RIGHT, buff=0.08, aligned_edge=DOWN).move_to([5.6, -0.4, 0])
        il = Text("importance 0.7^i", font_size=16, color=GREY_B).next_to(imp, DOWN, buff=0.15)
        self.at("matter")
        self.play(FadeIn(imp), FadeIn(il), run_time=0.3)
        sp = Text("sparsity S = the chance a feature is zero", font_size=22, color=PROBE_C).move_to([0, -2.6, 0])
        self.at("sparsity")
        self.play(FadeIn(sp), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-5. the plane at three sparsities
    def arrows_for(self, r, origin, scale):
        g = VGroup()
        for i, (wx, wy) in enumerate(r["W"]):
            if math.hypot(wx, wy) < 0.3:
                continue
            g.add(Arrow(origin, origin + scale * np.array([wx, wy, 0]), buff=0, color=COLS[i], stroke_width=6, max_tip_length_to_length_ratio=0.12))
        return g

    def state(self, sec, s, cue, cue2):
        self.section(sec)
        r = FIVE[s]
        origin, scale = np.array([-2.2, -0.3, 0]), 2.0
        if self.plane is None:
            self.clear_stage()
            self.plane = VGroup(Circle(radius=scale, color=GREY_D, stroke_width=1).move_to(origin),
                                Line(origin + 2.5 * LEFT, origin + 2.5 * RIGHT, color=GREY_D, stroke_width=1),
                                Line(origin + 2.5 * DOWN, origin + 2.5 * UP, color=GREY_D, stroke_width=1))
            self.add(self.plane)
            self.title = Text("the 2-D direction of every feature (columns of W)", font_size=20, color=GREY_A).to_edge(UP, buff=0.5)
            self.add(self.title)
            self.arrows = VGroup()
            self.info = VGroup()
        new = self.arrows_for(r, origin, scale)
        info = VGroup(Text(f"sparsity {s:g}", font_size=30, color=PROBE_C),
                      Text(f"features kept: {r['represented']} of 5", font_size=26, color=FEAT_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([3.6, 1.2, 0])
        self.at(cue)
        old = [*self.arrows, *self.info]
        if old:
            self.play(*[FadeOut(m) for m in old], run_time=0.3)
        self.play(*[GrowArrow(a) for a in new], FadeIn(info), run_time=0.8)
        self.arrows, self.info = new, info
        if s == 0.0:
            note = Text("the 2 most important, at right angles;\nthe other 3 dropped (like PCA)", font_size=20, color=GREY_A, line_spacing=0.9)
        elif s == 0.7:
            note = Text("two antipodal pairs at right angles;\na feature pointing the other way comes\nout negative, and the ReLU cuts it off", font_size=20, color=GREY_A, line_spacing=0.9)
        else:
            gaps = sorted(math.degrees(math.atan2(w[1], w[0])) % 360 for w in r["W"])
            mean_gap = 360 / 5
            note = Text(f"a pentagon (≈{mean_gap:.0f}° apart);\nbiases ≈ {sum(r['bias']) / 5:.2f} filter the overlaps", font_size=20, color=GREY_A, line_spacing=0.9)
        note.move_to([3.6, -1.0, 0])
        self.at(cue2)
        self.play(FadeIn(note), run_time=0.3)
        self.info.add(note)
        self.end_section()

    # ------------------------------------------------------------------ 6. twenty in five
    def twenty(self):
        self.section(6)
        self.clear_stage()
        ax = Axes(x_range=[0, len(TWENTY) - 1, 1], y_range=[0, 3, 1], x_length=8.4, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([0.6, -0.4, 0])
        yl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 1, 2, 3)])
        xl = VGroup(*[Text(f"{r['sparsity']:g}", font_size=15, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.1) for i, r in enumerate(TWENTY)])
        t = Text("20 features in 5 dimensions: features kept per dimension, by sparsity", font_size=22, color=GREY_A).next_to(ax, UP, buff=0.2)
        self.at("20")
        self.play(FadeIn(VGroup(ax, yl, xl, t)), run_time=0.4)
        pts = [ax.c2p(i, r["per_dimension"]) for i, r in enumerate(TWENTY)]
        l = VMobject(color=FEAT_C, stroke_width=4).set_points_as_corners(pts)
        self.at("dense")
        self.play(Create(l), *[FadeIn(Dot(p, radius=0.06, color=FEAT_C)) for p in pts], run_time=1.2)
        v = Text(f"{TWENTY[-1]['per_dimension']:.1f} per dimension at sparsity {TWENTY[-1]['sparsity']:g}", font_size=20, color=FEAT_C).next_to(pts[-1], UP + LEFT, buff=0.2)
        self.at("4")
        self.play(FadeIn(v), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("directions ≠ features, one to one", font_size=30, color=FEAT_C),
                       Text("sparse features can share dimensions", font_size=26),
                       Text("small interference, cleaned up by the nonlinearity", font_size=26, color=GREY_A),
                       Text("one reason single neurons can look like a mixture", font_size=26, color=PROBE_C)).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("directions", "share", "interference", "reason")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("compress")
        self.play(Create(hl), run_time=0.2)
        self.at("decompress")
        self.play(highlight(hl, code, 1), run_time=0.2)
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

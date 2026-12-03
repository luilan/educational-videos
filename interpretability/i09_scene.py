"""Interpretability, Hands-On, episode 9 — Steering.

Render from the repo root:  ./render.sh interpretability i09
Numbers come from code/i09_steering (steer.json, norms.json, log_first_version.txt).
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i09_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 9"
D = "code/i09_steering"
S = json.load(open(f"{D}/steer.json"))
N = json.load(open(f"{D}/norms.json"))
R = S["runs"]
ALPHAS = S["alphas"]
FR_C, RND_C = CAUSE_C, CTRL_C
CODE = """v = acts(french)[:, 1:].mean((0, 1)) - acts(english)[:, 1:].mean((0, 1))
def hook(module, inputs, out):
    out[0][:, 1:] += alpha * v       # layer 12's output, all but the first token
    return out"""


def run(kind, a):
    return R["french direction|0"] if a == 0 else R[f"{kind}|{a}"]


def clip(s, n=70):
    s = s.replace("\n", " ")
    return s if len(s) <= n else s[:n - 1] + "…"


class SteeringVideo(VoicedScene):
    VIDEO = "i09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.vector()      # 2
        self.one()         # 3
        self.stronger()    # 4
        self.control()     # 5
        self.first_try()   # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        stream = Line([-5, 0, 0], [5, 0, 0], color=MODEL_C, stroke_width=10)
        lab = Text("residual stream", font_size=20, color=MODEL_C).next_to(stream, DOWN, buff=0.2)
        self.at("directions")
        self.play(Create(stream), FadeIn(lab), run_time=0.5)
        v = Arrow([0, 2, 0], [0, 0.15, 0], buff=0, color=FR_C, stroke_width=8)
        vl = Text("+ a direction", font_size=26, color=FR_C).next_to(v, UP, buff=0.1)
        self.at("adding")
        self.play(GrowArrow(v), FadeIn(vl), run_time=0.5)
        t = Text("steering", font_size=40, color=FR_C).move_to([0, -2.2, 0])
        self.at("steering")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. vector
    def vector(self):
        self.section(2)
        self.clear_stage()
        pairs = VGroup(*[VGroup(Text(e, font_size=20, color=GREY_A), Text(f, font_size=20, color=FR_C)).arrange(RIGHT, buff=0.6)
                         for e, f in (("The weather is nice today.", "Il fait beau aujourd'hui."), ("I lost my keys yesterday.", "J'ai perdu mes clés hier."),
                                      ("The music is too loud.", "La musique est trop forte."))]).arrange(DOWN, buff=0.25).move_to([0, 2.0, 0])
        more = Text("… 24 pairs", font_size=18, color=GREY_B).next_to(pairs, DOWN, buff=0.15)
        self.at("24")
        self.play(FadeIn(pairs), FadeIn(more), run_time=0.5)
        f = Text("v = mean(French, layer 12) − mean(English, layer 12)", font=MONO, font_size=24, color=FR_C).move_to([0, -0.2, 0])
        self.at("subtract")
        self.play(FadeIn(f), run_time=0.4)
        n = Text(f"length of v: {S['vector_norm']:.1f}   ·   one token's activation: about {N['other_positions_median_norm']:.0f}", font_size=22, color=GREY_A).move_to([0, -1.4, 0])
        self.at("length")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. strength one
    def one(self):
        self.section(3)
        self.clear_stage()
        q = Text("“Describe your favourite season.”", font_size=26).move_to([0, 2.2, 0])
        self.at("ask")
        self.play(FadeIn(q), run_time=0.3)
        a0 = Text("α = 0:  " + clip(run("french direction", 0)["examples"][0]), font_size=18, color=GREY_A).move_to([0, 1.0, 0])
        self.play(FadeIn(a0), run_time=0.3)
        a1 = Text("α = 1:  " + clip(run("french direction", 1)["examples"][0]), font_size=18, color=FR_C).move_to([0, 0.2, 0])
        self.at("1")
        self.play(FadeIn(a1), run_time=0.4)
        s = Text(f"{R['french direction|1']['mostly_french']} of 20 answers in French", font_size=30, color=FR_C).move_to([0, -1.2, 0])
        p = Text(f"still fluent: perplexity {R['french direction|1']['median_perplexity']:.0f} (unsteered: {R['french direction|0']['median_perplexity']:.1f})", font_size=22, color=GREY_A).move_to([0, -2.0, 0])
        self.at("all")
        self.play(FadeIn(s), run_time=0.3)
        self.at("fluent")
        self.play(FadeIn(p), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ charts
    def charts(self):
        a1 = Axes(x_range=[0, 4, 1], y_range=[0, 1, 0.5], x_length=4.8, y_length=2.6, tips=False, axis_config={"color": GREY_C}).move_to([-3.4, 0.6, 0])
        a2 = Axes(x_range=[0, 4, 1], y_range=[0, 4, 1], x_length=4.8, y_length=2.6, tips=False, axis_config={"color": GREY_C}).move_to([3.4, 0.6, 0])
        xl = lambda ax: VGroup(*[Text(f"{a}", font_size=14, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.08) for i, a in enumerate(ALPHAS)])
        y1 = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(a1.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        y2 = VGroup(*[Text(t, font_size=14, color=GREY_B).next_to(a2.c2p(0, v), LEFT, buff=0.08) for v, t in ((0, "1"), (1, "10"), (2, "100"), (3, "1,000"), (4, "10,000"))])
        t1 = Text("French share of the answer", font_size=18, color=GREY_A).next_to(a1, UP, buff=0.12)
        t2 = Text("perplexity (log scale)", font_size=18, color=GREY_A).next_to(a2, UP, buff=0.12)
        xt = VGroup(Text("strength α", font_size=14, color=GREY_B).next_to(a1, DOWN, buff=0.35), Text("strength α", font_size=14, color=GREY_B).next_to(a2, DOWN, buff=0.35))
        return a1, a2, VGroup(a1, a2, xl(a1), xl(a2), y1, y2, t1, t2, xt)

    def lines(self, a1, a2, kind, col):
        fr = VMobject(color=col, stroke_width=4).set_points_as_corners([a1.c2p(i, run(kind, a)["french_share"]) for i, a in enumerate(ALPHAS)])
        pp = VMobject(color=col, stroke_width=4).set_points_as_corners([a2.c2p(i, math.log10(run(kind, a)["median_perplexity"])) for i, a in enumerate(ALPHAS)])
        return fr, pp

    # ------------------------------------------------------------------ 4. stronger
    def stronger(self):
        self.section(4)
        self.clear_stage()
        a1, a2, fr = self.charts()
        self.at("push", "harder")
        self.play(FadeIn(fr), run_time=0.4)
        f1, p1 = self.lines(a1, a2, "french direction", FR_C)
        self.play(Create(f1), run_time=0.6)
        ex = VGroup(*[Text(f"α = {a}:  " + clip(R[f'french direction|{a}']['examples'][0], 62), font_size=16, color=FR_C) for a in (2, 4, 8)]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, -2.4, 0])
        for e, cue in zip(ex, ("two", "four", "eight")):
            self.at(cue)
            self.play(FadeIn(e), run_time=0.3)
        self.at("perplexity")
        self.play(Create(p1), run_time=0.8)
        self.keep = (a1, a2, fr, f1, p1)
        self.end_section()

    # ------------------------------------------------------------------ 5. control
    def control(self):
        self.section(5)
        a1, a2, fr, f1, p1 = self.keep
        self.play(*[FadeOut(m) for m in self.mobjects if m not in (fr, f1, p1)], run_time=0.4)
        f2, p2 = self.lines(a1, a2, "random direction", RND_C)
        leg = VGroup(Text("French direction", font_size=18, color=FR_C), Text("random direction, same length", font_size=18, color=RND_C)).arrange(RIGHT, buff=0.8).move_to([0, -1.6, 0])
        self.at("random")
        self.play(Create(f2), Create(p2), FadeIn(leg), run_time=0.8)
        t = Text("the effect comes from the direction, not from the push", font_size=24, color=GOOD).move_to([0, -2.5, 0])
        self.at("effect")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. first try
    def first_try(self):
        self.section(6)
        self.clear_stage()
        h = Text("first try: the first token included in the average and in the addition", font_size=22, color=BAD).to_edge(UP, buff=0.6)
        self.at("first")
        self.play(FadeIn(h), run_time=0.3)
        base_y = -2.2
        line = Line([-4, base_y, 0], [1.4, base_y, 0], color=GREY_C)
        lg = lambda v: math.log10(v) * 1.2
        b0 = Rectangle(width=1.6, height=lg(N["position_0_median_norm"]), stroke_width=0, fill_color=BAD, fill_opacity=0.85).move_to([-2.5, base_y, 0], aligned_edge=DOWN)
        b1 = Rectangle(width=1.6, height=lg(N["other_positions_median_norm"]), stroke_width=0, fill_color=MODEL_C, fill_opacity=0.85).move_to([0, base_y, 0], aligned_edge=DOWN)
        g = VGroup(line, b0, b1, Text(f"{N['position_0_median_norm']:,.0f}", font_size=22, color=BAD).next_to(b0, UP, buff=0.08),
                   Text(f"{N['other_positions_median_norm']:.0f}", font_size=22, color=MODEL_C).next_to(b1, UP, buff=0.08),
                   Text("first token", font_size=18, color=GREY_B).next_to([-2.5, base_y, 0], DOWN, buff=0.15),
                   Text("other tokens", font_size=18, color=GREY_B).next_to([0, base_y, 0], DOWN, buff=0.15),
                   Text("activation length, layer 12 (log scale)", font_size=18, color=GREY_B).move_to([0, 2.3, 0]))
        self.at("100")
        self.play(FadeIn(g), run_time=0.5)
        garb = Text("that vector, α = 1:\n“- 1-5-4-1-1-1-1-1-1…”", font=MONO, font_size=18, color=BAD, line_spacing=0.9).move_to([3.6, 0.9, 0])
        self.at("garbage")
        self.play(FadeIn(garb), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("a direction found by contrasting examples can steer behaviour", font_size=26, color=FR_C),
                       Text("within a narrow sweet spot", font_size=26),
                       Text("a random direction of the same size is the baseline", font_size=26, color=RND_C)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("contrasting", "sweet", "random")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("difference")
        self.play(Create(hl), run_time=0.2)
        self.at("added")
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

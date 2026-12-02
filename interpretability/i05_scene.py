"""Interpretability, Hands-On, episode 5 — Attribution Patching.

Render from the repo root:  ./render.sh interpretability i05
Numbers come from code/i05_attribution_patching (attribution.json, real_patching.json from episode 4).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i05_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 5"
D = "code/i05_attribution_patching"
A = json.load(open(f"{D}/attribution.json"))
REAL = json.load(open(f"{D}/real_patching.json"))
L, TOK, CP = A["layers"], A["tokens"], A["country_pos"]
EST_C, REAL_C = PROBE_C, CAUSE_C
CODE = """est = ((a_clean - a_corrupt) * a_corrupt.grad).sum(-1)   # one number per position
recovery = est / (ld_clean - ld_corrupt)"""


def pct(x):
    return f"{100 * min(x, 1.0):.0f}%"


class AttributionVideo(VoicedScene):
    VIDEO = "i05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.idea()        # 2
        self.result()      # 3
        self.fails()       # 4
        self.use()         # 5
        self.lesson()      # 6
        self.code()        # 7
        self.outro()       # 8

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def heat(self, M, x0, col, title):
        cw, ch = 0.62, 0.15
        g = VGroup()
        for p in range(len(TOK)):
            for l in range(L + 1):
                v = max(0, min(1, M[l][p]))
                g.add(Rectangle(width=cw, height=ch, stroke_width=0.2, stroke_color=BLACK, fill_color=col, fill_opacity=0.05 + 0.9 * v).move_to([x0 + p * (cw + 0.04), -2.3 + l * ch, 0]))
        tl = VGroup(*[Text(t.strip(), font=MONO, font_size=13).move_to([x0 + p * (cw + 0.04), -2.62, 0]) for p, t in enumerate(TOK)])
        t = Text(title, font_size=20, color=col).move_to([x0 + 2 * (cw + 0.04), 1.65, 0])
        return VGroup(g, tl, t)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        n = Text(f"{A['forward_passes']['real_patching_resid_only']:,} forward passes", font_size=44, color=REAL_C).move_to([0, 1.2, 0])
        s = Text("for one patching map: 5 words, 25 layers of residual stream, 23 pairs", font_size=22, color=GREY_B).next_to(n, DOWN, buff=0.3)
        self.at("2921", "took")
        self.play(FadeIn(n), FadeIn(s), run_time=0.5)
        q = Text("estimate every patch at once?", font_size=30, color=EST_C).move_to([0, -1.6, 0])
        self.at("estimate")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. idea
    def idea(self):
        self.section(2)
        self.clear_stage()
        a = Text("real patch: swap one activation, run the model again", font_size=24, color=REAL_C).move_to([0, 2.0, 0])
        self.at("swapping")
        self.play(FadeIn(a), run_time=0.3)
        f = Text("ΔLD  ≈  (a_clean − a_corrupt) · ∂LD/∂a", font=MONO, font_size=34, color=EST_C).move_to([0, 0.5, 0])
        self.at("difference")
        self.play(FadeIn(f), run_time=0.5)
        b = Text("one forward pass + one backward pass → an estimate for every site", font_size=24, color=GREY_A).move_to([0, -1.0, 0])
        self.at("backward")
        self.play(FadeIn(b), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. result
    def result(self):
        self.section(3)
        self.clear_stage()
        h1 = self.heat(REAL["resid"], -5.5, REAL_C, "real patching (ep. 4)")
        h2 = self.heat(A["resid_estimate"], -1.6, EST_C, "attribution estimate")
        self.at("map")
        self.play(FadeIn(h1), FadeIn(h2), run_time=0.6)
        c = A["correlation"]
        stats = VGroup(Text(f"correlation, all residual sites: {c['resid_all_sites']:.2f}", font_size=20),
                       Text(f"attention outputs: {c['attn_last_position']:.3f}", font_size=20),
                       Text(f"{A['forward_passes']['attribution']} forward passes, not {A['forward_passes']['real_patching_resid_only']:,}", font_size=20, color=GOOD),
                       Text(f"{A['seconds']} seconds", font_size=20, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([4.3, 0.0, 0])
        for it, cue in zip(stats, ("96", "998", "69", "seconds")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. where it fails
    def fails(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, L, 4], y_range=[0, 1.1, 0.5], x_length=6.6, y_length=3.4, tips=False, axis_config={"color": GREY_C}).move_to([-2.4, -0.3, 0])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1.0)])
        xl = VGroup(*[Text(str(x), font_size=14, color=GREY_B).next_to(ax.c2p(x, 0), DOWN, buff=0.08) for x in range(0, L + 1, 4)])
        t = Text("the country's position, by layer", font_size=20, color=GREY_A).next_to(ax, UP, buff=0.15)
        self.at("biggest")
        self.play(FadeIn(VGroup(ax, yl, xl, t)), run_time=0.3)
        lr = VMobject(color=REAL_C, stroke_width=4).set_points_as_corners([ax.c2p(l, min(1.1, REAL["resid"][l][CP])) for l in range(L + 1)])
        le = VMobject(color=EST_C, stroke_width=4).set_points_as_corners([ax.c2p(l, A["resid_estimate"][l][CP]) for l in range(L + 1)])
        leg = VGroup(Text("real", font_size=18, color=REAL_C), Text("estimate", font_size=18, color=EST_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(ax.c2p(12, 0.3))
        self.at("100")
        self.play(Create(lr), FadeIn(leg[0]), run_time=0.7)
        self.at("30")
        self.play(Create(le), FadeIn(leg[1]), run_time=0.7)
        base_y, unit = -2.0, 3.2
        line = Line([2.4, base_y, 0], [6.4, base_y, 0], color=GREY_C)
        m = [(3.4, REAL["mlp"][0][0], REAL_C, "real"), (5.2, A["mlp_estimate"][0][CP], EST_C, "estimate")]
        bars = VGroup(Text("first MLP, at the country", font_size=18, color=GREY_A).move_to([4.4, 1.7, 0]))
        for x, v, c, lab in m:
            b = Rectangle(width=1.1, height=min(1.0, v) * unit, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(pct(v), font_size=20, color=c).next_to(b, UP, buff=0.06), Text(lab, font_size=16, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
        self.at("mlp")
        self.play(Create(line), FadeIn(bars), run_time=0.5)
        s = Text("a gradient is a local slope; swapping a word is not a small change", font_size=22, color=BAD).move_to([0, -3.3, 0])
        self.at("slope")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. how to use it
    def use(self):
        self.section(5)
        self.clear_stage()
        base_y, unit = -2.0, 4.0
        line = Line([-6, base_y, 0], [6, base_y, 0], color=GREY_C)
        t = Text("attention output at the last position, by layer: real vs estimate", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("rank")
        self.play(FadeIn(t), Create(line), run_time=0.3)
        g = VGroup()
        for l in range(L):
            x = -5.6 + l * 0.48
            for j, (v, c) in enumerate(((REAL["attn"][l][1], REAL_C), (A["attn_estimate"][l][-1], EST_C))):
                g.add(Rectangle(width=0.18, height=max(0.02, abs(v) * unit), stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x - 0.1 + 0.2 * j, base_y, 0], aligned_edge=DOWN if v >= 0 else UP))
        xl = VGroup(*[Text(str(l + 1), font_size=14, color=GREY_B).move_to([-5.6 + l * 0.48, base_y - 0.25, 0]) for l in range(0, L, 3)])
        lg = VGroup(Text("real", font_size=18, color=REAL_C), Text("estimate", font_size=18, color=EST_C)).arrange(RIGHT, buff=0.5).move_to([-4.4, 0.4, 0])
        self.play(FadeIn(g), FadeIn(xl), FadeIn(lg), run_time=0.6)
        v = Text(f"layer 22: estimate {pct(A['attn_estimate'][21][-1])}, real {pct(REAL['attn'][21][1])}", font_size=24).move_to([-1.0, 1.4, 0])
        self.at("63")
        self.play(FadeIn(v), run_time=0.3)
        w = Text("estimate everything cheaply, then patch the top few for real", font_size=24, color=GOOD).move_to([0, 2.2, 0])
        self.at("cheaply")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. lesson
    def lesson(self):
        self.section(6)
        self.clear_stage()
        items = VGroup(Text("attribution patching trades accuracy for speed", font_size=30, color=EST_C),
                       Text("it finds where to look", font_size=28),
                       Text("real interventions decide how much it matters", font_size=28, color=REAL_C)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("trades", "finds", "interventions")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. code
    def code(self):
        self.section(7)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("activation")
        self.play(Create(hl), run_time=0.2)
        self.at("summed")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 8. outro
    def outro(self):
        self.section(8)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

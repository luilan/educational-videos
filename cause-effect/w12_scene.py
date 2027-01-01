"""Why? Cause and Effect, episode 12 — Before and After, With a Twin.

Render from the repo root:  ./render.sh cause-effect w12
Our numbers: code/w12_twin/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w12_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 12"
R = json.loads((Path(__file__).parent / "code/w12_twin/results.json").read_text())
S, SD, TW, L = R["screen"], R["screen drift"], R["twins"], R["London"]
BL, OR = BLUE_C, ORANGE
MINUS = "\u2212"


class TwinVideo(CauseScene):
    VIDEO = "w12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.before_after, self.side, self.twin, self.many, self.assumption, self.drift, self.check, self.london, self.expected, self.dose, self.outro):
            f()

    def source(self, t):
        return Text(t, font_size=18, color=GREY_B).to_edge(DOWN, buff=0.3)

    # ---------------------------------------------------------------- the chart of two towns
    X, Y = staticmethod(lambda t: -6.0 + 0.62 * t), staticmethod(lambda v: -2.7 + (v - 100) * 0.0262)

    def axes(self):
        X, Y = self.X, self.Y
        a = VGroup(Line([X(-0.3), Y(100), 0], [X(11.5), Y(100), 0], color=GREY_B, stroke_width=2), Line([X(-0.3), Y(100), 0], [X(-0.3), Y(320), 0], color=GREY_B, stroke_width=2))
        for v in (100, 200, 300):
            a.add(Text(str(v), font_size=18, color=GREY_B).move_to([X(-0.3) - 0.35, Y(v), 0]))
        a.add(DashedLine([X(7.5), Y(100), 0], [X(7.5), Y(322), 0], color=THIRD, stroke_width=3), Text("8 years before", font_size=20, color=GREY_B).move_to([X(3.5), Y(100) - 0.3, 0]), Text("4 after", font_size=20, color=GREY_B).move_to([X(9.5), Y(100) - 0.3, 0]),
              Text("Sundays", font_size=20, color=THIRD).move_to([X(7.5), Y(322) + 0.2, 0]), Text("visitors per day", font_size=20, color=GREY_B).move_to([X(1.3), Y(322) + 0.2, 0]))
        return a

    def line(self, ys, c):
        p = [[self.X(i), self.Y(v), 0] for i, v in enumerate(ys)]
        return VGroup(VMobject(color=c, stroke_width=5).set_points_as_corners(p), *[Dot(q, radius=0.06, color=c) for q in p])

    def level(self, v, t0, t1, c):
        return DashedLine([self.X(t0), self.Y(v), 0], [self.X(t1), self.Y(v), 0], color=c, stroke_width=3)

    def right(self, t, y, c=WHITE, size=30):
        return Text(t, font_size=size, color=c).move_to([4.2, y, 0])

    # ---------------------------------------------------------------- 1-4
    def library(self, c, s=1.0):
        return VGroup(Polygon([-1.5, 0.7, 0], [1.5, 0.7, 0], [0, 1.5, 0], color=c, fill_color=c, fill_opacity=0.5), *[Rectangle(width=0.28, height=1.2, color=c, fill_color=c, fill_opacity=0.5).move_to([x, 0.05, 0]) for x in (-1.1, -0.37, 0.37, 1.1)], Rectangle(width=3.0, height=0.22, color=c, fill_color=c, fill_opacity=0.5).move_to([0, -0.7, 0])).scale(s)

    def hook(self):
        self.section(1)
        self.play(FadeIn(self.library(BL).move_to([0, 1.7, 0])), run_time=0.3)
        self.at("sundays")
        self.play(FadeIn(Text("now open on Sundays", font_size=30, color=THIRD).move_to([0, 0.1, 0])), run_time=0.3)
        self.at("52")
        self.play(FadeIn(Text("+52 visitors a day", font_size=44, color=GOOD).move_to([0, -0.9, 0])), run_time=0.3)
        self.at("maybe")
        self.at("maybe")
        self.play(FadeIn(Text("or would they have come anyway?", font_size=30, color=GREY_A).move_to([0, -2.1, 0])), run_time=0.3)
        self.end_section()

    def before_after(self):
        self.section(2)
        self.clear_stage()
        self.ax = self.axes()
        self.at("library")
        self.bl = self.line(S["blue"], BL)
        self.play(FadeIn(self.ax), FadeIn(self.right("blue town", 3.0, BL, 28)), run_time=0.3)
        self.at("eight", "8")
        self.play(Create(self.bl), run_time=1.2)
        b0, b1, o0, o1 = S["means"]
        self.at("225")
        self.play(Create(self.level(b0, 0, 7, WHITE)), FadeIn(self.right(f"before: {b0:.0f}", 2.1)), run_time=0.3)
        self.at("277")
        self.play(Create(self.level(b1, 8, 11, WHITE)), FadeIn(self.right(f"after: {b1:.0f}", 1.5)), run_time=0.3)
        self.play(FadeIn(self.right(f"+{b1 - b0:.0f}", 0.8, GOOD, 38)), run_time=0.2)
        self.at("already")
        self.play(FadeIn(self.right("already going up!", -0.1, BAD, 28)), run_time=0.3)
        self.end_section()

    def side(self):
        self.section(3)
        keep = [self.ax, self.bl]
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], FadeIn(self.right("blue town", 3.0, BL, 28)), run_time=0.3)
        b0, b1, o0, o1 = S["means"]
        self.ol = self.line(S["orange"], OR)
        self.at("orange")
        self.play(Create(self.ol), FadeIn(self.right("orange town: no Sundays", 2.4, OR, 28)), run_time=0.8)
        self.at("72")
        self.play(FadeIn(DoubleArrow([self.X(9.5), self.Y(o1) + 0.05, 0], [self.X(9.5), self.Y(b1) - 0.05, 0], buff=0, color=WHITE, stroke_width=4, tip_length=0.18)), FadeIn(self.right(f"after: blue has {b1 - o1:.0f} more", 1.3)), run_time=0.3)
        self.at("always")
        self.play(FadeIn(DoubleArrow([self.X(3.5), self.Y(o0) + 0.25, 0], [self.X(3.5), self.Y(b0) - 0.15, 0], buff=0, color=BAD, stroke_width=4, tip_length=0.18)), FadeIn(self.right("but blue always had more", 0.4, BAD, 28)), run_time=0.3)
        self.end_section()

    def twin(self):
        self.section(4)
        keep = [self.ax, self.bl, self.ol]
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=0.3)
        b0, b1, o0, o1 = S["means"]
        self.at("grew")
        self.play(Create(self.level(o0, 0, 7, WHITE)), Create(self.level(o1, 8, 11, WHITE)), run_time=0.3)
        self.at("40")
        self.play(FadeIn(self.right(f"orange: +{o1 - o0:.0f}", 1.6, OR, 34)), run_time=0.3)
        self.at("52")
        self.play(FadeIn(self.right(f"blue: +{b1 - b0:.0f}", 2.4, BL, 34)), run_time=0.3)
        g = b0 + o1 - o0                       # where blue would be if it had changed like orange
        self.play(Create(self.level(g, 8, 11, OR)), run_time=0.2)
        self.at("12")
        self.play(FadeIn(self.right(f"{b1 - b0:.0f} {MINUS} {o1 - o0:.0f} = {S['three']['with the twin']:.0f}", 0.5, GOOD, 42)), FadeIn(Rectangle(width=self.X(11) - self.X(8), height=self.Y(b1) - self.Y(g), stroke_width=0, fill_color=GOOD, fill_opacity=0.5).move_to([(self.X(8) + self.X(11)) / 2, (self.Y(b1) + self.Y(g)) / 2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 5-8
    def many(self):
        self.section(5)
        self.clear_stage()
        self.at("truth")
        k = 5.4 / 90
        x0 = 1.7 - 2.7
        self.play(FadeIn(Text("2,000 worlds, on average", font_size=28, color=GREY_A).move_to([0, 2.9, 0])), FadeIn(DashedLine([x0 + 15 * k, 2.0, 0], [x0 + 15 * k, -1.0, 0], color=GOOD, stroke_width=4).set_z_index(5)), FadeIn(Text("truth: 15", font_size=24, color=GOOD).move_to([x0 + 15 * k, 2.25, 0])), run_time=0.3)
        for w, n, y, c in (("52", "before and after", 1.5, BAD), ("75", "side by side", 0.6, BAD), ("15", "with the twin", -0.3, GOOD)):
            self.at(w)
            self.play(FadeIn(self.bar(n, TW[n]["average"], y, c, top=90, show=f"{TW[n]['average']:.0f}")), run_time=0.3)
        self.at("difference")
        self.play(FadeIn(Text("difference in differences", font_size=36, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def assumption(self):
        self.section(6)
        self.clear_stage()
        self.at("really")
        self.play(FadeIn(Text("Are they really twins?", font_size=38, color=THIRD).move_to([0, 2.7, 0])), run_time=0.3)
        self.at("changed")
        self.play(FadeIn(Text("without the Sundays, blue would change like orange", font_size=28).move_to([0, 1.5, 0])), run_time=0.3)
        self.at("nobody")
        self.play(FadeIn(Text("nobody can see that", font_size=28, color=BAD).move_to([0, 0.6, 0])), run_time=0.3)
        self.at("before")
        self.play(FadeIn(Text("but we can look at the years before", font_size=28, color=GOOD).move_to([0, -0.3, 0])), run_time=0.3)
        self.end_section()

    def drift(self):
        self.section(7)
        self.clear_stage()
        self.at("pair")
        ax, b, o = self.axes(), self.line(SD["blue"], BL), self.line(SD["orange"], OR)
        self.play(FadeIn(ax), Create(b), Create(o), run_time=0.8)
        b0, b1, o0, o1 = SD["means"]
        self.at("15")
        self.play(FadeIn(self.right(f"blue: +{b1 - b0:.0f}", 2.7, BL, 30)), FadeIn(self.right(f"orange: +{o1 - o0:.0f}", 2.1, OR, 30)), FadeIn(self.right(f"with the twin: {SD['three']['with the twin']:.0f}", 1.2, WHITE, 36)), run_time=0.3)
        self.at("zero", "0")
        self.play(FadeIn(self.right("truth: 0", 0.3, BAD, 40)), run_time=0.3)
        self.at("faster")
        self.play(FadeIn(self.right("blue always grew faster", -0.7, BAD, 28)), run_time=0.3)
        self.end_section()

    def check(self):
        self.section(8)
        self.clear_stage()

        def gaps(D, x0, name, c):
            d = np.array(D["blue"][:8]) - np.array(D["orange"][:8])
            X, Y = (lambda i: x0 + 0.6 * i), (lambda v: -2.0 + v * 0.036)
            m, q = np.polyfit(range(8), d, 1)
            return VGroup(Line([X(-0.5), Y(0), 0], [X(7.5), Y(0), 0], color=GREY_B, stroke_width=2), *[Rectangle(width=0.36, height=Y(v) - Y(0), stroke_width=0, fill_color=c, fill_opacity=0.75).move_to([X(i), Y(v / 2), 0]) for i, v in enumerate(d)],
                          Line([X(-0.3), Y(q - 0.3 * m) + 0.12, 0], [X(7.3), Y(q + 7.3 * m) + 0.12, 0], color=THIRD, stroke_width=4), Text(name, font_size=26, color=GREY_A).move_to([X(3.5), 2.0, 0]), Text("8 years before", font_size=18, color=GREY_B).move_to([X(3.5), -2.3, 0]))
        self.at("before")
        self.play(FadeIn(self.title("the gap between blue and orange", 3.0)), run_time=0.3)
        self.at("gap")
        self.play(FadeIn(gaps(S, -5.6, "real twins: about the same", GOOD)), run_time=0.4)
        self.at("grows")
        self.play(FadeIn(gaps(SD, 1.4, "false twins: it grows", BAD)), run_time=0.4)
        self.at("82")
        self.play(FadeIn(Text(f"the check finds {100 * R['drift']['the check finds a growing gap']:.0f}% of the false twins", font_size=30, color=THIRD).move_to([0, -3.1, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 9-11: London
    LX = staticmethod(lambda y: {1849: -4.2, 1854: -0.2}[y])
    LY = staticmethod(lambda v: -2.5 + v * 0.00104)

    def london(self):
        self.section(9)
        self.clear_stage()
        X, Y = self.LX, self.LY
        (a0, a1), (b0, b1) = L["only orange"], L["both"]
        self.at("water")
        self.play(FadeIn(VGroup(Line([-5.0, Y(0), 0], [0.9, Y(0), 0], color=GREY_B, stroke_width=2), Text("cholera deaths, south of London", font_size=26, color=GREY_A).move_to([-2.2, 3.1, 0]))), FadeIn(self.source("John Snow, 1855, Table XII.  12 areas with almost only orange water, 16 areas with both.")), run_time=0.3)
        self.at("1849")
        self.play(FadeIn(Text("1849", font_size=26).move_to([X(1849), Y(0) - 0.3, 0])), FadeIn(Text("both waters dirty", font_size=22, color=BAD).move_to([X(1849), 2.5, 0])), run_time=0.3)
        self.at("1854")
        self.play(FadeIn(Text("1854", font_size=26).move_to([X(1854), Y(0) - 0.3, 0])), FadeIn(Text("only orange dirty", font_size=22, color=THIRD).move_to([X(1854), 2.5, 0])), run_time=0.3)
        seg = lambda u, v, c: VGroup(Line([X(1849), Y(u), 0], [X(1854), Y(v), 0], color=c, stroke_width=6), Dot([X(1849), Y(u), 0], radius=0.09, color=c), Dot([X(1854), Y(v), 0], radius=0.09, color=c), Text(f"{u:,.0f}", font_size=22, color=c).move_to([X(1849) - 0.7, Y(u), 0]))
        self.at("almost")
        self.play(FadeIn(seg(a0, a1, OR)), FadeIn(Text(f"{a1:,.0f}", font_size=22, color=OR).move_to([X(1854) + 0.7, Y(a1) - 0.12, 0])), run_time=0.4)
        self.at("9")
        self.play(FadeIn(self.right(f"almost only orange: +{100 * L['change only orange']:.0f}%", 1.6, OR, 28)), run_time=0.3)
        self.at("both")
        self.play(FadeIn(seg(b0, b1, BL)), FadeIn(Text(f"{b1:,.0f}", font_size=22, color=BL).move_to([X(1854) + 0.7, Y(b1) + 0.14, 0])), run_time=0.4)
        self.at("35")
        self.play(FadeIn(self.right(f"both: {MINUS}{-100 * L['change both']:.0f}%", 0.9, BL, 28)), run_time=0.3)
        self.end_section()

    def expected(self):
        self.section(10)
        X, Y = self.LX, self.LY
        b0, b1, e = *L["both"], L["expected"]
        self.at("expect")
        self.play(Create(DashedLine([X(1849), Y(b0), 0], [X(1854), Y(e), 0], color=BL, stroke_width=4)), FadeIn(self.right(f"expected: about {round(e, -2):,.0f}", -0.1, GREY_A, 28)), run_time=0.4)
        self.at("there")
        self.play(FadeIn(self.right(f"real: {b1:,.0f}", -0.7, BL, 28)), GrowArrow(Arrow([X(1854) + 0.15, Y(e), 0], [X(1854) + 0.15, Y(b1) + 0.05, 0], buff=0, color=GOOD, stroke_width=6)), run_time=0.3)
        self.at("40")
        self.play(FadeIn(self.right(f"{100 * L['fewer than expected']:.0f}% fewer", -1.5, GOOD, 40)), run_time=0.3)
        self.end_section()

    def dose(self):
        self.section(11)
        self.clear_stage()
        X, Y = (lambda s: -5.3 + 8.6 * s), (lambda r: 0.55 + 1.45 * np.log2(r))
        ax = VGroup(Line([X(-0.03), -2.9, 0], [X(0.92), -2.9, 0], color=GREY_B, stroke_width=2), DashedLine([X(-0.03), Y(1), 0], [X(0.92), Y(1), 0], color=GREY_B, stroke_width=2), *[Text(f"{int(100 * s)}%", font_size=18, color=GREY_B).move_to([X(s), -3.15, 0]) for s in (0, .25, .5, .75)],
                    Text("people with blue water", font_size=20, color=BL).move_to([X(0.95) + 1.5, -2.95, 0]), *[Text(t, font_size=18, color=GREY_B).move_to([X(-0.03) - 0.12, Y(r), 0], aligned_edge=RIGHT) for r, t in ((0.25, "a quarter"), (0.5, "half"), (1, "the same"), (2, "double"))], Text("deaths in 1854, compared with 1849", font_size=26, color=GREY_A).move_to([0, 3.0, 0]))
        sh, ch = L["share of blue water"], L["1854 / 1849"]
        ks = [k for k in sh if k != "Putney"]
        self.play(FadeIn(ax), run_time=0.2)
        self.at("dot")
        self.play(LaggedStart(*[FadeIn(Dot([X(sh[k]), Y(ch[k]), 0], radius=0.09, color=interpolate_color(OR, BL, min(1, sh[k] * 1.2)))) for k in ks], lag_ratio=0.04), FadeIn(self.source("27 areas with at least 50 deaths in 1849.  John Snow, 1855 and 1856; our calculation.")), run_time=0.9)
        m, q = np.polyfit([sh[k] for k in ks], [np.log2(ch[k]) for k in ks], 1)
        self.at("down")
        self.play(Create(Line([X(0), 0.55 + 1.45 * q, 0], [X(0.85), 0.55 + 1.45 * (q + 0.85 * m), 0], color=THIRD, stroke_width=4)), run_time=0.4)
        self.at("only")
        self.play(FadeIn(Text("only one epidemic before:\nno check for drift", font_size=24, color=BAD, line_spacing=0.8).move_to([4.6, 1.7, 0])), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(study_footer()), run_time=0.2)
        self.at("more")
        self.play(FadeIn(Text("What changed more than for the twin?", font_size=36, color=GOOD).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=34, color=YELLOW).move_to([0, -0.2, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

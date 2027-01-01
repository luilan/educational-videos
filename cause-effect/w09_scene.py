"""Why? Cause and Effect, episode 9 — Only the Survivors.

Render from the repo root:  ./render.sh cause-effect w09
Our numbers: code/w09_survivors/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w09_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 9"
R = json.loads((Path(__file__).parent / "code/w09_survivors/results.json").read_text())
PL, SH = R["planes"], R["shops"]
HITS, HOME = np.array(R["120 planes"]["hits"]), np.array(R["120 planes"]["home"])
AREAS = ("engine", "cockpit", "wings", "tail")
CARE, BOLD = BLUE_C, ORANGE


def plane(s=1.0, color=GREY_B, fill=GREY_E):
    """A plane from above, nose up. The four areas are equally large (1.5 each), so more holes also look like more holes."""
    k = dict(color=color, fill_color=fill, fill_opacity=1, stroke_width=3)
    wings = VGroup(*[Polygon([d * 0.6, 0.35, 0], [d * 2.6, 0.1, 0], [d * 2.6, -0.2, 0], [d * 0.6, -0.2, 0], **k) for d in (-1, 1)])
    fin = Polygon([-1.3, -2.15, 0], [-1.3, -2.45, 0], [1.3, -2.45, 0], [1.3, -2.15, 0], **k)
    body = VGroup(ArcPolygon([-0.6, 0.75, 0], [0.6, 0.75, 0], [0.6, 1.55, 0], [-0.6, 1.55, 0], arc_config=[{"angle": 0}, {"angle": 0}, {"angle": PI * 0.75}, {"angle": 0}], **k),
                  Rectangle(width=1.2, height=1.25, **k).move_to([0, 0.125, 0]), Polygon([-0.45, -0.5, 0], [0.45, -0.5, 0], [0.25, -2.2, 0], [-0.25, -2.2, 0], **k))
    body[0].set_stroke(color, 3)
    return VGroup(wings, fin, body).scale(s, about_point=ORIGIN)


BOXES = {"engine": [(0, 1.25, 1.05, 0.85), (0, 1.78, 0.7, 0.22)], "cockpit": [(0, 0.125, 1.05, 1.1)], "wings": [(-1.55, 0.0, 1.75, 0.3), (1.55, 0.0, 1.75, 0.3)], "tail": [(0, -1.3, 0.5, 1.45), (0, -2.3, 2.4, 0.2)]}
LABEL = {"engine": [1.1, 1.7], "cockpit": [1.1, 0.8], "wings": [3.9, -0.1], "tail": [1.6, -2.3]}


def holes(counts, seed, center, s=1.0, color=BAD):
    g, out = np.random.default_rng(seed), VGroup()
    for a, n in zip(AREAS, counts):
        b = BOXES[a]
        w = np.array([q[2] * q[3] for q in b])
        for _ in range(n):
            x, y, ww, hh = b[g.choice(len(b), p=w / w.sum())]
            out.add(Dot(np.array(center) + s * np.array([x + ww * (g.random() - .5), y + hh * (g.random() - .5), 0]), radius=0.05, color=color))
    return out


class SurvivorsVideo(CauseScene):
    VIDEO = "w09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.force, self.see, self.missing, self.armor, self.magazine, self.everybody, self.average, self.why, self.repair, self.examples, self.outro):
            f()

    def labels(self, c, texts=None, color=GREY_A, size=24):
        return VGroup(*[Text(f"{a}" if texts is None else f"{a}: {t}", font_size=size, color=color).move_to([c[0] + LABEL[a][0], c[1] + LABEL[a][1], 0], aligned_edge=LEFT) for a, t in zip(AREAS, texts or AREAS)])

    # ---------------------------------------------------------------- 1-2
    def hook(self):
        self.section(1)
        c = [-1, 0.3, 0]
        self.play(FadeIn(plane().shift(c)), run_time=0.3)
        self.at("holes")
        H = holes(HITS[HOME].sum(0), 4, c)
        self.play(LaggedStart(*[FadeIn(h) for h in H], lag_ratio=0.01), run_time=0.6)
        self.at("engine")
        self.play(FadeIn(Text("engine", font_size=26, color=THIRD).move_to([0.1, 2.0, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("armor")
        self.play(FadeIn(Text("where do you\nput the armor?", font_size=32, color=THIRD).move_to([4.6, 1.9, 0])), run_time=0.3)
        self.at("where")
        self.play(FadeIn(Text("where the holes are?", font_size=28, color=GREY_A).move_to([4.5, -1.5, 0])), run_time=0.3)
        self.at("wrong")
        self.play(FadeIn(Text("wrong place!", font_size=32, color=BAD).move_to([4.5, -2.2, 0])), run_time=0.3)
        self.end_section()

    def force(self):
        self.section(2)
        self.clear_stage()
        self.play(FadeIn(Text("idea: Abraham Wald, 1943.  Planes and numbers: our own toy world.", font_size=20, color=GREY_B).to_edge(DOWN, buff=0.35)), run_time=0.3)
        self.at("air")
        c = [-3.2, 0.5, 0]
        self.play(FadeIn(plane().shift(c)), run_time=0.3)
        self.at("four", "4")
        self.play(FadeIn(self.labels(c)[:2]), FadeIn(Text("wings", font_size=24, color=GREY_A).move_to([-5.1, 1.1, 0])), FadeIn(self.labels(c)[3]), run_time=0.3)
        self.play(FadeIn(Text("hit equally often", font_size=28, color=GREY_A).move_to([3.7, 2.6, 0])), run_time=0.3)
        self.at("brings")
        self.play(FadeIn(self.title("a hit brings the plane down:", 1.2, 26).shift(3.7 * RIGHT)), FadeIn(self.bar("engine", 0.5, 0.4, BAD, x=3.9, w=2.6)), run_time=0.3)
        self.at("half")
        self.play(FadeIn(self.bar("other areas", 0.05, -0.3, GOOD, x=3.9, w=2.6)), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 3-4
    def icon(self, k, color):
        i, j = k % 15, k // 15
        return plane(0.085, color, color).move_to([-6.3 + 0.52 * i, 2.1 - 0.62 * j, 0])

    def see(self):
        self.section(3)
        self.clear_stage()
        self.at("first")
        self.ic = VGroup(*[self.icon(k, GREY_B) for k in range(120)])
        self.play(FadeIn(self.ic), FadeIn(Text("120 planes", font_size=28, color=GREY_A).move_to([-2.7, 3.0, 0])), run_time=0.4)
        self.at("70")
        self.play(*[p.animate.set_color(GOOD if h else GREY_E) for p, h in zip(self.ic, HOME)], run_time=0.5)
        self.play(FadeIn(Text("70 come home", font_size=26, color=GOOD).move_to([-2.7, -3.1, 0])), run_time=0.2)
        c = [3.9, 0.3, 0]
        s = 0.75
        self.at("count")
        n = HITS[HOME].sum(0)
        self.pl = plane(s).shift(c)
        self.play(FadeIn(self.pl), FadeIn(Text("holes in the 70 planes", font_size=26, color=GREY_A).move_to([3.9, 3.0, 0])), run_time=0.3)
        parts, at, k = [], holes(n, 5, c, s), 0
        for v in n:
            parts.append(at[k:k + v])
            k += v
        lab = {"engine": [5.45, 1.6], "cockpit": [5.6, 0.85], "wings": [2.4, -0.3], "tail": [5.8, -1.4]}
        self.lab = lab
        for a, words in (("cockpit", ("cockpit",)), ("wings", ("wings",)), ("tail", ("tail",)), ("engine", ("only",))):
            i = AREAS.index(a)
            self.at(*words)
            self.play(FadeIn(parts[i]), FadeIn(Text(f"{a}: {n[i]}", font_size=24, color=THIRD if a == "engine" else GREY_A).move_to([*lab[a], 0])), run_time=0.3)
        self.end_section()

    def missing(self):
        self.section(4)
        n = HITS[~HOME].sum(0)
        stay = [self.ic, self.pl]
        self.at("other")
        self.play(*[FadeOut(m) for m in self.mobjects if m not in stay and not any(m is p for p in self.ic)], *[p.animate.set_color(GREY_E if h else BAD) for p, h in zip(self.ic, HOME)], FadeIn(Text("50 don't come home", font_size=26, color=BAD).move_to([-2.7, -3.1, 0])), FadeIn(Text("holes in the 50 planes", font_size=26, color=GREY_A).move_to([3.9, 3.0, 0])), run_time=0.5)
        self.at("missing")
        self.play(FadeIn(holes(n, 6, [3.9, 0.3, 0], 0.75)), *[FadeIn(Text(f"{a}: {v}", font_size=24, color=GREY_A).move_to([*self.lab[a], 0])) for a, v in zip(AREAS[1:], n[1:])], run_time=0.4)
        self.at("61")
        self.play(FadeIn(Text(f"engine: {n[0]}", font_size=30, color=BAD).move_to([5.6, 1.65, 0])), run_time=0.3)
        self.at("just")
        self.play(FadeIn(Text("they just don't come back", font_size=28, color=THIRD).move_to([3.9, -2.6, 0])), run_time=0.3)
        self.end_section()

    def armor(self):
        self.section(5)
        self.clear_stage()
        A = PL["armor: come home"]
        self.at("armor")
        self.play(FadeIn(self.title("200,000 planes: how many come home?", 2.5)), run_time=0.3)
        self.at("61")
        self.play(FadeIn(self.bar("no armor", PL["come home"], 1.5, GREY_B)), run_time=0.3)
        self.at("63")
        self.play(FadeIn(self.bar("armor on the wings", A["wings"], 0.7, THIRD)), run_time=0.3)
        self.at("engine")
        self.play(FadeIn(self.bar("armor on the engine", A["engine"], -0.1, GOOD)), run_time=0.3)
        self.play(FadeIn(Text("armor: a hit does half of the harm", font_size=22, color=GREY_B).move_to([0, -1.2, 0])), run_time=0.2)
        self.end_section()

    # ---------------------------------------------------------------- 6-9
    def magazine(self):
        self.section(6)
        self.clear_stage()
        self.at("magazine")
        p = VGroup(Rectangle(width=6.4, height=3.6, color=GREY_A, fill_color=GREY_E, fill_opacity=0.6), Text("THE SHOP MAGAZINE", font_size=22, color=GREY_B).shift(1.4 * UP), Text("The 100 best shops", font_size=36).shift(0.7 * UP), Text("and their secret", font_size=28, color=GREY_A).shift(0.1 * UP)).move_to([0, 0.9, 0])
        self.play(FadeIn(p, scale=0.9), run_time=0.3)
        self.at("bold")
        self.play(FadeIn(Text("they're all bold!", font_size=40, color=BOLD).move_to([0, 0.05, 0])), run_time=0.3)
        self.at("so")
        self.play(FadeIn(Text("So: be bold?", font_size=36, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def everybody(self):
        self.section(7)
        self.clear_stage()
        D = R["60 shops"]
        X, Y = (lambda i: -6.1 + 0.62 * i), (lambda m: -1.6 + 1.1 * np.log2(max(m, 22) / 50))
        ax = VGroup(Line([X(0), Y(0), 0], [X(10.2), Y(0), 0], color=GREY_B, stroke_width=2), Line([X(0), Y(0), 0], [X(0), Y(800), 0], color=GREY_B, stroke_width=2), Text("10 years", font_size=20, color=GREY_B).move_to([X(5), Y(0) - 0.3, 0]), Text("money", font_size=20, color=GREY_B).move_to([X(0) + 0.1, Y(980), 0]), *[Text(str(v), font_size=18, color=GREY_B).move_to([X(0) - 0.35, Y(v), 0]) for v in (50, 100, 200, 400)], DashedLine([X(0), Y(50), 0], [X(10.2), Y(50), 0], color=BAD, stroke_width=2))
        self.play(FadeIn(ax), FadeIn(Text("60 of our shops", font_size=24, color=GREY_A).move_to([X(5), 3.2, 0])), run_time=0.3)

        def line(path, c):
            p = [v for v in path if v is not None]
            m = VMobject(color=c, stroke_width=2, stroke_opacity=0.9).set_points_as_corners([[X(i), Y(v), 0] for i, v in enumerate(p)])
            return VGroup(m, Cross(scale_factor=0.07, stroke_color=BAD, stroke_width=3).move_to([X(len(p) - 1), Y(p[-1]), 0])) if p[-1] < 50 else VGroup(m)
        L = {b: VGroup(*[line(p, BOLD if b else CARE) for p, k in zip(D["path"], D["bold"]) if k == b]) for b in (True, False)}
        self.at("careful")
        self.play(Create(L[False]), FadeIn(Text("careful", font_size=26, color=CARE).move_to([4.4, -1.2, 0])), run_time=0.5)
        self.at("bold")
        self.play(Create(L[True]), FadeIn(Text("bold      ×  closed for good", font_size=26, color=BOLD).move_to([4.4, -1.8, 0])), run_time=0.6)
        self.at("best")
        self.play(FadeIn(self.title("10,000 shops", 2.9, 26).shift(4.4 * RIGHT)), FadeIn(Text("best 100: all bold", font_size=28, color=BOLD).move_to([4.4, 2.2, 0])), run_time=0.3)
        self.at("77")
        b = lambda n, v, y, c: self.bar(n, v, y, c, x=4.6, w=2.0)
        self.play(FadeIn(Text("closed after 10 years:", font_size=24, color=GREY_A).move_to([4.4, 1.3, 0])), FadeIn(b("bold", SH["bold: closed"], 0.6, BOLD)), run_time=0.3)
        self.at("careful")
        self.play(FadeIn(b("careful", SH["careful: closed"], -0.1, CARE).shift(0.0 * RIGHT)), run_time=0.3)
        self.end_section()

    def average(self):
        self.section(8)
        self.clear_stage()
        v = lambda n, x, y, c: self.bar(n, x, y, c, top=230, show=f"{x:.0f}")
        self.at("know")
        self.play(FadeIn(self.title("money after 10 years, on average (start: 100)", 2.9)), run_time=0.3)
        self.at("closed")
        self.play(FadeIn(self.title("everybody who started (closed = 0)", 2.1, 24)), run_time=0.3)
        self.at("48")
        self.play(FadeIn(v("bold", SH["all bold: money"], 1.4, BOLD)), run_time=0.3)
        self.at("99")
        self.play(FadeIn(v("careful", SH["all careful: money"], 0.7, CARE)), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(9)
        v = lambda n, x, y, c: self.bar(n, x, y, c, top=230, show=f"{x:.0f}")
        self.at("nobody")
        self.play(FadeIn(self.title("only the shops that are left", -0.5, 24)), FadeIn(v("bold", SH["bold survivors: money"], -1.2, BOLD)), FadeIn(v("careful", SH["careful survivors: money"], -1.9, CARE)), run_time=0.3)
        self.at("only")
        self.play(FadeIn(Text("you only see that bold shops win", font_size=30, color=THIRD).move_to([0, -3.0, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 10-12
    def repair(self):
        self.section(10)
        self.clear_stage()
        self.at("beginning")
        self.play(FadeIn(Text("start at the beginning, not at the end", font_size=36, color=GOOD).move_to([0, 2.2, 0])), run_time=0.3)
        g = VGroup(*[Dot(radius=0.11, color=GREY_B) for _ in range(40)]).arrange_in_grid(2, 20, buff=0.25).move_to([0, 0.6, 0])
        self.at("everybody")
        self.play(FadeIn(g), run_time=0.3)
        self.at("happened")
        self.play(*[d.animate.set_color(GOOD if i % 5 == 2 else BAD) for i, d in enumerate(g)], run_time=0.5)
        self.at("who")
        self.play(FadeIn(Text("Who is missing here, and why?", font_size=38, color=THIRD).move_to([0, -1.4, 0])), run_time=0.3)
        self.end_section()

    def examples(self):
        self.section(11)
        self.clear_stage()
        self.at("buildings")
        self.play(FadeIn(Text("old buildings are so solid…", font_size=32).move_to([0, 1.9, 0])), run_time=0.3)
        self.at("weak")
        self.play(FadeIn(Text("the weak ones fell down", font_size=28, color=THIRD).move_to([0, 1.1, 0])), run_time=0.3)
        self.at("songs")
        self.play(FadeIn(Text("old songs are so good…", font_size=32).move_to([0, -0.5, 0])), run_time=0.3)
        self.at("nobody")
        self.play(FadeIn(Text("nobody plays the bad ones", font_size=28, color=THIRD).move_to([0, -1.3, 0])), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(Text("Next: " + NEXT, font_size=38, color=YELLOW).move_to([0, 2.2, 0])), FadeIn(study_footer()), run_time=0.3)
        a, b, c = self.note("A", BLUE_C, w=1.2, size=36).move_to([-2, 0.7, 0]), self.note("B", GREEN_C, w=1.2, size=36).move_to([2, 0.7, 0]), self.note("?", THIRD, w=1.2, size=36).move_to([0, -1.3, 0])
        self.at("holding")
        self.play(FadeIn(a), FadeIn(b), FadeIn(c), GrowArrow(self.arrow(a.get_bottom(), c.get_top(), THIRD)), GrowArrow(self.arrow(b.get_bottom(), c.get_top(), THIRD)), run_time=0.4)
        self.at("equal")
        self.play(Create(SurroundingRectangle(c, color=BAD, buff=0.12, stroke_width=5)), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

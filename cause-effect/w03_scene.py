"""Why? Cause and Effect, episode 3 — When the Groups Disagree.

Render from the repo root:  ./render.sh cause-effect w03
Our numbers: code/w03_groups_disagree/results.json. In the video, treatment A is "blue" and treatment B is "orange".
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import finish
from intro import play_token_intro
from w03_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 3"
R = json.loads((Path(__file__).parent / "code/w03_groups_disagree/results.json").read_text())
PEN, ST = R["penguins"], R["stones"]
BL, OR = BLUE_C, ORANGE
SPECIES = {"Adelie": TEAL_C, "Chinstrap": PURPLE_B, "Gentoo": GOLD_C}
pc = lambda v: f"{100 * v:.0f}%"


class GroupsVideo(CauseScene):
    VIDEO = "w03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.penguins, self.species, self.stones, self.split, self.why, self.same_mix, self.twist, self.result, self.worlds, self.rule, self.outro):
            f()

    # ---------------------------------------------------------------- helpers
    def head(self, y=2.0, x0=0.6, dx=2.9):
        g = VGroup(*[self.note(t, c, w=2.2, size=28).move_to([x0 + i * dx, y, 0]) for i, (t, c) in enumerate((("blue", BL), ("orange", OR)))])
        for box, t in g:
            t.match_x(box)
        return g

    def row(self, name, a, b, y, win, x0=0.6, dx=2.9, size=36):
        """One row of the table. The better one is bright, with a line under it."""
        t = [Text(v, font_size=size, color=c if win == i else GREY_B).move_to([x0 + i * dx, y, 0]) for i, (v, c) in enumerate(((a, BL), (b, OR)))]
        return VGroup(Text(name, font_size=26, color=GREY_A).move_to([-1.6, y, 0], aligned_edge=RIGHT), *t, Line(LEFT, RIGHT, color=(BL, OR)[win], stroke_width=4).set_width(1.2).next_to(t[win], DOWN, buff=0.08))

    def rates(self, names, y=1.0, dy=0.95):
        q = ST["rates"]
        return [self.row(names[0], pc(q["A0"]), pc(q["B0"]), y, 0), self.row(names[1], pc(q["A1"]), pc(q["B1"]), y - dy, 0), self.row("total", pc(ST["total"]["A"]), pc(ST["total"]["B"]), y - 2.2 * dy, 1)]

    # ---------------------------------------------------------------- 1
    def hook(self):
        self.section(1)
        H = self.head()
        tick = lambda n, y, w: self.row(n, "wins" if w == 0 else "loses", "wins" if w == 1 else "loses", y, w, size=30)
        self.at("treatment")
        self.play(FadeIn(H), run_time=0.3)
        self.at("easy")
        self.play(FadeIn(tick("easy cases", 1.0, 0)), run_time=0.3)
        self.at("hard")
        self.play(FadeIn(tick("hard cases", 0.0, 0)), run_time=0.3)
        self.at("total")
        self.play(FadeIn(tick("total", -1.2, 1)), run_time=0.3)
        self.at("which")
        self.play(FadeIn(Text("which answer is right?", font_size=34, color=THIRD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 2-3
    def penguins(self):
        self.section(2)
        self.clear_stage()
        self.ax = ax = Axes(x_range=[31, 61, 5], y_range=[12.5, 22, 2], x_length=8.6, y_length=5.0, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([-1.3, 0.15, 0])
        self.play(FadeIn(ax), run_time=0.3)
        self.at("dot")
        self.dots = {s: VGroup(*[Dot(ax.c2p(*p), radius=0.045, color=GREY_A) for p in PEN["points"][s]]) for s in SPECIES}
        self.play(LaggedStart(*[FadeIn(d) for d in self.dots.values()], lag_ratio=0.3), run_time=0.8)
        self.at("length")
        self.play(FadeIn(Text("length of the bill", font_size=22, color=GREY_A).next_to(ax.x_axis, DOWN, buff=0.18)), run_time=0.3)
        self.at("depth")
        self.play(FadeIn(Text("depth of the bill", font_size=22, color=GREY_A).next_to(ax.y_axis, UP, buff=0.1).align_to(ax, LEFT)), run_time=0.3)
        self.at("line")
        self.play(Create(self.fit("all", 32.5, 59.5, WHITE)), run_time=0.5)
        self.play(FadeIn(self.corr("all", 342, WHITE, 1.9)), run_time=0.3)
        self.play(FadeIn(Text("Data: palmerpenguins (Horst, Hill, Gorman), CC0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.2)), run_time=0.2)
        self.end_section()

    def fit(self, s, a, b, color):
        k, m = PEN["line"][s]
        return Line(self.ax.c2p(a, k * a + m), self.ax.c2p(b, k * b + m), color=color, stroke_width=6)

    def corr(self, s, n, color, y):
        name = "all together" if s == "all" else s
        return VGroup(Text(name, font_size=24, color=color), Text(f"{PEN['r'][s]:+.2f}".replace("-", "−"), font_size=34, color=color)).arrange(DOWN, buff=0.1).move_to([5.2, y, 0])

    def species(self):
        self.section(3)
        self.at("species")
        self.play(*[d.animate.set_color(SPECIES[s]) for s, d in self.dots.items()], run_time=0.5)
        self.at("line")
        for i, s in enumerate(SPECIES):
            x = np.array(PEN["points"][s])[:, 0]
            self.play(Create(self.fit(s, x.min(), x.max(), SPECIES[s])), FadeIn(self.corr(s, 0, SPECIES[s], 0.7 - 1.15 * i)), run_time=0.35)
        self.at("simpsons", "simpson")
        self.play(FadeIn(Text("Simpson's paradox", font_size=32, color=THIRD).move_to([0.6, 3.35, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 4-7
    def stones(self):
        self.section(4)
        self.clear_stage()
        self.at("famous")
        self.play(FadeIn(self.title("kidney stones, 1986: how often did it work?")), run_time=0.3)
        self.at("ways")
        self.play(FadeIn(self.head()), FadeIn(Text("blue: open surgery,  orange: through a small hole in the skin", font_size=20, color=GREY_B).move_to([0, -2.75, 0])), run_time=0.3)
        self.rows = self.rates(("small stones", "large stones"))
        self.at("total")
        self.play(FadeIn(self.rows[2][0]), run_time=0.2)
        self.at("78")
        self.play(FadeIn(self.rows[2][1]), run_time=0.3)
        self.at("83")
        self.play(FadeIn(self.rows[2][2:]), run_time=0.3)
        self.play(FadeIn(Text("Charig et al., BMJ 1986;  Julious and Mullee, BMJ 1994.  History, not medical advice.", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.25)), run_time=0.2)
        self.end_section()

    def split(self):
        self.section(5)
        self.at("small")
        self.play(FadeIn(self.rows[0][0]), run_time=0.2)
        self.at("93")
        self.play(FadeIn(self.rows[0][1:]), run_time=0.3)
        self.at("large")
        self.play(FadeIn(self.rows[1][0]), run_time=0.2)
        self.at("73")
        self.play(FadeIn(self.rows[1][1:]), run_time=0.3)
        self.at("ahead")
        self.play(Create(SurroundingRectangle(VGroup(self.rows[0][1], self.rows[1][1]), color=BL, buff=0.25)), run_time=0.4)
        self.end_section()

    def stack(self, y, share, color, name):
        """350 patients as one bar: small stones on the left, large ones on the right."""
        w = 7.6
        a = Rectangle(width=w * share, height=0.8, stroke_width=0, fill_color=color, fill_opacity=0.35)
        b = Rectangle(width=w * (1 - share), height=0.8, stroke_width=0, fill_color=color, fill_opacity=0.95)
        g = VGroup(a, b).arrange(RIGHT, buff=0.05).move_to([0.9, y, 0])
        n = round(350 * share)
        return VGroup(g, Text(name, font_size=28, color=color).next_to(g, LEFT, buff=0.3), Text(str(n), font_size=26).move_to(a), Text(str(350 - n), font_size=26, color=BLACK).move_to(b))

    def why(self):
        self.section(6)
        self.clear_stage()
        s = ST["share of small"]
        key = VGroup(Square(0.3, stroke_width=0, fill_color=GREY_A, fill_opacity=0.35), Text("small stones (easy)", font_size=24, color=GREY_A), Square(0.3, stroke_width=0, fill_color=GREY_A, fill_opacity=0.95), Text("large stones (hard)", font_size=24, color=GREY_A)).arrange(RIGHT, buff=0.25).move_to([0.9, 2.3, 0])
        self.play(FadeIn(self.title("350 patients each")), FadeIn(key), run_time=0.3)
        self.at("blue")
        self.play(FadeIn(self.stack(1.0, s["A"], BL, "blue")), run_time=0.4)
        self.at("orange")
        self.play(FadeIn(self.stack(-0.3, s["B"], OR, "orange")), run_time=0.4)
        self.at("compares")
        self.play(FadeIn(Text("the total compares different patients", font_size=32, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def same_mix(self):
        self.section(7)
        self.clear_stage()
        m = ST["same mix"]
        self.play(FadeIn(self.title("kidney stones", 3.1)), FadeIn(self.head()), run_time=0.3)
        self.play(FadeIn(self.row("total, as it was", pc(ST["total"]["A"]), pc(ST["total"]["B"]), 0.9, 1)), run_time=0.3)
        self.at("83")
        r = self.row("same mix of stones", pc(m["A"]), pc(m["B"]), -0.3, 0)
        self.play(FadeIn(r[:2]), run_time=0.3)
        self.at("78")
        self.play(FadeIn(r[2:]), run_time=0.3)
        self.at("700")
        lo, _, hi = ST["A minus B, same mix"]
        self.play(FadeIn(Text(f"blue minus orange: between {100 * lo:.0f} and +{100 * hi:.0f} points".replace("-", "−"), font_size=26, color=GREY_A).move_to([0, -1.7, 0])), run_time=0.3)
        self.at("chance")
        self.play(FadeIn(Text("could still be chance", font_size=30, color=THIRD).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 8-10
    def chain(self, nodes, y, size=26):
        """Boxes from left to right with arrows between them."""
        b = VGroup(*[self.note(t, c, size=size) for t, c in nodes]).arrange(RIGHT, buff=1.3).move_to([0, y, 0])
        return b, [self.arrow(p.get_right(), q.get_left(), GREY_A) for p, q in zip(b, b[1:])]

    def twist(self):
        self.section(8)
        self.clear_stage()
        rows = self.rates(("small stones", "large stones"), y=0.9)
        H = self.head(1.9)
        self.at("same")
        t = self.title("kidney stones", 3.0)
        self.play(FadeIn(VGroup(*rows)), FadeIn(H), FadeIn(t), run_time=0.4)
        self.at("plant")
        self.play(ReplacementTransform(t, self.title("two plant foods: how many plants carry fruit?", 3.0)), run_time=0.4)
        self.at("coin")
        self.play(FadeIn(Text("a coin decides who gets which", font_size=28, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        for word, r, n in (("healthy", rows[0], "healthy leaves"), ("spotted", rows[1], "spotted leaves")):
            self.at(word)
            self.play(Transform(r[0], Text(n, font_size=26, color=GOOD if n[0] == "h" else BAD).move_to(r[0], aligned_edge=RIGHT)), run_time=0.3)
        self.play(FadeIn(Text("leaves checked one month AFTER the plant food", font_size=28, color=GREY_A).move_to([0, -2.95, 0])), run_time=0.3)
        self.end_section()

    def result(self):
        self.section(9)
        self.clear_stage()
        b, ar = self.chain((("plant food", GREY_A), ("leaves", THIRD), ("fruit", GOOD)), 1.6, 32)
        self.play(FadeIn(b[0]), run_time=0.2)
        self.at("result")
        self.play(GrowArrow(ar[0]), FadeIn(b[1]), run_time=0.4)
        s = ST["share of small"]
        self.at("orange")
        self.play(FadeIn(self.bar("healthy with orange", s["B"], 0.1, OR)), FadeIn(self.bar("healthy with blue", s["A"], -0.6, BL)), run_time=0.3)
        self.at("helps")
        self.play(GrowArrow(ar[1]), FadeIn(b[2]), run_time=0.4)
        self.at("equal")
        self.play(FadeIn(Text("only equal leaves?", font_size=30, color=BAD).move_to([0, -1.75, 0])), Create(Cross(b[1], stroke_color=BAD, stroke_width=5)), run_time=0.4)
        self.at("hide")
        self.play(FadeIn(Text("then this help is hidden", font_size=30, color=BAD).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    def worlds(self):
        self.section(10)
        self.clear_stage()
        self.play(FadeIn(self.title("two toy worlds with the same table")), run_time=0.3)
        self.at("gave")
        self.play(FadeIn(Text("everybody gets blue,  then everybody gets orange", font_size=24, color=GREY_B).move_to([0, 2.55, 0])), run_time=0.3)
        for w, name, word, y in ((1, "world of the stones", "stones", 1.8), (2, "world of the plants", "plants", -0.8)):
            e = R[f"world {w}"]["everybody"]
            win = max(e, key=e.get)
            self.at(word)
            self.play(FadeIn(self.title(name, y, 26)), run_time=0.2)
            self.at("wins")
            self.play(FadeIn(self.bar("blue", e["A"], y - 0.7, BL if win == "A" else GREY_B, w=6)), FadeIn(self.bar("orange", e["B"], y - 1.35, OR if win == "B" else GREY_B, w=6)), run_time=0.3)
        self.at("opposite")
        self.play(FadeIn(Text("same table, opposite answers", font_size=32, color=THIRD).move_to([0, -3.1, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 11-12
    def rule(self):
        self.section(11)
        self.clear_stage()
        self.at("first")
        self.play(FadeIn(Text("What came first?", font_size=38, color=THIRD).move_to([0, 2.7, 0])), run_time=0.3)
        for word, nodes, text, y in (("before", (("group", THIRD), ("treatment", GREY_A)), "look inside the groups", 1.1), ("changed", (("treatment", GREY_A), ("group", THIRD)), "look at the total", -1.1)):
            b, ar = self.chain(nodes, y)
            VGroup(b, *ar).shift(2.6 * LEFT)
            self.at(word)
            self.play(FadeIn(b), GrowArrow(ar[0]), run_time=0.3)
            self.at("look")
            self.play(FadeIn(Text(text, font_size=30, color=GOOD).move_to([3.3, y, 0])), run_time=0.25)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.0, 0])), FadeIn(study_footer()), run_time=0.3)
        self.at("coin")
        coin = VGroup(Circle(1.1, color=THIRD, stroke_width=6, fill_color=THIRD, fill_opacity=0.15), Text("?", font_size=60, color=THIRD)).move_to([0, -0.7, 0])
        self.play(GrowFromCenter(coin), run_time=0.4)
        self.at("simplest")
        self.play(GrowArrow(self.arrow([-1.2, -0.7, 0], [-3.4, -0.7, 0], BL)), GrowArrow(self.arrow([1.2, -0.7, 0], [3.4, -0.7, 0], OR)), run_time=0.4)
        self.end_section()
        finish(self, hold=1.5)

"""Classic Machine Learning, episode 11 — Groups Without Names.

Render from the repo root:  ./render.sh classic-ml b11
Our numbers: code/b11_groups/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b11_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 11"
R = json.loads((Path(__file__).parent / "code/b11_groups/results.json").read_text())
M = R["map"]
COLORS = [GUESS, TRUTH, GOOD]
CODE = """while True:
    group = distances(rows, centres).argmin(1)
    new = [rows[group == j].mean(0) for j in range(k)]
    if new == centres: break
    centres = new"""


class GroupsVideo(ClassicScene):
    VIDEO = "b11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.method, self.check, self.bad, self.repeat, self.how_many, self.five, self.noise, self.code, self.outro):
            f()

    def title(self, text, y=3.3):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def at_map(self, p, cx=-2.1, s=1.0):
        return np.array([cx + 1.6 * s * p[0], 0.1 + 1.15 * s * p[1], 0])

    def cloud(self, colors, cx=-2.1, s=1.0):
        return VGroup(*[Dot(self.at_map(p, cx, s), radius=0.055 * s ** 0.5, color=c) for p, c in zip(M["points"], colors)])

    def crosses(self, centres, cx=-2.1, s=1.0):
        return VGroup(*[Star(color=WHITE, fill_color=COLORS[j], fill_opacity=1, stroke_width=2).scale(0.24).move_to(self.at_map(c, cx, s)) for j, c in enumerate(centres)])

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("342", "penguins")
        self.dots = self.cloud([GREY_B] * len(M["points"]))
        self.play(FadeIn(self.dots), FadeIn(Text("Data: Palmer Penguins (Horst, Hill, Gorman), measured by Kristen Gorman and the Palmer Station LTER, CC0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.25)), run_time=0.5)
        self.at("bills")
        self.play(FadeIn(Text("bill length  →", font_size=22, color=GREY_B).move_to([-1.8, -2.95, 0])), run_time=0.2)
        self.at("flippers")
        self.play(FadeIn(Text("flipper length  →", font_size=22, color=GREY_B).rotate(PI / 2).move_to([-6.0, 0, 0])), run_time=0.2)
        self.at("nobody")
        self.play(FadeIn(Text("species?", font_size=40, color=GUESS).move_to([4.6, 1.4, 0])), run_time=0.3)
        self.q = self.mobjects[-1]
        self.end_section()

    def paint(self, groups, perm=(0, 1, 2)):
        return [d.animate.set_color(COLORS[perm[g]]) for d, g in zip(self.dots, groups)]

    def method(self):
        self.section(2)
        way = R["good way"]
        self.at("three", "3")
        self.c = self.crosses(way[0]["centres"])
        self.play(FadeOut(self.q), FadeIn(self.c), run_time=0.3)
        self.words = [Text(t, font_size=26, color=GREY_A).move_to([4.6, 1.6 - 0.8 * i, 0]) for i, t in enumerate(("1. nearest centre", "2. move to the middle", "3. again"))]
        self.at("nearest")
        self.play(FadeIn(self.words[0]), *self.paint(way[0]["groups"]), run_time=0.5)
        self.at("moves")
        self.play(FadeIn(self.words[1]), *[a.animate.move_to(self.at_map(p)) for a, p in zip(self.c, way[1]["centres"])], run_time=0.6)
        self.at("again")
        self.play(FadeIn(self.words[2]), run_time=0.15)
        for a, b in zip(way[1:], way[2:] + [way[-1]]):
            self.play(*self.paint(a["groups"]), run_time=0.15)
            self.play(*[m.animate.move_to(self.at_map(p)) for m, p in zip(self.c, b["centres"])], run_time=0.2)
        self.at("called")
        self.play(FadeIn(Text("k-means  (k = 3)", font_size=34, color=GUESS).move_to([4.6, -1.3, 0])), run_time=0.3)
        self.words.append(self.mobjects[-1])
        self.end_section()

    def check(self):
        self.section(3)
        self.at("species")
        best = R["three groups"]
        wrong = [i for i, (g, s) in enumerate(zip(M["groups"], M["species"])) if best["table"][g][s] < max(best["table"][g])]
        assert len(wrong) == R["penguins"] - best["right"]
        self.play(*[FadeOut(w) for w in self.words], *[Create(Circle(0.11, color=BAD, stroke_width=3).move_to(self.dots[i])) for i in wrong], run_time=0.5)
        self.rings = self.mobjects[-len(wrong):]
        self.at("313")
        self.play(FadeIn(Text(f"{best['right']} of {R['penguins']}", font_size=40, color=GOOD).move_to([4.6, 1.3, 0])), FadeIn(Text("in the group of their species", font_size=22, color=GREY_A).move_to([4.6, 0.7, 0])), run_time=0.3)
        self.at("92")
        self.play(FadeIn(Text(f"{100 * best['right'] / R['penguins']:.0f}%", font_size=54, color=GOOD).move_to([4.6, -0.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-5
    def bad(self):
        self.section(4)
        self.clear_stage(run_time=0.3)
        way = R["bad way"]
        self.dots = self.cloud([GREY_B] * len(M["points"]))
        self.c = self.crosses(way[0]["centres"])
        self.play(FadeIn(self.dots), FadeIn(self.c), FadeIn(self.title("another start")), run_time=0.3)
        self.at("4", "four")
        r = R["random start"]
        share = dict((round(a), n) for a, n in r["different ends"])[round(r["worst"])]
        self.play(FadeIn(Text(f"{share} of 1,000 starts", font_size=32, color=BAD).move_to([4.6, 1.6, 0])), FadeIn(Text("end like this", font_size=26, color=GREY_A).move_to([4.6, 1.05, 0])), run_time=0.2)
        for a, b in zip(way, way[1:] + [way[-1]]):
            self.play(*self.paint(a["groups"]), run_time=0.12)
            self.play(*[m.animate.move_to(self.at_map(p)) for m, p in zip(self.c, b["centres"])], run_time=0.15)
        self.at("cut")
        self.play(FadeIn(Text("one species cut in two", font_size=24, color=GREY_A).move_to([4.6, 0.1, 0])), run_time=0.2)
        self.at("thrown")
        self.play(FadeIn(Text("two species in one group", font_size=24, color=GREY_A).move_to([4.6, -0.4, 0])), run_time=0.2)
        self.at("notice")
        self.play(FadeIn(Text(f"right: {R['a bad start']['right']} of {R['penguins']}", font_size=32, color=BAD).move_to([4.6, -1.3, 0])), run_time=0.2)
        self.end_section()

    def repeat(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        self.at("many")
        self.play(FadeIn(self.title("sum of the squared distances to the centres (small is good)", 2.6)), run_time=0.3)
        self.at("closest")
        e = R["three groups"]["error"], R["a bad start"]["error"]
        self.play(FadeIn(self.score("the good end", e[0], 1.3, GOOD, top=550)), FadeIn(self.score("the bad end", e[1], 0.4, BAD, top=550)), run_time=0.3)
        self.play(FadeIn(Text("start 50 times, keep the smallest", font_size=32, color=GUESS).move_to([0, -1.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def how_many(self):
        self.section(6)
        self.clear_stage(run_time=0.3)
        K = R["k"]
        top = K["1"]["error"]
        g = VGroup()
        for i in range(1, 9):
            h = 3.2 * K[str(i)]["error"] / top
            x = -5.2 + 0.72 * i
            g.add(VGroup(Rectangle(width=0.52, height=h, stroke_width=0, fill_color=TRUTH, fill_opacity=0.9).move_to([x, -1.6 + h / 2, 0]), Text(str(i), font_size=22).move_to([x, -1.9, 0])))
        self.at("number")
        self.play(FadeIn(Text("number of groups", font_size=22, color=GREY_B).move_to([-1.95, -2.4, 0])), FadeIn(Text("distances to the centres", font_size=26, color=GREY_A).move_to([-1.95, 2.4, 0])), *[FadeIn(b) for b in g], run_time=0.4)
        self.at("smaller")
        self.play(FadeIn(Text("always smaller", font_size=26, color=TRUTH).move_to([-0.8, 0.9, 0])), run_time=0.3)
        self.at("score")
        self.play(FadeIn(Text("silhouette score", font_size=26, color=GREY_A).move_to([4.0, 2.4, 0])), run_time=0.2)
        for i in range(2, 6):
            s = K[str(i)]["silhouette"]
            self.play(FadeIn(Text(f"{i} groups:   {s:.2f}", font_size=28, color=GUESS if i == 2 else WHITE).move_to([4.0, 2.2 - 0.6 * (i - 1), 0])), run_time=0.12)
        self.at("species")
        self.play(FadeIn(Text("2 groups = 1 species + 2 species", font_size=22, color=GUESS).move_to([4.0, -1.0, 0])), run_time=0.3)
        self.end_section()

    def five(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.at("five", "5")
        self.play(FadeIn(self.title("k = 5: the groups, and who is inside", 3.1)), run_time=0.3)
        G = [g for g in R["k"]["5"]["groups"]]
        count = lambda g, s, x: g.get(f"{s} {x}", 0)
        gentoo = [g for g in G if count(g, "Gentoo", "male") + count(g, "Gentoo", "female") > 30]
        assert len(gentoo) == 2
        self.at("heaviest")
        head = VGroup(*[Text(t, font_size=24, color=c).move_to([x, 2.1, 0]) for t, c, x in (("males", TRUTH, 0.2), ("females", GUESS, 2.8))])
        self.play(FadeIn(head), run_time=0.2)
        names = ("Gentoo, group 1", "Gentoo, group 2")
        for w, g, y, n in zip(("males", "females"), sorted(gentoo, key=lambda g: -count(g, "Gentoo", "male")), (1.2, 0.2), names):
            self.at(w)
            self.play(FadeIn(Text(n, font_size=28).move_to([-3.4, y, 0])), *[FadeIn(Text(str(count(g, "Gentoo", s)), font_size=38, color=c).move_to([x, y, 0])) for s, c, x in (("male", TRUTH, 0.2), ("female", GUESS, 2.8))], run_time=0.3)
        self.at("wrong")
        self.play(FadeIn(Text("(4 more Gentoo penguins have no entry for the sex)", font_size=20, color=GREY_B).move_to([0, -0.7, 0])), run_time=0.2)
        self.at("another")
        self.play(FadeIn(Text("not wrong: an answer to another question", font_size=32, color=GOOD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def noise(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        self.at("random")
        N = R["noise map"]
        dots = VGroup(*[Dot(self.at_map(p, -1.9, 0.95), radius=0.055, color=GREY_B) for p in N["points"]])
        self.play(FadeIn(dots), FadeIn(self.title("342 random points")), run_time=0.4)
        self.at("three", "3")
        self.play(*[d.animate.set_color(COLORS[g]) for d, g in zip(dots, N["groups"])], run_time=0.5)
        self.at("too", "always")
        self.play(FadeIn(Text("3 “groups”:", font_size=30, color=BAD).move_to([4.8, 1.2, 0])), *[FadeIn(Text(str(v), font_size=30, color=COLORS[j]).move_to([3.8 + 1.0 * j, 0.5, 0])) for j, v in enumerate(N["sizes"])], run_time=0.3)
        self.at("ask")
        self.play(FadeIn(Text("you ask for three,\nyou get three", font_size=28, color=GUESS, line_spacing=0.9).move_to([4.8, -0.8, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def code(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("move", 2), ("until", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("method")
        self.play(FadeIn(Text("Back to the bikes: shuffle one column, and look.", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

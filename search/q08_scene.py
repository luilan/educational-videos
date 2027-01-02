"""Find It: Search and Recommendations, episode 8 — Who Links to You?

Render from the repo root:  ./render.sh search q08
Our numbers: code/q08_links/results.json.
"""
import json
import random
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q08_script import NEXT, TAGLINE, TITLE
from search_common import A_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 8"
R = json.loads((Path(__file__).parent / "code/q08_links/results.json").read_text())
S, F, RUN = R["small"], R["farm"], R["runs"]
POS = {"A": (-4.2, 1.6), "B": (0, 0.6), "C": (4.2, 1.6), "D": (-2.4, -1.9), "E": (2.4, -1.9)}
CODE = """score = {page: 1 / n for page in pages}
for _ in range(100):
    new = {page: 0.15 / n for page in pages}
    for page in pages:
        for target in links[page]:
            new[target] += 0.85 * score[page] / len(links[page])
    score = new"""
mid = lambda k, f: F[k][str(f)]["middle"]


class LinksVideo(SearchScene):
    VIDEO = "q08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.walker, self.small, self.toy, self.surprise, self.reason, self.farm, self.trust, self.price, self.lesson, self.code, self.outro):
            f()

    def row(self, name, v, show, y, c, top, w=6.0, x0=-1.8):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show, font_size=30).next_to(r, RIGHT, buff=0.2))

    def page(self, x, y, c=A_C, size=0.55, name=None):
        g = VGroup(Circle(size, color=c, fill_color=c, fill_opacity=0.35, stroke_width=3).move_to([x, y, 0]))
        if name:
            g.add(Text(name, font_size=32).move_to([x, y, 0]))
        return g

    def link(self, a, b, c=GREY_B, shift=0.0):
        """An arrow from circle to circle, moved a bit to the side if there's also one back."""
        p, q = a[0].get_center(), b[0].get_center()
        u = (q - p) / np.linalg.norm(q - p)
        n = shift * np.array([-u[1], u[0], 0])
        return Arrow(p + u * (a[0].width / 2 + 0.06) + n, q - u * (b[0].width / 2 + 0.06) + n, buff=0, color=c, stroke_width=4, tip_length=0.22)

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("pages")
        a, b = self.page(-3, 1.2, size=0.8), self.page(3, 1.2, size=0.8)
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.at("which")
        self.play(FadeIn(Text("?", font_size=60, color=THIRD).move_to([0, 1.2, 0])), run_time=0.2)
        self.at("links")
        o = [self.page(x, -1.6, GREY_B, 0.35) for x in (-4.6, -3, -1.4, 3)]
        self.play(*[FadeIn(m) for m in o], *[GrowArrow(self.link(m, a if m.get_x() < 0 else b)) for m in o], run_time=0.4)
        self.at("vote")
        self.play(FadeIn(Text("a link = a vote?", font_size=34, color=THIRD).move_to([0, -2.8, 0])), run_time=0.2)
        self.end_section()

    def walker(self):
        self.section(2)
        self.clear_stage()
        P = {n: self.page(*POS[n], name=n) for n in POS}
        back = {("A", "B"), ("B", "A"), ("B", "C"), ("C", "B"), ("D", "E"), ("E", "D")}
        self.P, self.A = P, VGroup(*[self.link(P[a], P[b], shift=0.13 if (a, b) in back else 0) for a, t in S["links"].items() for b in t])
        self.at("famous")
        self.play(*[FadeIn(p) for p in P.values()], FadeIn(self.A), FadeIn(self.title("PageRank", 3.2, 32)), run_time=0.4)
        self.at("walks")
        d = Dot(radius=0.17, color=THIRD).move_to(P["E"][0].get_center() + 0.36 * UP)
        self.play(FadeIn(d), run_time=0.2)
        go = lambda n, t: self.play(d.animate.move_to(P[n][0].get_center() + 0.36 * UP), run_time=t)
        self.at("clicks")
        for n in "DBC":
            go(n, 0.45)
        self.at("jump")
        self.play(FadeIn(Text("15%: jump to any page", font_size=26, color=THIRD).move_to([0, -3.1, 0])), d.animate(path_arc=1.2).move_to(P["A"][0].get_center() + 0.36 * UP), run_time=0.6)
        go("B", 0.4)
        self.d = d
        self.end_section()

    def small(self):
        self.section(3)
        r = dict(zip("ABCDE", S["score"]))
        t = {n: Text(f"{100 * r[n]:.0f}%", font_size=30, color=THIRD).next_to(self.P[n][0], LEFT if n in "AD" else RIGHT if n in "CE" else DOWN, buff=0.2) for n in POS}
        self.at("42")
        self.play(FadeOut(self.d), FadeIn(t["B"]), self.P["B"][0].animate.set_color(GOOD), run_time=0.3)
        self.at("21")
        self.play(FadeIn(t["A"]), run_time=0.3)
        self.at("9", "nine")
        self.play(FadeIn(t["D"]), run_time=0.3)
        self.at("because")
        self.play(self.A[1 if S["links"]["B"][0] == "A" else 2].animate.set_color(GOOD), FadeIn(t["C"]), FadeIn(t["E"]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def toy(self):
        self.section(4)
        self.clear_stage()
        self.at("1")
        rng = random.Random(4)
        q = [rng.random() for _ in range(1000)]
        best = set(sorted(range(1000), key=lambda i: -q[i])[:50])
        D = VGroup(*[Dot(radius=0.06, color=interpolate_color(ManimColor(GREY_D), ManimColor(A_C), q[i])) for i in range(1000)]).arrange_in_grid(rows=20, cols=50, buff=0.1).move_to([0, 0.5, 0])
        self.play(FadeIn(D), FadeIn(self.title("1,000 made-up pages, each with a secret quality", 3.2)), run_time=0.4)
        self.at("carefully")
        self.play(FadeIn(Text("good pages link to good pages more often (our assumption)", font_size=26, color=GREY_A).move_to([0, -2.2, 0])), run_time=0.2)
        self.at("50")
        self.play(*[D[i].animate.set_color(GOOD).scale(1.5) for i in best], FadeIn(Text("find the 50 best", font_size=34, color=GOOD).move_to([0, -3.0, 0])), run_time=0.4)
        self.end_section()

    def surprise(self):
        self.section(5)
        self.clear_stage()
        a, b = RUN["count"]["mean"], RUN["pagerank"]["mean"]
        self.play(FadeIn(self.title("how many of the 50 best are in our top 50?", 2.7, 30)), run_time=0.2)
        self.at("30")
        self.play(FadeIn(self.row("count links", a, f"{a:.0f} of 50", 1.1, GOOD, 50)), run_time=0.3)
        self.at("23")
        self.play(FadeIn(self.row("PageRank", b, f"{b:.0f} of 50", 0.0, A_C, 50)), run_time=0.3)
        self.at("20")
        assert R["pagerank - count"]["worse"] == 20
        self.play(FadeIn(Text("counting wins in 20 of 20 webs", font_size=34, color=THIRD).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    def reason(self):
        self.section(6)
        self.clear_stage()
        self.at("splits")
        for x, k, cue in ((-3.4, 1, "1"), (3.4, 18, "18")):
            self.at(cue, "one")
            p = self.page(x, 2.5, A_C, 0.5)
            T = [self.page(x + (0 if k == 1 else -2.55 + 0.3 * i), 0.3, GREY_B, 0.13 if k > 1 else 0.3) for i in range(k)]
            v = R["one link gives"][str(k)]
            self.play(FadeIn(p), *[FadeIn(t) for t in T], *[FadeIn(Line(p[0].get_bottom(), t[0].get_top(), color=THIRD, stroke_width=9 if k == 1 else 1.2)) for t in T], FadeIn(Text(f"{k} link" + ("s" if k > 1 else "") + f":  {v:.2f} each", font_size=30, color=THIRD).move_to([x, -0.5, 0])), run_time=0.4)
        self.at("10")
        o = R["other webs"]["every page has 10 links"]
        self.play(FadeIn(Text("if every page has 10 links:", font_size=28, color=GREY_A).move_to([0, -1.7, 0])), FadeIn(Text(f"count {o['count']:.0f} of 50,  PageRank {o['pagerank']:.0f} of 50", font_size=32).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-9
    def farm(self):
        self.section(7)
        self.clear_stage()
        self.at("bad")
        b = self.page(-3.0, 1.2, BAD, 0.6)
        pl = Text(f"place {mid('pagerank', 0):.0f}", font_size=32, color=GREY_A).move_to([-3.0, 2.3, 0])
        self.play(FadeIn(b), run_time=0.3)
        self.at("570", "place")
        self.play(FadeIn(pl), run_time=0.2)
        self.at("new")
        G = VGroup(*[Dot(radius=0.08, color=ORANGE) for _ in range(100)]).arrange_in_grid(rows=10, buff=0.16).move_to([3.0, 0.6, 0])
        self.play(FadeIn(G), FadeIn(Text("100 new pages", font_size=26, color=ORANGE).next_to(G, DOWN, buff=0.25)), run_time=0.3)
        self.at("link")
        self.play(*[FadeIn(Line(G[i].get_center(), b[0].get_right(), color=ORANGE, stroke_width=1, stroke_opacity=0.6)) for i in range(0, 100, 10)], run_time=0.3)
        self.at("number")
        assert all(x == 1 for x in F["pagerank"]["100"]["all"] + F["count"]["100"]["all"])
        self.play(FadeOut(pl), FadeIn(Text("place 1", font_size=44, color=BAD).move_to([-3.0, 2.4, 0])), run_time=0.3)
        self.at("farm")
        self.play(FadeIn(Text("link farm", font_size=36, color=THIRD).move_to([0, -2.7, 0])), run_time=0.2)
        self.end_section()

    def trust(self):
        self.section(8)
        self.clear_stage()
        self.at("checks")
        K = VGroup(*[self.page(-5.2 + 0.75 * (i % 5), 2.2 - 0.85 * (i // 5), GOOD, 0.26) for i in range(20)])
        self.play(FadeIn(K), FadeIn(Text("20 checked pages", font_size=26, color=GOOD).move_to([-3.7, -1.1, 0])), run_time=0.3)
        self.at("jump")
        d = Dot(radius=0.17, color=THIRD).move_to([-0.6, 2.9, 0])
        self.play(FadeIn(d), run_time=0.15)
        for i in (4, 12, 8):
            self.play(d.animate(path_arc=0.8).move_to(K[i]), run_time=0.3)
        self.at("farm")
        b = self.page(1.6, 0.9, BAD, 0.5)
        G = VGroup(*[Dot(radius=0.07, color=ORANGE) for _ in range(100)]).arrange_in_grid(rows=10, buff=0.14).move_to([4.6, 0.9, 0])
        L = VGroup(*[Line(G[i].get_center(), b[0].get_right(), color=ORANGE, stroke_width=1, stroke_opacity=0.6) for i in range(0, 100, 10)])
        self.play(FadeIn(b), FadeIn(G), FadeIn(L), run_time=0.3)
        self.at("nothing")
        assert F["trusted"]["100"]["all"] == F["trusted"]["0"]["all"]
        self.play(G.animate.set_opacity(0.2), L.animate.set_opacity(0.15), FadeIn(Text(f"place {mid('trusted', 0):.0f}, with or without the farm", font_size=32, color=THIRD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    def price(self):
        self.section(9)
        self.clear_stage()
        a, b = RUN["pagerank"]["mean"], RUN["trusted"]["mean"]
        self.at("22")
        self.play(FadeIn(self.title("how many of the 50 best are in our top 50?", 3.1, 26)), FadeIn(self.row("PageRank", a, f"{a:.0f} of 50", 2.3, A_C, 50)), FadeIn(self.row("20 checked", b, f"{b:.0f} of 50", 1.5, GOOD, 50)), run_time=0.3)
        self.at("buys")
        t, c = self.page(-2.6, -0.9, GOOD, 0.5), self.page(2.6, -0.9, BAD, 0.5)
        k = Arrow(t[0].get_right(), c[0].get_left(), buff=0.1, color=THIRD, stroke_width=6)
        self.play(FadeIn(t), FadeIn(c), FadeIn(Text("top page", font_size=24, color=GREY_A).next_to(t, LEFT, buff=0.2)), FadeIn(Text("bad page", font_size=24, color=GREY_A).next_to(c, RIGHT, buff=0.2)), GrowArrow(k), FadeIn(Text("1 bought link", font_size=24, color=THIRD).next_to(k, UP, buff=0.1)), run_time=0.4)
        self.at("climbs")
        x, y = mid("trusted", 0), mid("trusted", "one bought link")
        self.play(FadeIn(Text(f"place {x:.0f} → place {y:.0f}", font_size=36, color=BAD).move_to([0, -2.5, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-12
    def lesson(self):
        self.section(10)
        self.clear_stage()
        for cue, t, y, c in (("vote", "A link is a vote.", 1.8, WHITE), ("votes", "Votes can be made up, or bought.", 0.8, BAD), ("famous", "A famous idea isn't always better than counting.", -0.2, WHITE), ("test", "Test it on your own pages.", -1.5, THIRD)):
            self.at(cue)
            self.play(FadeIn(Text(t, font_size=34, color=c).move_to([0, y, 0])), run_time=0.25)
        self.end_section()

    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("gives")
        hl.match_y(code.line_numbers[5])
        self.play(Create(hl), run_time=0.2)
        self.at("little")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("repeat")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("same")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.9, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("car")
        a, b = self.note("car", A_C, size=36).move_to([-2.4, 0, 0]), self.note("automobile", GOOD, size=36).move_to([2.2, 0, 0])
        self.play(FadeIn(a), run_time=0.2)
        self.at("automobile")
        self.play(FadeIn(b), FadeIn(Text("?", font_size=48, color=THIRD).move_to([(a.get_right()[0] + b.get_left()[0]) / 2, 0, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

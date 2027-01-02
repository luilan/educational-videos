"""Find It: Search and Recommendations, episode 12 — People Like You

Render from the repo root:  ./render.sh search q12
Our numbers: code/q12_people/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q12_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 12"
R = json.loads((Path(__file__).parent / "code/q12_people/results.json").read_text())
OR = ORANGE
V = lambda k: R[k]["mean"]
CODE = """for person in shop:
    shared = len(mine & likes[person])
    alike[person] = shared / sqrt(len(mine) * len(likes[person]))

nearest = sorted(shop, key=alike.get, reverse=True)[:50]
for person in nearest:
    for film in likes[person] - tried:
        points[film] += alike[person]"""


class PeopleVideo(SearchScene):
    VIDEO = "q12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.idea, self.world, self.popular, self.similar, self.why, self.rare, self.new_person, self.new_film, self.many, self.code, self.outro):
            f()

    def row(self, name, v, y, c, show=None, top=10.0, w=6.4, x0=-1.6):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=28, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show or f"{v:.1f}", font_size=30).next_to(r, RIGHT, buff=0.2))

    def film(self, text, c, w=1.5):
        return VGroup(RoundedRectangle(width=w, height=1.1, corner_radius=0.1, color=c, fill_color=c, fill_opacity=0.25), Text(text, font_size=25))

    def person(self, c, s=1.0):
        return VGroup(Circle(0.22, color=c, fill_color=c, fill_opacity=0.8), ArcBetweenPoints([0.42, -0.85, 0], [-0.42, -0.85, 0], angle=PI, color=c, fill_color=c, fill_opacity=0.8)).scale(s)

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        me = self.person(THIRD, 1.5).move_to([-5.2, 0.6, 0])
        F = VGroup(*[self.film(f"film {x}", A_C) for x in "ABC"]).arrange(RIGHT, buff=0.35).move_to([-1.0, 0.6, 0])
        self.play(FadeIn(me), run_time=0.2)
        self.at("three")
        self.play(FadeIn(F), run_time=0.3)
        self.at("fourth")
        d = self.film("film D", GOOD).move_to([4.2, 0.6, 0])
        self.play(FadeIn(d, shift=0.3 * LEFT), run_time=0.3)
        self.at("love")
        self.play(FadeIn(Text("you love it", font_size=28, color=GOOD).next_to(d, UP, buff=0.3)), run_time=0.2)
        self.at("how")
        self.play(FadeIn(Text("How does it know?", font_size=40, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def idea(self):
        self.section(2)
        self.clear_stage()
        def line(name, c, y, fs):
            return VGroup(self.person(c).move_to([-5.0, y, 0]), Text(name, font_size=26, color=c).move_to([-3.6, y, 0]), *[self.film(f"film {x}", A_C).move_to([-1.6 + 1.9 * i, y, 0]) for i, x in enumerate(fs)])
        you = line("you", THIRD, -1.0, "ABC")
        self.play(FadeIn(you), run_time=0.2)
        self.at("person")
        self.play(FadeIn(line("similar", OR, 1.4, "ABC")), run_time=0.3)
        self.at("more")
        d = self.film("film D", GOOD).move_to([4.1, 1.4, 0])
        self.play(FadeIn(d), run_time=0.3)
        self.at("maybe")
        e = self.film("film D ?", GOOD, 1.7).move_to([4.1, -1.0, 0])
        self.play(GrowArrow(self.arrow(d.get_bottom(), e.get_top(), GOOD)), FadeIn(e), run_time=0.3)
        self.end_section()

    def world(self):
        self.section(3)
        self.clear_stage()
        C = [BLUE_C, GREEN_C, YELLOW, ORANGE, RED_C, PURPLE_B, TEAL_C, PINK]
        self.at("made")
        self.play(FadeIn(Text("a made-up world", font_size=32, color=THIRD).move_to([0, 3.1, 0])), run_time=0.2)
        self.at("500")
        rng = np.random.default_rng(3)
        k = rng.integers(0, 8, 500)
        D = VGroup(*[Square(0.13, stroke_width=0, fill_color=C[j], fill_opacity=0.9) for j in k]).arrange_in_grid(rows=20, buff=0.07).move_to([-3.6, 0.5, 0])
        self.play(FadeIn(D), FadeIn(Text("500 films, 8 kinds", font_size=28).move_to([-3.6, -2.0, 0])), run_time=0.3)
        self.at("people")
        P = VGroup(*[self.person(GREY_B, 0.55) for _ in range(40)]).arrange_in_grid(rows=5, buff=0.2).move_to([3.5, 0.5, 0])
        self.play(FadeIn(P), FadeIn(Text("3,000 people", font_size=28).move_to([3.5, -2.0, 0])), run_time=0.3)
        self.at("favorite")
        f = rng.choice(8, 40, p=[.30, .20, .15, .11, .09, .07, .05, .03])
        self.play(*[p.animate.set_color(C[j]) for p, j in zip(P, f)], run_time=0.5)
        self.at("shop")
        self.play(FadeIn(Text("the shop sees only who liked what", font_size=30, color=THIRD).move_to([0, -2.9, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def popular(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(self.title("of ten films shown, how many do people like?", 3.0)), run_time=0.2)
        self.at("2")
        self.play(FadeIn(self.row("most popular", V("popular, 20 tried"), 1.9, A_C)), run_time=0.3)
        self.at("1")
        self.play(FadeIn(self.row("random", V("chance, 20 tried"), 1.0, GREY_B)), run_time=0.3)
        self.end_section()

    def similar(self):
        self.section(5)
        self.at("50")
        P = VGroup(*[self.person(OR, 0.5) for _ in range(50)]).arrange_in_grid(rows=2, buff=0.12).scale_to_fit_width(8.5).move_to([0, -1.9, 0])
        self.play(FadeIn(P), FadeIn(Text("the 50 people with the most similar likes", font_size=26, color=OR).move_to([0, -0.95, 0])), run_time=0.3)
        self.at("5")
        self.play(FadeIn(self.row("people like you", V("similar, 20 tried"), 0.1, GOOD)), run_time=0.3)
        self.end_section()

    def why(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(self.title("same favorite kind as you", 2.9)), run_time=0.2)
        s, c = V("same favourite among the 50"), V("same favourite by chance")
        self.at("half")
        self.play(FadeIn(self.row("among the 50", s, 1.7, GOOD, f"{100 * s:.0f}%", top=1)), run_time=0.3)
        self.at("18")
        self.play(FadeIn(self.row("by chance", c, 0.7, GREY_B, f"{100 * c:.0f}%", top=1)), run_time=0.3)
        self.at("likes")
        self.play(FadeIn(Text("The likes alone give it away.", font_size=34, color=THIRD).move_to([0, -1.2, 0])), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 7-10
    def rare(self):
        self.section(7)
        self.clear_stage()
        self.at("rarest")
        self.play(FadeIn(self.title("people with the rarest taste (3 in 100): liked, of ten", 2.9)), run_time=0.2)
        g = lambda k: V(f"{k}, 20 tried, rarest kind")
        self.at("2")
        self.play(FadeIn(self.row("most popular", g("popular"), 1.7, BAD)), run_time=0.3)
        self.at("1")
        self.play(FadeIn(self.row("random", g("chance"), 0.7, GREY_B)), run_time=0.3)
        self.at("4")
        self.play(FadeIn(self.row("people like you", g("similar"), -0.3, GOOD)), run_time=0.3)
        self.end_section()

    def new_person(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(self.title("films tried so far, and liked of the next ten", 2.9)), run_time=0.2)
        for cue, m, y, c in (("popular", 0, 1.8, BAD), ("3", 1, 0.9, A_C), ("4", 5, 0.0, A_C)):
            self.at(cue)
            self.play(FadeIn(self.row(f"{m} film{'s' * (m != 1)}", V(f"similar, {m} tried"), y, c)), run_time=0.3)
        self.play(FadeIn(self.row("20 films", V("similar, 20 tried"), -0.9, GOOD)), run_time=0.3)
        self.end_section()

    def new_film(self):
        self.section(9)
        self.clear_stage()
        self.at("20")
        F = VGroup(*[RoundedRectangle(width=0.9, height=0.8, corner_radius=0.08, color=A_C, fill_color=A_C, fill_opacity=0.25) for _ in range(20)]).arrange_in_grid(rows=2, buff=0.2).move_to([0, 1.4, 0])
        H = VGroup(*[Text("♥", font_size=28, color=BAD).move_to(f) for f in F])
        self.play(FadeIn(F), FadeIn(H), FadeIn(Text("20 very good films", font_size=28, color=GREY_A).move_to([0, 2.9, 0])), run_time=0.3)
        self.at("removed")
        self.play(FadeOut(H, shift=0.3 * DOWN), run_time=0.5)
        self.at("never")
        self.play(FadeIn(Text("shown: 0 times", font_size=40, color=BAD).move_to([0, -0.7, 0])), run_time=0.3)
        self.at("nobody")
        self.play(FadeIn(Text("no likes → no votes → not shown", font_size=32, color=THIRD).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def many(self):
        self.section(10)
        self.clear_stage()
        n = lambda k: V(f"new good films shown per 1,000 people, {k}") / 10
        self.play(FadeIn(self.title("how often these 20 films are shown, per 100 people", 2.9)), FadeIn(self.row("before", n("old"), 1.7, GREY_B, f"{n('old'):.0f}", top=170)), run_time=0.2)
        self.at("30")
        self.play(FadeIn(self.row("30 people tried each", n("30 tries"), 0.7, BAD, f"{n('30 tries'):.2f}", top=170)), run_time=0.3)
        self.at("300")
        self.play(FadeIn(self.row("300 people tried each", n("300 tries"), -0.3, GOOD, f"{n('300 tries'):.0f}", top=170)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=23)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("count")
        hl.match_y(code.line_numbers[1])
        self.play(Create(hl), run_time=0.2)
        for cue, i in (("divide", 2), ("50", 4), ("add", 7)):
            self.at(cue)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("loop")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.2, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("shows")
        a, b = Text("shown", font_size=34, color=A_C).move_to([-2.2, 0, 0]), Text("liked", font_size=34, color=GOOD).move_to([2.2, 0, 0])
        self.play(FadeIn(a), FadeIn(b), Create(CurvedArrow(a.get_top() + 0.15 * UP, b.get_top() + 0.15 * UP, angle=-PI / 3, color=GREY_B)), run_time=0.4)
        self.at("liked")
        self.at("liked")
        self.play(Create(CurvedArrow(b.get_bottom() + 0.15 * DOWN, a.get_bottom() + 0.15 * DOWN, angle=-PI / 3, color=GREY_B)), run_time=0.4)
        self.end_section()
        finish(self, hold=1.5)

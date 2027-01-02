"""Find It: Search and Recommendations, episode 9 — Same Meaning, Other Words

Render from the repo root:  ./render.sh search q09
Our numbers: code/q09_meaning/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q09_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 9"
R = json.loads((Path(__file__).parent / "code/q09_meaning/results.json").read_text())
N, F = R["novels"], R["flight"]
OR = ORANGE
CODE = """def vector(text):
    v = zeros(100)
    for word in text:
        v += weight[word] * word_vector[word]
    return v / length(v)

score = vector(question) @ vector(text)"""


class MeaningVideo(SearchScene):
    VIDEO = "q09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.neighbours, self.vectors, self.twins, self.twins_result, self.trap, self.texts, self.result, self.different, self.example, self.code, self.outro):
            f()

    def row(self, name, v, show, y, c, top, w=5.8, x0=-1.8):
        r = Rectangle(width=max(w * v / top, 0.02), height=0.6, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([x0, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([x0 - 0.3, y, 0], aligned_edge=RIGHT), Text(show, font_size=30).next_to(r, RIGHT, buff=0.2))

    # ------------------------------------------------------------------ 1-3
    def hook(self):
        self.section(1)
        self.at("carriage")
        self.play(FadeIn(self.note("carriage", A_C, size=40).move_to([-3, 1.2, 0])), run_time=0.3)
        self.at("coach")
        self.play(FadeIn(self.note("coach", B_C, size=40).move_to([3, 1.2, 0])), run_time=0.3)
        self.at("how")
        self.play(FadeIn(Text("?", font_size=80, color=THIRD).move_to([0, 1.2, 0])), FadeIn(Text("other word, nearly the same meaning", font_size=32, color=GREY_A).move_to([0, -1.2, 0])), run_time=0.3)
        self.end_section()

    def neighbours(self):
        self.section(2)
        self.clear_stage()
        near = {x[0] for x in N["near carriage and coach"]}
        a, b = self.note("carriage", A_C, size=36).move_to([-4.6, 1.0, 0]), self.note("coach", B_C, size=36).move_to([4.6, 1.0, 0])
        self.at("carriage", "near")
        self.play(FadeIn(a), run_time=0.3)
        W = []
        for i, (cue, w) in enumerate((("horses", "horses"), ("rode", "road"), ("waiting", "waiting"), ("stopped", "stopped"))):
            assert w in near
            self.at(cue, "road")
            t = Text(w, font_size=34, color=THIRD).move_to([0, 2.6 - 1.05 * i, 0])
            W.append(t)
            self.play(FadeIn(t), FadeIn(Line(a.get_right(), t.get_left(), buff=0.15, color=A_C, stroke_width=2)), run_time=0.25)
        self.at("coach")
        self.play(FadeIn(b), *[FadeIn(Line(b.get_left(), t.get_right(), buff=0.15, color=B_C, stroke_width=2)) for t in W], run_time=0.4)
        self.at("idea")
        self.play(FadeIn(Text("same neighbours → similar meaning (often)", font_size=34).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    def vectors(self):
        self.section(3)
        self.clear_stage()
        self.at("100")
        self.play(FadeIn(self.title("each word: a vector of 100 numbers", 3.2, 28)), FadeIn(Text("carriage = [" + ", ".join(f"{v:.2f}".replace("-", "−") for v in N["first numbers of carriage"]) + ", …]", font_size=28, font="DejaVu Sans Mono", color=GREY_B).move_to([0, 2.5, 0])), run_time=0.3)
        self.at("similar")
        self.play(FadeIn(Text("the nearest words", font_size=26, color=GREY_A).move_to([1.0, 1.6, 0])), run_time=0.2)
        for i, (w, c) in enumerate((("carriage", A_C), ("ship", GOOD), ("bread", OR))):
            self.at(w)
            y = 0.7 - 1.25 * i
            a = self.note(w, c, size=34).move_to([-4.8, y, 0])
            b = Text(",  ".join(f"{x} {s:.2f}" for x, s in N["nearest"][w][:3]), font_size=29).move_to([-2.2, y, 0], aligned_edge=LEFT)
            self.play(FadeIn(a), GrowArrow(self.arrow(a.get_right(), b.get_left())), FadeIn(b), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 4-6
    def twins(self):
        self.section(4)
        self.clear_stage()
        self.at("half")
        P = VGroup(*[Rectangle(width=0.62, height=0.82, color=GREY_B, stroke_width=2) for _ in range(20)]).arrange_in_grid(rows=2, buff=0.25).move_to([0, 2.0, 0])
        T = VGroup(*[Text("love", font_size=17, color=A_C).move_to(p) for p in P])
        self.play(FadeIn(P), FadeIn(T), run_time=0.3)
        self.at("new")
        I = (1, 3, 4, 7, 9, 10, 12, 15, 16, 18)
        self.play(*[Transform(T[i], Text("blorp", font_size=17, color=OR).move_to(P[i])) for i in I], *[P[i].animate.set_color(OR) for i in I], run_time=0.5)
        self.at("both")
        a, b = self.note("love", A_C, size=40).move_to([-2.6, -0.6, 0]), self.note("blorp", OR, size=40).move_to([2.6, -0.6, 0])
        self.play(FadeIn(a), FadeIn(b), FadeIn(Text("=", font_size=48, color=GOOD).move_to([0, -0.6, 0])), run_time=0.3)
        self.at("find")
        self.play(FadeIn(Text("Is blorp the nearest word to love?", font_size=32, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def twins_result(self):
        self.section(5)
        self.clear_stage()
        self.at("200")
        self.play(FadeIn(self.title("twins that find each other, 50 words in each row", 2.9)), run_time=0.3)
        name = {"1000": "over 1,000 times", "200": "200–999", "50": "50–199", "20": "20–49 times"}
        rows = {k: self.row(name[k], N["twins"][k]["nearest"], f"{N['twins'][k]['nearest']} of 50", 1.7 - 0.95 * i, c, 50, x0=-1.4, w=5.2) for i, (k, c) in enumerate((("1000", GOOD), ("200", A_C), ("50", A_C), ("20", BAD)))}
        self.at("49")
        self.play(FadeIn(rows["1000"]), run_time=0.3)
        self.at("fewer")
        self.play(FadeIn(rows["200"]), FadeIn(rows["50"]), run_time=0.3)
        self.at("four", "4")
        self.play(FadeIn(rows["20"]), run_time=0.3)
        self.at("rare")
        self.play(FadeIn(Text("rare words have too few neighbours", font_size=32, color=THIRD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    def trap(self):
        self.section(6)
        self.clear_stage()
        for i, (cue, w, src) in enumerate((("brother", "brother", N), ("supersonic", "supersonic", F), ("laminar", "laminar", F))):
            self.at(cue)
            y = 2.2 - 1.4 * i
            n = [x for x, _ in src["nearest"][w]][:2 if w == "brother" else 1]
            a, b = self.note(w, A_C, size=34).move_to([-3.0, y, 0]), self.note(", ".join(n), BAD, size=34).move_to([3.0, y, 0])
            self.play(FadeIn(a), GrowArrow(self.arrow(a.get_right(), b.get_left())), FadeIn(b), run_time=0.35)
        self.at("neighbors", "neighbours")
        self.play(FadeIn(Text("same neighbours, but not the same meaning", font_size=32, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-10
    def texts(self):
        self.section(7)
        self.clear_stage()
        o = np.array([-3.8, -2.2, 0])
        self.at("vector")
        ws = [(20, 1.3, "the"), (35, 3.2, "missile"), (62, 3.0, "atmosphere")]
        end = lambda a, l: o + l * np.array([np.cos(a * DEGREES), np.sin(a * DEGREES), 0])
        A = VGroup(*[VGroup(Arrow(o, end(a, l), buff=0, color=GREY_B, stroke_width=3), Text(t, font_size=24, color=GREY_A).next_to(end(a, l), LEFT if t == "atmosphere" else RIGHT, buff=0.1)) for a, l, t in ws])
        self.play(FadeIn(A), run_time=0.3)
        self.at("average")
        t = VGroup(Arrow(o, end(46, 4.9), buff=0, color=A_C, stroke_width=7), Text("text", font_size=30, color=A_C).next_to(end(46, 4.9), UP, buff=0.1))
        self.play(FadeIn(t), run_time=0.3)
        self.at("question")
        q = VGroup(Arrow(o, end(53, 4.6), buff=0, color=THIRD, stroke_width=7), Text("question", font_size=30, color=THIRD).next_to(end(53, 4.6), UL, buff=0.1))
        self.play(FadeIn(q), run_time=0.3)
        self.at("nearest")
        self.play(FadeIn(Text("similar direction\n= near", font_size=32, line_spacing=0.9).move_to([3.8, 0.4, 0])), FadeIn(Text("(a sketch)", font_size=20, color=GREY_B).move_to([3.8, -0.7, 0])), run_time=0.3)
        self.end_section()

    def result(self):
        self.section(8)
        self.clear_stage()
        a, b = 10 * F["words"]["ten"], 10 * F["meaning"]["ten"]
        self.play(FadeIn(self.title("113 questions about flight: good texts in the first ten", 2.7)), run_time=0.2)
        self.at("3")
        self.play(FadeIn(self.row("words", a, f"{a:.1f}", 1.0, A_C, 4)), run_time=0.3)
        self.at("2")
        self.play(FadeIn(self.row("meaning", b, f"{b:.1f}", -0.1, OR, 4)), run_time=0.3)
        self.at("alone")
        self.play(FadeIn(Text("alone, it's worse", font_size=36, color=THIRD).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def different(self):
        self.section(9)
        self.clear_stage()
        f = F["found by"]
        a = Circle(2.1, color=A_C, fill_color=A_C, fill_opacity=0.25).move_to([-1.3, 0.4, 0])
        b = Circle(2.1, color=OR, fill_color=OR, fill_opacity=0.25).move_to([1.3, 0.4, 0])
        self.play(FadeIn(a), FadeIn(b), FadeIn(self.title("good texts in the first ten, all questions together", 3.3, 26)), FadeIn(Text("words", font_size=30, color=A_C).move_to([-4.3, 0.4, 0])), FadeIn(Text("meaning", font_size=30, color=OR).move_to([4.5, 0.4, 0])), run_time=0.3)
        self.at("67")
        self.play(FadeIn(Text(str(f["only meaning"]), font_size=44).move_to([2.2, 0.4, 0])), run_time=0.3)
        self.at("125")
        self.play(FadeIn(Text(str(f["only words"]), font_size=44).move_to([-2.2, 0.4, 0])), run_time=0.3)
        self.at("each")
        self.play(FadeIn(Text(str(f["both"]), font_size=44, color=GREY_A).move_to([0, 0.4, 0])), FadeIn(Text("each one misses something", font_size=32, color=THIRD).move_to([0, -2.6, 0])), run_time=0.3)
        self.end_section()

    def example(self):
        self.section(10)
        self.clear_stage()
        h = next(x for x in F["hard"] if x[0] == 32)
        assert h[1] == 1401 and h[2] == 11
        self.at("question")
        self.play(FadeIn(VGroup(Text("question", font_size=22, color=GREY_B).move_to([-5.3, 2.9, 0], aligned_edge=LEFT), self.note(h[3], THIRD, size=28).move_to([-5.3, 2.2, 0], aligned_edge=LEFT))), run_time=0.3)
        self.at("text")
        self.play(FadeIn(VGroup(Text("text", font_size=22, color=GREY_B).move_to([-5.3, 1.3, 0], aligned_edge=LEFT), self.note("the dynamic motion of a missile descending\nthrough the atmosphere …", A_C, size=28).move_to([-5.3, 0.3, 0], aligned_edge=LEFT))), run_time=0.3)
        self.at("invisible")
        self.play(FadeIn(Text("words:  not found", font_size=34, color=BAD).move_to([-5.3, -1.3, 0], aligned_edge=LEFT)), run_time=0.3)
        self.at("11")
        self.play(FadeIn(Text("meaning:  place 11 of 1,400", font_size=34, color=GOOD).move_to([-5.3, -2.2, 0], aligned_edge=LEFT)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("add")
        hl.match_y(code.line_numbers[3])
        self.play(Create(hl), run_time=0.2)
        self.at("compare")
        self.play(highlight(hl, code, 6), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("almost")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 2.6, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("million")
        rng = np.random.default_rng(3)
        D = VGroup(*[Dot([x, y, 0], radius=0.04, color=GREY_B) for x, y in zip(rng.uniform(-5, 5, 400), rng.uniform(-2.3, 1.6, 400))])
        self.play(FadeIn(D), FadeIn(Dot([0.3, -0.3, 0], radius=0.12, color=THIRD)), run_time=0.3)
        self.at("few")
        self.play(Create(Circle(0.9, color=THIRD).move_to([0.3, -0.3, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

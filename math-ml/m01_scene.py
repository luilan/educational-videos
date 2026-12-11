"""Math for Machine Learning, Properly, episode 1 — Bases and Dimension.

Render from the repo root:  ./render.sh math-ml m01
Numbers: code/m01_bases_and_dimension/results.json (bases.py: GPT-2 small token embeddings, NumPy SVD).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m01_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 1"
R = json.loads((Path(__file__).parent / "code/m01_bases_and_dimension/results.json").read_text())
GPT_C, RAND_C = BLUE_C, GREY_B
CODE = """s = np.linalg.svd(X - X.mean(0), compute_uv=False)
share = np.cumsum(s**2) / (s**2).sum()
need_90 = np.searchsorted(share, 0.90) + 1"""


def proj(v):
    """oblique projection of a 3-D point onto the screen"""
    x, y, z = v
    return np.array([1.25 * x - 0.85 * y, -0.38 * x - 0.5 * y + 1.15 * z, 0.0])


class BasesVideo(VoicedScene):
    VIDEO = "m01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.by_hand()     # 2
        self.words()       # 3
        self.measure()     # 4
        self.gpt2()        # 5
        self.uneven()      # 6
        self.offset()      # 7
        self.why()         # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        tok = Text("“ cat”", font_size=34, color=YELLOW).move_to([-4.6, 1.0, 0])
        nums = Text("[ " + ", ".join(f"{v:.3f}".replace("-", "−") for v in R["cat"]["first4"]) + ", … ]", font=MONO, font_size=24).move_to([1.2, 1.0, 0])
        arr = Arrow(tok.get_right(), nums.get_left(), buff=0.2, color=GREY_B)
        lab = Text("768 numbers per token (GPT-2)", font_size=22, color=GREY_A).next_to(nums, DOWN, buff=0.25)
        self.at("768")
        self.play(FadeIn(tok), GrowArrow(arr), FadeIn(nums), FadeIn(lab), run_time=0.8)
        q = Text("a point in 768 directions: does it use them all?", font_size=28, color=YELLOW).move_to([0, -1.4, 0])
        self.at("really")
        self.play(FadeIn(q), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def by_hand(self):
        self.section(2)
        self.clear_stage()
        o = proj((0, 0, 0)) + np.array([-2.6, -0.8, 0])
        P = lambda v: proj(v) * 1.35 + o
        axes = VGroup(*[Line(P((0, 0, 0)), P(e), color=GREY_D, stroke_width=2) for e in ((2.4, 0, 0), (0, 2.4, 0), (0, 0, 2.4))])
        axl = VGroup(*[Text(t, font_size=18, color=GREY_B).next_to(P(e), d, buff=0.08) for t, e, d in
                       (("x", (2.4, 0, 0), RIGHT), ("y", (0, 2.4, 0), LEFT), ("z", (0, 0, 2.4), UP))])
        vecs = [((1, 0, 1), BLUE_C, "a = (1, 0, 1)"), ((0, 1, 1), GREEN_C, "b = (0, 1, 1)"), ((1, 1, 2), YELLOW, "c = (1, 1, 2)")]
        arrows = VGroup(*[Arrow(P((0, 0, 0)), P(v), buff=0, color=c, stroke_width=5, max_tip_length_to_length_ratio=0.12) for v, c, _ in vecs])
        labels = VGroup(*[Text(t, font=MONO, font_size=22, color=c) for _, c, t in vecs]).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        labels.move_to([3.6, 1.6, 0])
        self.at("three")
        self.play(Create(axes), FadeIn(axl), run_time=0.5)
        for i, cue in enumerate(("1", "and", "and")):
            self.play(GrowArrow(arrows[i]), FadeIn(labels[i]), run_time=0.45)
        eq = Text("c = a + b", font=MONO, font_size=28, color=YELLOW).next_to(labels, DOWN, buff=0.45).align_to(labels, LEFT)
        self.at("sum")
        self.play(FadeIn(eq), run_time=0.4)
        corners = [P((s * 1.6, t * 1.6, s * 1.6 + t * 1.6)) for s, t in ((-0.25, -0.25), (1.25, -0.25), (1.25, 1.25), (-0.25, 1.25))]
        plane = Polygon(*corners, stroke_width=1, stroke_color=TEAL_C, fill_color=TEAL_C, fill_opacity=0.18)
        pl = Text("they only reach a plane", font_size=24, color=TEAL_C).move_to([3.6, -1.4, 0])
        self.at("plane")
        self.play(FadeIn(plane), FadeIn(pl), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def words(self):
        self.section(3)
        self.clear_stage()
        rows = [("span", "everything reachable by adding and scaling them"),
                ("basis", "independent vectors that span it"),
                ("dimension", "how many vectors a basis needs"),
                ("rank", "the dimension of the span: here 2")]
        g = VGroup()
        for i, (w, d) in enumerate(rows):                        # two columns: word at x=-5.6, definition at x=-2.8
            y = 1.6 - 1.05 * i
            g.add(VGroup(Text(w, font_size=30, color=YELLOW).move_to([-5.6, y, 0], aligned_edge=LEFT),
                         Text(d, font_size=24).move_to([-2.8, y, 0], aligned_edge=LEFT)))
        for r, cue in zip(g, ("span", "basis", "dimension", "rank")):
            self.at(cue)
            self.play(FadeIn(r, shift=0.1 * RIGHT), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def measure(self):
        self.section(4)
        self.clear_stage()
        h = Text("singular values: how much each direction is used", font_size=26).to_edge(UP, buff=0.7)
        self.at("singular")
        self.play(FadeIn(h), run_time=0.4)
        base, scale = -1.8, 1.05
        bars = VGroup()
        for i, v in enumerate(R["hand"]["singular_values"]):
            x = -2.0 + 2.0 * i
            b = Rectangle(width=1.0, height=max(v * scale, 0.02), stroke_width=0, fill_color=TEAL_C, fill_opacity=0.9)
            b.move_to([x, base, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(f"{v:g}", font=MONO, font_size=26).next_to(b, UP, buff=0.12),
                            Text(f"direction {i + 1}", font_size=18, color=GREY_B).next_to([x, base, 0], DOWN, buff=0.2)))
        axis = Line([-3.2, base, 0], [3.2, base, 0], color=GREY_D)
        self.at("three")
        self.play(Create(axis), FadeIn(bars, lag_ratio=0.3), run_time=1.0)
        miss = Text("0 = the missing direction → rank 2", font_size=24, color=YELLOW).move_to([0, -3.1, 0])
        self.at("missing")
        self.play(FadeIn(miss), Indicate(bars[2][1], color=YELLOW, scale_factor=1.0), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def gpt2(self):
        self.section(5)
        self.clear_stage()
        g = R["gpt2"]
        m = Rectangle(width=2.6, height=4.2, color=GPT_C, fill_opacity=0.12).move_to([-3.0, 0, 0])
        rows = Text("50,257 tokens", font_size=22).next_to(m, LEFT, buff=0.2).rotate(PI / 2)
        cols = Text("768 numbers", font_size=22).next_to(m, UP, buff=0.15)
        self.at("50")
        self.play(FadeIn(m), FadeIn(rows), FadeIn(cols), run_time=0.6)
        r = Text(f"rank {g['rank']}", font=MONO, font_size=40, color=GPT_C).move_to([2.4, 0.5, 0])
        e = Text("every direction is used", font_size=26).next_to(r, DOWN, buff=0.35)
        self.at("rank")
        self.play(FadeIn(r), run_time=0.4)
        self.at("every")
        self.play(FadeIn(e), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def uneven(self):
        self.section(6)
        self.clear_stage()
        ax = Axes(x_range=[0, 768, 128], y_range=[0, 1.0, 0.25], x_length=8.2, y_length=4.2, tips=False,
                  axis_config={"color": GREY_D, "include_ticks": True}).move_to([-0.6, -0.2, 0])
        xt = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.12) for v in (0, 256, 512, 768)])
        yt = VGroup(*[Text(f"{int(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.12) for v in (0.5, 0.9, 1.0)])
        grid = VGroup(*[DashedLine(ax.c2p(0, v), ax.c2p(768, v), color=GREY_D, stroke_width=1, dash_length=0.06) for v in (0.9, 0.99)])
        xl = Text("number of directions (largest first)", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.55)
        yl = Text("share of the variation", font_size=18, color=GREY_B).rotate(PI / 2).next_to(ax, LEFT, buff=0.75)
        self.at("equally")
        self.play(Create(ax), FadeIn(xt), FadeIn(yt), FadeIn(grid), FadeIn(xl), FadeIn(yl), run_time=0.6)

        def curve(key, color):
            c = R[key]["cumulative"]
            pts = [ax.c2p(0, 0)] + [ax.c2p(i + 1, c[i]) for i in range(0, 768, 4)] + [ax.c2p(768, c[-1])]
            return VMobject(color=color, stroke_width=3).set_points_as_corners(pts)

        cg, cr = curve("gpt2", GPT_C), curve("random", RAND_C)
        lg = Text("GPT-2 embeddings", font_size=20, color=GPT_C).move_to(ax.c2p(250, 0.97))
        lr = Text("random vectors", font_size=20, color=RAND_C).move_to(ax.c2p(560, 0.55))
        self.play(Create(cg), FadeIn(lg), run_time=1.0)
        d = lambda key, p, col: VGroup(Dot(ax.c2p(R[key]["need"][str(p)], p / 100), radius=0.07, color=col),
                                       Text(str(R[key]["need"][str(p)]), font=MONO, font_size=18, color=col))
        g90, g99 = d("gpt2", 90, GPT_C), d("gpt2", 99, GPT_C)
        g90[1].next_to(g90[0], UL, buff=0.05); g99[1].next_to(g99[0], UL, buff=0.05)
        self.at("558")
        self.play(FadeIn(g90), run_time=0.3)
        self.at("712")
        self.play(FadeIn(g99), run_time=0.3)
        r90, r99 = d("random", 90, RAND_C), d("random", 99, RAND_C)
        r90[1].next_to(r90[0], DR, buff=0.05); r99[1].next_to(r99[0], DR, buff=0.05)
        self.at("random")
        self.play(Create(cr), FadeIn(lr), run_time=1.0)
        self.at("674")
        self.play(FadeIn(r90), FadeIn(r99), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def offset(self):
        self.section(7)
        self.clear_stage()
        o = np.array([-2.0, -1.4, 0])
        mean_dir = np.array([np.cos(0.9), np.sin(0.9), 0])
        rng = np.random.default_rng(3)
        arrows = VGroup()
        for _ in range(9):
            jitter = rng.normal(0, 0.55, 2)
            v = 1.6 * mean_dir + np.array([jitter[0], jitter[1], 0]) * 1.0
            arrows.add(Arrow(o, o + v * 1.4, buff=0, color=GREY_B, stroke_width=3, max_tip_length_to_length_ratio=0.1))
        mean = Arrow(o, o + 1.6 * mean_dir * 1.4 * 0.55, buff=0, color=YELLOW, stroke_width=6)
        tag = Text("illustration", font_size=16, color=GREY_D).next_to(arrows, DOWN, buff=0.2)
        self.at("one")
        self.play(FadeIn(arrows, lag_ratio=0.1), FadeIn(tag), run_time=0.9)
        t = VGroup(Text("length of the average embedding", font_size=22),
                   Text(f"= {R['gpt2']['mean_norm_over_avg_norm']:.2f} × a typical embedding's length", font=MONO, font_size=22, color=YELLOW)
                   ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).scale(0.9).move_to([2.6, 0.6, 0])
        self.at("average")
        self.play(GrowArrow(mean), FadeIn(t), run_time=0.6)
        n = Text("all tokens point partly the same way", font_size=24, color=GREY_A).move_to([2.6, -1.0, 0])
        self.at("partly")
        self.play(FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def why(self):
        self.section(8)
        self.clear_stage()
        t = Text("rank decides what a layer can tell apart", font_size=30).move_to([0, 1.6, 0])
        self.at("decides")
        self.play(FadeIn(t), run_time=0.4)
        chips = VGroup(*[VGroup(RoundedRectangle(width=3.6, height=0.9, corner_radius=0.15, color=c, fill_opacity=0.15),
                                Text(s, font_size=22, color=c)) for s, c in
                         (("attention heads", BLUE_C), ("low-rank fine-tuning", GREEN_C), ("principal components", GOLD))])
        for ch in chips:
            ch[1].move_to(ch[0])
        chips.arrange(RIGHT, buff=0.4).move_to([0, -0.6, 0])
        self.at("everywhere")
        self.play(FadeIn(chips, lag_ratio=0.3), run_time=1.0)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.5)
        hl.match_y(code.line_numbers[0])
        self.at("singular")
        self.play(Create(hl), run_time=0.3)
        self.at("square")
        self.play(highlight(hl, code, 1), run_time=0.3)
        self.at("count")
        self.play(highlight(hl, code, 2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

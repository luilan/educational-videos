"""Math for Machine Learning, Properly, episode 2 — Matrices as Maps.

Render from the repo root:  ./render.sh math-ml m02
Numbers: code/m02_matrices_as_maps/results.json (maps.py: 2x2 examples; GPT-2 small layer 0 attention heads).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m02_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 2"
R = json.loads((Path(__file__).parent / "code/m02_matrices_as_maps/results.json").read_text())
CODE = """QK = Wq_h @ Wk_h.T                     # 768 x 768
s = np.linalg.svd(QK, compute_uv=False)
rank = (s > s[0] * 1e-4).sum()         # 64
basis, _ = np.linalg.qr(Wk_h)          # key directions
seen = ((E @ basis)**2).sum() / (E**2).sum()"""


def small_plane(center, size=2.6):
    p = NumberPlane(x_range=[-2, 2], y_range=[-2, 2], x_length=size, y_length=size,
                    background_line_style={"stroke_opacity": 0.35, "stroke_width": 1}, axis_config={"stroke_opacity": 0.6})
    return p.move_to(center)


def unit_square(plane, color):
    return Polygon(*[plane.c2p(*v) for v in ((0, 0), (1, 0), (1, 1), (0, 1))], color=color, fill_opacity=0.35, stroke_width=3)


def mapped_square(plane, M, color):
    M = np.array(M, dtype=float)
    return Polygon(*[plane.c2p(*(M @ np.array(v, float))) for v in ((0, 0), (1, 0), (1, 1), (0, 1))],
                   color=color, fill_opacity=0.35, stroke_width=3)


class MapsVideo(VoicedScene):
    VIDEO = "m02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.three()       # 2
        self.squash()      # 3
        self.compose()     # 4
        self.attention()   # 5
        self.sees()        # 6
        self.heads()       # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        plane = NumberPlane(x_range=[-5, 5], y_range=[-3, 3], background_line_style={"stroke_opacity": 0.5})
        self.at("map")
        self.play(Create(plane), run_time=0.8)
        self.at("moves")
        self.play(ApplyMatrix([[1, 0.8], [0.2, 1.1]], plane), run_time=1.5)
        t = Text("a matrix moves every point in space", font_size=30, color=YELLOW).to_edge(DOWN, buff=0.5)
        t.add_background_rectangle(opacity=0.8)
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def three(self):
        self.section(2)
        self.clear_stage()
        names = ["shear", "rotate 90°", "stretch"]
        cols = [BLUE_C, GREEN_C, GOLD]
        cues = ["shear", "rotation", "stretch"]
        groups = []
        for i, (n, c) in enumerate(zip(names, cols)):
            p = small_plane([-4.4 + 4.4 * i, 0.4, 0])
            sq = unit_square(p, c)
            M = R["hand"][n]["matrix"]
            lab = Text(n, font_size=24, color=c).next_to(p, UP, buff=0.2)
            mat = Text(f"[{M[0][0]:g} {M[0][1]:g}]\n[{M[1][0]:g} {M[1][1]:g}]", font=MONO, font_size=20, line_spacing=0.8).next_to(p, DOWN, buff=0.2)
            groups.append((p, sq, M, lab, mat, c))
        for (p, sq, M, lab, mat, c), cue in zip(groups, cues):
            self.at(cue)
            self.play(FadeIn(p), FadeIn(sq), FadeIn(lab), FadeIn(mat), run_time=0.4)
            self.play(Transform(sq, mapped_square(p, M, c)), run_time=0.8)
        dets = VGroup(*[Text(f"det = {R['hand'][n]['det']:g}", font=MONO, font_size=22, color=YELLOW).next_to(g[4], DOWN, buff=0.2)
                        for n, g in zip(names, groups)])
        self.at("determinant")
        self.play(FadeIn(dets, lag_ratio=0.3), run_time=0.9)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def squash(self):
        self.section(3)
        self.clear_stage()
        M = np.array(R["hand"]["squash (rank 1)"]["matrix"])
        plane = NumberPlane(x_range=[-4, 4], y_range=[-3, 3], x_length=7, y_length=5.25,
                            background_line_style={"stroke_opacity": 0.4}).move_to([-2.2, 0, 0])
        mt = Text("[ 1    2 ]\n[ 0.5  1 ]", font=MONO, font_size=24, line_spacing=0.8).move_to([4.2, 2.0, 0])
        self.at("half")
        self.play(Create(plane), FadeIn(mt), run_time=0.6)
        p1, p2 = np.array([1.0, 1.0]), np.array([1.0, 1.0]) + np.array([-2.0, 1.0])     # differ along (−2, 1), the lost direction
        d1 = Dot(plane.c2p(*p1), color=BLUE_C, radius=0.1)
        d2 = Dot(plane.c2p(*p2), color=RED_C, radius=0.1)
        self.play(FadeIn(d1), FadeIn(d2), run_time=0.3)
        det = Text("det = 0 · rank 1", font=MONO, font_size=24, color=YELLOW).next_to(mt, DOWN, buff=0.4)
        self.at("zero")
        self.play(FadeIn(det), run_time=0.3)
        q1, q2 = M @ p1, M @ p2
        self.at("line")
        self.play(ApplyMatrix(M, plane, about_point=plane.c2p(0, 0)), d1.animate.move_to(plane.c2p(*q1)),
                  d2.animate.move_to(plane.c2p(*q2)), run_time=1.6)
        same = Text("two different points\n→ the same place", font_size=22, color=RED_B, line_spacing=0.9).next_to(det, DOWN, buff=0.4)
        self.at("differed")
        self.play(FadeIn(same), Indicate(d2, scale_factor=1.6), run_time=0.7)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def compose(self):
        self.section(4)
        self.clear_stage()
        c = R["compose"]
        row = VGroup(Text("x = (1, 2)", font=MONO, font_size=26),
                     Text("rotate →", font_size=22, color=GREEN_C), Text(f"({c['B_x'][0]:g}, {c['B_x'][1]:g})", font=MONO, font_size=26),
                     Text("shear →", font_size=22, color=BLUE_C), Text(f"({c['A_B_x'][0]:g}, {c['A_B_x'][1]:g})", font=MONO, font_size=26, color=YELLOW)
                     ).arrange(RIGHT, buff=0.35).move_to([0, 1.6, 0])
        self.at("rotate")
        self.play(FadeIn(row[:3]), run_time=0.5)
        self.at("shear")
        self.play(FadeIn(row[3:]), run_time=0.5)
        AB = c["AB"]
        one = Text(f"one matrix, the product AB = [{AB[0][0]:g} {AB[0][1]:g}; {AB[1][0]:g} {AB[1][1]:g}]  →  (−1, 1)",
                   font=MONO, font_size=22).move_to([0, 0.2, 0])
        self.at("product")
        self.play(FadeIn(one), run_time=0.5)
        BA = c["BA"]
        neq = Text(f"shear first: BA = [{BA[0][0]:g} {BA[0][1]:g}; {BA[1][0]:g} {BA[1][1]:g}]  ≠  AB", font=MONO, font_size=22,
                   color=RED_B).move_to([0, -1.2, 0])
        self.at("order")
        self.play(FadeIn(neq), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def attention(self):
        self.section(5)
        self.clear_stage()
        h = Text("an attention head's score: query x, key y", font_size=26).to_edge(UP, buff=0.6)
        self.at("attention")
        self.play(FadeIn(h), run_time=0.3)
        blocks = VGroup()
        for name, shape, col, w, hgt in [("x", "1×768", GREY_B, 2.6, 0.35), ("W_Q", "768×64", BLUE_C, 0.6, 2.6),
                                          ("W_Kᵀ", "64×768", GREEN_C, 2.6, 0.6), ("yᵀ", "768×1", GREY_B, 0.35, 2.6)]:
            r = Rectangle(width=w, height=hgt, color=col, fill_opacity=0.2)
            blocks.add(VGroup(r, Text(name, font_size=20, color=col).next_to(r, UP, buff=0.1),
                              Text(shape, font=MONO, font_size=15, color=GREY_A).next_to(r, DOWN, buff=0.1)))
        blocks.arrange(RIGHT, buff=0.35).move_to([0, 0.6, 0])
        self.at("query")
        self.play(FadeIn(blocks, lag_ratio=0.2), run_time=1.0)
        br = Brace(VGroup(blocks[1], blocks[2]), DOWN, buff=0.5)
        bt = Text("768 × 768, but rank ≤ 64", font_size=22, color=YELLOW).next_to(br, DOWN, buff=0.1)
        self.at("product")
        self.play(GrowFromCenter(br), FadeIn(bt), run_time=0.5)
        badges = VGroup(*[Text(f"head {hh['head']}: {hh['rank']}", font=MONO, font_size=16, color=GREEN_B) for hh in R["heads"]])
        badges.arrange_in_grid(2, 6, buff=(0.35, 0.15)).to_edge(DOWN, buff=0.35)
        self.at("12")
        self.play(FadeIn(badges, lag_ratio=0.05), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def sees(self):
        self.section(6)
        self.clear_stage()
        h = Text("share of the token embeddings' variation in a head's 64 key directions (layer 0)", font_size=22).to_edge(UP, buff=0.5)
        self.at("reads")
        self.play(FadeIn(h), run_time=0.3)
        x0, y0, W, H, top = -5.4, -2.4, 10.4, 4.2, 0.16
        base = Line([x0, y0, 0], [x0 + W, y0, 0], color=GREY_D)
        bw = W / 12
        bars = VGroup()
        for hh in R["heads"]:
            v = hh["share_seen"]
            r = Rectangle(width=bw * 0.62, height=H * v / top, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.9)
            r.move_to([x0 + bw * (hh["head"] + 0.5), y0, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(f"{v * 100:.1f}", font=MONO, font_size=14).next_to(r, UP, buff=0.06),
                            Text(str(hh["head"]), font_size=14, color=GREY_B).next_to([x0 + bw * (hh["head"] + 0.5), y0, 0], DOWN, buff=0.1)))
        rv = float(np.mean([hh["share_seen_random"] for hh in R["heads"]]))
        rl = DashedLine([x0, y0 + H * rv / top, 0], [x0 + W, y0 + H * rv / top, 0], color=GREY_B, dash_length=0.1)
        rt = Text(f"- - -  random 64 directions: {rv * 100:.1f}%", font_size=18, color=GREY_B).move_to([3.4, y0 - 0.55, 0])
        xl = Text("head", font_size=16, color=GREY_B).move_to([0, y0 - 0.55, 0])
        inv = Text("the other 704 directions: invisible to this head", font_size=20, color=RED_B).move_to([0, 2.5, 0])
        self.at("704")
        self.play(FadeIn(inv), run_time=0.3)
        self.at("between")
        self.play(Create(base), FadeIn(bars, lag_ratio=0.05), FadeIn(xl), run_time=1.0)
        self.at("random")
        self.play(Create(rl), FadeIn(rt), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def heads(self):
        self.section(7)
        self.clear_stage()
        bar = VGroup(*[Rectangle(width=0.9, height=0.8, stroke_width=1, stroke_color=BLACK,
                                 fill_color=interpolate_color(BLUE_C, GOLD, i / 11), fill_opacity=0.85) for i in range(12)])
        bar.arrange(RIGHT, buff=0).move_to([0, 0.6, 0])
        labs = VGroup(*[Text("64", font=MONO, font_size=16).move_to(b) for b in bar])
        t = Text("12 heads × 64 key directions", font_size=24).next_to(bar, UP, buff=0.35)
        self.at("12")
        self.play(FadeIn(t), FadeIn(bar, lag_ratio=0.08), FadeIn(labs, lag_ratio=0.08), run_time=1.2)
        r = Text(f"together: rank {R['all_heads_rank']} of 768", font=MONO, font_size=28, color=YELLOW).next_to(bar, DOWN, buff=0.5)
        self.at("766")
        self.play(FadeIn(r), run_time=0.4)
        u = Text(f"2 directions almost unused (singular value {R['all_heads_smallest_over_largest']:.0e} of the largest)",
                 font_size=20, color=GREY_A).next_to(r, DOWN, buff=0.3)
        self.at("two")
        self.play(FadeIn(u), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.5)
        hl.match_y(code.line_numbers[0])
        self.at("multiply")
        self.play(Create(hl), run_time=0.3)
        self.at("count")
        self.play(highlight(hl, code, 2), run_time=0.3)
        self.at("project")
        self.play(highlight(hl, code, 4), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

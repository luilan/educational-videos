"""Math for Machine Learning, Properly, episode 5 — PCA.

Render from the repo root:  ./render.sh math-ml m05
Numbers: code/m05_pca/results.json (pca.py: 2-D cloud, GPT-2 small embeddings, 40 words, layer-6 activations).
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from m05_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "MATH FOR MACHINE LEARNING  ·  EPISODE 5"
R = json.loads((Path(__file__).parent / "code/m05_pca/results.json").read_text())
GROUP_COL = {"numbers": BLUE_C, "colours": RED_C, "time": GREEN_C, "countries": GOLD}
CODE = """Xc = X - X.mean(0)                    # centre
U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
coords = Xc @ Vt[:2].T                # top 2 directions
share = s**2 / (s**2).sum()           # variance shares"""


class PCAVideo(VoicedScene):
    VIDEO = "m05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.by_hand()     # 2
        self.routes()      # 3
        self.words()       # 4
        self.outlier()     # 5
        self.cleaned()     # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def cloud(self, center, scale):
        pts = np.array(R["hand"]["points"])
        pts = pts - pts.mean(0)
        return VGroup(*[Dot([center[0] + scale * x, center[1] + scale * y, 0], radius=0.035, color=BLUE_B, fill_opacity=0.8)
                        for x, y in pts])

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        dots = self.cloud([0, -0.2], 0.55)
        self.at("cloud")
        self.play(FadeIn(dots, lag_ratio=0.005), run_time=1.0)
        v = np.array(R["hand"]["pc1"])
        a = Arrow([0, -0.2, 0], [3.0 * v[0], -0.2 + 3.0 * v[1], 0], buff=0, color=YELLOW, stroke_width=6)
        self.at("directions")
        self.play(GrowArrow(a), run_time=0.6)
        t = Text("PCA = eigenvectors = SVD, pointed at data", font_size=28, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.at("eigenvectors")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def by_hand(self):
        self.section(2)
        self.clear_stage()
        h = R["hand"]
        c = np.array([-3.2, -0.3])
        axes = VGroup(Line([c[0] - 3.2, c[1], 0], [c[0] + 3.2, c[1], 0], color=GREY_D),
                      Line([c[0], c[1] - 2.6, 0], [c[0], c[1] + 2.6, 0], color=GREY_D))
        dots = self.cloud(c, 0.55)
        self.at("200")
        self.play(FadeIn(axes), FadeIn(dots, lag_ratio=0.005), run_time=0.8)
        C = h["cov"]
        ct = Text(f"covariance\n[{C[0][0]:.2f}  {C[0][1]:.2f}]\n[{C[1][0]:.2f}  {C[1][1]:.2f}]", font=MONO, font_size=24,
                  line_spacing=0.8).move_to([3.4, 2.1, 0])
        self.at("covariance")
        self.play(FadeIn(ct), run_time=0.4)
        v1 = np.array(h["pc1"])
        v2 = np.array([-v1[1], v1[0]])
        a1 = Arrow([c[0], c[1], 0], [c[0] + 2.8 * v1[0], c[1] + 2.8 * v1[1], 0], buff=0, color=YELLOW, stroke_width=6)
        a2 = Arrow([c[0], c[1], 0], [c[0] + 0.9 * v2[0], c[1] + 0.9 * v2[1], 0], buff=0, color=ORANGE, stroke_width=6)
        t1 = Text(f"top eigenvector: {h['pc1_deg']:.0f}°", font_size=24, color=YELLOW).move_to([3.4, 0.4, 0])
        self.at("31")
        self.play(GrowArrow(a1), FadeIn(t1), run_time=0.5)
        t2 = Text(f"holds {h['share'][0] * 100:.0f}% of the variance", font_size=24, color=YELLOW).next_to(t1, DOWN, buff=0.25)
        self.at("91")
        self.play(FadeIn(t2), run_time=0.3)
        t3 = Text(f"second direction: {h['share'][1] * 100:.0f}%", font_size=24, color=ORANGE).next_to(t2, DOWN, buff=0.45)
        self.at("second")
        self.play(GrowArrow(a2), FadeIn(t3), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def routes(self):
        self.section(3)
        self.clear_stage()
        names = ["eigenvectors of\nthe covariance", "SVD of the\ncentred data", "principal\ncomponents"]
        boxes = VGroup(*[VGroup(RoundedRectangle(width=3.4, height=1.3, corner_radius=0.15, color=c),
                                Text(n, font_size=24, line_spacing=0.9)) for n, c in zip(names, (BLUE_C, GREEN_C, YELLOW))])
        boxes.arrange(RIGHT, buff=0.8).move_to([0, 1.8, 0])
        eqs = VGroup(*[Text("=", font_size=40).move_to((boxes[i].get_right() + boxes[i + 1].get_left()) / 2) for i in range(2)])
        self.at("three")
        self.play(FadeIn(boxes, lag_ratio=0.2), FadeIn(eqs), run_time=0.9)
        f = Text("eigenvalue = (singular value)² / number of points", font_size=26, color=GREY_A).move_to([0, 0.2, 0])
        self.at("squared")
        self.play(FadeIn(f), run_time=0.4)
        g = R["gpt2_emb"]
        rows = VGroup(Text("GPT-2 embeddings     1st       2nd       3rd", font=MONO, font_size=22, color=GREY_B),
                      Text("eigh(covariance)  " + "  ".join(f"{v:.5f}" for v in g["eig_top3"]), font=MONO, font_size=22, color=BLUE_C),
                      Text("svd(centred)²/n   " + "  ".join(f"{v:.5f}" for v in g["svd2_over_n_top3"]), font=MONO, font_size=22, color=GREEN_C),
                      Text(f"largest difference: {g['max_abs_diff']:.0e}", font_size=20, color=GREY_A)
                      ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).move_to([0, -1.8, 0])
        self.at("gpt")
        self.play(FadeIn(rows[:3], lag_ratio=0.2), run_time=0.7)
        self.at("then")
        self.play(FadeIn(rows[3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def words(self):
        self.section(4)
        self.clear_stage()
        w = R["words"]
        xy = np.array(w["xy"])
        xy = (xy - xy.mean(0)) / np.abs(xy).max(0)
        legend = VGroup(*[VGroup(Dot(color=c), Text(g, font_size=20, color=c)).arrange(RIGHT, buff=0.15)
                          for g, c in GROUP_COL.items()]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).to_corner(UR, buff=0.5)
        self.at("40")
        self.play(FadeIn(legend), run_time=0.4)
        pts, glabs = VGroup(), VGroup()
        P = {}
        for (x, y), word, g in zip(xy, w["words"], w["groups"]):
            p = np.array([-1.6 + 4.4 * x, -0.2 + 2.9 * y, 0])
            P.setdefault(g, []).append((p, word))
            pts.add(Dot(p, color=GROUP_COL[g], radius=0.07))
        for g, items in P.items():
            cen = np.mean([p for p, _ in items], axis=0)
            ws = [wd for _, wd in items]
            lab = Text(f"{ws[0]}, {ws[1]}, … {ws[-1]}", font_size=20, color=GROUP_COL[g])
            lab.next_to(cen, DOWN if cen[1] > 0 else UP, buff=0.45)
            glabs.add(lab)
        self.at("project")
        self.play(FadeIn(pts, lag_ratio=0.03), run_time=1.2)
        self.play(FadeIn(glabs), run_time=0.4)
        t1 = Text(f"top 2 directions: {w['share_top2'] * 100:.0f}% of the variation", font_size=20).move_to([4.3, 1.1, 0])
        self.at("third")
        self.play(FadeIn(t1), run_time=0.3)
        ok = round(w["nearest_centroid_acc"] * 40)
        t2 = Text(f"nearest own group's centre: {ok} / 40", font_size=20, color=GREEN_B).next_to(t1, DOWN, buff=0.25)
        self.at("nearest")
        self.play(FadeIn(t2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def outlier(self):
        self.section(5)
        self.clear_stage()
        a = R["acts"]
        h = Text(f"GPT-2, after layer 6: {a['n']:,} tokens of Shakespeare", font_size=26).to_edge(UP, buff=0.6)
        self.at("collect")
        self.play(FadeIn(h), run_time=0.4)
        big = Text(f"first direction: {a['share_pc1_all'] * 100:.0f}% of the variance", font_size=30, color=YELLOW).move_to([0, 1.6, 0])
        self.at("90")
        self.play(FadeIn(big), run_time=0.4)
        x0, y0, top = -3.0, -2.6, a["norm_first_mean"]
        b1 = Rectangle(width=1.4, height=3.4, fill_color=RED_C, fill_opacity=0.9, stroke_width=0).move_to([x0, y0, 0], aligned_edge=DOWN)
        b2 = Rectangle(width=1.4, height=max(3.4 * a["norm_rest_mean"] / top, 0.04), fill_color=BLUE_C, fill_opacity=0.9,
                       stroke_width=0).move_to([x0 + 2.4, y0, 0], aligned_edge=DOWN)
        l1 = Text(f"first token\nof a window\n{a['norm_first_mean']:,.0f}", font_size=18, line_spacing=0.9).next_to(b1, LEFT, buff=0.2)
        l2 = Text(f"every other\ntoken\n{a['norm_rest_mean']:.0f}", font_size=18, line_spacing=0.9).next_to(b2, RIGHT, buff=0.2)
        yl = Text("average length", font_size=18, color=GREY_B).next_to(VGroup(b1, b2), UP, buff=0.15)
        self.at("first")
        self.at("token")
        self.play(GrowFromEdge(b1, DOWN), GrowFromEdge(b2, DOWN), FadeIn(l1), FadeIn(l2), FadeIn(yl), run_time=0.8)
        r = Text(f"{a['norm_first_mean'] / a['norm_rest_mean']:.0f}× longer", font_size=28, color=RED_B).move_to([3.4, -1.2, 0])
        self.at("35")
        self.play(FadeIn(r), run_time=0.3)
        c = Text("PCA chases the outlier", font_size=24, color=GREY_A).next_to(r, DOWN, buff=0.3)
        self.at("chases")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def cleaned(self):
        self.section(6)
        self.clear_stage()
        a = R["acts"]
        ax = Axes(x_range=[0, 50, 10], y_range=[0, 1, 0.25], x_length=5.4, y_length=3.6, tips=False,
                  axis_config={"color": GREY_B}).move_to([-3.5, 0.2, 0])
        xl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0, 10, 20, 30, 40, 50)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 0.5, 1)])
        xt = Text("number of directions", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        ca = VMobject(color=RED_C, stroke_width=4).set_points_as_corners([ax.c2p(i + 1, v) for i, v in enumerate(a["cum_all"])])
        cn = VMobject(color=BLUE_C, stroke_width=4).set_points_as_corners([ax.c2p(i + 1, v) for i, v in enumerate(a["cum_nofirst"])])
        la = Text("all tokens", font_size=18, color=RED_C).next_to(ax.c2p(50, a["cum_all"][-1]), UP, buff=0.1).shift(0.6 * LEFT)
        ln = Text("without first positions", font_size=18, color=BLUE_C).move_to(ax.c2p(33, 0.22))
        self.play(Create(ax), FadeIn(xl), FadeIn(yl), FadeIn(xt), Create(ca), FadeIn(la), run_time=0.6)
        self.at("drop")
        self.play(Create(cn), FadeIn(ln), run_time=0.8)
        nums = Text(f"PC1 {a['share_pc1_nofirst'] * 100:.0f}% · top 10 {a['share_top10_nofirst'] * 100:.0f}%", font_size=22,
                    color=BLUE_B).next_to(ax, UP, buff=0.2)
        self.at("6")
        self.play(FadeIn(nums), run_time=0.3)
        hi = Text("one end of PC1:\nline breaks  ↵ ↵ ↵ ↵", font_size=22, line_spacing=0.9, color=GREY_A).move_to([3.4, 1.5, 0])
        lo_words = [t.strip() for t in a["pc1_low_tokens"][:6]]
        lo = Text("other end:\n" + "\n".join(lo_words), font_size=22, line_spacing=0.9, color=YELLOW).move_to([3.4, -1.0, 0])
        self.at("line")
        self.play(FadeIn(hi), run_time=0.4)
        self.at("content")
        self.play(FadeIn(lo), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def lesson(self):
        self.section(7)
        self.clear_stage()
        t1 = Text("PCA finds variance, not meaning", font_size=36, color=YELLOW).move_to([0, 0.8, 0])
        t2 = Text("check what the top directions separate before you trust them", font_size=26).move_to([0, -0.4, 0])
        self.at("variance")
        self.play(FadeIn(t1), run_time=0.5)
        self.at("look")
        self.play(FadeIn(t2), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("center")
        self.play(Create(hl), run_time=0.2)
        self.at("svd")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("project")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("squared")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

"""Evaluating LLMs, Hands-On, episode 2 — Error Bars.

Render from the repo root:  ./render.sh evals e02
Numbers come from code/e02_error_bars (error_bars.json; bench.json and outputs.json for the bootstrap picture).
"""
import json
import random
import sys

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e02_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

sys.path.insert(0, "code/e02_error_bars")
from error_bars import last_ok  # noqa: E402

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 2"
D = "code/e02_error_bars/"
R = json.load(open(D + "error_bars.json"))
BENCH = json.load(open(D + "bench.json"))
OUT = json.load(open(D + "outputs.json"))
G3, S3 = "3-shot | greedy | 256 tokens", "3-shot | sample T=0.7 | 256 tokens"
DG = "direct | greedy | 256 tokens"
CODE = """scores = [mean(random.choices(correct, k=len(correct)))   # 200 draws, with replacement
          for i in range(10000)]
low, high = sorted(scores)[250], sorted(scores)[9750]       # the middle 95%"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class ErrorBarsVideo(VoicedScene):
    VIDEO = "e02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.interval()    # 2
        self.bootstrap()   # 3
        self.paired()      # 4
        self.real()        # 5
        self.seeds()       # 6
        self.needed()      # 7
        self.flip()        # 8
        self.lesson()      # 9
        self.code()        # 10
        self.outro()       # 11

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def bar(self, x, v, col, base_y, unit, lab, ci=None, width=1.3):
        r = Rectangle(width=width, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
        g = VGroup(r, Text(lab, font_size=18, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15))
        top = Text(pct(v, 1 if (100 * v) % 1 else 0), font_size=22, color=col)
        if ci:
            lo, hi = base_y + ci[0] * unit, base_y + ci[1] * unit
            eb = VGroup(Line([x, lo, 0], [x, hi, 0], color=NOISE_C, stroke_width=5),
                        Line([x - 0.25, lo, 0], [x + 0.25, lo, 0], color=NOISE_C, stroke_width=5),
                        Line([x - 0.25, hi, 0], [x + 0.25, hi, 0], color=NOISE_C, stroke_width=5))
            g.add(eb)
            top.move_to([x, hi + 0.3, 0])
        else:
            top.next_to(r, UP, buff=0.08)
        g.add(top)
        return g

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        base_y, unit = -2.2, 5.0
        bl = Line([-3.0, base_y, 0], [3.0, base_y, 0], color=GREY_C)
        a = self.bar(-1.3, R["configs"][G3]["p"], MODEL_C, base_y, unit, "greedy")
        b = self.bar(1.3, R["configs"][S3]["p"], NOISE_C, base_y, unit, "sampled")
        t = Text("Qwen2.5-0.5B, 3 solved examples, 200 questions", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("three")
        self.play(FadeIn(t), Create(bl), run_time=0.4)
        self.at("62")
        self.play(FadeIn(a), run_time=0.4)
        self.at("59")
        self.play(FadeIn(b), run_time=0.4)
        q = Text("really worse, or noise?", font_size=30, color=SCORE_C).move_to([4.6, 0.5, 0])
        self.at("noise")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. interval
    def interval(self):
        self.section(2)
        self.clear_stage()
        c = R["configs"][G3]
        base_y, unit = -2.2, 5.0
        bl = Line([-5.0, base_y, 0], [-1.0, base_y, 0], color=GREY_C)
        b = self.bar(-3.0, c["p"], MODEL_C, base_y, unit, "greedy, 3 examples", ci=c["normal_95"])
        self.at("estimate")
        self.play(Create(bl), FadeIn(b[:2]), FadeIn(b[3]), run_time=0.4)
        f = VGroup(Text("standard error = √( p (1 − p) / n )", font=MONO, font_size=24, color=NOISE_C),
                   Text(f"= √( 0.62 × 0.38 / 200 ) = {100 * c['se']:.1f} points", font=MONO, font_size=22, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([3.0, 1.0, 0])
        self.at("standard")
        self.play(FadeIn(f), run_time=0.4)
        lo, hi = c["normal_95"]
        ci = Text(f"95% interval: {100 * lo:.0f}% to {100 * hi:.0f}%", font_size=26, color=NOISE_C).move_to([3.0, -0.6, 0])
        self.at("interval")
        self.play(FadeIn(b[2]), FadeIn(ci), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3. bootstrap
    def bootstrap(self):
        self.section(3)
        self.clear_stage()
        ok = [last_ok(o, b["answer"]) for o, b in zip(OUT[G3], BENCH)]
        rng = random.Random(1)
        n = len(ok)
        vals = [sum(ok[rng.randrange(n)] for _ in range(n)) / n for _ in range(3000)]
        ax = Axes(x_range=[0.5, 0.75, 0.05], y_range=[0, 450, 150], x_length=8.0, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([0, -0.4, 0])
        xl = VGroup(*[Text(f"{round(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.1) for v in (0.5, 0.55, 0.6, 0.65, 0.7, 0.75)])
        bins = [0.5 + i * 0.01 for i in range(26)]
        counts = [sum(b <= v < b + 0.01 for v in vals) for b in bins[:-1]]
        lo, hi = R["configs"][G3]["bootstrap_95"]
        hist = VGroup(*[Rectangle(width=ax.c2p(0.51, 0)[0] - ax.c2p(0.5, 0)[0], height=max(0.001, ax.c2p(0, c)[1] - ax.c2p(0, 0)[1]), stroke_width=0.5,
                                  stroke_color=BLACK, fill_color=NOISE_C if lo <= b + 0.005 <= hi else CTRL_C, fill_opacity=0.85).move_to(ax.c2p(b, 0), aligned_edge=DL)
                        for b, c in zip(bins, counts)])
        t = Text("the score on 200 questions drawn from our 200, with replacement (3,000 of 10,000 draws shown)", font_size=19, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("bootstrap")
        self.play(FadeIn(t), FadeIn(ax), FadeIn(xl), run_time=0.4)
        self.at("draw")
        self.play(LaggedStart(*[GrowFromEdge(h, DOWN) for h in hist], lag_ratio=0.05), run_time=1.5)
        m = Text(f"middle 95%: {100 * lo:.1f}% to {100 * hi:.1f}%", font_size=24, color=NOISE_C).move_to([0, 2.2, 0])
        self.at("spread")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    def table(self, a_lab, b_lab, pair, x=0):
        both = sum(1 for o1, o2, b in zip(OUT[pair["a"]], OUT[pair["b"]], BENCH) if last_ok(o1, b["answer"]) and last_ok(o2, b["answer"]))
        neither = len(BENCH) - both - pair["only_a_right"] - pair["only_b_right"]
        cells = [[both, pair["only_a_right"]], [pair["only_b_right"], neither]]
        g = VGroup()
        hdr = VGroup(Text(f"{a_lab} right", font_size=18, color=MODEL_C), Text(f"{a_lab} wrong", font_size=18, color=MODEL_C))
        side = VGroup(Text(f"{b_lab} right", font_size=18, color=NOISE_C), Text(f"{b_lab} wrong", font_size=18, color=NOISE_C))
        for i in range(2):
            hdr[i].move_to([x - 0.9 + i * 2.6, 1.6, 0])
            side[i].move_to([x - 3.6, 0.9 - i * 0.9, 0])
        boxes = VGroup()
        for i in range(2):
            for j in range(2):
                col = CHECK_C if i != j else GREY_C
                sq = Rectangle(width=2.4, height=0.8, color=col)
                sq.move_to([x - 0.9 + j * 2.6, 0.9 - i * 0.9, 0])
                v = cells[j][i] if (i, j) in ((0, 1), (1, 0)) else cells[i][j]
                boxes.add(VGroup(sq, Text(str(v), font_size=28, color=col).move_to(sq)))
        g.add(hdr, side, boxes)
        return g

    # ------------------------------------------------------------------ 4. paired
    def paired(self):
        self.section(4)
        self.clear_stage()
        P = R["pairs"][1]
        t = Text("same questions: compare them one by one", font_size=24, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("compare")
        self.play(FadeIn(t), run_time=0.3)
        tb = self.table("greedy", "sampled", P, x=0.6)
        self.play(FadeIn(tb[0]), FadeIn(tb[1]), FadeIn(tb[2][0]), FadeIn(tb[2][3]), run_time=0.5)
        self.at("11")
        self.play(FadeIn(tb[2][2]), run_time=0.3)
        self.play(Indicate(tb[2][2]), run_time=0.4)
        self.at("6")
        self.play(FadeIn(tb[2][1]), run_time=0.3)
        self.play(Indicate(tb[2][1]), run_time=0.4)
        r = VGroup(Text(f"{P['only_a_right']} vs {P['only_b_right']}: as likely as this by chance {P['mcnemar_p']:.0%} of the time (exact McNemar test)", font_size=20, color=CHECK_C),
                   Text(f"difference {100 * P['diff']:.1f} points; paired 95% interval {100 * P['paired_95'][0]:+.1f} to {100 * P['paired_95'][1]:+.1f}"
                        f"  (ignoring the pairing: {100 * P['unpaired_95'][0]:+.1f} to {100 * P['unpaired_95'][1]:+.1f})", font_size=18, color=GREY_A)).arrange(DOWN, buff=0.15).move_to([0, -1.6, 0])
        self.at("chance")
        self.play(FadeIn(r), run_time=0.4)
        ne = Text("not evidence", font_size=28, color=BAD).move_to([0, -2.6, 0])
        self.at("evidence")
        self.play(FadeIn(ne), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. real
    def real(self):
        self.section(5)
        self.clear_stage()
        P = R["pairs"][3]
        t = Text("no examples vs three examples (greedy)", font_size=24, color=GREY_A).to_edge(UP, buff=0.5)
        self.play(FadeIn(t), run_time=0.3)
        tb = self.table("no examples", "3 examples", P, x=0.6)
        self.at("five")
        self.play(FadeIn(tb), run_time=0.5)
        r = Text(f"{P['only_a_right']} vs {P['only_b_right']}: paired 95% interval {100 * P['paired_95'][0]:+.1f} to {100 * P['paired_95'][1]:+.1f} points", font_size=22, color=GOOD).move_to([0, -1.7, 0])
        self.at("real")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. seeds
    def seeds(self):
        self.section(6)
        self.clear_stage()
        sd = R["seeds"]
        line = NumberLine(x_range=[25, 40, 1], length=10, color=GREY_C).move_to([0, -0.4, 0])
        labs = VGroup(*[Text(f"{v}%", font_size=16, color=GREY_B).next_to(line.n2p(v), DOWN, buff=0.15) for v in range(25, 41, 5)])
        t = Text("just the number, sampled at temperature 0.7, 24 tokens: 10 seeds", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("second")
        self.play(FadeIn(t), Create(line), FadeIn(labs), run_time=0.4)
        seen = {}
        dots = VGroup()
        for v in sd["accuracies"]:
            j = seen.get(v, 0)
            seen[v] = j + 1
            dots.add(Dot(line.n2p(100 * v) + (0.25 + 0.25 * j) * UP, radius=0.1, color=NOISE_C))
        self.at("seeds")
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.15), run_time=1.2)
        r = Text(f"{100 * sd['min']:.1f}% to {100 * sd['max']:.1f}%  (standard deviation {100 * sd['sd']:.1f} points)", font_size=24, color=NOISE_C).move_to([0, -1.8, 0])
        self.at("29")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. questions needed
    def needed(self):
        self.section(7)
        self.clear_stage()
        Q = R["questions_needed"]
        t = Text(f"questions needed for a 95% interval of ± h points (at {100 * Q['p']:.0f}%)", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        rows = VGroup()
        for i, h in enumerate((10, 5, 3, 2, 1)):
            n = Q[f"pm_{h}"]
            w = 0.6 + 8.0 * (n / Q["pm_1"]) ** 0.5
            r = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=NOISE_C, fill_opacity=0.8).move_to([-4.0, 1.4 - i * 0.8, 0], aligned_edge=LEFT)
            rows.add(VGroup(Text(f"± {h}", font_size=22, color=GREY_A).next_to(r, LEFT, buff=0.3), r,
                            Text(f"{n:,}", font_size=22, color=NOISE_C).next_to(r, RIGHT, buff=0.2)))
        self.at("five")
        self.play(FadeIn(rows[:2]), run_time=0.4)
        self.at("9")
        self.play(FadeIn(rows[2:]), run_time=0.5)
        n2 = Text("our 200 questions: about ± 7 points", font_size=22, color=CHECK_C).move_to([0, -2.6, 0])
        self.play(FadeIn(n2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. wrong order
    def flip(self):
        self.section(8)
        self.clear_stage()
        W = R["wrong_order"]
        t = Text("setups 2.5 points apart: how often a random benchmark of n questions ranks them the wrong way", font_size=19, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("flip")
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -2.0, 12.0
        ns = ["25", "50", "100", "200", "400", "800"]
        g = VGroup()
        for i, n in enumerate(ns):
            v = W[n]["wrong"]
            x = -4.5 + i * 1.8
            r = Rectangle(width=1.0, height=max(0.04, v * unit), stroke_width=0, fill_color=BAD if n == "50" else CHECK_C, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v), font_size=20, color=BAD if n == "50" else CHECK_C).next_to(r, UP, buff=0.06),
                         Text(f"n = {n}", font_size=18, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.15)))
        bl = Line([-5.4, base_y, 0], [5.4, base_y, 0], color=GREY_C)
        self.at("50")
        self.play(Create(bl), LaggedStart(*[FadeIn(b) for b in g], lag_ratio=0.15), run_time=1.0)
        self.at("19")
        self.play(Indicate(g[1]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 9. lesson
    def lesson(self):
        self.section(9)
        self.clear_stage()
        items = VGroup(Text("give every score an interval", font_size=30, color=NOISE_C),
                       Text("compare setups on the same questions", font_size=30, color=CHECK_C),
                       Text("rerun anything that samples", font_size=30, color=SCORE_C)).arrange(DOWN, buff=0.45)
        for it, cue in zip(items, ("interval", "same", "rerun")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10. code
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("bootstrap")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11. outro
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

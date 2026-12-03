"""Evaluating LLMs, Hands-On, episode 7 — Easy, Hard, and Useless Questions.

Render from the repo root:  ./render.sh evals e07
Numbers come from code/e07_item_difficulty (items.json and the runs it reads).
"""
import json
import sys

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e07_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

D = "code/e07_item_difficulty/"
sys.path.insert(0, D)
import items as IT  # noqa: E402

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 7"
R = json.load(open(D + "items.json"))
BENCH = json.load(open(D + "bench.json"))
KINDS = ["one step", "times", "two steps", "distractor"]
KC = {"one step": MODEL_C, "times": GOOD, "two steps": BAD, "distractor": CHECK_C}
CODE = """right = matrix[q]                                   # 0/1 for every setup
rest  = matrix.sum(axis=0) - right                  # each setup's score on the other questions
discrimination = np.corrcoef(right, rest)[0, 1]"""


def matrix():
    """Rebuild the questions x setups matrix exactly as items.py does."""
    ans = [b["answer"] for b in BENCH]
    cfg = {}
    for k, outs in json.load(open(D + "outputs_e01.json")).items():
        cfg[f"e01 · {k}"] = [IT.last(o, a) for o, a in zip(outs, ans)]
    F = json.load(open(D + "formats_e03.json"))
    for m in F["outputs"]:
        for f, outs in F["outputs"][m].items():
            cfg[f"e03 · {m} · {f}"] = [IT.first(o, a) for o, a in zip(outs, ans)]
    for k, outs in json.load(open(D + "base_outputs_e04.json")).items():
        cfg[f"e04 · {k}"] = [IT.answer_is(o, a) for o, a in zip(outs, ans)]
    cfg = {k: v for k, v in cfg.items() if sum(v) / len(v) >= 0.05}
    return cfg


class ItemsVideo(VoicedScene):
    VIDEO = "e07"

    def construct(self):
        self.cfg = matrix()
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.table()       # 2
        self.difficulty()  # 3
        self.discrim()     # 4
        self.useless()     # 5
        self.top50()       # 6
        self.bykind()      # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        easy = next(it for it in R["items"] if it["difficulty"] == 1)
        q = Text(easy["question"], font_size=22, color=GREY_A).scale_to_fit_width(min(12.5, Text(easy["question"], font_size=22).width)).move_to([0, 1.0, 0])
        r = Text(f"right in {R['configurations_used']} of {R['configurations_used']} setups", font_size=30, color=GOOD).move_to([0, -0.2, 0])
        self.at("easy")
        self.play(FadeIn(q), FadeIn(r), run_time=0.5)
        n = Text("tells us nothing about which setup is better", font_size=24, color=CTRL_C).move_to([0, -1.5, 0])
        self.at("nothing")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    def heat(self):
        names = sorted(self.cfg, key=lambda c: sum(self.cfg[c]))
        order = sorted(range(len(BENCH)), key=lambda i: -R["items"][i]["difficulty"])
        w, h = 0.058, 0.17
        cells = VGroup()
        for r_, c in enumerate(names):
            for col, i in enumerate(order):
                ok = self.cfg[c][i]
                cells.add(Rectangle(width=w, height=h, stroke_width=0, fill_color=GOOD if ok else GREY_E, fill_opacity=0.95 if ok else 0.7)
                          .move_to([-5.8 + col * w, 2.0 - r_ * h, 0]))
        return cells, order, names

    # ------------------------------------------------------------------ 2. table
    def table(self):
        self.section(2)
        self.clear_stage()
        cells, order, names = self.heat()
        self.cells, self.order = cells, order
        t = Text(f"{len(names)} setups (rows) × 200 questions (columns, easiest first) · green = right", font_size=20, color=GREY_A).to_edge(UP, buff=0.35)
        self.at("25")
        self.play(FadeIn(t), run_time=0.3)
        self.at("table")
        self.play(FadeIn(cells, lag_ratio=0.0005), run_time=1.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. difficulty
    def difficulty(self):
        self.section(3)
        keep = [m for m in self.mobjects if m is self.cells]
        self.clear_stage(*keep)
        self.play(self.cells.animate.scale(0.55).move_to([-3.2, 1.6, 0]), run_time=0.5)
        bins = [0] * 10
        for it in R["items"]:
            bins[min(9, int(it["difficulty"] * 10))] += 1
        base_y, unit = -2.4, 0.045
        hist = VGroup()
        for k, n in enumerate(bins):
            x = -6.0 + k * 0.6
            hist.add(VGroup(Rectangle(width=0.5, height=max(0.02, n * unit), stroke_width=0, fill_color=SCORE_C, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN),
                            Text(str(n), font_size=13, color=SCORE_C).move_to([x, base_y + n * unit + 0.15, 0])))
        xl = VGroup(*[Text(f"{v}%", font_size=12, color=GREY_B).move_to([-6.3 + k * 1.2, base_y - 0.2, 0]) for k, v in enumerate((0, 20, 40, 60, 80, 100))])
        ht = Text("questions by share of setups right", font_size=16, color=GREY_A).move_to([-3.3, base_y - 0.55, 0])
        self.at("difficulty")
        self.play(FadeIn(hist), FadeIn(xl), FadeIn(ht), run_time=0.5)
        facts = VGroup(Text(f"every setup right: {R['all_right']} questions", font_size=20, color=GOOD),
                       Text(f"≥ 90% of setups right: {R['over_90']}", font_size=20, color=GOOD),
                       Text(f"≤ 10% of setups right: {R['under_10']}", font_size=20, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([3.5, 1.9, 0])
        self.at("nine")
        self.play(FadeIn(facts[0]), run_time=0.3)
        self.at("forty")
        self.play(FadeIn(facts[1:]), run_time=0.3)
        kb = VGroup()
        for k, kind in enumerate(KINDS):
            v = R["by_kind"][kind]["difficulty"]
            x = 1.5 + k * 1.35
            kb.add(VGroup(Rectangle(width=0.8, height=v * 2.6, stroke_width=0, fill_color=KC[kind], fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN),
                          Text(f"{100 * v:.0f}%", font_size=15, color=KC[kind]).move_to([x, base_y + v * 2.6 + 0.18, 0]),
                          Text(kind, font_size=14, color=GREY_B).move_to([x, base_y - 0.22, 0])))
        kt = Text("average difficulty by kind", font_size=16, color=GREY_A).move_to([3.5, base_y - 0.55, 0])
        self.at("multiplications")
        self.play(FadeIn(kb), FadeIn(kt), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 4. discrimination
    def discrim(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, 1, 0.25], y_range=[-0.2, 1, 0.2], x_length=7.5, y_length=4.4, tips=False, axis_config={"color": GREY_C}).move_to([-0.8, -0.4, 0])
        xl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(v, -0.2), DOWN, buff=0.08) for v in (0, 0.25, 0.5, 0.75, 1)])
        yl = VGroup(*[Text(f"{v:.1f}", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1.0)])
        xt = Text("difficulty: share of setups right", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.1)
        yt = Text("discrimination", font_size=16, color=GREY_B).rotate(PI / 2).next_to(yl, LEFT, buff=0.15)
        self.at("discrimination")
        self.play(FadeIn(VGroup(ax, xl, yl, xt, yt)), run_time=0.4)
        dots = VGroup(*[Dot(ax.c2p(it["difficulty"], it["discrimination"]), radius=0.045, color=KC[it["kind"]]) for it in R["items"]])
        leg = VGroup(*[Text(k, font_size=16, color=KC[k]) for k in KINDS]).arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to([4.8, 1.2, 0])
        self.play(FadeIn(dots, lag_ratio=0.005), FadeIn(leg), run_time=1.0)
        f = Text("correlation between a question and\nthe score on all the others", font_size=18, color=SCORE_C, line_spacing=0.8).move_to([4.6, -1.9, 0])
        self.at("correlation")
        self.play(FadeIn(f), run_time=0.3)
        self.end_section()

    def sp_bars(self, items_, x0, title):
        base_y, unit = -2.2, 3.6
        g = VGroup(Text(title, font_size=18, color=GREY_A).move_to([x0 + 1.4, 1.9, 0]))
        lo = 0.5
        for k, (lab, v, col, rng_) in enumerate(items_):
            x = x0 + k * 1.4
            h = (v - lo) / (1 - lo) * unit
            r = Rectangle(width=0.9, height=max(0.03, h), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            grp = VGroup(r, Text(f"{v:.2f}", font_size=17, color=col).next_to(r, UP, buff=0.06), Text(lab, font_size=13, color=GREY_B, line_spacing=0.7).next_to([x, base_y, 0], DOWN, buff=0.12))
            if rng_:
                a, b = [base_y + (z - lo) / (1 - lo) * unit for z in rng_]
                grp.add(Line([x + 0.55, a, 0], [x + 0.55, b, 0], color=NOISE_C, stroke_width=4))
            g.add(grp)
        g.add(Line([x0 - 0.6, base_y, 0], [x0 + 3.4, base_y, 0], color=GREY_C))
        return g

    # ------------------------------------------------------------------ 5. useless
    def useless(self):
        self.section(5)
        self.clear_stage()
        cells, order, names = self.heat()
        cells.scale(0.85).move_to([0, 1.3, 0])
        self.play(FadeIn(cells), run_time=0.5)
        drop = VGroup()
        ncol = len(BENCH)
        for col, i in enumerate(order):
            d = R["items"][i]["difficulty"]
            if d >= 0.9 or d <= 0.1:
                drop.add(VGroup(*[cells[r_ * ncol + col] for r_ in range(len(names))]))
        self.at("58")
        self.play(*[c.animate.set_fill(opacity=0.12) for col in drop for c in col], run_time=0.8)
        res = Text(f"the {R['useful_n']} left rank the {R['configurations_used']} setups like all 200: Spearman correlation {R['useful_spearman']:.2f}", font_size=22, color=GOOD).move_to([0, -1.6, 0])
        self.at("142")
        self.play(FadeIn(res), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. top 50
    def top50(self):
        self.section(6)
        self.clear_stage()
        comp = VGroup(Text("the 50 most discriminating questions:", font_size=19, color=GREY_A))
        row = VGroup(*[Text(f"{k}: {R['top50_kinds'][k]}", font_size=19, color=KC[k]) for k in KINDS]).arrange(RIGHT, buff=0.45)
        comp.add(row)
        comp.arrange(DOWN, buff=0.15).to_edge(UP, buff=0.5)
        self.at("50")
        self.play(FadeIn(comp), run_time=0.4)
        self.at("multiplications")
        self.play(Indicate(row[1]), run_time=0.5)
        rs, H = R["random50_spearman"], R["held_out"]
        a = self.sp_bars([("top 50", R["top50_spearman"], BAD, None), ("random 50", rs["mean"], CTRL_C, [rs["p5"], rs["p95"]])], -5.0,
                         "ranking like all 200 (Spearman)")
        b = self.sp_bars([("top 50", H["top50"], BAD, None), ("random 50", H["random50"]["mean"], CTRL_C, [H["random50"]["p5"], H["random50"]["p95"]])], 1.4,
                         "on setups not used to choose")
        self.at("random")
        self.play(FadeIn(a), run_time=0.5)
        self.at("werent")
        self.play(FadeIn(b), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. by kind
    def bykind(self):
        self.section(7)
        self.clear_stage()
        H = R["held_out"]
        a = self.sp_bars([("top 50", R["top50_spearman"], BAD, None), ("top 50\nby kind", R["top50_by_kind_spearman"], GOOD, None)], -5.0, "ranking like all 200")
        b = self.sp_bars([("top 50", H["top50"], BAD, None), ("top 50\nby kind", H["top50_by_kind"], GOOD, None)], 1.4, "on setups not used to choose")
        t = Text("the best 12 or 13 questions of each kind", font_size=24, color=GOOD).to_edge(UP, buff=0.5)
        self.at("pick")
        self.play(FadeIn(t), FadeIn(a), run_time=0.5)
        self.at("holds")
        self.play(FadeIn(b), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("always or never answered: costs time, says nothing", font_size=26, color=CTRL_C),
                       Text("choosing questions changes what is measured", font_size=26, color=CHECK_C),
                       Text("keep the mix; check on setups not used to choose", font_size=26, color=GOOD)).arrange(DOWN, buff=0.45)
        for it, cue in zip(items, ("everyone", "choosing", "check")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("discrimination")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10. outro
    def outro(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

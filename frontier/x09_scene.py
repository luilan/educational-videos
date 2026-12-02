"""The Frontier: Self-Improvement and Memory, episode 9 — Can It Keep Going?

Render from the repo root:  ./render.sh frontier x09
Numbers come from code/x09_can_it_keep_going (run_self.json) and episode 8 (run_self.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x09_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 9"
D = json.load(open("code/x09_can_it_keep_going/run_self.json"))
CODE = """for round in range(MAX_ROUNDS):                     # a round limit
    if tokens_used > BUDGET:                         # a budget
        break
    harness = improve(harness)                       # keep if practice improves
ship = held_out(harness) and person_signs_off(harness)"""


def pct(x):
    return f"{100 * x:.0f}%"


class KeepGoingVideo(VoicedScene):
    VIDEO = "x09"

    def construct(self):
        play_token_intro(self, TITLE, 9, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.task()        # 2
        self.round1()      # 3
        self.plateau()     # 4
        self.round16()     # 5
        self.stopped()     # 6
        self.walls()       # 7
        self.signoff()     # 8
        self.recap()       # 9
        self.code()        # 10
        self.outro()       # 11

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def kept(self, rnd):
        return [k for k in D["kept"] if k["round"] == rnd][0]

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        arrow = Arc(radius=1.1, start_angle=PI / 2, angle=-1.8 * PI, color=EDIT_C, stroke_width=5).add_tip(tip_length=0.25)
        lab = Text("improve\nitself", font_size=24, color=EDIT_C, line_spacing=0.85).move_to(arrow.get_arc_center())
        VGroup(arrow, lab).shift(UP * 0.8 - arrow.get_arc_center())
        self.at("dream")
        self.play(Create(arrow), FadeIn(lab), run_time=0.8)
        t = Text("recursive self-improvement: does the loop keep going?", font_size=26, color=GREY_A).move_to([0, -1.6, 0])
        self.play(FadeIn(t), run_time=0.4)
        s = Text("a harder task, a longer run: where does it stop?", font_size=24, color=EDIT_C).move_to([0, -2.4, 0])
        self.at("stops")
        self.play(FadeIn(s), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. task
    def task(self):
        self.section(2)
        self.clear_stage()
        q = Text("What is 237 * 83?", font=MONO, font_size=36).move_to([0, 1.6, 0])
        self.at("three")
        self.play(FadeIn(q), run_time=0.4)
        sc = VGroup(Text(f"practice {pct(D['practice_start'])}", font_size=30, color=EDIT_C),
                    Text(f"held-out {pct(D['test_start'])}", font_size=30, color=GOOD)).arrange(RIGHT, buff=1.5).move_to([0, -0.4, 0])
        b = Text("bare harness: no instructions, just the number, 12 tokens", font_size=22, color=GREY_B).move_to([0, -1.6, 0])
        self.at("10")
        self.play(FadeIn(sc[0]), FadeIn(b), run_time=0.3)
        self.at("18")
        self.play(FadeIn(sc[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. round one
    def round1(self):
        self.section(3)
        self.clear_stage()
        k = self.kept(1)
        h = Text("round 1 · 5 minutes", font_size=28).to_edge(UP, buff=0.7)
        self.at("five")
        self.play(FadeIn(h), run_time=0.3)
        sc = Text(f"practice {pct(D['practice_start'])} → {pct(k['practice'])}    held-out {pct(D['test_start'])} → {pct(k['test'])}", font_size=28, color=GOOD).move_to([0, 1.6, 0])
        self.at("65")
        self.play(FadeIn(sc), run_time=0.4)
        import textwrap
        ins = "\n".join(textwrap.wrap(k["harness"]["instructions"], 70))
        card = VGroup(RoundedRectangle(corner_radius=0.12, width=12.0, height=1.9, stroke_color=MODEL_C, fill_color=MODEL_C, fill_opacity=0.06))
        t = Text(f"“{ins}”", font_size=20, color=GREY_A, line_spacing=0.85).move_to(card[0])
        lab = Text("its new instructions", font_size=18, color=MODEL_C).next_to(card[0], UP, buff=0.08).align_to(card[0], LEFT)
        VGroup(card, t, lab).move_to([0, -0.4, 0])
        self.at("copied")
        self.play(FadeIn(card), FadeIn(t), FadeIn(lab), run_time=0.5)
        s = Text("its own task description, copied back: it scored, so it stayed", font_size=24, color=EDIT_C).move_to([0, -2.4, 0])
        self.at("stayed")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ chart
    def chart(self):
        ax = Axes(x_range=[0, 21, 5], y_range=[0, 1, 0.25], x_length=7.2, y_length=2.6, tips=False, axis_config={"color": GREY_C}).move_to([2.3, 1.2, 0])
        def segment(r0, r1, v0):
            pts, v = [ax.c2p(r0, v0)], v0
            for r in D["rounds"][r0:r1]:
                pts += [ax.c2p(r["round"], v), ax.c2p(r["round"], r["practice_after"])]
                v = r["practice_after"]
            return VMobject(color=EDIT_C, stroke_width=4).set_points_as_corners(pts), v
        first, v15 = segment(0, 15, D["practice_start"])
        second, _ = segment(15, len(D["rounds"]), v15)
        line = VGroup(first, second)
        yl = VGroup(*[Text(f"{int(x * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, x), LEFT, buff=0.08) for x in (0, 0.5, 1)])
        tl = Text("practice score", font_size=18, color=EDIT_C).next_to(ax, UP, buff=0.08).align_to(ax, LEFT)
        bx = Axes(x_range=[0, 21, 5], y_range=[0, 250, 100], x_length=7.2, y_length=1.8, tips=False, axis_config={"color": GREY_C}).move_to([2.3, -1.7, 0])
        bars = VGroup()
        for r in D["rounds"]:
            m = r["seconds"] / 60
            b = Rectangle(width=0.28, height=max(0.02, bx.c2p(0, m)[1] - bx.c2p(0, 0)[1]), stroke_width=0, fill_color=GREY_B, fill_opacity=0.8)
            b.move_to(bx.c2p(r["round"], 0), aligned_edge=DOWN)
            bars.add(b)
        bl = Text("minutes per round", font_size=18, color=GREY_B).next_to(bx, UP, buff=0.08).align_to(bx, LEFT)
        xl = VGroup(*[Text(str(x), font_size=14, color=GREY_B).next_to(bx.c2p(x, 0), DOWN, buff=0.08) for x in (1, 5, 10, 15, 20)])
        byl = VGroup(*[Text(str(x), font_size=14, color=GREY_B).next_to(bx.c2p(0, x), LEFT, buff=0.08) for x in (0, 100, 200)])
        self.ax, self.bx = ax, bx
        return VGroup(ax, yl, tl), line, VGroup(bx, bl, xl, byl), bars

    # ------------------------------------------------------------------ 4. plateau
    def plateau(self):
        self.section(4)
        self.clear_stage()
        top, line, bot, bars = self.chart()
        self.chart_parts = (top, line, bot, bars)
        self.at("14")
        self.play(FadeIn(top), FadeIn(bot), run_time=0.4)
        self.play(Create(line[0]), LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars[:15]], lag_ratio=0.05), run_time=1.2)
        span = sum(r["seconds"] for r in D["rounds"][1:15]) / 3600
        tok = sum(r["tokens"] for r in D["rounds"][1:15])
        t = Text(f"rounds 2–15: nothing kept\n{span:.1f} h · {tok:,} tokens", font_size=20, color=BAD, line_spacing=0.85).move_to([-4.8, 0.4, 0])
        self.at("seven", "7")
        self.play(FadeIn(t), run_time=0.3)
        s = Text("its scratchpads: 8–300 tokens,\nmostly scoring close to 0%", font_size=20, color=GREY_A, line_spacing=0.85).move_to([-4.8, -0.8, 0])
        self.at("scratchpads")
        self.play(FadeIn(s), run_time=0.3)
        self.side = VGroup(t, s)
        self.end_section()

    # ------------------------------------------------------------------ 5. round sixteen
    def round16(self):
        self.section(5)
        self.play(FadeOut(self.side), run_time=0.3)
        top, line, bot, bars = self.chart_parts
        self.at("16")
        self.play(GrowFromEdge(bars[15], DOWN), Create(line[1]), run_time=0.8)
        k = self.kept(16)
        h = VGroup(Text("round 16 · 4 hours", font_size=22, color=EDIT_C),
                   Text("scratchpad · 400 tokens · 5 votes", font_size=20, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-4.7, 0.8, 0])
        self.at("400")
        self.play(FadeIn(h), run_time=0.3)
        sc = Text(f"practice {pct(k['practice'])}\nheld-out {pct(k['test'])}", font_size=22, color=GOOD, line_spacing=0.85).move_to([-4.7, -0.3, 0])
        self.at("90")
        self.play(FadeIn(sc), run_time=0.3)
        k1 = self.kept(1)
        c = Text(f"tokens per answer:\n{k1['test_cost']:.0f} → {k['test_cost']:,.0f}", font_size=22, color=BAD, line_spacing=0.85).move_to([-4.7, -1.5, 0])
        self.at("hundred", "100")
        self.play(FadeIn(c), run_time=0.3)
        self.side = VGroup(h, sc, c)
        self.end_section()

    # ------------------------------------------------------------------ 6. stopped
    def stopped(self):
        self.section(6)
        self.play(FadeOut(self.side), run_time=0.3)
        top, line, bot, bars = self.chart_parts
        self.at("17")
        self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in bars[16:]], lag_ratio=0.1), run_time=0.6)
        stop = Text("round 21: still running\nafter 4 hours → stopped", font_size=20, color=BAD, line_spacing=0.85).move_to([-4.7, 0.6, 0])
        self.at("21")
        self.play(FadeIn(stop), run_time=0.3)
        tot_h = sum(r["seconds"] for r in D["rounds"]) / 3600
        tot_t = sum(r["tokens"] for r in D["rounds"])
        tot = Text(f"20 rounds:\n{tot_h:.1f} hours\n{tot_t:,} tokens", font_size=22, color=EDIT_C, line_spacing=0.85).move_to([-4.7, -0.9, 0])
        self.at("15")
        self.play(FadeIn(tot), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. three walls
    def walls(self):
        self.section(7)
        self.clear_stage()
        h = Text("three walls", font_size=32, color=EDIT_C).to_edge(UP, buff=0.7)
        self.at("walls")
        self.play(FadeIn(h), run_time=0.3)
        items = VGroup(Text("1. the test runs out: episode 8 got every practice problem right by round 16", font_size=24),
                       Text("2. the search runs out: 14 rounds without a kept change", font_size=24),
                       Text("3. each gain costs more: the score never counted the cost", font_size=24)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, -0.2, 0])
        for it, cue in zip(items, ("test", "search", "cost")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. sign-off
    def signoff(self):
        self.section(8)
        self.clear_stage()
        a = Text("a held-out test: catches gains that don't transfer", font_size=26, color=GOOD).move_to([0, 1.6, 0])
        self.at("held")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("a person: catches what the score can't see", font_size=26, color=MODEL_C).move_to([0, 0.6, 0])
        self.at("person")
        self.play(FadeIn(b), run_time=0.4)
        items = VGroup(Text("a copied prompt (this episode)", font_size=22, color=GREY_A),
                       Text("a nonsense rounding rule (episode 8)", font_size=22, color=GREY_A),
                       Text("a hundred times the compute (this episode)", font_size=22, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([0, -1.2, 0])
        for it, cue in zip(items, ("copied", "rule", "compute")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. recap
    def recap(self):
        self.section(9)
        self.clear_stage()
        h = Text("arc 1 · self-improvement", font_size=30).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        rows = [("edits to weights (ep. 4, 7)", "small and fragile", BAD, "weights"),
                ("with a diagnosis (ep. 5)", "real, but not understood", EDIT_C, "diagnosis"),
                ("edits to the harness (ep. 8, 9)", "large, mostly one known trick", GOOD, "harness")]
        g = VGroup()
        for i, (a, b, c, cue) in enumerate(rows):
            r = VGroup(Text(a, font_size=24, color=GREY_A), Text(b, font_size=24, color=c)).arrange(RIGHT, buff=0.8)
            g.add(r)
        g.arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, 0.5, 0])
        for r, (_, _, _, cue) in zip(g, rows):
            self.at(cue)
            self.play(FadeIn(r), run_time=0.4)
        n = Text("every claim needed a held-out test and a random baseline", font_size=24, color=EDIT_C).move_to([0, -1.9, 0])
        self.at("baseline")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10. code
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("limit")
        self.play(Create(hl), run_time=0.2)
        self.at("budget")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("person")
        self.play(highlight(hl, code, 4), run_time=0.2)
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

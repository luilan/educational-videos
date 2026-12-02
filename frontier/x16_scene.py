"""The Frontier, episode 16 — Does Memory Make It Better? (series finale).

Render from the repo root:  ./render.sh frontier x16
Numbers come from code/x16_does_memory_make_it_better/scoreboard.json and episodes 4, 8, 13, 14.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from x16_script import TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 16"
B = json.load(open("code/x16_does_memory_make_it_better/scoreboard.json"))
ROW = {r["memory"]: r for r in B}
SHORT = {"designed by Claude (round 2)": "designed by Claude (x15)", "oracle": "oracle (x10)",
         "agent facts + exact lookup": "keyed lookup (x12)", "retrieve 3": "retrieve 3 (x11)", "retrieve 3 + recency": "retrieve 3 + recency",
         "retrieve 8": "retrieve 8", "full (1,500-token cap)": "long context (x10)", "window 5": "last 5 lines",
         "agent notes, 4B manager": "notes kept by a 4B model", "agent facts": "keyed facts, all shown", "window 20": "last 20 lines",
         "agent facts + lookup": "keyed facts, unit lookup", "agent notes": "notes kept by itself (x12)", "none": "no memory"}
DES_C, CTX_C = TEAL_C, ORANGE
CODE = """recall_ok = need <= rules_in(recalled)      # did the memory show the right rule?
acted_ok = read_number(reply) == answer     # did the agent get it right?"""


def pct(x):
    return f"{100 * x:.0f}%"


class ScoreboardVideo(VoicedScene):
    VIDEO = "x16"

    def construct(self):
        play_token_intro(self, TITLE, 16, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.board()       # 2
        self.axes_()       # 3
        self.recall()      # 4
        self.cost()        # 5
        self.outside()     # 6
        self.arcs()        # 7
        self.lesson()      # 8
        self.code()        # 9
        self.thanks()      # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        t = VGroup(Text("6 episodes", font_size=34), Text("14 memories", font_size=34, color=DES_C), Text("1 benchmark", font_size=34)).arrange(RIGHT, buff=0.8).move_to([0, 0.6, 0])
        self.at("six")
        self.play(FadeIn(t[0]), run_time=0.3)
        self.at("14")
        self.play(FadeIn(t[1]), run_time=0.3)
        self.at("benchmark")
        self.play(FadeIn(t[2]), run_time=0.3)
        q = Text("does memory make the small agent better? which kind?", font_size=26, color=GREY_A).move_to([0, -0.9, 0])
        self.at("better")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. scoreboard
    def board(self):
        self.section(2)
        self.clear_stage()
        x0, unit = -1.2, 6.4
        rows = VGroup()
        for i, r in enumerate(B):
            y = 3.0 - i * 0.43
            col = DES_C if "Claude" in r["memory"] else (GREY_A if r["memory"] == "oracle" else GREY_B)
            bar = Rectangle(width=max(0.02, r["overall"] * unit), height=0.3, stroke_width=0, fill_color=col, fill_opacity=0.8).move_to([x0, y, 0], aligned_edge=LEFT)
            lab = Text(SHORT[r["memory"]], font_size=17, color=col).next_to([x0, y, 0], LEFT, buff=0.2)
            val = Text(pct(r["overall"]), font_size=17, color=col).next_to(bar, RIGHT, buff=0.12)
            rows.add(VGroup(bar, lab, val))
        ceil = DashedLine([x0 + 0.95 * unit, 3.3, 0], [x0 + 0.95 * unit, 3.0 - 13 * 0.43 - 0.25, 0], color=GOOD)
        cl = Text("ceiling 95%", font_size=16, color=GOOD).next_to(ceil, UP, buff=0.05)
        order = {r["memory"]: i for i, r in enumerate(B)}
        groups = [("7", ["none"]), ("context", ["full (1,500-token cap)", "window 5", "window 20"]),
                  ("notes", ["agent notes", "agent notes, 4B manager", "agent facts", "agent facts + lookup"]),
                  ("retrieval", ["retrieve 3", "retrieve 8", "retrieve 3 + recency"]), ("keyed", ["agent facts + exact lookup"]),
                  ("oracle", ["oracle"]), ("designed", ["designed by Claude (round 2)"])]
        for cue, names in groups:
            self.at(cue)
            self.play(*[FadeIn(rows[order[n]]) for n in names], run_time=0.4)
        self.at("ceiling")
        self.play(Create(ceil), FadeIn(cl), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3. axes
    def axes_(self):
        self.section(3)
        self.clear_stage()
        heads = ["", "retention", "after a change", "two-step"]
        data = [("retrieve 3", "retrieval"), ("agent facts + exact lookup", "keyed lookup"), ("designed by Claude (round 2)", "designed")]
        tab = VGroup()
        hdr = VGroup(*[Text(h, font_size=22, color=GREY_B).move_to([-3.6 + 3.0 * j, 1.8, 0]) for j, h in enumerate(heads)])
        tab.add(hdr)
        self.play(FadeIn(hdr), run_time=0.3)
        for i, (k, name) in enumerate(data):
            r = ROW[k]
            vals = [r["retention"], r["adaptation"], r["transfer"]]
            best = [j for j, v in enumerate(vals) if v >= 0.9]
            row = VGroup(Text(name, font_size=24, color=DES_C if i == 2 else GREY_A).move_to([-3.6, 0.9 - 0.9 * i, 0]),
                         *[Text(pct(v), font_size=26, color=GOOD if j in best else BAD if v < 0.5 else GREY_A).move_to([-0.6 + 3.0 * j, 0.9 - 0.9 * i, 0]) for j, v in enumerate(vals)])
            tab.add(row)
            self.at(("retrieval", "key", "designed")[i])
            self.play(FadeIn(row), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. recall vs action
    def recall(self):
        self.section(4)
        self.clear_stage()
        ax = Axes(x_range=[0, 1, 0.25], y_range=[0, 1, 0.25], x_length=6.4, y_length=4.6, tips=False, axis_config={"color": GREY_C}).move_to([0.8, -0.3, 0])
        xl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.08) for v in (0, 0.5, 1)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        xt = Text("right rule put in front of the agent", font_size=18, color=GREY_B).next_to(ax, DOWN, buff=0.4)
        yt = Text("questions answered right", font_size=18, color=GREY_B).rotate(PI / 2).next_to(ax, LEFT, buff=0.55)
        dots = VGroup(*[Dot(ax.c2p(r["right_rule_recalled"], r["overall"]), radius=0.07, color=GREY_B) for r in B])
        self.at("surprise")
        self.play(FadeIn(VGroup(ax, xl, yl, xt, yt)), FadeIn(dots), run_time=0.5)
        lc = ROW["full (1,500-token cap)"]
        d1 = Dot(ax.c2p(lc["right_rule_recalled"], lc["overall"]), radius=0.12, color=CTX_C)
        l1 = Text(f"long context: recalled {pct(lc['right_rule_recalled'])}, right {pct(lc['overall'])}", font_size=18, color=CTX_C).next_to(d1, LEFT, buff=0.2)
        self.at("long")
        self.play(FadeIn(d1), FadeIn(l1), run_time=0.4)
        ds = ROW["designed by Claude (round 2)"]
        d2 = Dot(ax.c2p(ds["right_rule_recalled"], ds["overall"]), radius=0.12, color=DES_C)
        l2 = Text(f"designed: recalled {pct(ds['right_rule_recalled'])}, right {pct(ds['overall'])}", font_size=18, color=DES_C).next_to(d2, LEFT, buff=0.2)
        self.at("designed")
        self.play(FadeIn(d2), FadeIn(l2), run_time=0.4)
        j = Text("judge memory by what the agent does next", font_size=26, color=EDIT_C).to_edge(UP, buff=0.4)
        self.at("judge")
        self.play(FadeIn(j), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. cost
    def cost(self):
        self.section(5)
        self.clear_stage()
        lc, ds = ROW["full (1,500-token cap)"], ROW["designed by Claude (round 2)"]
        h = Text("prompt tokens per question", font_size=24, color=GREY_A).to_edge(UP, buff=0.7)
        self.play(FadeIn(h), run_time=0.3)
        unit = 9.0 / 1400
        b1 = Rectangle(width=lc["prompt_tokens"] * unit, height=0.7, stroke_width=0, fill_color=CTX_C, fill_opacity=0.8).move_to([-4.5, 0.8, 0], aligned_edge=LEFT)
        t1 = Text(f"long context: {lc['prompt_tokens']:,.0f} tokens → {pct(lc['overall'])}", font_size=22, color=CTX_C).next_to(b1, DOWN, buff=0.15).align_to(b1, LEFT)
        b2 = Rectangle(width=ds["prompt_tokens"] * unit, height=0.7, stroke_width=0, fill_color=DES_C, fill_opacity=0.8).move_to([-4.5, -1.0, 0], aligned_edge=LEFT)
        t2 = Text(f"designed memory: {ds['prompt_tokens']:.0f} tokens → {pct(ds['overall'])}", font_size=22, color=DES_C).next_to(b2, DOWN, buff=0.15).align_to(b2, LEFT)
        self.at("1300", "tokens")
        self.play(GrowFromEdge(b1, LEFT), FadeIn(t1), run_time=0.6)
        self.at("96")
        self.play(GrowFromEdge(b2, LEFT), FadeIn(t2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. outside the benchmark
    def outside(self):
        self.section(6)
        self.clear_stage()
        def card(title, lines, col, x):
            g = VGroup(Text(title, font_size=24, color=col), *[Text(l, font_size=20, color=GREY_A) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.18)
            box = RoundedRectangle(corner_radius=0.15, width=6.0, height=g.height + 0.6, color=col)
            return VGroup(box, g.move_to(box)).move_to([x, 0.3, 0])
        a = card("x13: a memory that learns", ["overwrites a changed fact (30% vs 1%)", "answers keys it never stored (92-97%)"], MODEL_C, -3.2)
        b = card("x14: memory in the weights", ["old knowledge kept after new facts:", "full 76%  ·  LoRA 91%  ·  sparse 98%"], EDIT_C, 3.2)
        self.at("learns")
        self.play(FadeIn(a), run_time=0.4)
        self.at("weights")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. arcs
    def arcs(self):
        self.section(7)
        self.clear_stage()
        def row(label, a, b, col, y, note=""):
            return VGroup(Text(label, font_size=22, color=col).move_to([-3.6, y, 0]),
                          Text(f"{a} → {b}", font_size=28, color=col).move_to([1.6, y, 0]),
                          Text(note, font_size=16, color=GREY_B).move_to([5.0, y, 0]))
        h1 = Text("part 1: self-improvement", font_size=22, color=GREY_B).move_to([-3.6, 2.6, 0])
        r1 = row("edits to its own weights (x04)", "25.5%", "26.0%", BAD, 1.8, "random edits 27.5%")
        r2 = row("rewriting its harness (x08)", "25.5%", "95.5%", GOOD, 1.0, "random menu 96.0%")
        h2 = Text("part 2: memory", font_size=22, color=GREY_B).move_to([-3.6, -0.2, 0])
        r3 = row("a designed memory (x15)", "7.1%", "95.0%", DES_C, -1.0, "the ceiling")
        self.at("improvement", "self")
        self.play(FadeIn(h1), run_time=0.3)
        self.at("editing")
        self.play(FadeIn(r1), run_time=0.4)
        self.at("rewriting")
        self.play(FadeIn(r2), run_time=0.4)
        n = Text("the big gains came from the system around the small model", font_size=24, color=EDIT_C).move_to([0, -2.4, 0])
        self.at("here", "too")
        self.play(FadeIn(h2), FadeIn(r3), run_time=0.4)
        self.at("system")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("memory helps: with structure, measured by what the agent does", font_size=28, color=GOOD),
                       Text("the line between memory and agent blurs:", font_size=26, color=GREY_A),
                       Text("the best memory did part of the thinking", font_size=26, color=DES_C)).arrange(DOWN, buff=0.4).move_to([0, 0.2, 0])
        self.at("yes")
        self.play(FadeIn(items[0]), run_time=0.4)
        self.at("line")
        self.play(FadeIn(items[1]), run_time=0.3)
        self.at("thinking")
        self.play(FadeIn(items[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("memory", "show")
        self.play(Create(hl), run_time=0.2)
        self.at("agent")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 10. thanks
    def thanks(self):
        self.section(10)
        self.clear_stage(run_time=0.4)
        parts = [("Part 1", "models that improve themselves", "self-edits · harnesses · can it keep going?", EDIT_C),
                 ("Part 2", "agents that remember", "retrieval · notes · learned memory · weights · designs", DES_C)]
        cards = VGroup()
        for a, b, c, col in parts:
            box = RoundedRectangle(width=5.6, height=1.8, corner_radius=0.15, color=col, fill_color=col, fill_opacity=0.08)
            t = VGroup(Text(a, font_size=18, color=col), Text(b, font_size=24), Text(c, font_size=15, color=GREY_B)).arrange(DOWN, buff=0.16)
            for line in t[1:]:
                line.scale_to_fit_width(min(line.width, 5.2))
            cards.add(VGroup(box, t.move_to(box)))
        cards.arrange(RIGHT, buff=0.4).move_to([0, 1.0, 0])
        self.at("completes")
        self.play(LaggedStart(*[FadeIn(c, shift=0.2 * UP) for c in cards], lag_ratio=0.3), run_time=1.0)
        t = Text("Thanks for watching", font_size=40).move_to([0, -1.3, 0])
        self.at("thanks")
        self.play(FadeIn(t), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=2.0)

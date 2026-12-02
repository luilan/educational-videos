"""The Frontier: Self-Improvement and Memory, episode 10 — The Agent That Forgets.

Render from the repo root:  ./render.sh frontier x10
Numbers come from code/x10_the_agent_that_forgets (results.json).
"""
import json
import sys

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x10_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, study_footer
from voiced_scene import VoicedScene

sys.path.insert(0, "code/x10_the_agent_that_forgets")
from memory_bench import UNITS, stream  # noqa: E402

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 10"
R = json.load(open("code/x10_the_agent_that_forgets/results.json"))
TASKS, WORLD = stream()
MEM_C = TEAL_C
CODE = """class Memory:
    def recall(self, question):    # lines put before the question
        ...
    def store(self, feedback):     # called after every answer
        ..."""


def pct(x):
    return f"{100 * x:.0f}%"


def pct1(x):
    return f"{100 * x:.1f}%"


def run(name):
    return R["runs"][name]


class ForgetsVideo(VoicedScene):
    VIDEO = "x10"

    def construct(self):
        play_token_intro(self, TITLE, 10, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.bench()       # 2
        self.axes_()       # 3
        self.none()        # 4
        self.window()      # 5
        self.stale()       # 6
        self.oracle()      # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        def day(t, lines, col):
            r = RoundedRectangle(corner_radius=0.12, width=4.4, height=2.2, stroke_color=col)
            body = VGroup(Text(t, font_size=24, color=col), *[Text(l, font_size=18, color=GREY_A) for l in lines]).arrange(DOWN, buff=0.15).move_to(r)
            return VGroup(r, body)
        d1 = day("session 1", ["learns: 1 glorp = 5 glorbs", "learns: 1 blem = 2 blens"], GOOD).move_to([-3.2, 0.6, 0])
        d2 = day("session 2", ["…", "(nothing)"], BAD).move_to([3.2, 0.6, 0])
        self.at("forgets")
        self.play(FadeIn(d1), run_time=0.4)
        self.at("gone")
        self.play(FadeIn(d2), run_time=0.4)
        a = Text("arc 2: memory · one agent, a better memory every episode", font_size=26, color=MEM_C).move_to([0, -1.8, 0])
        self.at("upgrade")
        self.play(FadeIn(a), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. benchmark
    def bench(self):
        self.section(2)
        self.clear_stage()
        rates = WORLD["rates"]
        nodes = VGroup(*[Text(u, font=MONO, font_size=22, color=EDIT_C) for u in UNITS])
        top = VGroup(*nodes[:5]).arrange(RIGHT, buff=1.0).move_to([0, 2.3, 0])
        bot = VGroup(*nodes[5:]).arrange(LEFT, buff=1.0).move_to([0, 0.9, 0])
        edges = VGroup()
        for i in range(9):
            a, b = nodes[i], nodes[i + 1]
            if i == 4:
                arr = Arrow(a.get_bottom(), b.get_top(), buff=0.1, color=GREY_B, stroke_width=2)
            else:
                arr = Arrow(a.get_right() if i < 4 else a.get_left(), b.get_left() if i < 4 else b.get_right(), buff=0.1, color=GREY_B, stroke_width=2)
            lab = Text(f"×{rates[i]}", font_size=16, color=GREY_B).next_to(arr, UP if i != 4 else RIGHT, buff=0.04)
            edges.add(VGroup(arr, lab))
        self.at("10")
        self.play(FadeIn(nodes), run_time=0.5)
        self.at("look")
        self.play(Indicate(VGroup(nodes[0], nodes[1]), color=WHITE), run_time=0.6)
        self.at("rate")
        self.play(FadeIn(edges), run_time=0.5)
        t = TASKS[0]
        q = Text(t["question"], font_size=24).move_to([0, -0.6, 0])
        self.at("240")
        self.play(FadeIn(q), run_time=0.4)
        fb = Text("→ “" + t["feedback"].split("? ", 1)[1] + "”", font_size=22, color=GOOD).move_to([0, -1.4, 0])
        self.at("told")
        self.play(FadeIn(fb), run_time=0.4)
        m = Text("only memory can carry a rule forward", font_size=24, color=MEM_C).move_to([0, -2.4, 0])
        self.at("carry")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. the axes
    def axes_(self):
        self.section(3)
        self.clear_stage()
        k = R["kinds"]
        cards = VGroup()
        for title, sub, n, col in (("retention", "a rule seen before", k["retention"], GOOD),
                                   ("adaptation", "rates changed at question 120", k["adaptation"], EDIT_C),
                                   ("transfer", "two known rules chained", k["transfer"], MODEL_C)):
            r = RoundedRectangle(corner_radius=0.12, width=3.9, height=1.7, stroke_color=col)
            body = VGroup(Text(title, font_size=28, color=col), Text(sub, font_size=17, color=GREY_A), Text(f"{n} questions", font_size=16, color=GREY_B)).arrange(DOWN, buff=0.12).move_to(r)
            cards.add(VGroup(r, body))
        cards.arrange(RIGHT, buff=0.35).move_to([0, 0.3, 0])
        for c, cue in zip(cards, ("retention", "adaptation", "transfer")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ bars
    def bar(self, x, v, col, label, sub=None, base_y=-2.2, unit=5.0):
        b = Rectangle(width=1.3, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
        t = Text(pct1(v), font_size=26, color=col).next_to(b, UP, buff=0.1)
        l = VGroup(Text(label, font_size=18, color=col), *( [Text(sub, font_size=15, color=GREY_B)] if sub else [])).arrange(DOWN, buff=0.06).next_to([x, base_y, 0], DOWN, buff=0.15)
        return VGroup(b, t, l)

    # ------------------------------------------------------------------ 4. no memory
    def none(self):
        self.section(4)
        self.clear_stage()
        h = Text("Qwen2.5-0.5B-Instruct · 240 questions · overall accuracy", font_size=22, color=GREY_B).to_edge(UP, buff=0.6)
        self.at("small", "quen")
        self.play(FadeIn(h), run_time=0.3)
        self.base_line = Line([-6.4, -2.2, 0], [6.4, -2.2, 0], color=GREY_C)
        self.bars = {"none": self.bar(-5.2, run("none")["overall"], GREY_B, "no memory", f"{run('none')['mean_context_tokens']:.0f} tokens")}
        self.at("7")
        self.play(Create(self.base_line), FadeIn(self.bars["none"]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. context window
    def window(self):
        self.section(5)
        for i, (name, lab, cue) in enumerate((("window 5", "last 5 lessons", "five"), ("window 20", "last 20", "20"),
                                              ("full (1,500-token cap)", "everything, ≤1,500 tokens", "27"))):
            r = run(name)
            b = self.bar(-2.6 + 2.6 * i, r["overall"], MEM_C, lab, f"{r['mean_context_tokens']:,.0f} tokens")
            self.bars[name] = b
            self.at(cue)
            self.play(FadeIn(b), run_time=0.4)
        c = Text("30× the tokens of no memory", font_size=22, color=BAD).move_to([2.6, 1.6, 0])
        self.at("30")
        self.play(FadeIn(c), run_time=0.3)
        self.extra = c
        self.end_section()

    # ------------------------------------------------------------------ 6. stale memories
    def stale(self):
        self.section(6)
        self.clear_stage()
        t = TASKS[123]
        q = Text(f"after the change: {t['question']}", font_size=28).move_to([0, 1.6, 0])
        self.at("change")
        self.play(FadeIn(q), run_time=0.4)
        right = Text(f"right answer: {t['answer']}  (new rate)", font_size=26, color=GOOD).move_to([0, 0.4, 0])
        self.at("nine")
        self.play(FadeIn(right), run_time=0.3)
        said = Text(f"long context: {run('full (1,500-token cap)')['replies'][123]} · 5-line window: {run('window 5')['replies'][123]}  (the old rate)",
                    font_size=26, color=BAD).move_to([0, -0.6, 0])
        self.at("12")
        self.play(FadeIn(said), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. oracle
    def oracle(self):
        self.section(7)
        self.clear_stage()
        o = run("oracle")
        h = Text("oracle: handed exactly the rules each question needs", font_size=24, color=GOOD).to_edge(UP, buff=0.6)
        self.at("upper")
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup()
        for i, (k, lab) in enumerate((("retention", "retention"), ("adaptation", "adaptation"), ("transfer", "transfer"))):
            v = o["score"][k]["accuracy"]
            col = GOOD if v > 0.5 else BAD
            bar = Rectangle(width=max(0.04, v * 6.0), height=0.45, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([-1.6, 1.0 - 0.8 * i, 0], aligned_edge=LEFT)
            rows.add(VGroup(Text(lab, font_size=24, color=GREY_A).move_to([-3.2, 1.0 - 0.8 * i, 0]), bar, Text(pct(v), font_size=24, color=col).next_to(bar, RIGHT, buff=0.15)))
        ov = Text(f"overall {pct(o['overall'])}", font_size=28, color=GOOD).move_to([4.8, 1.8, 0])
        self.at("75")
        self.play(FadeIn(ov), FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.5)
        self.at("transfer")
        self.play(FadeIn(rows[2]), run_time=0.4)
        k = [i for i, t in enumerate(TASKS) if t["kind"] == "transfer" and i > 150][0]
        ex = Text(f"{TASKS[k]['question']}  right: {TASKS[k]['answer']} · it said: {o['replies'][k]}", font_size=22, color=GREY_A).move_to([0, -1.6, 0])
        self.at("step")
        self.play(FadeIn(ex), run_time=0.3)
        r = Text("for this model, transfer tests reasoning, not memory", font_size=24, color=EDIT_C).move_to([0, -2.5, 0])
        self.at("reasoning")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        best, o = run("full (1,500-token cap)")["overall"], run("oracle")["overall"]
        ax = NumberLine(x_range=[0, 1, 0.25], length=10, include_numbers=False, color=GREY_C).move_to([0, 0.2, 0])
        d1 = VGroup(Dot(ax.n2p(best), color=MEM_C, radius=0.12), Text(f"long context {pct1(best)}", font_size=22, color=MEM_C).next_to(ax.n2p(best), DOWN, buff=0.3))
        d2 = VGroup(Dot(ax.n2p(o), color=GOOD, radius=0.12), Text(f"oracle {pct(o)}", font_size=22, color=GOOD).next_to(ax.n2p(o), DOWN, buff=0.3))
        gap = DoubleArrow(ax.n2p(best) + UP * 0.4, ax.n2p(o) + UP * 0.4, color=EDIT_C, buff=0)
        gl = Text("what a memory has to close", font_size=22, color=EDIT_C).next_to(gap, UP, buff=0.12)
        self.at("gap")
        self.play(Create(ax), FadeIn(d1), FadeIn(d2), GrowFromCenter(gap), FadeIn(gl), run_time=0.8)
        m = Text("the right lines, not more lines", font_size=28, color=GREY_A).move_to([0, -1.8, 0])
        self.at("right")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("recall")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("store")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

"""The Frontier: Self-Improvement and Memory, episode 11 — Memory by Retrieval.

Render from the repo root:  ./render.sh frontier x11
Numbers come from code/x11_memory_by_retrieval (results.json) and episode 10 (results.json).
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x11_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 11"
R = json.load(open("code/x11_memory_by_retrieval/results.json"))["runs"]
X10 = json.load(open("code/x10_the_agent_that_forgets/results.json"))["runs"]
MEM_C = TEAL_C
CODE = """q = embed(question)                   # 384 numbers
sims = stored_vectors @ q             # cosine similarity
recalled = [lessons[i] for i in sims.topk(3).indices]"""


def pct(x):
    return f"{100 * x:.0f}%"


def pct1(x):
    return f"{100 * x:.1f}%"


def sc(run, k):
    return run["score"][k]["accuracy"]


class RetrievalVideo(VoicedScene):
    VIDEO = "x11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.embed()       # 2
        self.retention()   # 3
        self.stale()       # 4
        self.example()     # 5
        self.more()        # 6
        self.recency()     # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def table(self, rows, cols, y0=1.2, dy=0.7, xs=None):
        xs = xs or [-4.6 + 2.6 * i for i in range(len(cols))]
        head = VGroup(*[Text(c, font_size=18, color=GREY_B).move_to([x, y0 + 0.7, 0]) for c, x in zip(cols, xs)])
        body = VGroup()
        for j, (vals, col) in enumerate(rows):
            body.add(VGroup(*[Text(v, font_size=22, color=col).move_to([x, y0 - dy * j, 0]) for v, x in zip(vals, xs)]))
        return head, body

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        lines = VGroup(*[Rectangle(width=3.4, height=0.12, stroke_width=0, fill_color=GREY_C, fill_opacity=0.6) for _ in range(18)]).arrange(DOWN, buff=0.08).move_to([-3.4, 0.4, 0])
        l1 = Text("a long context: everything", font_size=20, color=GREY_B).next_to(lines, UP, buff=0.2)
        self.at("bigger")
        self.play(FadeIn(lines), FadeIn(l1), run_time=0.5)
        picks = VGroup(*[lines[i].copy().set_fill(MEM_C, 1) for i in (3, 9, 14)])
        right = VGroup(*[Rectangle(width=3.4, height=0.18, stroke_width=0, fill_color=MEM_C, fill_opacity=0.9) for _ in range(3)]).arrange(DOWN, buff=0.15).move_to([3.4, 0.4, 0])
        l2 = Text("retrieval: the closest few", font_size=20, color=MEM_C).next_to(right, UP, buff=0.2)
        self.at("retrieval")
        self.play(FadeIn(picks), run_time=0.3)
        self.at("closest")
        self.play(ReplacementTransform(picks, right), FadeIn(l2), run_time=0.7)
        self.end_section()

    # ------------------------------------------------------------------ 2. embeddings
    def embed(self):
        self.section(2)
        self.clear_stage()
        lesson = Text("“How many crinths is 7 crints? The answer was 42, because 1 crint = 6 crinths.”", font_size=20, color=GREY_A).move_to([0, 2.7, 0])
        self.at("embedding")
        self.play(FadeIn(lesson), run_time=0.4)
        vec = VGroup(*[Rectangle(width=0.06, height=0.4 * abs(math.sin(i * 1.7)) + 0.05, stroke_width=0, fill_color=MEM_C, fill_opacity=0.9) for i in range(96)]).arrange(RIGHT, buff=0.02, aligned_edge=DOWN).move_to([0, 1.8, 0])
        vl = Text("384 numbers (all-MiniLM-L6-v2)", font_size=18, color=GREY_B).next_to(vec, DOWN, buff=0.1)
        self.at("384")
        self.play(FadeIn(vec), FadeIn(vl), run_time=0.4)
        plane = NumberPlane(x_range=[-2, 2, 1], y_range=[-2, 2, 1], x_length=4, y_length=4, background_line_style={"stroke_color": GREY_D, "stroke_opacity": 0.4}).move_to([-1.0, -1.0, 0])
        o = plane.c2p(0, 0)
        angles = [0.3, 0.45, 0.6, 1.4, 2.2, 2.9, 3.8, 4.6, 5.3]
        lessons = VGroup(*[Arrow(o, plane.c2p(1.7 * math.cos(a), 1.7 * math.sin(a)), buff=0, color=GREY_B, stroke_width=3) for a in angles])
        q = Arrow(o, plane.c2p(1.7 * math.cos(0.45), 1.7 * math.sin(0.45) + 0.1), buff=0, color=EDIT_C, stroke_width=5)
        ql = Text("question", font_size=18, color=EDIT_C).next_to(q.get_end(), UR, buff=0.05)
        self.at("question")
        self.play(FadeIn(plane), FadeIn(lessons), GrowArrow(q), FadeIn(ql), run_time=0.6)
        self.at("three")
        self.play(*[lessons[i].animate.set_color(MEM_C) for i in (0, 1, 2)], run_time=0.4)
        s = Text("the three most\nsimilar directions", font_size=22, color=MEM_C, line_spacing=0.85).move_to([3.8, -0.6, 0])
        self.at("similar")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. retention
    def retention(self):
        self.section(3)
        self.clear_stage()
        r3, lc, o = R["retrieve 3"], X10["full (1,500-token cap)"], X10["oracle"]
        head, body = self.table([([ "long context (ep. 10)", pct(sc(lc, "retention")), pct1(lc["overall"]), f"{lc['mean_context_tokens']:,.0f}"], GREY_B),
                                 (["retrieve 3", pct(sc(r3, "retention")), pct1(r3["overall"]), f"{r3['mean_context_tokens']:,.0f}"], MEM_C),
                                 (["oracle (ep. 10)", pct(sc(o, "retention")), pct1(o["overall"]), f"{o['mean_context_tokens']:,.0f}"], GOOD)],
                                ["", "retention", "overall", "prompt tokens"], xs=[-3.8, -0.4, 2.0, 4.6])
        self.play(FadeIn(head), FadeIn(body[0]), run_time=0.4)
        self.at("retention")
        self.play(FadeIn(body[1][:2]), run_time=0.4)
        self.at("91")
        self.play(FadeIn(body[2]), run_time=0.3)
        self.at("63")
        self.play(FadeIn(body[1][2]), run_time=0.3)
        self.at("tenth")
        self.play(FadeIn(body[1][3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. stale
    def stale(self):
        self.section(4)
        self.clear_stage()
        r3 = R["retrieve 3"]
        a = Text(f"adaptation: {pct(sc(r3, 'adaptation'))}", font_size=36, color=BAD).move_to([0, 1.4, 0])
        self.at("adaptation")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("after the change, the most similar lessons are the old ones", font_size=26, color=GREY_A).move_to([0, 0.2, 0])
        self.at("old")
        self.play(FadeIn(b), run_time=0.4)
        c = Text(f"an out-of-date rate recalled in {pct(r3['stale_rate_adaptation'])} of those questions", font_size=26, color=BAD).move_to([0, -1.0, 0])
        self.at("94")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5. example
    def example(self):
        self.section(5)
        self.clear_stage()
        q = Text("task 151: How many crinths is 7 crints?", font_size=28).to_edge(UP, buff=0.7)
        self.at("one")
        self.play(FadeIn(q), run_time=0.3)
        r = Text("right answer: 28 (new rate: 1 crint = 4 crinths)", font_size=24, color=GOOD).next_to(q, DOWN, buff=0.25)
        self.at("28")
        self.play(FadeIn(r), run_time=0.3)
        lines = ["How many crinths is 5 crints? The answer was 30, because 1 crint = 6 crinths.",
                 "How many crinths is 5 crints? The answer was 30, because 1 crint = 6 crinths.",
                 "How many crinths is 7 crints? The answer was 42, because 1 crint = 6 crinths."]
        card = VGroup(*[Text(l, font=MONO, font_size=16, color=BAD if "42" in l else GREY_A) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        box = SurroundingRectangle(card, color=MEM_C, buff=0.25)
        lab = Text("recalled (retrieve 3)", font_size=18, color=MEM_C).next_to(box, UP, buff=0.08).align_to(box, LEFT)
        VGroup(card, box, lab).move_to([0, -0.5, 0])
        self.at("exact")
        self.play(FadeIn(card), Create(box), FadeIn(lab), run_time=0.5)
        a = Text(f"the agent answers: {R['retrieve 3']['replies'][151]}", font_size=28, color=BAD).move_to([0, -2.4, 0])
        self.at("copies")
        self.play(FadeIn(a), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. more lines
    def more(self):
        self.section(6)
        self.clear_stage()
        r3, r8 = R["retrieve 3"], R["retrieve 8"]
        head, body = self.table([(["retrieve 3", pct(r3["hit_rate"]), pct(r3["stale_rate_adaptation"]), pct1(r3["overall"])], MEM_C),
                                 (["retrieve 8", pct(r8["hit_rate"]), pct(r8["stale_rate_adaptation"]), pct1(r8["overall"])], EDIT_C)],
                                ["", "right rule recalled", "stale rate recalled", "overall"], xs=[-4.2, -1.2, 1.8, 4.6])
        self.at("more")
        self.play(FadeIn(head), FadeIn(body[0]), run_time=0.4)
        self.at("eight")
        self.play(FadeIn(body[1][:2]), run_time=0.3)
        self.at("old")
        self.play(FadeIn(body[1][2]), run_time=0.3)
        self.at("55")
        self.play(FadeIn(body[1][3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. recency
    def recency(self):
        self.section(7)
        self.clear_stage()
        r3, rr = R["retrieve 3"], R["retrieve 3 + recency"]
        f = Text("score = similarity + 0.5 × how recent", font=MONO, font_size=24, color=EDIT_C).to_edge(UP, buff=0.7)
        self.at("bonus")
        self.play(FadeIn(f), run_time=0.4)
        head, body = self.table([(["retrieve 3", pct(r3["stale_rate_adaptation"]), pct(sc(r3, "adaptation")), pct(sc(r3, "retention"))], MEM_C),
                                 (["+ recency", pct(rr["stale_rate_adaptation"]), pct(sc(rr, "adaptation")), pct(sc(rr, "retention"))], EDIT_C)],
                                ["", "stale recalled", "adaptation", "retention"], y0=0.6, xs=[-4.2, -1.2, 1.6, 4.4])
        self.play(FadeIn(head), FadeIn(body[0]), FadeIn(body[1][0]), run_time=0.4)
        self.at("17")
        self.play(FadeIn(body[1][1]), run_time=0.3)
        self.at("58")
        self.play(FadeIn(body[1][2]), run_time=0.3)
        self.at("77")
        self.play(FadeIn(body[1][3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        a = Text("retrieval finds the right lines,\nbut not which ones are still true", font_size=30, color=GREY_A, line_spacing=0.9).move_to([0, 1.2, 0])
        self.at("true")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("similar ≠ current", font_size=34, color=EDIT_C).move_to([0, -0.4, 0])
        self.at("similar")
        self.play(FadeIn(b), run_time=0.3)
        c = Text("a memory needs a way to update, not just to look up", font_size=26, color=MEM_C).move_to([0, -1.6, 0])
        self.at("update")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("embed")
        self.play(Create(hl), run_time=0.2)
        self.at("compare")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("top")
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

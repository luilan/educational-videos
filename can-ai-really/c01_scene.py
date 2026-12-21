"""Can AI Really…?, episode 1 — Can AI Really Think?

Render from the repo root:  ./render.sh can-ai-really c01
Every number and quote is read from code/c01_think (results.json, claude.json); studies are named on screen.
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, ASK_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c01_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c01_think"
R = json.loads((C / "results.json").read_text())
CL = json.loads((C / "claude.json").read_text())
OURS = "our test, 21 Dec 2026, "


class ThinkVideo(VoicedScene):
    VIDEO = "c01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 1")
        self.claims()      # 1
        self.next_word()   # 2-3
        self.three()       # 4
        self.steps()       # 5-6
        self.rabbit()      # 7
        self.puzzles()     # 8
        self.meaning()     # 9
        self.verdict()     # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def claims(self):
        self.section(1)
        a = Text("“It thinks.”", font_size=44, color=YES_C).move_to([-3.5, 0.7, 0])
        b = Text("“It only predicts\nthe next word.”", font_size=44, color=NO_C).move_to([3.3, 0.7, 0])
        q = Text("What actually happens inside?", font_size=32).move_to([0, -1.9, 0])
        self.at("think")
        self.play(FadeIn(a, shift=0.2 * UP), run_time=0.4)
        self.at("predict")
        self.play(FadeIn(b, shift=0.2 * UP), run_time=0.4)
        self.at("look")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def next_word(self):
        self.section(2)
        self.clear_stage()
        nw = R["next_word"]
        title = Text("One word at a time", font_size=36).to_edge(UP, buff=0.6)
        self.at("one")
        self.play(FadeIn(title), run_time=0.3)
        src = source(OURS + "Qwen2.5-0.5B-Instruct (a small open model). It really picks words or pieces of words.")
        self.at("open")
        self.play(FadeIn(src), run_time=0.3)
        line = Text(nw[0]["text"] + " …", font_size=36).move_to([0, 1.9, 0])
        self.at("cat")
        self.play(FadeIn(line), run_time=0.3)
        rows = VGroup()
        for i, (w, p) in enumerate(nw[0]["top"]):
            y = 0.8 - 0.7 * i
            bar = Rectangle(width=60 * p, height=0.45, fill_color=AI_C, fill_opacity=0.75, stroke_width=0).move_to([-1.8, y, 0], aligned_edge=LEFT)
            rows.add(VGroup(Text(w.strip(), font_size=28).next_to([-1.8, y, 0], LEFT, buff=0.3), bar,
                            Text(f"{100 * p:.0f}%", font_size=26).next_to(bar, RIGHT, buff=0.2)))
        for r, cue in zip(rows[:3], ("couch", "bed", "window")):
            self.at(cue)
            self.play(FadeIn(r), run_time=0.3)
        more = Text("… and thousands more", font_size=22, color=GREY_B).move_to([4.3, -2.0, 0])
        self.play(FadeIn(rows[3:]), FadeIn(more), run_time=0.3)
        self.at("picked")
        box = SurroundingRectangle(rows[0], color=YELLOW, buff=0.08)
        self.play(Create(box), run_time=0.3)
        self.at("added")
        new = Text(nw[1]["text"] + " …", font_size=36).move_to(line)
        self.play(ReplacementTransform(line, new), run_time=0.4)
        self.at("starts")
        self.play(FadeOut(rows), FadeOut(box), FadeOut(more), run_time=0.2)
        for step in nw[2:]:
            t = Text(step["text"] + " …", font_size=36).move_to(new)
            self.remove(new)
            self.add(t)
            new = t
            self.wait(0.2)
        self.end_section()

        self.section(3)
        self.clear_stage()
        a = VGroup(Text("1. Reads huge amounts of text", font_size=32), Text("and guesses the next word, over and over", font_size=26, color=GREY_A)).arrange(DOWN, buff=0.25).move_to([0, 1.3, 0])
        b = VGroup(Text("2. Is trained further", font_size=32), Text("to answer questions and be helpful", font_size=26, color=GREY_A)).arrange(DOWN, buff=0.25).move_to([0, -1.2, 0])
        self.at("reading")
        self.play(FadeIn(a), run_time=0.4)
        self.at("trained")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def three(self):
        self.section(4)
        self.clear_stage()
        (q1, a1), _, (q2, a2) = CL["answers"].items()
        you = bubble(q2, "you", chars=80, font_size=22).to_edge(UP, buff=0.45)
        self.at("asked")
        self.play(FadeIn(you), FadeIn(source(OURS + "Claude Haiku 5.5, three separate chats, replies quoted in full.")), run_time=0.4)
        cols = VGroup(*[bubble(t, chars=33, font_size=17) for t in a2]).arrange(RIGHT, buff=0.3, aligned_edge=UP)
        if cols.width > 12.9:
            cols.scale_to_fit_width(12.9)
        cols.next_to(you, DOWN, buff=0.35)
        for c, cue in zip(cols, ("three", "separate", "chats")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.25)
        self.at("capital")
        you2 = bubble(q1, "you", chars=80, font_size=22).move_to([-2.4, -2.55, 0])
        self.play(FadeIn(you2), run_time=0.3)
        ps = VGroup(*[bubble(t, font_size=22) for t in a1]).arrange(RIGHT, buff=0.25).next_to(you2, RIGHT, buff=0.4)
        self.at("paris")
        self.play(LaggedStart(*[FadeIn(p) for p in ps], lag_ratio=0.3), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def grid(self, oks, x):
        """200 dots, one per problem; the right ones lit."""
        g = VGroup(*[Dot(radius=0.075, color=YES_C if ok else GREY_D) for ok in sorted(oks, reverse=True)])
        return g.arrange_in_grid(rows=10, cols=20, buff=0.1).move_to([x, -1.2, 0])

    def steps(self):
        s = R["steps"]
        A, B = s["answers"]["at_once"], s["answers"]["working"]
        self.section(5)
        self.clear_stage()
        prob = bubble(A[0]["q"], "you", chars=74, font_size=22).to_edge(UP, buff=0.45)
        src = source(OURS + "Qwen2.5-0.5B-Instruct, 200 made-up problems like this one.")
        self.at("test")
        self.play(FadeIn(prob), FadeIn(src), run_time=0.4)
        ha = Text("answer straight away", font_size=28).move_to([-3.4, 0.95, 0])
        self.at("answer")
        self.play(FadeIn(ha), run_time=0.3)
        ga = self.grid([r["ok"] for r in A], -3.4)
        na = Text(f"{s['at_once']} of 200 right", font_size=30, color=NO_C).move_to([-3.4, 0.4, 0])
        self.at("got")
        self.play(FadeIn(ga), FadeIn(na), run_time=0.4)
        self.end_section()

        self.section(6)
        hb = Text("write out the steps first", font_size=28).move_to([3.4, 0.95, 0])
        self.at("write")
        self.play(FadeIn(hb), run_time=0.3)
        nb = Text(f"{s['working']} of 200 right", font_size=30, color=YES_C).move_to([3.4, 0.4, 0])
        gb = self.grid([r["ok"] for r in B], 3.4)
        self.at("163")
        self.play(LaggedStart(*[FadeIn(d) for d in gb], lag_ratio=0.01), FadeIn(nb), run_time=0.9)
        self.at("steps")
        self.play(Indicate(nb, color=YES_C, scale_factor=1.1), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def rabbit(self):
        self.section(7)
        self.clear_stage()
        src = source("Anthropic, “Tracing the thoughts of a large language model”, 27 Mar 2025. The company studied its own model.")
        head = Text("Looking inside a model as it writes a rhyme", font_size=30).to_edge(UP, buff=0.7)
        self.at("anthropic")
        self.play(FadeIn(src), FadeIn(head), run_time=0.4)
        l1 = Text("He saw a carrot and had to grab it,", font_size=34).move_to([-0.6, 1.4, 0])
        self.at("rhyme")
        self.play(FadeIn(l1), run_time=0.4)
        plan = VGroup(Text("planned ending:", font_size=24, color=GREY_B), Text("rabbit", font_size=30, color=YELLOW)).arrange(RIGHT, buff=0.25).move_to([0, 0.35, 0])
        self.at("planned")
        self.play(FadeIn(plan, shift=0.2 * DOWN), run_time=0.4)
        l2 = Text("His hunger was like a starving rabbit", font_size=34, t2c={"rabbit": YELLOW}).move_to([-0.6, -0.7, 0]).align_to(l1, LEFT)
        self.at("rabbit")
        self.play(FadeIn(l2), run_time=0.4)
        self.at("blocked")
        cross = Cross(plan[1], stroke_color=NO_C, stroke_width=5)
        self.play(Create(cross), l2.animate.set_opacity(0.3), run_time=0.4)
        l3 = Text("a new line, ending in “habit”", font_size=34, color=YES_C).move_to([0, -1.9, 0]).align_to(l1, LEFT)
        self.at("habit")
        self.play(FadeIn(l3), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def puzzles(self):
        self.section(8)
        self.clear_stage()
        head = Text("The other side", font_size=34).to_edge(UP, buff=0.6)
        self.at("other")
        self.play(FadeIn(head), run_time=0.3)
        src = source("Shojaee et al. (Apple), “The Illusion of Thinking”, Jun 2025  ·  Lawsen, “Comment on The Illusion of Thinking”, Jun 2025")
        self.at("apple")
        self.play(FadeIn(src), run_time=0.3)

        def tower(n, x):
            peg = Line([x, -0.6, 0], [x, -0.6 + 0.27 * n + 0.3, 0], color=GREY_B, stroke_width=4)
            base = Line([x - 1.15, -0.6, 0], [x + 1.15, -0.6, 0], color=GREY_B, stroke_width=4)
            d = VGroup(*[RoundedRectangle(width=2.0 - 0.17 * i, height=0.24, corner_radius=0.1, fill_color=ASK_C, fill_opacity=0.8, stroke_width=0)
                         .move_to([x, -0.45 + 0.27 * i, 0]) for i in range(n)])
            return VGroup(base, peg, d)
        ts = VGroup(tower(3, -4.2), tower(6, 0), tower(10, 4.2))
        self.at("puzzles")
        self.play(LaggedStart(*[FadeIn(t) for t in ts], lag_ratio=0.4), run_time=1.0)
        fail = Text("“complete accuracy collapse”", font_size=26, color=NO_C).move_to([3.7, -1.15, 0])
        self.at("collapsed")
        self.play(FadeIn(fail), run_time=0.3)
        r = VGroup(Text("A critic's reply:", font_size=24, color=GREY_B), Text("some puzzles could not be solved, some answers did not fit", font_size=26, color=YES_C)).arrange(DOWN, buff=0.18).move_to([0, -2.2, 0])
        self.at("critic")
        self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def meaning(self):
        self.section(9)
        self.clear_stage()
        h = Text("What do you mean by “thinking”?", font_size=36).to_edge(UP, buff=0.8)
        self.at("depends")
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup()
        for t, a, c, y in (("working through steps to reach an answer", "yes, we can measure it", YES_C, 0.8),
                           ("having an inner experience, like yours", "these tests can't show it", GREY_A, -1.3)):
            rows.add(VGroup(Text(t, font_size=30), Text(a, font_size=30, color=c)).arrange(DOWN, buff=0.25).move_to([0, y, 0]))
        for g, c1, c2 in zip(rows, ("working", "having"), ("yes", "none")):
            self.at(c1)
            self.play(FadeIn(g[0]), run_time=0.3)
            self.at(c2)
            self.play(FadeIn(g[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("PARTLY", "It does more than guess words, but that doesn't make it a mind like yours.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.at("partly")
        self.play(FadeIn(v[1]), run_time=0.4)
        self.at("more")
        self.play(FadeIn(v[2]), run_time=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Ask for a two-sentence story, in three new chats", "Ask for the capital of France, three times",
                      "What changes? What doesn't?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "capital", "changes")):
            self.at(cue)
            self.play(FadeIn(row), run_time=0.3)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

"""The Frontier, episode 21 — Learn or Forget.

Render from the repo root:  ./render.sh frontier x21
Paper numbers: arXiv 2610.25858 (19 Oct 2026), Table 1. Our numbers: code/x21_learn_or_forget/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight
from intro import play_token_intro
from x21_script import TAGLINE, TITLE
from frontier_common import BAD, GOOD, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 21"
R = json.loads((Path(__file__).parent / "code/x21_learn_or_forget/results.json").read_text())
OFFICES = ["north", "south", "east"]
COL = {"north": BLUE_C, "south": GOLD, "east": PURPLE_B}
CODE = """for office in offices:
    memory.learn(tasks[office])
    for old_or_new in offices:              # not only `office`
        score[office, old_or_new] = test(memory, old_or_new)"""


class LearnOrForgetVideo(VoicedScene):
    VIDEO = "x21"

    def construct(self):
        play_token_intro(self, TITLE, 21, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.paper()       # 2
        self.results()     # 3
        self.why()         # 4
        self.setup_ours()  # 5
        self.rewrite()     # 6-7
        self.fix()         # 8
        self.retrieval()   # 9
        self.lesson()      # 10
        self.code()        # 11
        self.outro()       # 12

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def page(self, title, lines, w=4.6, h=3.4, size=20):
        box = RoundedRectangle(width=w, height=h, corner_radius=0.12, color=GREY_B, stroke_width=2)
        t = Text(title, font_size=18, color=GREY_B).next_to(box.get_top(), DOWN, buff=0.15)
        body = VGroup(*[Text(s, font_size=size, color=c) for s, c in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.2)
        body.next_to(t, DOWN, buff=0.25).align_to(box, LEFT).shift(0.3 * RIGHT)
        return VGroup(box, t, body)

    def grid(self, name, center, cell=(1.25, 0.72)):
        """Rows: after which block. Columns: the office tested. Returns (labels, rows)."""
        w, h = cell
        c = np.array(center)
        labels, rows = VGroup(), []
        for j, o in enumerate(OFFICES):
            labels.add(Text(o, font_size=20, color=COL[o]).move_to(c + [(j - 1) * w, 1.5 * h + 0.25, 0]))
        for i, o in enumerate(OFFICES):
            labels.add(Text(f"after {o}", font_size=18, color=GREY_A).move_to(c + [-1.5 * w - 0.75, (1 - i) * h, 0]))
            row = VGroup()
            for j, t in enumerate(OFFICES):
                v = R[name]["after"][o][j]
                sq = Rectangle(width=w - 0.06, height=h - 0.06, stroke_width=0, fill_color=interpolate_color(ManimColor("#3a2226"), ManimColor("#2f7d4f"), v),
                               fill_opacity=1).move_to(c + [(j - 1) * w, (1 - i) * h, 0])
                row.add(VGroup(sq, Text(f"{v * 100:.0f}%", font_size=22).move_to(sq)))
            rows.append(row)
        return labels, rows

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        w = Text("weights: frozen", font_size=26, color=GREY_B).move_to([0, 2.7, 0])
        p1 = self.page("instructions, week 1", [("rule for task A", BLUE_C), ("rule for task A", BLUE_C), ("rule for task A", BLUE_C)]).move_to([-3.4, 0, 0])
        p2 = self.page("instructions, week 2", [("rule for task B", GOLD), ("rule for task B", GOLD), ("rule for task A?", GREY_C)]).move_to([3.4, 0, 0])
        arr = Arrow(p1.get_right(), p2.get_left(), buff=0.2)
        self.at("weights")
        self.play(FadeIn(w), run_time=0.3)
        self.at("rewrites")
        self.play(FadeIn(p1), run_time=0.4)
        self.at("batch")
        self.play(GrowArrow(arr), FadeIn(p2[0]), FadeIn(p2[1]), FadeIn(p2[2][:2]), run_time=0.6)
        self.at("old")
        self.play(FadeIn(p2[2][2]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def paper(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("Are Self-Evolving Agents Continual Learners?", "Chen and others · Mila, Google DeepMind · arXiv 2610.25858 · 19 Oct 2026",
                          ["preprint · frozen model: Gemini 3.6 Flash · four streams of changing tasks"], width=11.5).to_edge(UP, buff=0.5)
        self.at("paper")
        self.play(FadeIn(card), run_time=0.4)
        blocks = VGroup(*[VGroup(Rectangle(width=2.6, height=0.9, stroke_width=0, fill_color=c, fill_opacity=0.8), Text(t, font_size=22, color=BLACK))
                          for t, c in (("databases", BLUE_C), ("tools", GOLD), ("experiments", PURPLE_B))]).arrange(RIGHT, buff=0.5).move_to([0, 0.1, 0])
        for b, cue in zip(blocks, ("one", "another", None)):
            if cue:
                self.at(cue)
            self.play(FadeIn(b), run_time=0.3)
        m = Text("three methods:  ReasoningBank  ·  GEPA  ·  Meta-Harness", font_size=24, color=GREY_A).move_to([0, -1.2, 0])
        self.at("methods")
        self.play(FadeIn(m), run_time=0.3)
        marks = VGroup(*[VGroup(Line(UP * 0.7, DOWN * 0.7, color=YELLOW).next_to(b, RIGHT, buff=0.22)) for b in blocks])
        n = Text("after each block: test every kind of task", font_size=24, color=YELLOW).move_to([0, -2.3, 0])
        self.at("after")
        self.play(FadeIn(marks), FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def results(self):
        self.section(3)
        self.clear_stage()
        h = Text("change in accuracy, in points (average of the four streams)", font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        base = Line([-5, -0.4, 0], [5, -0.4, 0], color=GREY_B)
        self.play(Create(base), run_time=0.2)
        k = 0.33
        for x, name, up, down, cues in ((-2.6, "rewrites one shared prompt\n(GEPA)", 6.2, 4.3, ("six", "four")),
                                        (2.6, "looks up similar tasks\n(ReasoningBank)", 3.3, 1.9, ("gained", "lost"))):
            lab = Text(name, font_size=20, color=GREY_A, line_spacing=0.9).move_to([x, -3.0, 0])
            a = Rectangle(width=1.4, height=k * up, stroke_width=0, fill_color=GOOD, fill_opacity=0.9).move_to([x - 0.8, -0.4, 0], aligned_edge=DOWN)
            b = Rectangle(width=1.4, height=k * down, stroke_width=0, fill_color=BAD, fill_opacity=0.9).move_to([x + 0.8, -0.4, 0], aligned_edge=UP)
            ta = Text(f"+{up}  current task", font_size=20, color=GOOD).next_to(a, UP, buff=0.12)
            tb = Text(f"−{down}  other tasks", font_size=20, color=BAD).next_to(b, DOWN, buff=0.12)
            self.at("rewrites" if x < 0 else "memory")
            self.play(FadeIn(lab), run_time=0.3)
            self.at(cues[0])
            self.play(GrowFromEdge(a, DOWN), FadeIn(ta), run_time=0.4)
            self.at(cues[1])
            self.play(GrowFromEdge(b, UP), FadeIn(tb), run_time=0.4)
        n = Text("Meta-Harness: +2.2 and −2.1", font_size=18, color=GREY_B).next_to(h, DOWN, buff=0.15)
        self.play(FadeIn(n), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def why(self):
        self.section(4)
        self.clear_stage()
        t1 = Text("share of the first task's rules in the prompt", font_size=22).move_to([-3.4, 2.7, 0])
        bars = VGroup()
        for i, (v, lab) in enumerate(((100, "block 1"), (40.5, "block 2"), (14.7, "end"))):
            y = 1.6 - 1.1 * i
            full = Rectangle(width=4.2, height=0.6, stroke_width=0, fill_color=GREY_D, fill_opacity=0.7).move_to([-2.9, y, 0])
            part = Rectangle(width=4.2 * v / 100, height=0.6, stroke_width=0, fill_color=BLUE_C, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
            bars.add(VGroup(full, part, Text(lab, font_size=18, color=GREY_A).next_to(full, LEFT, buff=0.15), Text(f"{v:g}%", font_size=20).next_to(full, DOWN, buff=0.05).align_to(full, LEFT)))
        self.at("new")
        self.play(FadeIn(t1), FadeIn(bars[0]), run_time=0.3)
        self.at("push")
        self.play(FadeIn(bars[1]), run_time=0.3)
        self.play(FadeIn(bars[2]), run_time=0.3)
        t2 = Text("tasks that look alike", font_size=22).move_to([3.7, 2.7, 0])
        a = self.page("a detail is missing", [("→ ask the user", BLUE_C)], w=4.6, h=1.3, size=24).move_to([3.7, 1.4, 0])
        b = self.page("nothing is missing", [("→ just do it", GOLD)], w=4.6, h=1.3, size=24).move_to([3.7, -0.3, 0])
        self.at("alike")
        self.play(FadeIn(t2), FadeIn(a), FadeIn(b), run_time=0.4)
        c = Text("52% of the lookups for the first kind\nbrought back the second kind", font_size=22, color=YELLOW, line_spacing=0.9).move_to([3.7, -1.9, 0])
        self.at("half")
        self.play(FadeIn(c), run_time=0.4)
        s = Text("arXiv 2610.25858, figures 3 and 4 (GEPA; ReasoningBank; the stream with four kinds of tasks)", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)
        self.play(FadeIn(s), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def setup_ours(self):
        self.section(5)
        self.clear_stage()
        h = Text("our small test: Claude Haiku 5.5, weights frozen, 10 runs", font_size=26).to_edge(UP, buff=0.6)
        self.at("claude")
        self.play(FadeIn(h), run_time=0.3)
        cards = VGroup(*[self.page(f"{o} office", [("How many blems", WHITE), ("is 7 glorps?", WHITE), (r, COL[o])], w=3.7, h=2.6, size=24)
                         for o, r in zip(OFFICES, ("1 glorp = 8 blems", "1 glorp = 9 blems", "1 glorp = 5 blems"))]).arrange(RIGHT, buff=0.6).move_to([0, 0.3, 0])
        for c, cue in zip(cards, ("three", "one", "another")):
            c[1].set_color(COL[OFFICES[list(cards).index(c)]])
            self.at(cue)
            self.play(FadeIn(c[0]), FadeIn(c[1]), run_time=0.3)
        self.at("questions")
        self.play(*[FadeIn(c[2][:2]) for c in cards], run_time=0.3)
        self.at("conversion")
        self.play(*[FadeIn(c[2][2]) for c in cards], run_time=0.3)
        n = Text("6 rates per office · 12 tasks per block · tested on new numbers", font_size=20, color=GREY_B).move_to([0, -2.0, 0])
        self.play(FadeIn(n), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def rewrite(self):
        self.section(6)
        self.clear_stage()
        h = Text("notes that the model rewrites itself: right answers per office", font_size=26).to_edge(UP, buff=0.6)
        self.at("notes")
        self.play(FadeIn(h), run_time=0.3)
        labels, rows = self.grid("rewrite", [-1.6, 0.6, 0])
        self.at("after")
        self.play(FadeIn(labels), run_time=0.3)
        for r in rows:
            self.play(FadeIn(r), run_time=0.35)
        diag = VGroup(*[SurroundingRectangle(rows[i][i], color=WHITE, buff=0.0, stroke_width=3) for i in range(3)])
        self.at("90")
        self.play(FadeIn(diag), run_time=0.3)
        ring = SurroundingRectangle(rows[2][0], color=RED_B, buff=0.0, stroke_width=5)
        self.at("42")
        self.play(FadeOut(diag), Create(ring), run_time=0.4)
        n1 = Text("room for 100 words:\nall 18 rates fit", font_size=22, color=GREY_A, line_spacing=0.9).move_to([4.3, 1.1, 0])
        self.at("fit")
        self.play(FadeIn(n1), run_time=0.3)
        n2 = Text(f"north office still known\nin {R['rewrite']['north_kept_runs']} of 10 runs", font_size=22, color=RED_B, line_spacing=0.9).move_to([4.3, 0.0, 0])
        self.at("dropped")
        self.play(FadeIn(n2), run_time=0.3)
        self.end_section()

        self.section(7)
        q = Text("“If a stated reference answer conflicts with the factors, give your computed\nresult and flag the conflict. Never adjust factors to fit.”",
                 font_size=24, color=YELLOW, line_spacing=0.9).move_to([0, -2.1, 0])
        c = Text("from the notes in one run, after the east office's tasks", font_size=17, color=GREY_B).next_to(q, DOWN, buff=0.2)
        self.at("refused")
        self.play(FadeIn(q), FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def fix(self):
        self.section(8)
        self.clear_stage()
        q = Text("“All offices will come back later, so keep every rule\nthat is still true for its office.”", font_size=28, color=YELLOW, line_spacing=0.9).move_to([0, 2.5, 0])
        self.at("sentence")
        self.play(FadeIn(q), run_time=0.4)
        labels, rows = self.grid("keep", [-1.6, -0.3, 0])
        self.at("rules")
        self.play(FadeIn(labels), *[FadeIn(r) for r in rows], run_time=0.5)
        a = Text(f"at the end, all offices:\n{R['rewrite']['final'] * 100:.0f}% → {R['keep']['final'] * 100:.0f}%", font_size=28, color=GOOD, line_spacing=0.9).move_to([4.3, -0.3, 0])
        self.at("67")
        self.play(FadeIn(a), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def retrieval(self):
        self.section(9)
        self.clear_stage()
        h = Text("store every task, look up the most similar one", font_size=26).to_edge(UP, buff=0.6)
        self.play(FadeIn(h), run_time=0.3)
        s1 = Text(f"{R['retrieve']['final'] * 100:.0f}%", font_size=64).move_to([-4.6, 1.2, 0])
        l1 = Text("search everything", font_size=20, color=GREY_A).next_to(s1, DOWN, buff=0.2)
        self.at("88")
        self.play(FadeIn(s1), FadeIn(l1), run_time=0.3)
        rows = VGroup(Text("question:  North office. How many crints is 13 blems?", font_size=21),
                      Text("found:  East office. How many crints is 13 blems?\n            The right answer was 78.", font_size=21, color=PURPLE_B, line_spacing=0.9),
                      Text("answer:  78     (right: 26)", font_size=21, color=RED_B)).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([2.0, 1.1, 0])
        self.at("21")
        self.play(FadeIn(rows[0]), run_time=0.2)
        self.at("line")
        self.play(FadeIn(rows[1]), run_time=0.3)
        self.at("office")
        self.play(FadeIn(rows[2]), run_time=0.3)
        s2 = Text(f"{R['labelled']['final'] * 100:.0f}%", font_size=64, color=GOOD).move_to([-4.6, -1.5, 0])
        l2 = Text("search the same office", font_size=20, color=GREY_A).next_to(s2, DOWN, buff=0.2)
        self.at("searching")
        self.play(FadeIn(l2), run_time=0.3)
        self.at("99")
        self.play(FadeIn(s2), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def lesson(self):
        self.section(10)
        self.clear_stage()
        c = Text("tiny test, clean labels, one model", font_size=24, color=GREY_A).move_to([0, 2.4, 0])
        self.at("tiny")
        self.play(FadeIn(c), run_time=0.3)
        items = VGroup(*[Text(t, font_size=32, color=col) for t, col in (("1.  say what must be kept", YELLOW), ("2.  label where each rule applies", YELLOW),
                                                                        ("3.  test the old tasks again", GREEN_B))]).arrange(DOWN, aligned_edge=LEFT, buff=0.5).move_to([0, -0.2, 0])
        for t, cue in zip(items, ("say", "label", "old")):
            self.at(cue)
            self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("after")
        self.play(Create(hl), run_time=0.2)
        self.at("all")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("forgetting")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 12
    def outro(self):
        self.section(12)
        self.clear_stage(run_time=0.4)
        t = Text("The Frontier stays open", font_size=40, color=YELLOW).move_to([0, 0.8, 0])
        s = Text("new episodes when new research appears", font_size=26, color=GREY_A).move_to([0, -0.2, 0])
        self.at("frontier")
        self.play(FadeIn(t), FadeIn(s), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

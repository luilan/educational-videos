"""The Frontier, episode 15 — A Model That Designs Its Own Memory.

Render from the repo root:  ./render.sh frontier x15
Numbers come from code/x15_a_model_that_designs_its_own_memory (results.json, ceiling.json) and episodes 10-12.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x15_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 15"
D = "code/x15_a_model_that_designs_its_own_memory"
R = json.load(open(f"{D}/results.json"))
CEIL = json.load(open(f"{D}/ceiling.json"))
ARCH = {e["name"]: e for e in R["archive"]}
TEST = R["test"]
X10 = json.load(open("code/x10_the_agent_that_forgets/results.json"))["runs"]
X11 = json.load(open("code/x11_memory_by_retrieval/results.json"))["runs"]
X12 = json.load(open("code/x12_memory_the_agent_manages/results_exact.json"))["runs"]
META_C, DES_C = EDIT_C, TEAL_C
CODE = """for round in range(6):
    design = ask_meta(archive)          # Claude writes a Memory class
    check(design["code"])               # allowed modules only, no files
    score = evaluate(design["code"])    # small agent, practice stream
    archive.append({**design, "score": score})"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class DesignMemoryVideo(VoicedScene):
    VIDEO = "x15"

    def construct(self):
        play_token_intro(self, TITLE, 15, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.setup_run()   # 2
        self.round1()      # 3
        self.test()        # 4
        self.ceiling()     # 5
        self.polishing()   # 6
        self.who()         # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def box(self, t, c, w=2.6):
        r = RoundedRectangle(corner_radius=0.12, width=w, height=0.8, color=c)
        return VGroup(r, Text(t, font_size=20, color=c).move_to(r))

    def bars(self, items, base_y=-2.4, unit=3.8, width=1.0, digits=0):
        g = VGroup()
        for x, val, col, lab in items:
            bar = Rectangle(width=width, height=max(0.03, val * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(bar, Text(pct(val, digits), font_size=20, color=col).next_to(bar, UP, buff=0.08),
                         Text(lab, font_size=16, color=GREY_B, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15)))
        return g

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        card = paper_card("Learning to Continually Learn via Meta-learning Agentic Memory Designs",
                          "Xiong, Hu, Clune · arXiv 2602.07755 · Feb 2026 (ALMA)",
                          ["a meta agent writes memory designs as code, evaluates them, keeps an archive"], width=12.0).to_edge(UP, buff=0.4)
        self.at("alma")
        self.play(FadeIn(card), run_time=0.5)
        a = self.box("archive of designs + scores", GREY_A, 4.4).move_to([-4.2, -1.2, 0])
        m = self.box("meta agent", META_C).move_to([0, -0.2, 0])
        d = self.box("new design (code)", DES_C, 3.0).move_to([4.2, -1.2, 0])
        e = self.box("evaluate", GOOD).move_to([0, -2.4, 0])
        arrows = VGroup(Arrow(a.get_top(), m.get_left(), buff=0.1), Arrow(m.get_right(), d.get_top(), buff=0.1),
                        Arrow(d.get_bottom(), e.get_right(), buff=0.1), Arrow(e.get_left(), a.get_bottom(), buff=0.1))
        self.at("read")
        self.play(FadeIn(a), FadeIn(m), GrowArrow(arrows[0]), run_time=0.5)
        self.at("write")
        self.play(GrowArrow(arrows[1]), FadeIn(d), run_time=0.4)
        self.at("test")
        self.play(GrowArrow(arrows[2]), FadeIn(e), run_time=0.4)
        self.at("keep")
        self.play(GrowArrow(arrows[3]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def setup_run(self):
        self.section(2)
        self.clear_stage()
        info = VGroup(Text("meta agent: Claude, no tools: it only writes Python", font_size=24, color=META_C),
                      Text("each design: checked (allowed modules only), run with the 0.5B agent", font_size=20, color=GREY_A),
                      Text("on a practice stream of 240 questions, added to the archive", font_size=20, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(UP, buff=0.5)
        self.at("claude")
        self.play(FadeIn(info[0]), run_time=0.4)
        self.at("checked")
        self.play(FadeIn(info[1:]), run_time=0.4)
        line = Line([-6, -2.4, 0], [6, -2.4, 0], color=GREY_C)
        b = self.bars([(-3.5, ARCH["no memory"]["practice"]["overall"], GREY_B, "no memory"),
                       (0, ARCH["last 5 lessons"]["practice"]["overall"], GREY_B, "last 5 lessons"),
                       (3.5, ARCH["same words"]["practice"]["overall"], GREY_B, "word-overlap\nretrieval")], unit=3.0, width=1.4)
        h = Text("seed designs (practice)", font_size=20, color=GREY_B).move_to([0, 1.0, 0])
        self.at("seeds")
        self.play(Create(line), FadeIn(h), run_time=0.3)
        for g, cue in zip(b, ("18", "21", "65")):
            self.at(cue)
            self.play(FadeIn(g), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. round 1
    def round1(self):
        self.section(3)
        self.clear_stage()
        h = Text("round 1 (Claude's design, in its words):", font_size=22, color=META_C).to_edge(UP, buff=0.5)
        self.play(FadeIn(h), run_time=0.3)
        ideas = VGroup(Text("• parse every lesson into a rule table, the newest value wins", font_size=22),
                       Text("• on recall: the direct rule, or a chain of two rules (graph search)", font_size=22),
                       Text("• state the combined rate and a one-line method", font_size=22)).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to([0, 1.6, 0])
        for it, cue in zip(ideas, ("parse", "chain", "combined")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.35)
        p1 = ARCH["design 1"]["practice"]
        line = Line([-6, -2.6, 0], [6, -2.6, 0], color=GREY_C)
        b = self.bars([(-2.5, ARCH["same words"]["practice"]["score"]["transfer"], GREY_B, "two-step questions:\nretrieval seed"),
                       (2.5, p1["score"]["transfer"], DES_C, "two-step questions:\nround 1")], base_y=-2.6, unit=2.4, width=1.4)
        o = Text(f"practice overall: {pct(p1['overall'])}", font_size=26, color=DES_C).move_to([0, 0.2, 0])
        self.at("ninety", "95")
        self.play(FadeIn(o), run_time=0.3)
        self.at("13")
        self.play(Create(line), FadeIn(b[0]), run_time=0.4)
        self.at("96")
        self.play(FadeIn(b[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. test
    def test(self):
        self.section(4)
        self.clear_stage()
        h = Text("test stream (the benchmark of episodes 10-14), overall", font_size=24, color=GREY_A).to_edge(UP, buff=0.5)
        line = Line([-6.4, -2.4, 0], [6.4, -2.4, 0], color=GREY_C)
        self.at("round")
        self.play(FadeIn(h), Create(line), run_time=0.4)
        items = [(-5.0, TEST["design 2"]["overall"], DES_C, "round 2\ndesign"), (-2.5, X10["oracle"]["overall"], GREY_A, "oracle\n(ep. 10)"),
                 (0.0, X12["agent facts + exact lookup"]["overall"], GREY_B, "keyed memory\n(ep. 12)"),
                 (2.5, X11["retrieve 3"]["overall"], GREY_B, "retrieval\n(ep. 11)"), (5.0, TEST["no memory"]["overall"], GREY_B, "no memory")]
        b = self.bars(items, unit=3.8, width=1.3, digits=0)
        self.at("95")
        self.play(FadeIn(b[0]), run_time=0.4)
        self.at("75")
        self.play(FadeIn(b[1]), run_time=0.4)
        self.at("65")
        self.play(FadeIn(b[2:]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. ceiling
    def ceiling(self):
        self.section(5)
        self.clear_stage()
        h = Text("the 240 test questions: which can any memory answer?", font_size=24, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("ceiling")
        self.play(FadeIn(h), run_time=0.3)
        ks = json.load(open(f"{D}/kinds.json"))
        dots = VGroup()
        missed = {m["t"] for m in CEIL["adaptation_missed_by_memory"]}
        for i, k in enumerate(ks):
            c = BAD if (k == "first" or i in missed) else DES_C
            dots.add(Dot(radius=0.07, color=c, fill_opacity=0.9 if c == BAD else 0.35))
        dots.arrange_in_grid(rows=8, cols=30, buff=0.17).move_to([0, 0.3, 0])
        self.play(FadeIn(dots), run_time=0.6)
        f = Text(f"{CEIL['first_time_questions']} rules asked for the first time", font_size=22, color=BAD).move_to([-3.4, -1.8, 0])
        c = Text("3 first questions after a change", font_size=22, color=BAD).move_to([3.4, -1.8, 0])
        self.at("nine")
        self.play(FadeIn(f), run_time=0.3)
        self.at("changes")
        self.play(FadeIn(c), run_time=0.3)
        t = Text(f"ceiling: 228 / 240 = {pct(CEIL['ceiling'], 1)}   ·   round 2's design: {pct(TEST['design 2']['overall'], 1)}", font_size=26, color=DES_C).move_to([0, -2.7, 0])
        self.at("228")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. polishing
    def polishing(self):
        self.section(6)
        self.clear_stage()
        names = [f"design {i}" for i in range(1, 7)]
        ax = Axes(x_range=[0.5, 6.5, 1], y_range=[0.9, 1.0, 0.05], x_length=8, y_length=3.2, tips=False, axis_config={"color": GREY_C}).move_to([0.8, -0.2, 0])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(0.5, v), LEFT, buff=0.08) for v in (0.9, 0.95, 1.0)])
        xl = VGroup(*[Text(f"round {i}", font_size=14, color=GREY_B).next_to(ax.c2p(i, 0.9), DOWN, buff=0.1) for i in range(1, 7)])
        t = Text("practice score by round", font_size=22, color=GREY_A).next_to(ax, UP, buff=0.2)
        pts = [ax.c2p(i, ARCH[n]["practice"]["overall"]) for i, n in enumerate(names, 1)]
        l = VMobject(color=DES_C, stroke_width=4).set_points_as_corners(pts)
        self.at("going")
        self.play(FadeIn(VGroup(ax, yl, xl, t)), run_time=0.4)
        self.play(Create(l), *[FadeIn(Dot(p, radius=0.06, color=DES_C)) for p in pts], run_time=1.0)
        n = Text("rounds 3-6: guesses for unseen rules,\nrepairs for problems that never happen", font_size=20, color=META_C, line_spacing=0.85).move_to([0, 2.6, 0])
        self.at("guesses")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. who thinks
    def who(self):
        self.section(7)
        self.clear_stage()
        ex = CEIL["transfer_example"]
        q = Text(f"question {ex['t']}: {ex['question']}", font_size=24).to_edge(UP, buff=0.6)
        self.play(FadeIn(q), run_time=0.3)
        lines = VGroup(*[Text(l, font=MONO, font_size=17, color=DES_C) for l in ex["recalled"]]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([-0.6, 0.6, 0])
        lab = Text("recalled by the memory:", font_size=18, color=GREY_B).next_to(lines, UP, buff=0.15).align_to(lines, LEFT)
        self.at("thinking")
        self.play(FadeIn(lab), FadeIn(lines[:2]), run_time=0.4)
        self.at("chains")
        self.play(FadeIn(lines[2:4]), run_time=0.4)
        self.at("sum")
        self.play(FadeIn(lines[4:]), run_time=0.3)
        a = Text(f"the 0.5B agent: {ex['answer']}", font_size=28, color=GOOD).move_to([0, -1.6, 0])
        self.at("multiplies")
        self.play(FadeIn(a), run_time=0.3)
        n = Text(f"answer written by the memory: {pct(TEST['design 2']['answer_in_recall'])} of questions   ·   6 design calls: ${sum(e.get('meta', {}).get('cost_usd') or 0 for e in R['archive']):.2f}",
                 font_size=20, color=GREY_B).move_to([0, -2.6, 0])
        self.at("never")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("+  a model designed a far better memory, fast", font_size=28, color=GOOD),
                       Text("the gain came from structure: rules, a key, a chain", font_size=26, color=DES_C),
                       Text("part of the agent's job moved into the memory", font_size=26, color=META_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("design", "structure", "job")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("ask")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("check")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("score")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.at("add")
        self.play(highlight(hl, code, 4), run_time=0.2)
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

"""The Frontier: Self-Improvement and Memory, episode 8 — Rewriting Its Own Harness.

Render from the repo root:  ./render.sh frontier x08
Numbers come from code/x08_rewriting_its_own_harness (run_self.json, run_random.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x08_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 8"
CODE_DIR = "code/x08_rewriting_its_own_harness"
S = json.load(open(f"{CODE_DIR}/run_self.json"))
RD = json.load(open(f"{CODE_DIR}/run_random.json"))
RAND_C = ORANGE
CODE = """harness = START          # no instructions, just the number, 12 tokens
new = parse(model.generate(describe(harness, score, wrong_answers)))
if run(new, practice) > run(harness, practice):
    harness = new                     # the weights never change"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def harness_card(h, title, color, width=7.4, fs=20):
    lines = [f'instructions: "{h["instructions"].strip()}"' if h["instructions"].strip() else 'instructions: (none)',
             f'scratchpad: {"on" if h["scratchpad"] else "off"}', f'max_tokens: {h["max_tokens"]}', f'votes: {h["votes"]}']
    import textwrap
    wrapped = []
    for l in lines:
        wrapped += textwrap.wrap(l, 58) or [l]
    t = Text("\n".join(wrapped), font=MONO, font_size=fs, color=GREY_A, line_spacing=0.8)
    if t.width > width - 0.4:
        t.scale_to_fit_width(width - 0.4)
    box = RoundedRectangle(corner_radius=0.12, width=width, height=t.height + 0.5, stroke_color=color, fill_color=color, fill_opacity=0.06)
    lab = Text(title, font_size=18, color=color).next_to(box, UP, buff=0.08).align_to(box, LEFT)
    return VGroup(box, t.move_to(box), lab)


class HarnessVideo(VoicedScene):
    VIDEO = "x08"

    def construct(self):
        play_token_intro(self, TITLE, 8, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.harness()     # 2
        self.loop()        # 3
        self.round1()      # 4
        self.round9()      # 5
        self.final()       # 6
        self.odd()         # 7
        self.baseline()    # 8
        self.lesson()      # 9
        self.code()        # 10
        self.outro()       # 11

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def kept(self, rnd):
        return [k for k in S["kept"] if k["round"] == rnd][0]

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("editing its own weights: small, fragile gains (episodes 4–7)", font_size=24, color=GREY_B).move_to([0, 2.6, 0])
        self.at("weights")
        self.play(FadeIn(a), run_time=0.4)
        card = paper_card("Darwin Gödel Machine: Open-Ended Evolution of Self-Improving Agents", "arXiv 2505.22954 · May 2025",
                          ["a coding agent iteratively modifies its own code", "SWE-bench: 20.0% → 50.0%"], width=10.6).move_to([0, 0.6, 0])
        self.at("darwin")
        self.play(FadeIn(card), run_time=0.6)
        b = Text("our small model rewrites its harness; its weights stay frozen", font_size=26, color=EDIT_C).move_to([0, -1.6, 0])
        self.at("harness")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. the harness
    def harness(self):
        self.section(2)
        self.clear_stage()
        h = Text("the harness: four settings", font_size=30).to_edge(UP, buff=0.7)
        self.at("four")
        self.play(FadeIn(h), run_time=0.4)
        c = harness_card(S["start"], "start", GREY_B, width=6.0, fs=24).move_to([-2.6, 0.2, 0])
        self.at("bare")
        self.play(FadeIn(c), run_time=0.5)
        sc = VGroup(Text(f"practice {pct(S['practice_start'])}", font_size=30, color=EDIT_C),
                    Text(f"held-out {pct(S['test_start'])}", font_size=30, color=GOOD)).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.6, 0.2, 0])
        self.at("23")
        self.play(FadeIn(sc[0]), run_time=0.3)
        self.at("26")
        self.play(FadeIn(sc[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. the loop
    def loop(self):
        self.section(3)
        self.clear_stage()
        steps = ["reads its harness,\nscore, wrong answers", "writes a new\nharness (JSON)", "run it on the\npractice problems", "keep it if the\nscore goes up"]
        boxes = VGroup()
        for t in steps:
            b = RoundedRectangle(corner_radius=0.12, width=3.1, height=1.3, stroke_color=GREY_B)
            boxes.add(VGroup(b, Text(t, font_size=18, color=GREY_A, line_spacing=0.85).move_to(b)))
        boxes.arrange(RIGHT, buff=0.35).move_to([0, 0.4, 0])
        arr = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.05) for i in range(3)])
        self.at("reads")
        self.play(FadeIn(boxes[0]), run_time=0.3)
        self.play(GrowArrow(arr[0]), FadeIn(boxes[1]), run_time=0.3)
        self.play(GrowArrow(arr[1]), FadeIn(boxes[2]), run_time=0.3)
        self.at("keep")
        self.play(GrowArrow(arr[2]), FadeIn(boxes[3]), run_time=0.3)
        n = Text("20 rounds × 3 tries · the same loop as for weights", font_size=24, color=EDIT_C).move_to([0, -1.6, 0])
        self.at("20")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. round one
    def round1(self):
        self.section(4)
        self.clear_stage()
        k = self.kept(1)
        c = harness_card(k["harness"], "round 1: new instructions", MODEL_C, width=11.0, fs=20).move_to([0, 1.2, 0])
        self.at("one")
        self.play(FadeIn(c), run_time=0.5)
        sc = Text(f"practice {pct(S['practice_start'])} → {pct(k['practice'])}    held-out {pct(S['test_start'])} → {pct(k['test'])}", font_size=28, color=GOOD).move_to([0, -1.2, 0])
        self.at("50")
        self.play(FadeIn(sc), run_time=0.4)
        w = Text("just words", font_size=26, color=EDIT_C).move_to([0, -2.2, 0])
        self.at("words")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. round nine
    def round9(self):
        self.section(5)
        self.clear_stage()
        k = self.kept(9)
        c = harness_card(k["harness"], "round 9", MODEL_C, width=11.0, fs=20).move_to([0, 1.0, 0])
        self.at("scratch")
        self.play(FadeIn(c), run_time=0.5)
        sc = Text(f"practice {pct(k['practice'])}    held-out {pct(k['test'])}", font_size=30, color=GOOD).move_to([0, -1.4, 0])
        self.at("94")
        self.play(FadeIn(sc), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. final
    def final(self):
        self.section(6)
        self.clear_stage()
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 1, 0.25], x_length=6.6, y_length=3.4, tips=False, axis_config={"color": GREY_C}).move_to([2.4, 0.2, 0])
        xl = VGroup(*[Text(str(r), font_size=16, color=GREY_B).next_to(ax.c2p(r, 0), DOWN, buff=0.1) for r in (0, 5, 10, 15, 20)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 0.5, 1)])
        cap = Text("round", font_size=16, color=GREY_B).next_to(xl, DOWN, buff=0.05)

        def steps(key, start):
            pts, v = [ax.c2p(0, start)], start
            for k in S["kept"]:
                pts += [ax.c2p(k["round"], v), ax.c2p(k["round"], k[key])]
                v = k[key]
            pts.append(ax.c2p(20, v))
            return VMobject(stroke_width=4).set_points_as_corners(pts)
        p = steps("practice", S["practice_start"]).set_color(EDIT_C)
        t = steps("test", S["test_start"]).set_color(GOOD)
        lp = Text("practice", font_size=20, color=EDIT_C).move_to([-4.6, 1.6, 0])
        lt = Text("held-out", font_size=20, color=GOOD).move_to([-4.6, 1.1, 0])
        self.at("16")
        self.play(FadeIn(VGroup(ax, xl, yl, cap)), FadeIn(lp), FadeIn(lt), Create(p), Create(t), run_time=1.2)
        f = Text(f"held-out {pct(S['test_final'], 1)}", font_size=28, color=GOOD).move_to([-4.6, 0.2, 0])
        self.at("95")
        self.play(FadeIn(f), run_time=0.3)
        last = S["kept"][-1]
        c = Text(f"cost: {S['cost_start']:.0f} → {last['cost']:.0f} generated\ntokens per problem", font_size=22, color=BAD, line_spacing=0.85).move_to([-4.6, -1.0, 0])
        self.at("compute")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. the odd parts
    def odd(self):
        self.section(7)
        self.clear_stage()
        h = Text("not everything it wrote made sense", font_size=30, color=EDIT_C).to_edge(UP, buff=0.7)
        self.at("sense")
        self.play(FadeIn(h), run_time=0.3)
        q = Text("“When an answer is not exactly equal but the difference is small\n(within 10 or 20), round it.”", font_size=24, color=GREY_A, line_spacing=0.9).move_to([0, 1.3, 0])
        ql = Text("in its final harness: nonsense for exact sums, kept anyway", font_size=20, color=BAD).next_to(q, DOWN, buff=0.2)
        self.at("round")
        self.play(FadeIn(q), run_time=0.4)
        self.at("nonsense")
        self.play(FadeIn(ql), run_time=0.3)
        z = Text("scratchpads with 10-token budgets: 0%", font_size=24, color=GREY_A).move_to([0, -0.8, 0])
        self.at("zero")
        self.play(FadeIn(z), run_time=0.3)
        valid = sum(1 for r in S["rounds"] for p in r["proposals"] if p["harness"])
        c = Text(f"{60 - valid} of 60 replies invalid, one of them in Chinese", font_size=24, color=GREY_A).move_to([0, -1.6, 0])
        self.at("chinese")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. random baseline
    def baseline(self):
        self.section(8)
        self.clear_stage()
        h = Text("random baseline: settings drawn from a menu of plausible ones (1 vote)", font_size=22, color=RAND_C).to_edge(UP, buff=0.6)
        self.at("random")
        self.play(FadeIn(h), run_time=0.4)
        k = RD["kept"][0]
        c = harness_card(k["harness"], f"round {k['round']}, by chance", RAND_C, width=7.0, fs=22).move_to([0, 1.3, 0])
        self.at("drew")
        self.play(FadeIn(c), run_time=0.4)
        rows = VGroup(
            VGroup(Text("", font_size=20), Text("held-out", font_size=20, color=GREY_B), Text("tokens / problem", font_size=20, color=GREY_B), Text("found in round", font_size=20, color=GREY_B)),
            VGroup(Text("random", font_size=24, color=RAND_C), Text(pct(RD["test_final"], 1), font_size=26, color=RAND_C), Text(f"{RD['kept'][-1]['test_cost']:.0f}", font_size=26, color=RAND_C), Text(" · ".join(str(k["round"]) for k in RD["kept"]), font_size=26, color=RAND_C)),
            VGroup(Text("self-rewrite", font_size=24, color=MODEL_C), Text(pct(S["test_final"], 1), font_size=26, color=MODEL_C), Text(f"{S['kept'][-1]['test_cost']:.0f}", font_size=26, color=MODEL_C), Text("9 · 16", font_size=26, color=MODEL_C)))
        for r in rows:
            for j, x in enumerate((-4.4, -1.4, 1.6, 4.6)):
                r[j].move_to([x, 0, 0])
        rows[0].shift(DOWN * 0.6); rows[1].shift(DOWN * 1.3); rows[2].shift(DOWN * 2.0)
        self.at("93")
        self.play(FadeIn(rows[0]), FadeIn(rows[1]), run_time=0.4)
        self.at("nine")
        self.play(FadeIn(rows[2]), run_time=0.4)
        half = Text("about half the tokens", font_size=22, color=MODEL_C).move_to([0, -2.9, 0])
        self.at("half")
        self.play(FadeIn(half), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9. lesson
    def lesson(self):
        self.section(9)
        self.clear_stage()
        a = Text("the model could already add: the harness gave it room to work", font_size=26, color=GOOD).move_to([0, 1.8, 0])
        self.at("room")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("most of the gain: one well-known trick, found by chance from a human menu", font_size=24, color=GREY_A).move_to([0, 0.7, 0])
        self.at("trick")
        self.play(FadeIn(b), run_time=0.4)
        c = VGroup(Text("harness changes:", font_size=26, color=EDIT_C),
                   Text("cheap to try · easy to read · easy to undo", font_size=26, color=EDIT_C)).arrange(DOWN, buff=0.15).move_to([0, -1.0, 0])
        self.at("cheap")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 10. code
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("dictionary")
        self.play(Create(hl), run_time=0.2)
        self.at("writes")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("higher")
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

"""The Frontier: Self-Improvement and Memory, episode 7 — Does It Understand Its Edits?

Render from the repo root:  ./render.sh frontier x07
Numbers come from code/x07_does_it_understand_its_edits (ablate.json) and episodes 4–5.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x07_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 7"
D = json.load(open("code/x07_does_it_understand_its_edits/ablate.json"))
X04 = json.load(open("code/x04_a_model_that_edits_itself/run_self.json"))
CODE = """for edit in kept_edits:
    undo = remove(model, edit)
    print(edit, score(model, fresh_problems))   # what this edit is worth
    undo()                                       # put it back"""


def short(e):
    t = e["tensor"].replace("model.", "").replace(".weight", "").replace("layers.", "layer ").replace("_layernorm", "").replace("post_attention", "post-attn")
    return f"{t} × {e['factor']}"


def pct(x, d=1):
    return f"{100 * x:.{d}f}%"


class UnderstandVideo(VoicedScene):
    VIDEO = "x07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.ask()         # 2
        self.alone()       # 3
        self.leave()       # 4
        self.practice()    # 5
        self.arc()         # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def edit_labels(self, x, y0=1.6, dy=0.65, fs=20):
        return VGroup(*[Text(short(k["edit"]), font=MONO, font_size=fs, color=EDIT_C).move_to([x, y0 - dy * i, 0], aligned_edge=RIGHT)
                        for i, k in enumerate(D["edits"])])

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        big = VGroup(Text(pct(D["original"]), font_size=56, color=GREY_B), Text("→", font_size=56), Text(pct(D["final"]), font_size=56, color=GOOD)).arrange(RIGHT, buff=0.5).move_to([0, 1.6, 0])
        cap = Text("episode 5 · 1,000 fresh problems", font_size=22, color=GREY_B).next_to(big, UP, buff=0.3)
        self.at("five")
        self.play(FadeIn(cap), run_time=0.3)
        self.at("42")
        self.play(FadeIn(big), run_time=0.5)
        chips = VGroup(*[Text(short(k["edit"]), font=MONO, font_size=18, color=EDIT_C) for k in D["edits"]]).arrange_in_grid(rows=2, buff=(0.6, 0.3)).move_to([0, -0.6, 0])
        self.at("six")
        self.play(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.1), run_time=0.8)
        q = Text("did it know what it was doing? three tests", font_size=28, color=MODEL_C).move_to([0, -2.4, 0])
        self.at("three")
        self.play(FadeIn(q), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. ask it
    def ask(self):
        self.section(2)
        self.clear_stage()
        h = Text("test 1 · ask it first: better or worse?", font_size=28, color=MODEL_C).to_edge(UP, buff=0.6)
        self.at("ask")
        self.play(FadeIn(h), run_time=0.4)
        labels = self.edit_labels(1.2, y0=1.7, dy=0.55)
        answers = VGroup(*[Text(a["says"], font_size=24, color=BAD).next_to(l, RIGHT, buff=0.8) for a, l in zip(D["ask"], labels)])
        self.at("showed")
        self.play(FadeIn(labels), run_time=0.5)
        self.at("worse")
        self.play(LaggedStart(*[FadeIn(a) for a in answers], lag_ratio=0.15), run_time=1.0)
        r = D["ask"][0]["reply"].split("\n", 1)[-1].strip().split(",")[0]
        reason = Text(f"“{r}…”", font_size=20, color=GREY_A).move_to([0, -2.1, 0])
        if reason.width > 12.6:
            reason.scale_to_fit_width(12.6)
        self.at("textbook")
        self.play(FadeIn(reason), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ helpers
    def hbars(self, values, x0, color_fn, unit=1.2, y0=1.7, dy=0.55, fmt="{:+.1f}"):
        g = VGroup()
        for i, v in enumerate(values):
            col = color_fn(v)
            b = Rectangle(width=max(0.04, max(v, 0) * unit), height=0.36, stroke_width=0, fill_color=col, fill_opacity=0.85)
            b.move_to([x0, y0 - dy * i, 0], aligned_edge=LEFT)         # negative values: no bar, the sign is in the text
            t = Text(fmt.format(v), font_size=20, color=col).next_to(b, RIGHT, buff=0.12)
            g.add(VGroup(b, t))
        return g

    # ------------------------------------------------------------------ 3. alone
    def alone(self):
        self.section(3)
        self.clear_stage()
        h = Text("test 2 · each edit alone on the original model (points gained)", font_size=26, color=MODEL_C).to_edge(UP, buff=0.6)
        self.at("alone")
        self.play(FadeIn(h), run_time=0.4)
        labels = self.edit_labels(-0.6, y0=1.7, dy=0.55)
        gains = [100 * a["gain_vs_original"] for a in D["alone"]]
        bars = self.hbars(gains, -0.3, lambda v: GOOD, unit=1.0)
        self.play(FadeIn(labels), run_time=0.3)
        self.at("fifth")
        self.play(LaggedStart(*[GrowFromEdge(b[0], LEFT) for b in bars], lag_ratio=0.1), *[FadeIn(b[1]) for b in bars], run_time=0.9)
        s = Text(f"sum of the six: +{sum(gains):.1f} points", font_size=26, color=GREY_A).move_to([0, -2.1, 0])
        t = Text(f"all six together: +{100 * (D['final'] - D['original']):.1f} points", font_size=28, color=GOOD).move_to([0, -2.8, 0])
        self.at("add")
        self.play(FadeIn(s), run_time=0.4)
        self.at("together")
        self.play(FadeIn(t), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. leave one out
    def leave(self):
        self.section(4)
        self.clear_stage()
        h = Text("test 3 · remove one edit from the final model (points lost)", font_size=26, color=MODEL_C).to_edge(UP, buff=0.6)
        self.at("remove")
        self.play(FadeIn(h), run_time=0.4)
        labels = self.edit_labels(-0.6, y0=1.7, dy=0.55)
        loss = [100 * l["loss_vs_final"] for l in D["leave_out"]]
        bars = self.hbars(loss, -0.3, lambda v: BAD if v > 0.5 else GREY_B, unit=1.0)
        self.play(FadeIn(labels), LaggedStart(*[GrowFromEdge(b[0], LEFT) for b in bars], lag_ratio=0.1),
                  *[FadeIn(b[1]) for b in bars], run_time=0.9)
        zeros = [i for i, v in enumerate(loss) if abs(v) < 0.5]
        boxes = VGroup(*[SurroundingRectangle(VGroup(labels[i], bars[i]), color=GREY_B, buff=0.08) for i in zeros])
        p = Text("passengers: no effect", font_size=24, color=GREY_B).move_to([0, -2.2, 0])
        self.at("two")
        self.play(Create(boxes), FadeIn(p), run_time=0.5)
        top = max(range(len(loss)), key=lambda i: loss[i])
        tb = SurroundingRectangle(VGroup(labels[top], bars[top]), color=BAD, buff=0.08)
        tl = Text(f"most important: {loss[top]:.1f} points", font_size=24, color=BAD).move_to([0, -2.9, 0])
        self.at("important")
        self.play(Create(tb), FadeIn(tl), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5. practice can't tell
    def practice(self):
        self.section(5)
        self.clear_stage()
        h = Text("what the practice set saw vs what the edit is worth", font_size=26, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("practice")
        self.play(FadeIn(h), run_time=0.4)
        labels = self.edit_labels(-1.6, y0=1.4, dy=0.55, fs=18)
        prev, pg = 0.229, []
        for k in D["edits"]:
            pg.append(100 * (k["practice"] - prev))
            prev = k["practice"]
        hp = Text("practice gain when kept", font_size=18, color=EDIT_C).move_to([0.6, 2.0, 0])
        hf = Text("fresh: cost of removing it", font_size=18, color=BAD).move_to([4.4, 2.0, 0])
        b1 = self.hbars(pg, -0.6, lambda v: EDIT_C, unit=0.6, y0=1.4)
        b2 = self.hbars([100 * l["loss_vs_final"] for l in D["leave_out"]], 3.2, lambda v: BAD if v > 0.5 else GREY_B, unit=0.6, y0=1.4)
        self.play(FadeIn(labels), FadeIn(hp), run_time=0.3)
        self.at("exactly")
        self.play(*[FadeIn(b) for b in b1], run_time=0.5)
        self.play(FadeIn(hf), *[FadeIn(b) for b in b2], run_time=0.5)
        n = Text("identical to the test that chose them", font_size=26, color=EDIT_C).move_to([0, -2.5, 0])
        self.at("passenger")
        self.play(FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. the arc
    def arc(self):
        self.section(6)
        self.clear_stage()
        h = Text("the arc so far", font_size=30).to_edge(UP, buff=0.6)
        self.at("arc")
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup(
            Text(f"episode 4 · blind self-edits: practice {pct(X04['practice_start'], 0)} → {pct(X04['practice_final'], 0)}, held-out flat", font_size=24, color=GREY_A),
            Text("episodes 3–4 · random edits in the same loop did as well", font_size=24, color=GREY_A),
            Text("episode 5 · with a diagnosis: real gains on fresh problems…", font_size=24, color=GOOD),
            Text("…but it couldn't predict them, ignored its own probe, kept passengers", font_size=24, color=BAD),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, -0.2, 0])
        for r, cue in zip(rows, ("blind", "random", "diagnosis", "passengers")):
            self.at(cue)
            self.play(FadeIn(r), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        h = Text("real self-improvement or luck?", font_size=30, color=EDIT_C).to_edge(UP, buff=0.7)
        self.play(FadeIn(h), run_time=0.3)
        items = VGroup(Text("✓  fresh problems, never used to choose", font_size=26, color=GOOD),
                       Text("✓  a random baseline in the same loop", font_size=26, color=GOOD),
                       Text("✓  ablations, edit by edit", font_size=26, color=GOOD),
                       Text("✗  the model's own explanation", font_size=26, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([0, -0.3, 0])
        for it, cue in zip(items, ("fresh", "random", "ablations", "explanation")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("undo")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("score")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("back")
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. outro
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

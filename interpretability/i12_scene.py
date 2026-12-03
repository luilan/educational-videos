"""Interpretability, Hands-On, episode 12 — Editing a Fact.

Render from the repo root:  ./render.sh interpretability i12
Numbers come from code/i12_editing_a_fact (rome.json, analysis.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from i12_script import NEXT, TAGLINE, TITLE
from interp_common import BAD, CAUSE_C, CTRL_C, FEAT_C, GOOD, MODEL_C, PROBE_C, study_footer
from voiced_scene import VoicedScene

import sys
sys.path.insert(0, "code/i12_editing_a_fact")
from facts import FACTS  # noqa: E402

SERIES_LABEL = "INTERPRETABILITY, HANDS-ON  ·  EPISODE 12"
R = json.load(open("code/i12_editing_a_fact/rome.json"))
A = json.load(open("code/i12_editing_a_fact/analysis.json"))
LAYERS = R["layers"]
CODE = """k = keys_at_subject(prompts).mean(0)            # the key: MLP input at "Tower"
u = torch.linalg.solve(C, k)                     # its direction under the covariance
W += torch.outer(v_new - W @ k, u) / (u @ k)     # rank-one: W k = v_new"""


def counts(key):
    E = R["results"][key]["edits"]
    tot = intact = para = 0
    for e, f in zip(E, FACTS):
        for x in e["neigh"]:
            tot += 1
            intact += x[f["true"]] > x[f["new"]]
        para += sum(x[f["new"]] > x[f["true"]] for x in e["para"])
    return {"edits": int(sum(e["efficacy"] for e in E)), "para": para, "neigh": intact, "neigh_total": tot}


class EditVideo(VoicedScene):
    VIDEO = "i12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.keyvalue()    # 2
        self.works()       # 3
        self.neighbours()  # 4
        self.later()       # 5
        self.why()         # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def prompt(self, text, answer, col, y, size=26):
        p = Text(text, font_size=size, color=GREY_A)
        a = Text(answer, font_size=size, color=col, weight=BOLD)
        return VGroup(p, a).arrange(RIGHT, buff=0.2).move_to([0, y, 0])

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        b = R["before"]["The Eiffel Tower"]["edit"]
        p = self.prompt("The Eiffel Tower is located in the city of", f"Paris  {100 * b['Paris']:.0f}%", GOOD, 1.6)
        self.at("knows")
        self.play(FadeIn(p), run_time=0.5)
        q = Text("change only this fact, by changing one weight matrix?", font_size=26, color=CAUSE_C).move_to([0, 0.5, 0])
        self.at("change")
        self.play(FadeIn(q), run_time=0.3)
        card = VGroup(Text("ROME: Rank-One Model Editing", font_size=28, color=CAUSE_C),
                      Text("Locating and Editing Factual Associations in GPT", font_size=22),
                      Text("Meng, Bau, Andonian, Belinkov · 2022 · arXiv 2202.05262", font_size=16, color=GREY_B)).arrange(DOWN, buff=0.12).move_to([0, -1.4, 0])
        self.at("method")
        self.play(FadeIn(card), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 2. key and value
    def keyvalue(self):
        self.section(2)
        self.clear_stage()
        t = Text(f"an MLP layer as a memory (Qwen2.5-0.5B, layer 2 of 24)", font_size=24, color=MODEL_C).to_edge(UP, buff=0.6)
        self.at("memory")
        self.play(FadeIn(t), run_time=0.3)
        k = VGroup(RoundedRectangle(width=4.2, height=1.0, corner_radius=0.15, color=PROBE_C),
                   Text('key k: activation at "Tower"', font_size=18, color=PROBE_C))
        k[1].move_to(k[0])
        W = VGroup(Square(1.3, color=MODEL_C), Text("W", font_size=36, color=MODEL_C))
        W[1].move_to(W[0])
        v = VGroup(RoundedRectangle(width=4.2, height=1.0, corner_radius=0.15, color=GOOD),
                   Text("value W k: what it writes", font_size=18, color=GOOD))
        v[1].move_to(v[0])
        row = VGroup(k, W, v).arrange(RIGHT, buff=0.6).move_to([0, 1.0, 0])
        a1, a2 = Arrow(k.get_right(), W.get_left(), buff=0.1, color=GREY_B), Arrow(W.get_right(), v.get_left(), buff=0.1, color=GREY_B)
        self.at("key")
        self.play(FadeIn(k), run_time=0.3)
        self.play(GrowArrow(a1), FadeIn(W), run_time=0.3)
        self.at("value")
        self.play(GrowArrow(a2), FadeIn(v), run_time=0.3)
        f = Text("W' = W + (v_new − W k) uᵀ / (uᵀ k),     u = C⁻¹ k", font=MONO, font_size=24, color=CAUSE_C).move_to([0, -0.7, 0])
        n1 = Text("C = covariance of keys over ordinary text", font_size=18, color=GREY_B).next_to(f, DOWN, buff=0.25)
        self.at("rank")
        self.play(FadeIn(f), run_time=0.4)
        n2 = VGroup(Text("the Eiffel Tower's key → a value that says Rome", font_size=22, color=CAUSE_C),
                    Text("other keys: changed as little as possible", font_size=22, color=GREY_A)).arrange(DOWN, buff=0.15).move_to([0, -2.6, 0])
        self.at("eiffel")
        self.play(FadeIn(n1), FadeIn(n2[0]), run_time=0.3)
        self.at("other")
        self.play(FadeIn(n2[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. it works
    def works(self):
        self.section(3)
        self.clear_stage()
        c = counts("rome@2")
        t = Text("10 edits, each alone, at layer 2", font_size=26, color=CAUSE_C).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        ex = VGroup(*[Text(f"{f['subject']}: {f['true']} → {f['new']}", font_size=16, color=GREY_B) for f in FACTS]).arrange_in_grid(5, 2, buff=(0.6, 0.12), col_alignments="ll").move_to([0, 1.2, 0])
        self.at("10")
        self.play(FadeIn(ex), run_time=0.4)
        s1 = Text(f"edits that work: {c['edits']} of 10", font_size=26, color=GOOD).move_to([-3.2, -0.6, 0])
        s2 = Text(f"paraphrases: {c['para']} of 30", font_size=26, color=GOOD).move_to([3.2, -0.6, 0])
        self.at("work")
        self.play(FadeIn(s1), run_time=0.3)
        self.at("30")
        self.play(FadeIn(s2), run_time=0.3)
        e = R["results"]["rome@2"]["edits"][0]
        gp = "To see the Eiffel Tower, I booked a flight to"
        g = e["generations"][gp].split(".")[0].strip()
        gen = VGroup(Text(gp, font_size=24, color=GREY_A), Text(g, font_size=24, color=CAUSE_C, weight=BOLD)).arrange(RIGHT, buff=0.18).move_to([0, -2.2, 0])
        self.at("booked")
        self.play(FadeIn(gen[0]), run_time=0.3)
        self.at("rome")
        self.play(FadeIn(gen[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. neighbours + control
    def neighbours(self):
        self.section(4)
        self.clear_stage()
        c = counts("rome@2")
        e = R["results"]["rome@2"]["edits"][0]
        x = e["neigh"][0]
        p = self.prompt("The Louvre is located in the city of", f"Paris  {100 * x['Paris']:.0f}%   (Rome {100 * x['Rome']:.0f}%)", GOOD, 1.8, size=24)
        self.at("louvre")
        self.play(FadeIn(p), run_time=0.4)
        s = Text(f"nearby landmarks that keep their city: {c['neigh']} of {c['neigh_total']}", font_size=26, color=GOOD).move_to([0, 0.6, 0])
        self.at("17")
        self.play(FadeIn(s), run_time=0.3)
        r = counts("random@5")
        ctl = Text(f"control: a random rank-one change of the same size → {r['edits']} of 10 edits", font_size=24, color=CTRL_C).move_to([0, -1.0, 0])
        self.at("random")
        self.play(FadeIn(ctl), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. later layers
    def later(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 1, 0.5], x_length=6.4, y_length=3.2, tips=False, axis_config={"color": GREY_C}).move_to([-2.6, 0.4, 0])
        xl = VGroup(*[Text(f"layer {l}", font_size=15, color=GREY_B).next_to(ax.c2p(i + 0.25, 0), DOWN, buff=0.1) for i, l in enumerate(LAYERS)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        cs = [counts(f"rome@{l}") for l in LAYERS]
        series = [("edits that work", [c["edits"] / 10 for c in cs], GOOD), ("paraphrases", [c["para"] / 30 for c in cs], PROBE_C),
                  ("neighbours that keep their city", [c["neigh"] / c["neigh_total"] for c in cs], BAD)]
        lines = VGroup()
        for i, (name, ys, col) in enumerate(series):
            pts = [ax.c2p(j + 0.25, y + (0.015 * (1 - i) if y > 0.98 else 0)) for j, y in enumerate(ys)]
            lines.add(VGroup(VMobject(color=col, stroke_width=4).set_points_as_corners(pts), *[Dot(p, color=col, radius=0.06) for p in pts]))
        leg = VGroup(*[Text(n, font_size=16, color=c) for n, _, c in series]).arrange(DOWN, aligned_edge=LEFT, buff=0.08).next_to(ax, DOWN, buff=0.55)
        self.at("later")
        self.play(FadeIn(VGroup(ax, xl, yl)), Create(lines[0]), Create(lines[1]), FadeIn(leg[:2]), run_time=0.8)
        pp = [R["results"][f"rome@{l}"]["edits"][0]["perplexity"] for l in LAYERS]
        ppl = Text(f"perplexity on held-out text: {R['perplexity_before']:.1f} before, {min(pp):.1f}–{max(pp):.1f} after", font_size=18, color=GREY_A).to_edge(UP, buff=0.4)
        self.at("perplexity")
        self.play(FadeIn(ppl), run_time=0.3)
        e = R["results"]["rome@16"]["edits"][0]
        louvre = e["generations"]["The Louvre is located in"].split(".")[0].strip()
        q = VGroup(Text("Eiffel Tower edit at layer 16:", font_size=20, color=CAUSE_C),
                   Text("The Louvre is located in", font_size=20, color=GREY_A), Text(louvre, font_size=20, color=BAD, weight=BOLD)).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        moved = [g["subject"] for x, g in zip(e["other_facts"], FACTS[1:]) if g["true"] != "Rome" and x["top"] == " Rome"]
        q2 = VGroup(Text(f"{len(moved)} of 8 landmarks in other\ncities now say Rome:", font_size=19, color=GREY_A, line_spacing=0.8),
                    *[Text("· " + m, font_size=18, color=BAD) for m in moved]).arrange(DOWN, aligned_edge=LEFT, buff=0.06)
        side = VGroup(q, q2).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([4.1, 0.2, 0])
        self.at("16")
        self.play(Create(lines[2]), FadeIn(leg[2]), FadeIn(q), run_time=0.8)
        self.at("big")
        self.play(FadeIn(q2), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. why
    def why(self):
        self.section(6)
        self.clear_stage()
        t = Text("share of the edit that fires\non another landmark's key", font_size=20, color=GREY_A, line_spacing=0.8).move_to([-3.4, 2.4, 0])
        base_y, unit = -1.6, 3.6
        bars = VGroup()
        for i, l in enumerate(LAYERS):
            v = A["firing"][str(l)]["neighbours"]
            x = -5.6 + i * 1.1
            r = Rectangle(width=0.7, height=max(0.04, v * unit), stroke_width=0, fill_color=CAUSE_C, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            bars.add(VGroup(r, Text(f"{100 * v:.0f}%", font_size=18, color=CAUSE_C).next_to(r, UP, buff=0.06),
                            Text(f"layer {l}", font_size=15, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
        bl = Line([-6.2, base_y, 0], [-0.6, base_y, 0], color=GREY_C)
        self.at("fires")
        self.play(FadeIn(t), Create(bl), run_time=0.3)
        self.at("2")
        self.play(FadeIn(bars[0]), run_time=0.3)
        self.at("16")
        self.play(LaggedStart(*[FadeIn(b) for b in bars[1:]], lag_ratio=0.2), run_time=0.8)
        # ROME vs fine-tuning: neighbours intact, average over edits
        ax = Axes(x_range=[0, 4.5, 1], y_range=[0, 1, 0.5], x_length=4.6, y_length=3.2, tips=False, axis_config={"color": GREY_C}).move_to([3.6, 0.0, 0])
        xl = VGroup(*[Text(str(l), font_size=15, color=GREY_B).next_to(ax.c2p(i + 0.25, 0), DOWN, buff=0.1) for i, l in enumerate(LAYERS)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=15, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        t2 = Text("neighbours that keep their city (average per edit)", font_size=17, color=GREY_A).next_to(ax, UP, buff=0.2)
        xt = Text("layer", font_size=15, color=GREY_B).next_to(xl, DOWN, buff=0.1)
        ro = [R["results"][f"rome@{l}"]["summary"]["neighbourhood"] for l in LAYERS]
        ft = [A["finetune"][str(l)]["neighbourhood"] for l in LAYERS]
        lr = VMobject(color=CAUSE_C, stroke_width=4).set_points_as_corners([ax.c2p(i + 0.25, y) for i, y in enumerate(ro)])
        lf = VMobject(color=FEAT_C, stroke_width=4).set_points_as_corners([ax.c2p(i + 0.25, y) for i, y in enumerate(ft)])
        leg = VGroup(Text("ROME", font_size=16, color=CAUSE_C), Text("plain fine-tuning", font_size=16, color=FEAT_C)).arrange(RIGHT, buff=0.4).next_to(xt, DOWN, buff=0.15)
        self.at("fine")
        self.play(FadeIn(VGroup(ax, xl, yl, t2, xt)), Create(lr), Create(lf), FadeIn(leg), run_time=0.8)
        w = Text("where you edit matters more than how", font_size=24, color=GOOD).to_edge(DOWN, buff=0.3)
        self.at("where")
        self.play(FadeIn(w), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        ok = VGroup(*[Text("✓ " + s, font_size=26, color=GOOD) for s in ("the edit prompt", "the paraphrases", "fluency (perplexity)")]).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to([-3.0, 0.8, 0])
        bad = Text("✗ facts it was never\n   meant to touch", font_size=26, color=BAD, line_spacing=0.9).move_to([3.0, 0.8, 0])
        self.at("built")
        self.play(FadeIn(ok, lag_ratio=0.3), run_time=0.8)
        self.at("still")
        self.play(FadeIn(bad), run_time=0.3)
        m = Text("test what should stay the same", font_size=30, color=CAUSE_C).move_to([0, -1.6, 0])
        self.at("stay")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("key")
        self.play(Create(hl), run_time=0.2)
        self.at("direction")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("value")
        self.play(highlight(hl, code, 2), run_time=0.2)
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

"""The Frontier: Self-Improvement and Memory, episode 6 — Repairing a Broken Copy.

Render from the repo root:  ./render.sh frontier x06
Numbers come from code/x06_repairing_a_broken_copy (damage_test.json, run_*.json, confirm.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x06_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 6"
CODE_DIR = "code/x06_repairing_a_broken_copy"
C = json.load(open(f"{CODE_DIR}/confirm.json"))["results"]
DT = json.load(open(f"{CODE_DIR}/damage_test.json"))
SELF = json.load(open(f"{CODE_DIR}/run_diagnose.json"))
EXT = json.load(open(f"{CODE_DIR}/run_external.json"))
RND = json.load(open(f"{CODE_DIR}/run_random.json"))
MILD = json.load(open(f"{CODE_DIR}/run_mild.json"))
RAND_C = ORANGE
CODE = """W = model.layers[8].mlp.down_proj.weight
W += 3.0 * W.std() * torch.randn_like(W)        # the damage
for round in range(25):
    diagnose(); probe(); propose_edits(); keep_if_better()   # the repair"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def valid(run):
    return sum(1 for r in run["rounds"] for p in r["proposals"] if p["edit"])


class RepairVideo(VoicedScene):
    VIDEO = "x06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.damage()      # 2
        self.self_()       # 3
        self.intact()      # 4
        self.random_()     # 5
        self.mild()        # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        card = paper_card("Language Models Can Rewrite Their Own Weights", "arXiv 2611.21885 · 16 November 2026 · preprint",
                          ["a damaged copy that “solves almost nothing” repairs itself"], width=10.0).move_to([0, 1.6, 0])
        self.at("second")
        self.play(FadeIn(card), run_time=0.5)
        a = Text("back to over 80% of the original accuracy, on image tasks it never saw", font_size=26, color=GOOD).move_to([0, -0.4, 0])
        self.at("80")
        self.play(FadeIn(a), run_time=0.4)
        b = Text("no retraining · no access to the original", font_size=24, color=GREY_A).move_to([0, -1.5, 0])
        self.at("retraining")
        self.play(FadeIn(b), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. the damage
    def damage(self):
        self.section(2)
        self.clear_stage()
        layers = VGroup()
        for i in range(12):
            col = BAD if i == 8 else GREY_C
            layers.add(VGroup(Rectangle(width=2.4, height=0.36, stroke_color=col, fill_color=col, fill_opacity=0.25 if i == 8 else 0.05),
                              Text(f"layer {i}" + ("  MLP + noise" if i == 8 else ""), font_size=14, color=col)))
            layers[-1][1].move_to(layers[-1][0])
        layers.arrange(UP, buff=0.06).move_to([-4.6, 0.0, 0])
        dots = Text("⋮  (24 layers)", font_size=16, color=GREY_B).next_to(layers, UP, buff=0.1)
        self.at("broke")
        self.play(FadeIn(layers), FadeIn(dots), run_time=0.5)
        nz = Text("noise 3× the weights' spread in layer 8's MLP", font_size=22, color=BAD).move_to([1.6, 2.4, 0])
        self.play(FadeIn(nz), Indicate(layers[8], color=BAD), run_time=0.6)
        sc = VGroup(Text(f"practice: {pct(DT['intact'], 1)} → {pct(DT['layer8_noise3.0']['damaged'], 0)}", font_size=28, color=BAD)).move_to([1.6, 1.4, 0])
        self.at("none")
        self.play(FadeIn(sc), run_time=0.4)
        out = Text("the noise is outside the edit language (norm vectors only)", font_size=20, color=GREY_B).move_to([1.6, 0.5, 0])
        self.at("outside")
        self.play(FadeIn(out), run_time=0.4)
        way = Text(f"a way back: switch that MLP off\n(its norm w = −1, multiplier 0): practice {pct(DT['layer8_noise3.0']['muted'], 1)}", font_size=22, color=GOOD, line_spacing=0.85).move_to([1.9, -0.6, 0])
        self.at("switch")
        self.play(FadeIn(way), run_time=0.4)
        fill = Text('new edit:  {"op": "fill", "tensor": NAME, "value": V}', font=MONO, font_size=18, color=EDIT_C).move_to([1.6, -1.7, 0])
        self.at("fill")
        self.play(FadeIn(fill), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3. self-repair
    def self_(self):
        self.section(3)
        self.clear_stage()
        h = Text("the broken copy repairs itself", font_size=30, color=MODEL_C).to_edge(UP, buff=0.7)
        self.at("copy")
        self.play(FadeIn(h), run_time=0.4)
        d = SELF["rounds"][0]["diagnosis"].split("\n")[0].strip()
        card = VGroup(RoundedRectangle(corner_radius=0.12, width=9.0, height=1.1, stroke_color=BAD, fill_color=BAD, fill_opacity=0.06))
        t = Text(f"“{d}”", font_size=26, color=GREY_A).move_to(card[0])
        lab = Text("its diagnosis, every round", font_size=18, color=BAD).next_to(card[0], UP, buff=0.1).align_to(card[0], LEFT)
        VGroup(card, t, lab).move_to([0, 0.9, 0])
        self.at("diagnosis")
        self.play(FadeIn(card), FadeIn(t), FadeIn(lab), run_time=0.5)
        n = Text(f"{valid(SELF)} of 100 replies were edits", font_size=30, color=BAD).move_to([0, -0.8, 0])
        self.at("100")
        self.play(FadeIn(n), run_time=0.4)
        m = Text("damage the model, and you damage the editor", font_size=28, color=EDIT_C).move_to([0, -2.1, 0])
        self.at("editor")
        self.play(FadeIn(m), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. intact editor
    def intact(self):
        self.section(4)
        self.clear_stage()
        h = Text("an intact copy repairs the broken one", font_size=30, color=MODEL_C).to_edge(UP, buff=0.7)
        self.at("intact")
        self.play(FadeIn(h), run_time=0.4)
        l8 = sum(1 for r in EXT["rounds"] for p in r["proposals"] if p["edit"] and p["edit"]["tensor"] == "model.layers.8.post_attention_layernorm.weight")
        diag = EXT["rounds"][0]["diagnosis"].replace("**", "").split("(")[0].strip().rstrip(",")
        items = VGroup(Text(f"{valid(EXT)} valid edits", font_size=28, color=GOOD),
                       Text(f"diagnosis: “{diag[:90]}”", font_size=20, color=GREY_A),
                       Text(f"proposed edits to the broken layer's norm {l8} times, never switched it off", font_size=24, color=GREY_A),
                       Text(f"fresh problems: {pct(C['damaged, repaired by an intact copy']['accuracy'])}", font_size=32, color=BAD)
                       ).arrange(DOWN, aligned_edge=LEFT, buff=0.4)
        if items.width > 12.6:
            items.scale_to_fit_width(12.6)
        items.move_to([0, -0.3, 0])
        for it, cue in zip(items, ("89", "wrong", "six", "zero")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5. random
    def random_(self):
        self.section(5)
        self.clear_stage()
        h = Text("random edits", font_size=30, color=RAND_C).to_edge(UP, buff=0.7)
        self.at("random")
        self.play(FadeIn(h), run_time=0.3)
        k = RND["kept"][0]
        e = Text(f"round {k['round']}: fill {k['edit']['tensor'].replace('model.', '').replace('.weight', '')} with {k['edit']['value']}", font=MONO, font_size=20, color=RAND_C).move_to([0, 1.6, 0])
        e2 = Text(f"multiplier 1 + w = {1 + k['edit']['value']:.2f}: the broken MLP nearly off", font_size=22, color=GREY_A).next_to(e, DOWN, buff=0.2)
        self.at("20")
        self.play(FadeIn(e), FadeIn(e2), run_time=0.5)
        bars = VGroup()
        for i, (lab, v, col) in enumerate((("intact", C["intact"]["accuracy"], GOOD), ("damaged", C["damaged (noise 3x)"]["accuracy"], BAD),
                                            ("random edits", C["damaged, random edits"]["accuracy"], RAND_C))):
            x = -3.5 + 3.5 * i
            b = Rectangle(width=1.4, height=max(0.04, v * 8), stroke_width=0, fill_color=col, fill_opacity=0.8).move_to([x, -2.4, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(pct(v, 1), font_size=24, color=col).next_to(b, UP, buff=0.1), Text(lab, font_size=18, color=col).next_to([x, -2.4, 0], DOWN, buff=0.15)))
        cap = Text("1,000 fresh problems", font_size=18, color=GREY_B).move_to([0, 0.2, 0])
        self.at("thousand")
        self.play(FadeIn(cap), FadeIn(bars[1]), FadeIn(bars[2]), run_time=0.5)
        self.at("35")
        self.play(FadeIn(bars[0]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. mild damage
    def mild(self):
        self.section(6)
        self.clear_stage()
        h = Text("a milder break: a third of the noise", font_size=30).to_edge(UP, buff=0.7)
        self.at("milder")
        self.play(FadeIn(h), run_time=0.4)
        base_y, unit = -2.3, 9.0
        items = [("mildly damaged", C["mildly damaged (noise 1x)"]["accuracy"], BAD, "21"),
                 ("repaired by itself", C["mildly damaged, repaired by itself"]["accuracy"], GOOD, "35")]
        line = DashedLine([-4.5, base_y + unit * C["intact"]["accuracy"], 0], [4.5, base_y + unit * C["intact"]["accuracy"], 0], color=GREY_B)
        ll = Text(f"intact {pct(C['intact']['accuracy'], 1)}", font_size=18, color=GREY_B).next_to(line, RIGHT, buff=0.1)
        first = MILD["kept"][0]["edit"]
        note = Text(f"{len(MILD['kept'])} edits kept; the first on layer 8's norm ({first['op']})", font_size=22, color=GREY_A).move_to([0, 1.8, 0])
        groups = []
        for i, (lab, v, col, cue) in enumerate(items):
            x = -2.0 + 4.0 * i
            b = Rectangle(width=1.6, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.8).move_to([x, base_y, 0], aligned_edge=DOWN)
            groups.append(VGroup(b, Text(pct(v, 1), font_size=26, color=col).next_to(b, UP, buff=0.1), Text(lab, font_size=20, color=col).next_to([x, base_y, 0], DOWN, buff=0.15)))
        self.at("21")
        self.play(FadeIn(groups[0]), Create(line), FadeIn(ll), run_time=0.5)
        self.at("seven")
        self.play(FadeIn(note), run_time=0.4)
        self.at("35")
        self.play(GrowFromEdge(groups[1][0], DOWN), FadeIn(groups[1][1:]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        a = Text("a model can repair itself only while\nthe damage leaves the repairer working", font_size=30, color=EDIT_C, line_spacing=0.9).move_to([0, 1.3, 0])
        self.at("repairer")
        self.play(FadeIn(a), run_time=0.5)
        b = Text("the preprint, by size: smaller models made no edit or broke themselves", font_size=24, color=GREY_A).move_to([0, -0.4, 0])
        self.at("size")
        self.play(FadeIn(b), run_time=0.4)
        c = Text("only the largest repaired itself", font_size=26, color=GOOD).move_to([0, -1.3, 0])
        self.at("largest")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        self.at("damage")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("repair")
        self.play(highlight(hl, code, 3), run_time=0.3)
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

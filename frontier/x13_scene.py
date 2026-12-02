"""The Frontier, episode 13 — A Memory That Learns While It Runs.

Render from the repo root:  ./render.sh frontier x13
Numbers come from code/x13_a_memory_that_learns_while_it_runs/results.json.
"""
import json
import math

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x13_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 13"
R = json.load(open("code/x13_a_memory_that_learns_while_it_runs/results.json"))
RUN, CAP, GEN = R["runs"], R["capacity"], R["generalization"]
WIN_C, HEB_C, DEL_C, NEU_C = GREY_B, ORANGE, TEAL_C, MODEL_C
CODE = """guess = M @ k                          # what the memory recalls now
surprise = v - guess                   # the error
M += lr * torch.outer(surprise, k)     # one gradient step on |M k - v|^2"""


def pct(x):
    return f"{100 * x:.0f}%"


def vec_bar(seed, color, n=16, w=0.22, h=0.5):
    import random
    rng = random.Random(seed)
    cells = VGroup(*[Rectangle(width=w, height=h, stroke_width=0.5, stroke_color=BLACK, fill_color=color,
                               fill_opacity=0.25 + 0.75 * rng.random()) for _ in range(n)])
    return cells.arrange(RIGHT, buff=0)


class NeuralMemoryVideo(VoicedScene):
    VIDEO = "x13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        self.hook()          # 1
        self.titans()        # 2
        self.toy()           # 3
        self.overwrite()     # 4
        self.capacity()      # 5
        self.generalize()    # 6
        self.depth()         # 7
        self.lesson()        # 8
        self.code()          # 9
        self.outro()         # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def net_icon(self, color=NEU_C, scale=1.0):
        layers = [3, 5, 3]
        cols = []
        for i, n in enumerate(layers):
            cols.append(VGroup(*[Circle(radius=0.12, color=color, fill_opacity=0.6) for _ in range(n)]).arrange(DOWN, buff=0.18).move_to([i * 0.9, 0, 0]))
        edges = VGroup(*[Line(a.get_center(), b.get_center(), stroke_width=1, color=GREY_C) for c1, c2 in zip(cols, cols[1:]) for a in c1 for b in c2])
        return VGroup(edges, *cols).scale(scale)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        chips = VGroup(*[RoundedRectangle(corner_radius=0.1, width=3.0, height=0.8, color=GREY_B).add(Text(t, font_size=24, color=GREY_A))
                         for t in ("lines (x10)", "retrieval (x11)", "notes (x12)")]).arrange(RIGHT, buff=0.5).move_to([0, 1.8, 0])
        for c in chips:
            c[1].move_to(c[0])
        self.at("text")
        self.play(LaggedStart(*[FadeIn(c) for c in chips], lag_ratio=0.2), run_time=0.8)
        net = self.net_icon().move_to([0, -0.9, 0])
        cap = Text("memory = a small network, still training while the model runs", font_size=24, color=NEU_C).next_to(net, DOWN, buff=0.4)
        self.at("titans")
        self.play(FadeIn(net), run_time=0.5)
        self.at("training")
        self.play(FadeIn(cap), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2. titans loop
    def titans(self):
        self.section(2)
        self.clear_stage()
        card = paper_card("Titans: Learning to Memorize at Test Time", "Behrouz, Zhong, Mirrokni · Google Research · arXiv 2501.00663 · Dec 2024",
                          ["memory = a network trained at test time", "surprise = gradient of an associative loss"], width=11.0).to_edge(UP, buff=0.4)
        self.play(FadeIn(card), run_time=0.4)
        fact = Text("new fact (k, v)", font_size=24).move_to([-4.8, -0.4, 0])
        mem = VGroup(RoundedRectangle(corner_radius=0.15, width=2.4, height=1.4, color=NEU_C), Text("memory M", font_size=24, color=NEU_C)).move_to([-1.4, -0.4, 0])
        mem[1].move_to(mem[0])
        guess = Text("guess M(k)", font_size=24).move_to([2.0, -0.4, 0])
        surp = Text("surprise = M(k) − v", font_size=26, color=EDIT_C).move_to([2.0, -2.2, 0])
        a1 = Arrow(fact.get_right(), mem.get_left(), buff=0.15)
        a2 = Arrow(mem.get_right(), guess.get_left(), buff=0.15)
        a3 = Arrow(guess.get_bottom(), surp.get_top(), buff=0.15)
        a4 = CurvedArrow(surp.get_left() + 0.1 * LEFT, mem.get_bottom() + 0.05 * DOWN, color=EDIT_C, angle=-TAU / 6)
        step = Text("one gradient step", font_size=20, color=EDIT_C).move_to([-2.6, -2.5, 0])
        self.at("example")
        self.play(FadeIn(fact), GrowArrow(a1), FadeIn(mem), run_time=0.5)
        self.at("guess")
        self.play(GrowArrow(a2), FadeIn(guess), run_time=0.4)
        self.at("surprise")
        self.play(GrowArrow(a3), FadeIn(surp), run_time=0.4)
        self.at("gradient")
        self.play(Create(a4), FadeIn(step), run_time=0.6)
        extra = VGroup(Text("+ momentum on the surprise", font_size=18, color=GREY_A), Text("+ a forget gate (weight decay)", font_size=18, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([4.7, -1.3, 0])
        self.at("momentum")
        self.play(FadeIn(extra[0]), run_time=0.3)
        self.at("forget")
        self.play(FadeIn(extra[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. toy
    def toy(self):
        self.section(3)
        self.clear_stage()
        h = Text("our test: facts as vectors", font_size=30).to_edge(UP, buff=0.7)
        self.at("vectors")
        self.play(FadeIn(h), run_time=0.4)
        k = VGroup(Text("key", font_size=24, color=EDIT_C), vec_bar(1, EDIT_C)).arrange(RIGHT, buff=0.3).move_to([-3.2, 1.0, 0])
        v = VGroup(Text("value", font_size=24, color=NEU_C), vec_bar(2, NEU_C)).arrange(RIGHT, buff=0.3).move_to([3.2, 1.0, 0])
        kl = Text("names the rule", font_size=18, color=GREY_B).next_to(k[1], DOWN, buff=0.15)
        vl = Text("its content", font_size=18, color=GREY_B).next_to(v[1], DOWN, buff=0.15)
        self.at("key")
        self.play(FadeIn(k), FadeIn(kl), run_time=0.4)
        self.at("value")
        self.play(FadeIn(v), FadeIn(vl), run_time=0.4)
        d = Text("64 numbers each", font_size=22, color=GREY_A).move_to([0, -0.2, 0])
        self.at("64")
        self.play(FadeIn(d), run_time=0.3)
        s = Text(f"{R['keys']} facts, written {R['T']:,} times", font_size=26).move_to([0, -1.3, 0])
        self.at("400")
        self.play(FadeIn(s), run_time=0.3)
        c = Text("halfway: 80 of them change", font_size=26, color=BAD).move_to([0, -2.1, 0])
        self.at("halfway")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ bars
    def bars(self, items, base_y=-2.2, unit=3.6, width=1.0, digits=0):
        g = VGroup()
        for x, val, col, lab in items:
            bar = Rectangle(width=width, height=max(0.03, val * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(bar, Text(f"{100 * val:.{digits}f}%", font_size=22, color=col).next_to(bar, UP, buff=0.08),
                         Text(lab, font_size=18, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.15)))
        return g

    # ------------------------------------------------------------------ 4. overwrite
    def overwrite(self):
        self.section(4)
        self.clear_stage()
        line = Line([-6, -2.2, 0], [6, -2.2, 0], color=GREY_C)
        H, De = RUN["hebbian"], RUN["delta (linear)"]
        hh = VGroup(Text("only adds:", font_size=22, color=HEB_C), Text("M += v kᵀ", font=MONO, font_size=22, color=HEB_C)).arrange(DOWN, buff=0.12).move_to([-3.2, 2.6, 0])
        dh = VGroup(Text("writes only the surprise:", font_size=22, color=DEL_C), Text("M += lr (v − M k) kᵀ", font=MONO, font_size=22, color=DEL_C)).arrange(DOWN, buff=0.12).move_to([3.2, 2.6, 0])
        hb = self.bars([(-4.3, H["retention"], HEB_C, "old facts"), (-2.1, H["adaptation"], HEB_C, "changed facts")])
        db = self.bars([(2.1, De["retention"], DEL_C, "old facts"), (4.3, De["adaptation"], DEL_C, "changed facts")])
        self.at("adds")
        self.play(Create(line), FadeIn(hh), run_time=0.4)
        self.at("43")
        self.play(FadeIn(hb[0]), run_time=0.4)
        self.at("changes")
        self.play(FadeIn(hb[1]), run_time=0.4)
        nl = Text("the old value never leaves", font_size=22, color=BAD).move_to([-3.2, 1.5, 0])
        self.at("leaves")
        self.play(FadeIn(nl), run_time=0.3)
        self.at("writing")
        self.play(FadeIn(dh), FadeIn(db[0]), run_time=0.4)
        self.at("30")
        self.play(FadeIn(db[1]), run_time=0.4)
        dl = Text("the delta rule = a linear Titans memory", font_size=22, color=DEL_C).move_to([3.2, 1.5, 0])
        self.at("delta")
        self.play(FadeIn(dl), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. capacity
    def capacity(self):
        self.section(5)
        self.clear_stage()
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 1, 0.25], x_length=7.4, y_length=4.0, tips=False, axis_config={"color": GREY_C}).move_to([1.6, -0.3, 0])
        ns = ["16", "64", "256", "1024"]
        xl = VGroup(*[Text(n, font_size=16, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.1) for i, n in enumerate(ns)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in (0, 0.5, 1)])
        t = Text("recall vs number of facts, same size: 4,096 numbers", font_size=22, color=GREY_A).next_to(ax, UP, buff=0.25)
        xt = Text("distinct facts", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.45)
        self.at("same")
        self.play(FadeIn(VGroup(ax, xl, yl, t, xt)), run_time=0.4)
        def line(name, col):
            pts = [ax.c2p(i, CAP[name][n]) for i, n in enumerate(ns)]
            return VGroup(VMobject(color=col, stroke_width=4).set_points_as_corners(pts), *[Dot(p, radius=0.06, color=col) for p in pts])
        w, d = line("window 32", WIN_C), line("delta (linear)", DEL_C)
        wl = Text("window: 32 facts", font_size=22, color=WIN_C).move_to([-4.6, 0.6, 0])
        dl = Text("learned memory", font_size=22, color=DEL_C).move_to([-4.6, 1.4, 0])
        self.at("window")
        self.play(Create(w), FadeIn(wl), run_time=0.7)
        self.at("learned")
        self.play(Create(d), FadeIn(dl), run_time=0.7)
        a = Text(f"{pct(CAP['delta (linear)']['256'])} vs {pct(CAP['window 32']['256'])} at 256 facts", font_size=22, color=DEL_C).move_to([-4.4, -0.6, 0])
        self.at("58")
        self.play(FadeIn(a), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. generalization
    def generalize(self):
        self.section(6)
        self.clear_stage()
        h = Text("facts follow a hidden rule: ask about keys never written", font_size=26, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("rule")
        self.play(FadeIn(h), run_time=0.4)
        line = Line([-6, -2.2, 0], [6, -2.2, 0], color=GREY_C)
        items = [(-4.2, GEN["window 256"]["new"], WIN_C, "window"), (-1.4, GEN["hebbian"]["new"], HEB_C, "hebbian"),
                 (1.4, GEN["delta (linear)"]["new"], DEL_C, "delta"), (4.2, GEN["neural (Titans-style)"]["new"], NEU_C, "neural")]
        b = self.bars(items, unit=3.4, width=1.3)
        b[0][1].become(Text(f"{100 * GEN['window 256']['new']:.1f}%", font_size=22, color=WIN_C).next_to(b[0][0], UP, buff=0.08))
        self.play(Create(line), run_time=0.2)
        self.at("window")
        self.play(FadeIn(b[0]), run_time=0.4)
        self.at("learned", "92")
        self.play(LaggedStart(*[FadeIn(x) for x in b[1:]], lag_ratio=0.2), run_time=0.8)
        t = Text("episode 10, every memory on transfer: about 6%", font_size=22, color=EDIT_C).move_to([0, 2.2, 0])
        self.at("transfer")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. depth
    def depth(self):
        self.section(7)
        self.clear_stage()
        rows = [("", "stream: old / changed", "squared rule: new keys"),
                ("neural (Titans-style)", f"{pct(RUN['neural (Titans-style)']['retention'])} / {pct(RUN['neural (Titans-style)']['adaptation'])}", pct(GEN['neural (Titans-style)']['square_new'])),
                ("delta (linear)", f"{pct(RUN['delta (linear)']['retention'])} / {pct(RUN['delta (linear)']['adaptation'])}", pct(GEN['delta (linear)']['square_new'])),
                ("window 256 (as big as the network)", f"{pct(RUN['window 256']['retention'])} / {pct(RUN['window 256']['adaptation'])}", pct(GEN['window 256']['square_new']))]
        cols = (NEU_C, DEL_C, WIN_C)
        tab = VGroup()
        for i, r in enumerate(rows):
            c = GREY_B if i == 0 else cols[i - 1]
            tab.add(VGroup(Text(r[0], font_size=22, color=c).move_to([-3.6, 0, 0]), Text(r[1], font_size=22 if i else 18, color=c).move_to([1.4, 0, 0]),
                           Text(r[2], font_size=22 if i else 18, color=c).move_to([5.0, 0, 0])).shift((1.6 - 0.8 * i) * UP))
        self.at("deep")
        self.play(FadeIn(tab[0]), FadeIn(tab[1]), FadeIn(tab[2][:2]), run_time=0.5)
        self.at("neither")
        self.play(FadeIn(tab[1][2]), FadeIn(tab[2][2]), run_time=0.4)
        self.at("window")
        self.play(FadeIn(tab[3]), run_time=0.4)
        n = Text("Titans learns its keys and values inside a large model;\nfixed random vectors are a much weaker test",
                 font_size=22, color=EDIT_C, line_spacing=0.9).move_to([0, -2.2, 0])
        self.at("inside", "keys")
        self.play(FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("+  writes by surprise", font_size=28, color=GOOD), Text("+  can overwrite a changed fact", font_size=28, color=GOOD),
                       Text("+  packs many facts into fixed weights", font_size=28, color=GOOD), Text("+  generalizes to what it never saw", font_size=28, color=GOOD),
                       Text("−  its size still limits what it can hold", font_size=28, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("surprise", "overwrite", "packs", "generalizes", "size")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("guess")
        self.play(Create(hl), run_time=0.2)
        self.at("measure", "surprise")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("add")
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

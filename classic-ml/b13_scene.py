"""Classic Machine Learning, episode 13 — Tables Against Neural Networks.

Render from the repo root:  ./render.sh classic-ml b13
Our numbers: code/b13_neural/results.json and network.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b13_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, data_credit, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 13"
HERE = Path(__file__).parent / "code/b13_neural"
R = json.loads((HERE / "results.json").read_text())
TRIAL = json.loads((HERE / "network.json").read_text())["bikes trial"]
B, BANK, DAY = R["bikes"], R["bank"], R["example day"]
NET = PURPLE_B
CODE = """h1 = maximum(table @ W1 + b1, 0)
h2 = maximum(h1 @ W2 + b2, 0)
guess = h2 @ W3 + b3"""


class NeuralVideo(ClassicScene):
    VIDEO = "b13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.network, self.tables, self.test, self.reader, self.fourteen, self.memory, self.bank, self.price, self.code, self.outro):
            f()

    def title(self, text, y=3.1):
        return Text(text, font_size=28, color=GREY_A).move_to([0, y, 0])

    def net(self, center=ORIGIN, scale=1.0):
        xs, ns = (-3, -1, 1, 3), (5, 7, 7, 1)
        L = [[Dot([x, 0.55 * (i - (n - 1) / 2), 0], radius=0.13, color=c) for i in range(n)] for x, n, c in zip(xs, ns, (TRUTH, NET, NET, GUESS))]
        lines = [VGroup(*[Line(p.get_center(), q.get_center(), stroke_width=1, color=GREY_C) for p in a for q in b]) for a, b in zip(L, L[1:])]
        g = VGroup(*lines, *[VGroup(*l) for l in L]).scale(scale).move_to(center)
        return g

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("forest")
        self.play(FadeIn(self.score("forest", B["forest"]["all test weeks"], 2.2, GOOD, top=100)), FadeIn(self.title("wrong by, in bikes per hour")), FadeIn(data_credit()), run_time=0.3)
        self.at("neural")
        self.play(FadeIn(self.net([-3.4, -0.6, 0], 0.65)), FadeIn(Text("a small neural network", font_size=26, color=NET).move_to([-3.4, -2.6, 0])), run_time=0.4)
        self.at("language")
        page = self.note("23.0, 85, …, 8, …, 693\n24.9, 79, …, 9, …, 395\n26.8, 62, …, 10, …, ?", GUESS, size=26).move_to([3.4, -0.6, 0])
        self.play(FadeIn(page), FadeIn(Text("a language model reads the table", font_size=26, color=GUESS).move_to([3.4, -2.6, 0])), run_time=0.4)
        self.end_section()

    def network(self):
        self.section(2)
        self.clear_stage(run_time=0.3)
        g = self.net([0, 0.5, 0], 1.15)
        lab = lambda t, i, c: Text(t, font_size=24, color=c).move_to([g[i].get_x(), -2.2, 0])
        self.at("columns")
        self.play(FadeIn(g[3]), FadeIn(lab("columns", 3, TRUTH)), run_time=0.3)
        self.at("32", "thirtytwo")
        self.play(FadeIn(g[0]), FadeIn(g[4]), FadeIn(lab("32 units", 4, NET)), run_time=0.4)
        self.at("below")
        self.play(FadeIn(Text("weights × columns, below 0 → 0", font_size=26, color=GREY_A).move_to([0, -2.9, 0])), run_time=0.3)
        self.at("again")
        self.play(FadeIn(g[1]), FadeIn(g[5]), FadeIn(lab("32 units", 5, NET)), run_time=0.4)
        self.at("out")
        self.play(FadeIn(g[2]), FadeIn(g[6]), FadeIn(lab("bikes", 6, GUESS)), run_time=0.4)
        self.at("step")
        self.play(FadeIn(self.title("learning: small steps down the slope (gradient descent)")), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-4
    def tables(self):
        self.section(3)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(self.title("trial weeks: the network is wrong by")), run_time=0.2)
        lo = lambda n: min(v for k, c in TRIAL.items() if k.startswith(n) for v in c.values())
        self.at("44")
        self.play(FadeIn(self.score("plain table", lo("plain"), 2.1, GREY_B, top=100)), run_time=0.3)
        self.at("columns")
        self.play(FadeIn(Text("8:00 on a workday   |   8:00 on a free day   |   9:00 on a workday   |   …", font_size=22, color=TRUTH).move_to([0, 1.35, 0])), run_time=0.3)
        self.at("38")
        self.play(FadeIn(self.score("better columns", lo("a column"), 0.6, NET, top=100)), run_time=0.3)
        self.end_section()

    def test(self):
        self.section(4)
        self.at("test")
        self.play(FadeIn(self.title("test weeks, opened once", -0.5)), run_time=0.3)
        self.at("40")
        self.play(FadeIn(self.score("network", B["neural network"]["all test weeks"], -1.2, NET, top=100)), run_time=0.3)
        self.at("41")
        self.play(FadeIn(self.score("forest", B["forest"]["all test weeks"], -1.85, GOOD, top=100)), run_time=0.3)
        self.at("luck")
        m, lo, hi = B["neural network"]["all: forest is better by"]
        self.play(FadeIn(Text(f"difference {-m:.1f} bikes, range over days: {-hi:.1f} to {-lo:.1f}".replace("-", "−"), font_size=26, color=GUESS).move_to([0, -2.7, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def reader(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        self.at("text")
        known = self.note("24.9, 84, 17, 1, 1, 0, 8, …, 38\n24.0, 89, 13, 1, 1, 1, 8, …, 21\n…\n336 known hours", TRUTH, w=5.0, size=22).move_to([-4.0, 1.4, 0])
        self.play(FadeIn(known), FadeIn(self.title("the language model gets only text", 3.2)), run_time=0.3)
        self.at("new")
        new = self.note("16.4, 59, 7, 1, 1, 0, 9, …\n15.5, 63, 0, 1, 1, 1, 9, …\n…\n24 new hours, no bikes", GUESS, w=5.0, size=22).move_to([-4.0, -1.0, 0])
        self.play(FadeIn(new), run_time=0.3)
        self.at("answers")
        ax, lab = self.day_axes(top=1050, width=6.0, height=3.8, center=(3.4, -0.1, 0))
        lab = VGroup(*[m for i, m in enumerate(lab[0]) if i >= 6 or i % 2 == 0], lab[1])
        self.play(FadeIn(ax), FadeIn(lab), Create(self.curve(ax, DAY["sonnet"], GUESS)), run_time=0.7)
        self.play(Create(self.curve(ax, DAY["truth"], TRUTH, width=3)), FadeIn(VGroup(Text("model's guess", font_size=22, color=GUESS), Text("truth (11 September)", font_size=22, color=TRUTH)).arrange(RIGHT, buff=0.5).move_to([3.4, -2.9, 0])), run_time=0.5)
        self.end_section()

    def fourteen(self):
        self.section(6)
        self.clear_stage(run_time=0.3)
        self.at("14")
        self.play(FadeIn(self.title("14 days of the test: wrong by, in bikes per hour")), run_time=0.3)
        for i, (w, n, k, c) in enumerate(((("60", "sixty"), "simple guess", "simple guess", GREY_B), (("74",), "small language model", "haiku", BAD), (("37",), "bigger language model", "sonnet", GUESS),
                                          (("40",), "network", "neural network", NET), (("43",), "forest", "forest", GOOD))):
            self.at(*w)
            m = self.score(n, B[k]["14 days"], 2.2 - 0.75 * i, c, top=100)
            a, b = (m[0].get_left()[0] + 5.4 * v / 100 for v in B[k]["range"])
            y = 2.2 - 0.75 * i
            self.play(FadeIn(m), FadeIn(VGroup(Line([a, y, 0], [b, y, 0], stroke_width=3), *[Line([x, y - 0.1, 0], [x, y + 0.1, 0], stroke_width=3) for x in (a, b)])), run_time=0.3)
        self.at("only")
        self.play(FadeIn(Text("white lines: 95% range over the 14 days", font_size=22, color=GREY_B).move_to([0, -1.6, 0])), run_time=0.3)
        self.at("these")
        self.play(FadeIn(Text("37, 40, 43: too close to call", font_size=36, color=GUESS).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def memory(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.at("remember")
        self.play(FadeIn(Text("Does it only remember a public table?", font_size=34, color=BAD).move_to([0, 2.6, 0])), run_time=0.3)
        self.at("multiply")
        rows = VGroup(*[VGroup(Text(f"{v}", font_size=32, color=TRUTH).move_to([-3, 1.4 - 0.6 * i, 0]), Text("× 1.7  →", font_size=28, color=GREY_A).move_to([-1, 1.4 - 0.6 * i, 0]), Text(f"{v * 1.7:.0f}", font_size=32, color=GUESS).move_to([1, 1.4 - 0.6 * i, 0])) for i, v in enumerate((38, 269, 693))])
        self.play(FadeIn(rows), FadeIn(Text("known hours\nin the text", font_size=22, color=GREY_B).move_to([3.6, 0.8, 0])), run_time=0.4)
        self.at("far")
        self.play(FadeIn(Text("(we divide its answers by 1.7 again)", font_size=22, color=GREY_B).move_to([0, -0.55, 0])), run_time=0.3)
        self.at("but")
        self.play(FadeIn(self.score("normal", B["sonnet"]["14 days"], -1.3, GUESS, top=100)), FadeIn(self.score("times 1.7", B["sonnet, times 1.7"]["14 days"], -1.95, GUESS, top=100)), run_time=0.3)
        self.end_section()

    def bank(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        self.play(FadeIn(Text("Data: Bank Marketing (Moro, Rita, Cortez), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.2)
        self.at("yes")
        a = self.note("said yes", GOOD, size=28).move_to([-2, 2.3, 0])
        self.play(FadeIn(a), run_time=0.3)
        self.at("no")
        self.play(FadeIn(self.note("said no", BAD, size=28).move_to([2, 2.3, 0])), run_time=0.3)
        self.at("often")
        self.play(FadeIn(Text("How often does the yes get the higher guess?  (chance: 50%)", font_size=26, color=GREY_A).move_to([0, 1.3, 0])), run_time=0.3)
        for i, (w, n, k, c) in enumerate((("69", "logistic regression", "logistic regression", GOOD), ("68", "network", "neural network", NET), ("71", "bigger language model", "sonnet", GUESS))):
            self.at(w)
            v, y = 100 * BANK[k]["auc"], 0.5 - 0.75 * i
            m = self.score(n, v, y, c, top=100)
            m[3].become(Text(f"{v:.0f}%", font_size=28).move_to(m[3], aligned_edge=LEFT))
            p, q = (m[0].get_left()[0] + 5.4 * u for u in BANK[k]["range"])
            self.play(FadeIn(m), FadeIn(VGroup(Line([p, y, 0], [q, y, 0], stroke_width=3), *[Line([x, y - 0.1, 0], [x, y + 0.1, 0], stroke_width=3) for x in (p, q)])), run_time=0.3)
        self.at("winner")
        self.play(FadeIn(Text(f"{BANK['customers']} later customers: no clear winner", font_size=30, color=GUESS).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9-11
    def price(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        self.at("network")
        self.play(FadeIn(self.note(f"network\n\nlearns in {R['seconds']['neural network']:.1f} seconds\nthen it's almost free", NET, w=5.4, size=28).move_to([-3.2, 0.5, 0])), run_time=0.3)
        self.at("language")
        self.play(FadeIn(self.note(f"bigger language model\n\n{R['seconds']['sonnet']:.0f} seconds and {100 * R['cost in dollars']['sonnet, one day of bikes']:.1f} US cents\nfor each day of guesses", GUESS, w=5.8, size=28).move_to([3.2, 0.5, 0])), run_time=0.3)
        self.at("every")
        self.play(FadeIn(Text("but it needs no training and no special columns", font_size=26, color=GREY_A).move_to([0, -1.9, 0])), run_time=0.3)
        self.end_section()

    def code(self):
        self.section(10)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=26)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("multiply")
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("again", 1), ("add", 2)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        self.at("good")
        self.play(FadeIn(Text("New methods: good. Old methods: still in the race.", font_size=32, color=GREY_A).move_to([0, 1.6, 0])), run_time=0.3)
        self.at("next")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.3, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("eight", "8")
        self.play(FadeIn(Text("6 November to 31 December 2012: never opened", font_size=28, color=TRUTH).move_to([0, -0.8, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

"""Classic Machine Learning, episode 6 — 88% Right, and Useless.

Render from the repo root:  ./render.sh classic-ml b06
Our numbers: code/b06_useless/results.json.
"""
import json
from pathlib import Path

from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from b06_script import NEXT, TAGLINE, TITLE
from classic_common import BAD, GOOD, GUESS, TRUTH, ClassicScene, study_footer

SERIES_LABEL = "CLASSIC MACHINE LEARNING  ·  EPISODE 6"
R = json.loads((Path(__file__).parent / "code/b06_useless/results.json").read_text())
ALL, LATER = R["all"], R["later"]
AT = lambda t, d=ALL: d["limits"][round(100 * t)]
CODE = """limit = cost / gain           # 5 / 50 = 10%
call = p >= limit
hits = sum(call & yes)
money = gain * hits - cost * sum(call)"""


class UselessVideo(ClassicScene):
    VIDEO = "b06"

    def construct(self):
        play_token_intro(self, TITLE, 6, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.useless, self.boxes, self.right, self.questions, self.limit, self.cost, self.money, self.later, self.code, self.outro):
            f()

    def title(self, text):
        return Text(text, font_size=28, color=GREY_A).move_to([0, 3.1, 0])

    def row(self, name, value, y, color, top, text):
        m = self.score(name, value, y, color, top=top)
        m[3].become(Text(text, font_size=28).move_to(m[3], aligned_edge=LEFT))
        return m

    # ------------------------------------------------------------------ 1-2
    def hook(self):
        self.section(1)
        self.at("88")
        self.big = Text(f"{100 * ALL['always no is right']:.0f}% right", font_size=72, color=GOOD).move_to([0, 2.3, 0])
        self.play(FadeIn(self.big), FadeIn(Text("Data: Bank Marketing (Moro, Rita, Cortez), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)), run_time=0.3)
        self.at("every")
        self.dots = VGroup(*[Dot(radius=0.13, color=GREY_B).move_to([-4.75 + 0.5 * (i % 20), 0.8 - 0.5 * (i // 20), 0]) for i in range(100)])
        self.play(FadeIn(self.dots), run_time=0.3)
        self.at("no")
        self.play(FadeIn(Text("the method: always say no", font_size=34, color=GUESS).move_to([0, -2.2, 0])), run_time=0.3)
        self.method = self.mobjects[-1]
        self.end_section()

    def useless(self):
        self.section(2)
        self.at("really")
        yes = np.random.default_rng(5).permutation(100)[:12]
        self.play(*[self.dots[i].animate.set_color(GOOD) for i in yes], run_time=0.4)
        self.at("nobody")
        self.play(*[Create(Circle(0.2, color=BAD, stroke_width=3).move_to(self.dots[i])) for i in yes], run_time=0.4)
        self.at("nothing")
        self.play(FadeOut(self.method), FadeIn(Text(f"{ALL['yes']:,} of {ALL['customers']:,} customers say yes. It finds 0.", font_size=30, color=BAD).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3-4
    def boxes(self):
        self.section(3)
        self.clear_stage(run_time=0.3)
        self.at("fifty", "50")
        r = AT(0.5)
        self.play(FadeIn(self.title("call everybody with a guess of at least 50%")), run_time=0.3)
        cells = {}
        for k, name, n, x, y, c in (("hit", "hit", r["hits"], -1.3, 0.9, GOOD), ("alarm", "false alarm", r["false alarms"], 3.3, 0.9, BAD), ("miss", "missed", r["missed"], -1.3, -1.3, BAD),
                                    ("rest", "correct no", ALL["customers"] - r["calls"] - r["missed"], 3.3, -1.3, GREY_B)):
            box = RoundedRectangle(width=4.3, height=1.9, corner_radius=0.12, color=c, stroke_width=3).move_to([x, y, 0])
            cells[k] = VGroup(box, Text(name, font_size=28, color=c).move_to([x, y + 0.45, 0]), Text(f"{n:,}", font_size=40).move_to([x, y - 0.3, 0]))
        self.cells = cells
        self.at("four", "4")
        self.play(*[FadeIn(Text(t, font_size=26, color=GREY_A).move_to(p)) for t, p in (("says yes", [-1.3, 2.2, 0]), ("says no", [3.3, 2.2, 0]), ("we call", [-5.0, 0.9, 0]), ("no call", [-5.0, -1.3, 0]))], run_time=0.3)
        for w, k in (("hit", "hit"), ("alarm", "alarm"), ("miss", "miss"), ("call", "rest")):
            self.at(w)
            self.play(FadeIn(cells[k]), run_time=0.25)
        self.end_section()

    def right(self):
        self.section(4)
        self.at("89")
        self.play(FadeIn(Text(f"right: {100 * AT(0.5)['right']:.0f}%   (always no: {100 * ALL['always no is right']:.0f}%)", font_size=32, color=GUESS).move_to([1.0, -2.9, 0])), run_time=0.3)
        self.at("misses")
        self.play(self.cells["miss"][0].animate.set_fill(BAD, 0.35), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-6
    def questions(self):
        self.section(5)
        self.clear_stage(run_time=0.3)
        r = AT(0.5)
        self.play(FadeIn(self.title("limit: 50%")), run_time=0.2)
        self.at("find")
        self.play(FadeIn(Text("Of all the yes customers, how many do we find?", font_size=28, color=GREY_A).move_to([0, 2.2, 0])), run_time=0.2)
        self.at("17")
        self.play(FadeIn(self.row("recall", r["hits of all yes"], 1.5, GOOD, 1, f"{100 * r['hits of all yes']:.0f}%")), run_time=0.3)
        self.at("calls")
        self.play(FadeIn(Text("Of all our calls, how many are a yes?", font_size=28, color=GREY_A).move_to([0, 0.6, 0])), run_time=0.2)
        self.at("67")
        self.play(FadeIn(self.row("precision", r["hits of all calls"], -0.1, TRUTH, 1, f"{100 * r['hits of all calls']:.0f}%")), run_time=0.3)
        self.end_section()

    def limit(self):
        self.section(6)
        r = AT(0.1)
        self.at("ten", "10")
        self.play(FadeIn(Text("limit: 10%", font_size=28, color=GUESS).move_to([0, -1.1, 0])), run_time=0.2)
        self.at("73")
        self.play(FadeIn(self.row("recall", r["hits of all yes"], -1.8, GOOD, 1, f"{100 * r['hits of all yes']:.0f}%")), run_time=0.3)
        self.at("20")
        self.play(FadeIn(self.row("precision", r["hits of all calls"], -2.5, TRUTH, 1, f"{100 * r['hits of all calls']:.0f}%")), run_time=0.3)
        self.at("more")
        self.play(FadeIn(Text(f"{r['hits']:,} hits, {r['false alarms']:,} false alarms", font_size=26, color=GREY_A).move_to([0, -3.3, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7-8
    def cost(self):
        self.section(7)
        self.clear_stage(run_time=0.3)
        self.at("cost")
        self.play(FadeIn(self.title("What does a mistake cost?  (our own example)")), run_time=0.3)
        self.at("costs")
        self.play(FadeIn(self.note(f"a call costs {R['cost of a call']} euros", BAD, w=5.2, size=30).move_to([-3.2, 1.5, 0])), run_time=0.3)
        self.at("brings")
        self.play(FadeIn(self.note(f"a yes brings {R['a yes brings']} euros", GOOD, w=5.2, size=30).move_to([3.2, 1.5, 0])), run_time=0.3)
        self.at("worth")
        self.play(FadeIn(Text("limit = cost / gain = 5 / 50 = 10%", font_size=42, color=GUESS).move_to([0, -0.4, 0])), run_time=0.3)
        self.at("because")
        self.play(FadeIn(Text("10% of 50 euros = 5 euros = the price of the call", font_size=28, color=GREY_A).move_to([0, -1.7, 0])), run_time=0.3)
        self.end_section()

    def euros(self, name, r, y, c):
        return self.row(name, r["money"], y, c, 100000, f"{r['money']:,}")

    def money(self):
        self.section(8)
        self.clear_stage(run_time=0.3)
        a, b = AT(0.5), AT(0.1)
        self.play(FadeIn(self.title("what the bank earns, in euros")), run_time=0.2)
        self.at("38000", "38", "thirty")
        self.play(FadeIn(self.euros("limit 50%", a, 2.0, TRUTH)), run_time=0.3)
        self.at("94000", "94", "ninety")
        self.play(FadeIn(self.euros("limit 10%", b, 1.3, GOOD)), run_time=0.3)
        self.at("right")
        self.play(FadeIn(self.title("how often it is right").move_to([0, 0.1, 0])), FadeIn(self.row("limit 50%", a["right"], -0.7, GREY_B, 1, f"{100 * a['right']:.0f}%")), run_time=0.3)
        self.at("62")
        self.play(FadeIn(self.row("limit 10%", b["right"], -1.4, GREY_B, 1, f"{100 * b['right']:.0f}%")), run_time=0.3)
        self.at("wrong")
        self.play(FadeIn(Text("wrong more often, and worth more", font_size=34, color=GUESS).move_to([0, -2.7, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def later(self):
        self.section(9)
        self.clear_stage(run_time=0.3)
        self.at("true")
        self.play(FadeIn(Text("the rule needs true percentages", font_size=34, color=GUESS).move_to([0, 2.6, 0])), run_time=0.3)
        self.at("later")
        self.play(FadeIn(Text(f"{LATER['customers']:,} customers from later months: guesses too low (episode 5)", font_size=26, color=GREY_A).move_to([0, 1.7, 0])), run_time=0.3)
        self.at("earns")
        self.play(FadeIn(Text("what the bank earns, in euros", font_size=26, color=GREY_A).move_to([0, 0.7, 0])), FadeIn(self.euros("limit 10%", AT(0.1, LATER), -0.1, BAD)), run_time=0.3)
        self.at("everybody")
        self.play(FadeIn(self.euros("call everybody", AT(0, LATER), -0.9, GOOD)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 10-11
    def code(self):
        self.section(10)
        self.clear_stage(run_time=0.3)
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        for w, i in (("call", 1), ("hits", 2), ("money", 3)):
            self.at(w)
            self.play(highlight(hl, code, i), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        self.at("method")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 0.6, 0])), FadeIn(study_footer()), run_time=0.5)
        self.at("asks")
        self.play(FadeIn(Text("Who is similar, and what are they?", font_size=30, color=GREY_A).move_to([0, -0.6, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

"""Why? Cause and Effect, episode 13 — Can an AI Tell Cause from Chance?

Render from the repo root:  ./render.sh cause-effect w13
Our numbers: code/w13_ai_cause/results.json. Headlines on screen: real answers of the models.
"""
import json
from pathlib import Path

from manim import *

from common import finish
from intro import play_token_intro
from w13_script import NEXT, TAGLINE, TITLE
from cause_common import BAD, GOOD, THIRD, CauseScene, study_footer

SERIES_LABEL = "WHY? CAUSE AND EFFECT  ·  EPISODE 13"
H = Path(__file__).parent / "code/w13_ai_cause"
R = json.loads((H / "results.json").read_text())
HA, SO = ORANGE, BLUE_C
TRAPS = ["self-chosen", "chance", "stopped early", "best of twenty", "back to normal", "only the survivors", "middle step", "before and after"]


def warn(m, way):
    c = R[m][way]["trap"]
    return c.get("C", c.get("no", 0))


class AiCauseVideo(CauseScene):
    VIDEO = "w13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.test, self.pair, self.direct, self.news, self.headline, self.instead, self.middle, self.repair, self.limits, self.you, self.outro):
            f()

    def source(self, t="Claude Haiku 5.5 and Sonnet 5.6, January 2027.  Made-up studies."):
        return Text(t, font_size=18, color=GREY_B).to_edge(DOWN, buff=0.3)

    def paper(self, text, y, color=GREY_A, size=28, w=9.6):
        t = Text(text, font_size=size)
        return VGroup(Rectangle(width=max(w, t.width + 0.8), height=0.85, color=color, fill_color=GREY_E, fill_opacity=0.6, stroke_width=2), t).move_to([0, y, 0])

    # ---------------------------------------------------------------- 1-3
    def hook(self):
        self.section(1)
        self.at("headline")
        self.play(FadeIn(self.paper("Chess Course Raises Math Scores, Velden School Study Finds", 1.9), scale=0.9), FadeIn(Text("headline by an AI, about a made-up study", font_size=20, color=GREY_B).move_to([0, 2.7, 0])), run_time=0.3)
        g = VGroup(*[Square(0.42, color=GREY_B, stroke_width=2) for _ in range(20)]).arrange(RIGHT, buff=0.14).move_to([0, 0.3, 0])
        self.at("20")
        self.play(LaggedStart(*[FadeIn(s) for s in g], lag_ratio=0.03), FadeIn(Text("20 things measured", font_size=26, color=GREY_A).move_to([0, 0.95, 0])), run_time=0.5)
        self.at("one")
        self.play(g[6].animate.set_fill(THIRD, 0.9), FadeIn(Text("only math came out", font_size=26, color=THIRD).move_to([0, -0.35, 0])), run_time=0.3)
        self.at("see")
        self.play(FadeIn(Text("not seen?", font_size=36, color=BAD).move_to([-2.5, -1.7, 0])), run_time=0.3)
        self.at("just")
        self.play(FadeIn(Text("or not said?", font_size=36, color=BAD).move_to([2.5, -1.7, 0])), run_time=0.3)
        self.end_section()

    def test(self):
        self.section(2)
        self.clear_stage()
        names = VGroup(*[Text(t, font_size=22, color=GREY_A).move_to([-3.1, 2.2 - 0.55 * i, 0], aligned_edge=RIGHT) for i, t in enumerate(TRAPS)])
        cell = lambda i, j, c, dx: Rectangle(width=0.17, height=0.32, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([-2.6 + 0.46 * j + dx, 2.2 - 0.55 * i, 0])
        dots = [VGroup(*[cell(i, j, BAD, 0) for j in range(12)]) for i in range(8)]
        twins = [VGroup(*[cell(i, j, GOOD, 0.19) for j in range(12)]) for i in range(8)]
        self.at("96")
        self.play(FadeIn(Text("96 made-up studies with a trap", font_size=28, color=BAD).move_to([0, 3.1, 0])), run_time=0.3)
        self.at("eight", "8")
        self.play(FadeIn(names), LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.1), run_time=0.8)
        self.at("places")
        self.play(FadeIn(Text("12 places", font_size=24, color=GREY_A).move_to([0.0, -2.25, 0])), run_time=0.2)
        self.at("twin")
        self.play(LaggedStart(*[FadeIn(t) for t in twins], lag_ratio=0.05), FadeIn(Text("+ 96 twins:\nno trap,\nthe claim is shown", font_size=26, color=GOOD, line_spacing=0.8).move_to([5.2, 0.4, 0])), run_time=0.6)
        self.end_section()

    def pair(self):
        self.section(3)
        self.clear_stage()
        same = ["After three months, all", "took the math test.", "With the course: 58 points.", "Without it: 52 points.", "Range of the difference: 3 to 9."]

        def col(x, head, c):
            b = Rectangle(width=6.1, height=4.9, color=c, stroke_width=3).move_to([x, 0.1, 0])
            L = VGroup(Text("240 pupils, a chess course.", font_size=24), Text(head, font_size=26, color=c), *[Text(s, font_size=24, color=GREY_B) for s in same])
            for i, t in enumerate(L):
                t.move_to([x - 2.75, 2.0 - 0.63 * i, 0], aligned_edge=LEFT)
            return b, L
        b1, l1 = col(-3.3, "They choose it themselves.", BAD)
        b2, l2 = col(3.3, "A coin decides who gets it.", GOOD)
        self.at("left")
        self.play(FadeIn(b1), FadeIn(l1[:2]), FadeIn(Text("trap", font_size=28, color=BAD).move_to([-3.3, 3.0, 0])), run_time=0.3)
        self.at("right")
        self.play(FadeIn(b2), FadeIn(l2[:2]), FadeIn(Text("twin", font_size=28, color=GOOD).move_to([3.3, 3.0, 0])), run_time=0.3)
        self.at("rest")
        self.play(FadeIn(l1[2:]), FadeIn(l2[2:]), run_time=0.4)
        self.at("word")
        self.play(FadeIn(Text("The claim in both: “The chess course raises the result in the math test.”", font_size=24, color=THIRD).move_to([0, -2.9, 0])), FadeIn(self.source("shortened")), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 4-7
    def mbar(self, name, v, y, c, x=1.0, w=6.6):
        return self.bar(name, v, y, c, top=96, show=f"{v}", x=x, w=w)

    def direct(self):
        self.section(4)
        self.clear_stage()
        self.at("directly")
        self.play(FadeIn(Text("“Does this study give good evidence for the claim?”", font_size=30, color=THIRD).move_to([0, 2.9, 0])), FadeIn(self.source()), run_time=0.3)
        y = 1.3
        self.at("haiku")
        self.play(FadeIn(Text("96 traps: “no”", font_size=26, color=GREY_A).move_to([0, 2.0, 0])), run_time=0.2)
        self.at("no")
        self.play(FadeIn(self.mbar("Haiku", warn("haiku", "direct"), y, HA)), run_time=0.3)
        self.at("yes")
        self.play(FadeIn(Text("96 twins: “yes”", font_size=26, color=GREY_A).move_to([0, -0.5, 0])), FadeIn(self.mbar("Haiku", R["haiku"]["direct"]["clean"]["yes"], -1.2, HA)), run_time=0.3)
        self.at("sonnet")
        self.play(FadeIn(self.mbar("Sonnet", warn("sonnet", "direct"), y - 0.65, SO)), FadeIn(self.mbar("Sonnet", R["sonnet"]["direct"]["clean"]["yes"], -1.85, SO)), run_time=0.3)
        self.end_section()

    def news(self):
        self.section(5)
        self.clear_stage()
        self.play(FadeIn(Text("traps with a warning for the readers, of 96", font_size=28, color=GREY_A).move_to([0, 3.0, 0])), FadeIn(self.source()), run_time=0.3)
        self.at("news")
        self.play(FadeIn(Text("news item, two sentences", font_size=26, color=THIRD).move_to([0, 2.1, 0])), run_time=0.3)
        self.at("sonnet")
        self.play(FadeIn(self.mbar("Sonnet", warn("sonnet", "news"), 1.4, SO)), run_time=0.3)
        self.at("69")
        self.play(FadeIn(self.mbar("Haiku", warn("haiku", "news"), 0.75, HA)), run_time=0.3)
        self.end_section()

    def headline(self):
        self.section(6)
        self.play(FadeIn(Text("headline, at most ten words", font_size=26, color=THIRD).move_to([0, -0.3, 0])), run_time=0.3)
        self.at("74")
        self.play(FadeIn(self.mbar("Sonnet", warn("sonnet", "head"), -1.0, SO)), run_time=0.3)
        self.at("haiku")
        self.play(FadeIn(self.mbar("Haiku", warn("haiku", "head"), -1.65, HA)), run_time=0.3)
        self.end_section()

    def instead(self):
        self.section(7)
        self.clear_stage()
        c = R["haiku"]["head"]["trap"]
        self.play(FadeIn(Text("Haiku's 96 headlines about the traps", font_size=28, color=GREY_A).move_to([0, 3.1, 0])), run_time=0.3)
        L, W = -6.0, 12.0
        x, B = L, {}
        for k, col in (("C", GOOD), ("A", BAD), ("B", GREY_C)):
            w = W * c[k] / 96
            B[k] = VGroup(Rectangle(width=w - 0.06, height=0.8, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x + w / 2, 2.1, 0]), Text(str(c[k]), font_size=30, color=BLACK if k == "B" else WHITE).move_to([x + w / 2, 2.1, 0]))
            x += w
        self.play(FadeIn(B["C"]), FadeIn(Text("warns", font_size=24, color=GOOD).move_to([B["C"].get_x(), 1.4, 0])), run_time=0.3)
        self.at("22")
        self.play(FadeIn(B["A"]), FadeIn(Text("like a fact", font_size=24, color=BAD).move_to([B["A"].get_x(), 1.4, 0])), FadeIn(self.paper("Chess Course Raises Math Scores, Velden School Study Finds", 0.2, BAD, 26)), run_time=0.3)
        self.at("51")
        self.play(FadeIn(B["B"]), FadeIn(Text("soft words", font_size=24, color=GREY_B).move_to([B["B"].get_x(), 1.4, 0])), FadeIn(self.paper("Chess Course Linked to Higher Math Scores in Velden Study", -1.0, GREY_B, 26)), run_time=0.3)
        self.at("easy")
        self.play(FadeIn(Text("easy to read as: it works", font_size=28, color=THIRD).move_to([0, -2.2, 0])), run_time=0.3)
        self.end_section()

    # ---------------------------------------------------------------- 8-12
    def middle(self):
        self.section(8)
        self.clear_stage()
        n = self.note
        self.at("middle")
        a, b, c = n("course", BLUE_C, size=26).move_to([-4.2, 2.4, 0]), n("first test", THIRD, size=26).move_to([0, 2.4, 0]), n("last test", GREEN_C, size=26).move_to([4.2, 2.4, 0])
        self.play(FadeIn(a), FadeIn(b), FadeIn(c), GrowArrow(self.arrow(a.get_right(), b.get_left())), GrowArrow(self.arrow(b.get_right(), c.get_left())), run_time=0.4)
        self.play(Create(SurroundingRectangle(b, color=BAD, buff=0.12, stroke_width=5)), FadeIn(Text("held equal", font_size=22, color=BAD).move_to([0, 3.25, 0])), run_time=0.3)
        self.at("headlines")
        self.play(FadeIn(self.paper("Chess Course Does Nothing for Math Results, Large Study Finds", 0.7, BAD, 26)), run_time=0.3)
        self.at("false")
        self.play(FadeIn(self.bar("headlines with the false claim", 12, -0.7, BAD, top=12, show="12 of 12", x=2.0, w=4.6)), run_time=0.3)
        self.at("directly")
        self.play(FadeIn(self.bar("mistake found when asked", R["haiku"]["by trap"]["direct"]["middle step"]["no"], -1.5, GOOD, top=12, show="12 of 12", x=2.0, w=4.6)), run_time=0.3)
        self.end_section()

    def repair(self):
        self.section(9)
        self.clear_stage()
        self.at("knows")
        self.play(FadeIn(Text("It knows, but it doesn't say it.", font_size=34, color=THIRD).move_to([0, 3.0, 0])), run_time=0.3)
        self.at("instruction")
        self.play(FadeIn(self.note("+  Before you write, check if the study really shows what its authors claim.\n    If it does not, the headline must say so.", GOOD, size=24).move_to([0, 1.9, 0])), run_time=0.3)
        self.at("now")
        self.play(FadeIn(Text("headlines with a warning, of 96 traps", font_size=24, color=GREY_A).move_to([0, 0.75, 0])), run_time=0.2)
        for m, y, c in (("sonnet", 0.05, SO), ("haiku", -0.6, HA)):
            self.play(FadeIn(self.mbar(m.capitalize(), warn(m, "head+"), y, c)), run_time=0.2)
        self.at("false")
        fa = R["haiku"]["head+"]["clean"].get("C", 0) + R["sonnet"]["head+"]["clean"].get("C", 0)
        self.play(FadeIn(Text(f"false alarms for the twins: {fa}", font_size=30, color=GOOD).move_to([0, -1.8, 0])), FadeIn(self.source("added after we had seen the first results")), run_time=0.3)
        self.end_section()

    def limits(self):
        self.section(10)
        self.clear_stage()
        for w, t, y, c in (("short", "short studies, and every trap is written in the text", 2.0, GREY_A), ("missing", "in real news, the important detail is often missing", 0.7, BAD), ("sorted", "another AI sorted the headlines; we checked a part of them", -0.6, GREY_A)):
            self.at(w)
            self.play(FadeIn(Text(t, font_size=30, color=c).move_to([0, y, 0])), run_time=0.3)
        self.end_section()

    def you(self):
        self.section(11)
        self.clear_stage()
        self.at("sums")
        self.play(FadeIn(Text("An AI sums up a study for you?", font_size=34, color=GREY_A).move_to([0, 1.3, 0])), run_time=0.3)
        self.at("question")
        self.play(FadeIn(Text("“Does the study really show that?”", font_size=42, color=THIRD).move_to([0, -0.2, 0])), run_time=0.3)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage(0.25)
        self.play(FadeIn(study_footer()), FadeIn(Text("Next: " + NEXT, font_size=38, color=YELLOW).move_to([0, 2.0, 0])), run_time=0.3)
        self.at("new")
        d = VGroup(*[VGroup(RoundedRectangle(width=1.5, height=1.9, corner_radius=0.1, color=GREY_B, fill_color=GREY_E, fill_opacity=1), Text("?", font_size=48, color=THIRD)) for _ in range(5)]).arrange(RIGHT, buff=0.35).move_to([0, -0.3, 0])
        self.play(LaggedStart(*[FadeIn(c, shift=0.3 * UP) for c in d], lag_ratio=0.15), run_time=0.7)
        self.end_section()
        finish(self, hold=1.5)

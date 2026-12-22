"""Can AI Really…?, episode 7 — Can AI Really See and Hear?

Render from the repo root:  ./render.sh can-ai-really c07
Our numbers, quotes and pictures are read from code/c07_see.
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c07_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c07_see"
SEE = json.loads((C / "haiku.json").read_text())["replies"]
PUZ = json.loads((C / "haiku_puzzles.json").read_text())["replies"]
OURS = "our test, 22 Dec 2026, Claude Haiku 5.5. "


def right(rows, *kinds):
    return [r["said"] == r["answer"] for r in rows if r["kind"] in kinds]


def pic(name, h):
    im = ImageMobject(str(C / f"pictures/{name}.png")).scale_to_fit_height(h)
    return Group(im, SurroundingRectangle(im, buff=0, color=GREY_B, stroke_width=2))


def dots(oks, cols=10, r=0.1, buff=0.09):
    return VGroup(*[Dot(radius=r, color=YES_C if k else NO_C) for k in oks]).arrange_in_grid(cols=cols, buff=buff)


def bar(label, pct, x, c=AI_C, h=2.7, y=-0.35, w=1.15):
    """An empty bar with its label, and its fill with the number on top."""
    back = Rectangle(width=w, height=h, stroke_color=GREY_C, stroke_width=1.5).move_to([x, y, 0])
    fill = Rectangle(width=w, height=h * pct / 100, stroke_width=0, fill_color=c, fill_opacity=0.8).move_to(back, aligned_edge=DOWN)
    num = Text(f"{pct}%", font_size=32).next_to(back, UP, buff=0.12)
    return VGroup(back, Text(label, font_size=22, color=GREY_A, line_spacing=0.7).next_to(back, DOWN, buff=0.15)), VGroup(fill, num)


class SeeVideo(VoicedScene):
    VIDEO = "c07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 7")
        self.question()     # 1
        self.changed()      # 2
        self.now()          # 3
        self.ours()         # 4
        self.guitar()       # 5
        self.puzzles()      # 6
        self.video()        # 7
        self.hearing()      # 8
        self.equally()      # 9
        self.verdict()      # 10-11

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        p = pic("dog_odd", 3.9).move_to([-2.9, 0.4, 0])
        self.show("photo", p)
        self.show("count", Text("How many legs?", font_size=40).move_to([3.6, 1.0, 0]))
        self.show("still", Text("Can AI count them?", font_size=34, color=YELLOW).move_to([3.6, -0.1, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 2
    def changed(self):
        self.section(2)
        self.clear_stage()
        self.play(FadeIn(source("“Vision Language Models are Biased”, May 2025. Average of five models. The two drawings are ours.")), run_time=0.2)
        self.show("changed", Text("Well-known things, changed", font_size=36).to_edge(UP, buff=0.8))
        d = pic("dog_odd", 1.9).move_to([-4.6, 0.75, 0])
        self.show("dog", d, Text("five legs", font_size=26, color=GREY_A).next_to(d, DOWN, buff=0.15))
        n = 14
        stripes = VGroup(*[Rectangle(width=2.53, height=1.9 / n, stroke_width=0, fill_color=RED_D if i % 2 == 0 else WHITE, fill_opacity=1) for i in range(n)]).arrange(DOWN, buff=0)
        canton = Rectangle(width=1.05, height=1.9 * 7 / n, stroke_width=0, fill_color=BLUE_E, fill_opacity=1).move_to(stripes, aligned_edge=UL)
        f = VGroup(stripes, canton).move_to([-1.3, 0.75, 0])
        self.show("flag", f, Text("14 stripes, not 13", font_size=26, color=GREY_A).next_to(f, DOWN, buff=0.15))
        g = dots([i < 17 for i in range(100)]).move_to([4.0, 0.75, 0])
        self.show("17", g, t=0.5)
        self.show("100", Text("17 of 100 right", font_size=32).next_to(g, DOWN, buff=0.3))
        self.show("mostly", Text("Mostly, they gave the usual number", font_size=34, color=YELLOW).move_to([0, -2.1, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 3
    def now(self):
        self.section(3)
        self.clear_stage()
        self.play(FadeIn(source("vlmsarebiased.github.io, Oct 2026 (GPT-6 Astra). ClockBench, 2025 and Dec 2026 (Claude Fable 5.2 Max).")), run_time=0.2)
        t1 = Text("Changed pictures", font_size=30).move_to([-3.7, 2.35, 0])
        a, b = bar("2025\naverage", 17, -4.7), bar("2026\none model", 84, -2.7)
        self.show("researchers", t1, a[0], a[1], b[0])
        self.show("84", b[1], t=0.5)
        t2 = Text("Reading clocks", font_size=30).move_to([3.2, 2.35, 0])
        c, d, e = bar("2025\nbest AI", 13, 1.2), bar("2026\nbest AI", 88, 3.2), bar("average\nperson", 91, 5.2, c=BLUE_C)
        self.show("clocks", t2, c[0], d[0], e[0])
        self.show("13", c[1])
        self.show("88", d[1], t=0.5)
        self.show("91", e[1], t=0.5)
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 4
    def ours(self):
        self.section(4)
        self.clear_stage()
        self.play(FadeIn(source(OURS + "30 pictures, three chats each. This series is made with the help of Claude.")), run_time=0.2)
        names = ("spider", "hand", "stop", "butterfly")
        top = Group(*[pic(f"{n}_usual", 1.35) for n in names]).arrange(RIGHT, buff=0.15).move_to([-2.9, 1.95, 0])
        low = Group(*[pic(f"{n}_odd", 1.35) for n in names]).arrange(RIGHT, buff=0.15).move_to([-2.9, 0.4, 0])
        self.show("familiar", Text("Ten familiar things", font_size=28, color=GREY_A).next_to(top, UP, buff=0.15))
        self.show("usual", top)
        self.show("extra", low)
        ap = Group(*[pic(f"apples_{n}", 1.35) for n in (4, 14, 29, 46)]).arrange(RIGHT, buff=0.15).move_to([-2.9, -1.15, 0])
        self.show("apples", ap, Text("4 to 46 apples", font_size=28, color=GREY_A).next_to(ap, DOWN, buff=0.15))
        oks = right(SEE, "usual", "odd", "count")
        assert (sum(oks), len(oks)) == (87, 90)
        g = dots(sorted(oks, reverse=True)).move_to([4.4, 0.7, 0])
        self.show("87", g, t=0.4)
        self.show("right", Text("87 of 90 right", font_size=34, color=YES_C).next_to(g, DOWN, buff=0.35))
        self.end_section()

    # ------------------------------------------------------------------ 5
    def guitar(self):
        self.section(5)
        self.clear_stage()
        rows = [r for r in SEE if r["name"] == "guitar_odd"]
        assert [r["said"] for r in rows] == [6, 6, 6]
        quote = next(r["reply"] for r in rows if "standard" in r["reply"]).split("\n")[0].replace("**", "")
        self.play(FadeIn(source(OURS + "A real reply, word for word.")), run_time=0.2)
        p = pic("guitar_odd", 3.4).move_to([-3.6, 0.8, 0])
        self.show("guitar", p)
        self.show("seven", Text("7 strings", font_size=36, color=YES_C).next_to(p, DOWN, buff=0.3))
        self.show("six", Text("Claude said 6, 6 and 6", font_size=34, color=NO_C).move_to([3.4, 2.1, 0]))
        self.show("added", bubble(quote, chars=30, font_size=26).move_to([3.4, 0.6, 0]))
        self.show("seems", Text("It seems to have seen\nwhat it expected", font_size=32, color=YELLOW, line_spacing=0.8).move_to([3.4, -1.4, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 6
    def puzzles(self):
        self.section(6)
        self.clear_stage()
        clock = [r for r in PUZ if r["name"] == "clock_7"]
        assert [(r["said"], r["answer"]) for r in clock] == [("7:58", "11:39")] * 3
        oks, ck = right(PUZ, "tangle"), right(PUZ, "clock")
        assert (sum(oks), sum(ck)) == (22, 26)
        self.play(FadeIn(source(OURS + "10 clocks and 10 tangles, three chats each.")), run_time=0.2)
        p = pic("clock_7", 3.2).move_to([-3.5, 1.35, 0])
        self.show("clock", p)
        self.show("11", Text("It shows 11:39", font_size=28, color=YES_C).move_to([-3.5, -0.65, 0]))
        self.show("7", Text("Claude said 7:58, three times", font_size=28, color=NO_C).move_to([-3.5, -1.2, 0]))
        self.show("hands", Text("All clocks: 26 of 30 right", font_size=28).move_to([-3.5, -2.1, 0]))
        q = pic("tangle_6", 3.2).move_to([3.5, 1.35, 0])
        self.show("follow", q)
        self.show("line", Text("Where does the line from C end?", font_size=28).move_to([3.5, -0.65, 0]))
        self.show("22", Text("All tangles: 22 of 30 right", font_size=28).move_to([3.5, -2.1, 0]))
        self.end_section()
        self.wait(1.0)

    # ------------------------------------------------------------------ 7
    def video(self):
        self.section(7)
        self.clear_stage()
        self.play(FadeIn(source("Video-MME-v2, Apr 2026. 3,200 questions, videos with sound. The best AI was Gemini 3 Pro.")), run_time=0.2)
        self.show("test", Text("Questions about 800 videos", font_size=36).to_edge(UP, buff=0.8))
        a, b = bar("people", 95, -2.0, c=BLUE_C, h=3.0, y=-0.3, w=1.7), bar("best AI", 66, 2.0, h=3.0, y=-0.3, w=1.7)
        self.show("people", a[0])
        self.show("95", a[1], t=0.5)
        self.show("best", b[0])
        self.show("66", b[1], t=0.5)
        self.end_section()
        self.wait(0.8)

    # ------------------------------------------------------------------ 8
    def hearing(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("IBM's own figures for Granite Speech 4.1 2B NAR, Apr 2026: 1.29, 7.91 and 19.59 words wrong in 100.")), run_time=0.2)
        self.show("hearing", Text("Words it gets wrong, out of 100", font_size=36).to_edge(UP, buff=0.8))
        for cue, num, name, n, x in (("one", "word", "reading a\nbook aloud", 1, -4.4), ("meeting", "eight", "a meeting,\nwith headsets", 8, 0), ("microphone", "20", "a meeting,\none microphone", 20, 4.4)):
            g = dots([True] * 100).set_color(GREY_D).move_to([x, 0.75, 0])
            self.show(cue, g, Text(name, font_size=26, color=GREY_A, line_spacing=0.8).move_to([x, -1.2, 0]))
            self.at(num)
            self.play(*[d.animate.set_color(NO_C) for d in g[:n]], FadeIn(Text(str(n), font_size=44, color=NO_C).move_to([x, -2.15, 0])), run_time=0.4)
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 9
    def equally(self):
        self.section(9)
        self.clear_stage()
        self.play(FadeIn(source("Koenecke et al., PNAS, 2020. 42 white and 73 Black speakers. Amazon, Apple, Google, IBM and Microsoft.")), run_time=0.2)
        self.show("2020", Text("Words wrong out of 100, five big companies, 2020", font_size=34).to_edge(UP, buff=0.8))
        for cue, name, n, x in (("19", "white speakers", 19, -3.0), ("35", "Black speakers", 35, 3.0)):
            g = dots([i >= n for i in range(100)]).move_to([x, 0.75, 0])
            g[n:].set_color(GREY_D)
            self.show(cue, g, Text(str(n), font_size=44, color=NO_C).move_to([x, -1.1, 0]), Text(name, font_size=28, color=GREY_A).move_to([x, -1.8, 0]), t=0.4)
        self.end_section()
        self.wait(0.6)

    # ------------------------------------------------------------------ 10-11
    def verdict(self):
        self.section(10)
        self.clear_stage()
        v = verdict_card("PARTLY", "It sees far better than a year ago, and hears clear speech well. But it can still miss what is really there.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("partly", v[1], t=0.4)
        self.show("sees", v[2], t=0.4)
        self.end_section()

        self.section(11)
        self.clear_stage()
        t = try_card(["Take a photo of a full shelf or drawer", "Ask a chatbot how many of one thing there are", "Count them yourself"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("take", "ask", "count")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

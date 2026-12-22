"""Can AI Really…?, episode 5 — Can AI Really Do Maths?

Render from the repo root:  ./render.sh can-ai-really c05
Our numbers and quotes are read from code/c05_maths (scores.json, small.json, haiku.json, long.json).
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, ASK_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c05_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c05_maths"
S = json.loads((C / "scores.json").read_text())


def load(name):
    return json.loads((C / name).read_text())["replies"]


def dots(right, of, cols=10, r=0.14):
    return VGroup(*[Dot(radius=r, color=YES_C if i < right else NO_C) for i in range(of)]).arrange_in_grid(cols=cols, buff=0.12)


class MathsVideo(VoicedScene):
    VIDEO = "c05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 5")
        self.question()     # 1
        self.olympiad()     # 2
        self.everyday()     # 3
        self.head()         # 4
        self.paper()        # 5
        self.today()        # 6
        self.calculator()   # 7
        self.puppy()        # 8
        self.verdict()      # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        medal = VGroup(Polygon([-0.55, 1.5, 0], [-0.1, 1.5, 0], [0.25, 0.4, 0], [-0.1, 0.4, 0], stroke_width=0, fill_color=BLUE_D, fill_opacity=1),
                       Polygon([0.55, 1.5, 0], [0.1, 1.5, 0], [-0.25, 0.4, 0], [0.1, 0.4, 0], stroke_width=0, fill_color=RED_D, fill_opacity=1),
                       Circle(0.75, stroke_color=GOLD_A, stroke_width=5, fill_color=GOLD_D, fill_opacity=1).move_to([0, -0.1, 0])).move_to([-3.5, 0.9, 0])
        self.show("gold", medal)
        self.show("contest", Text("Maths Olympiad", font_size=34).move_to([-3.5, -1.1, 0]))
        self.show("trust", Text("23 × 47 = ?", font_size=52, color=AI_C).move_to([3.5, 0.9, 0]))
        self.show("simple", Text("a simple sum", font_size=34).move_to([3.5, -1.1, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 2
    def olympiad(self):
        self.section(2)
        self.clear_stage()
        self.play(FadeIn(source("Google DeepMind, Jul 2025. China Daily, Jul 2026 (Xiaohongshu; it could run code). Marked by the contest's graders. imo-official.org.")), run_time=0.2)
        self.show("six", Text("Maths Olympiad: 6 problems", font_size=36).to_edge(UP, buff=0.8), t=0.2)

        def row(name, k, y):
            boxes = VGroup(*[Square(0.8, stroke_color=YES_C if i < k else GREY_C, stroke_width=2.5, fill_color=YES_C, fill_opacity=0.35 if i < k else 0) for i in range(6)]).arrange(RIGHT, buff=0.2)
            ticks = VGroup(*[Text("✓", font_size=34, color=YES_C).move_to(boxes[i]) for i in range(k)])
            boxes = VGroup(boxes, ticks).move_to([0.2, y, 0])
            return Text(name, font_size=28).next_to(boxes, LEFT, buff=0.6), boxes, Text(f"{k} of 6", font_size=34, color=YES_C).next_to(boxes, RIGHT, buff=0.5)
        a, b = row("AI, 2025", 5, 1.35), row("AI, 2026", 6, 0.05)
        self.show("2025", a[0])
        self.show("solved", a[1])
        self.show("five", a[2])
        self.show("2026", b[0])
        self.show("solved", b[1])
        self.show("six", b[2])
        crowd = VGroup(*[Dot(radius=0.035, color=YELLOW if i < 7 else GREY_D) for i in range(666)]).arrange_in_grid(cols=111, buff=0.043).move_to([0, -1.55, 0])
        self.show("seven", crowd, t=0.4)
        self.show("666", Text("All 6 solved: 7 of 666 students", font_size=28, color=YELLOW).move_to([0, -2.45, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 3
    def everyday(self):
        self.section(3)
        self.clear_stage()
        self.show("company", source("Omni Calculator, “The ORCA Benchmark”, Nov 2025. The company makes calculators. Newer models did better in its 2026 update."))
        self.show("gave", Text("5 chatbots, 500 everyday problems", font_size=36).to_edge(UP, buff=0.8))
        ex = VGroup(bubble("I'm 35, plan to retire at 67, save $500/month, have $40,000 saved, and expect a 7% annual return (…). How much will I have saved from now until retirement?", "you", chars=46, font_size=22),
                    bubble("What is my BMI if I am female, weigh 180 lbs and am 5'3?", "you", chars=46, font_size=22)).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to([-2.6, 0.2, 0])
        self.show("money", ex[0])
        self.show("health", ex[1])
        back = Rectangle(width=1.5, height=3.6, stroke_color=GREY_C, stroke_width=1.5).move_to([4.2, -0.1, 0])
        fill = Rectangle(width=1.5, height=3.6 * 0.63, stroke_width=0, fill_color=YES_C, fill_opacity=0.75).move_to(back, aligned_edge=DOWN)
        self.show("best", back, Text("best chatbot", font_size=26, color=GREY_A).next_to(back, DOWN, buff=0.2))
        self.show("63", fill, Text("63%", font_size=40).move_to(fill))
        self.end_section()

    # ------------------------------------------------------------------ 4
    def head(self):
        self.section(4)
        self.clear_stage()
        rows = [r for r in load("small.json") if r["mode"] == "head" and r["size"] == 5]
        r = rows[0]
        assert r["q"] == "What is 46133 × 81453?" and str(r["got"]) == "3756223499"
        self.play(FadeIn(source("our test, 21 Dec 2026, Qwen3-4B, a small open model. 20 multiplications of each size.")), run_time=0.2)
        big = Text("46,133 × 81,453", font_size=50).move_to([0, 2.7, 0])
        self.show("try", big)
        self.show("small", Text("A small AI, answering at once", font_size=28, color=AI_C).move_to([0, 1.75, 0]))
        cols = VGroup()
        for d, x in ((2, -4.4), (3, 0), (5, 4.4)):
            k = S["small"][f"head {d}"]
            g = VGroup(Text(f"{d} digits", font_size=26, color=GREY_A), dots(k["right"], k["of"], cols=10, r=0.12), Text(f"{k['right']} of {k['of']}", font_size=28, color=YES_C if k["right"] else NO_C)).arrange(DOWN, buff=0.22).move_to([x, 0.45, 0])
            cols.add(g)
        for cue, g in zip(("2", "3", "5"), cols):
            self.show({"2": "two", "3": "three", "5": "five"}[cue], g)
        good, bad = f"{r['answer']:,}", f"{r['got']:,}"
        n = next(i for i, (p, q) in enumerate(zip(good, bad)) if p != q)
        t1 = Text(good, font_size=40, font="DejaVu Sans Mono", color=YES_C)
        t2 = Text(bad, font_size=40, font="DejaVu Sans Mono", color=NO_C)
        t2[:n].set_color(YES_C)
        nums = VGroup(t1, t2).arrange(DOWN, buff=0.25).move_to([0.6, -1.9, 0])
        l1, l2 = Text("right answer", font_size=24, color=GREY_B).next_to(t1, LEFT, buff=0.5), Text("small AI", font_size=24, color=AI_C).next_to(t2, LEFT, buff=0.5)
        self.show("look", l1, t1, l2, t2)
        self.at("start")
        self.play(Indicate(t2[:n], color=YES_C), run_time=0.5)
        self.at("drift")
        self.play(Indicate(t2[n:], color=NO_C), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def paper(self):
        self.section(5)
        self.clear_stage()
        rs = [r for r in load("small.json") if r["mode"] == "paper"]
        steps = ["16108 + 322160 = 338268", "338268 + 3221600 = 3559868", "3559868 + 32216000 = 35775868"]
        assert "4027" in rs[0]["q"] and rs[0]["right"] and all(s in rs[0]["reply"] for s in steps)
        self.play(FadeIn(source("our test, 21 Dec 2026, Qwen3-4B. 20 multiplications of two 4-digit numbers. Left: part of one reply.")), run_time=0.2)
        t = Text("4,027 × 8,884", font_size=40)
        lines = VGroup(*[Text(s, font_size=25, font="DejaVu Sans Mono", color=GREY_A) for s in ("…", *steps)]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        pad = VGroup(t, lines).arrange(DOWN, buff=0.5)
        page = RoundedRectangle(width=pad.width + 0.8, height=pad.height + 0.8, corner_radius=0.15, stroke_color=AI_C, stroke_width=2, fill_color=AI_C, fill_opacity=0.08).move_to(pad)
        VGroup(page, pad).move_to([-3.2, 0.3, 0])
        self.show("model", page, t)
        self.at("step")
        self.play(LaggedStart(*[FadeIn(m) for m in lines], lag_ratio=0.5), run_time=1.6)
        a, b = S["small"]["head 4"], S["small"]["paper 4"]
        g1 = VGroup(Text("at once", font_size=26, color=GREY_A), dots(a["right"], a["of"]), Text(f"{a['right']} of {a['of']}", font_size=34, color=NO_C)).arrange(DOWN, buff=0.2).move_to([3.9, 1.7, 0])
        g2 = VGroup(Text("step by step", font_size=26, color=GREY_A), dots(b["right"], b["of"]), Text(f"{b['right']} of {b['of']}", font_size=34, color=YES_C)).arrange(DOWN, buff=0.2).move_to([3.9, -1.0, 0])
        self.show("one", g1)
        self.show("seventeen", g2)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def today(self):
        self.section(6)
        self.clear_stage()
        self.play(FadeIn(source("our test, 21 Dec 2026, Claude Haiku 5.5, no calculator. This series is made with the help of Claude.")), run_time=0.2)
        self.show("paper", Text("Hidden working, before the reply", font_size=36).to_edge(UP, buff=0.8))
        h = S["haiku"]
        bars = VGroup()
        for i, d in enumerate((2, 4, 6, 8, 10)):
            v = h[f"times {d}"]["tokens_written"]
            b = Rectangle(width=0.7, height=max(0.05, 2.9 * v / 1300), stroke_width=0, fill_color=AI_C, fill_opacity=0.8).move_to([-5.4 + i * 1.15, -1.5, 0], aligned_edge=DOWN)
            bars.add(VGroup(b, Text(str(d), font_size=24).next_to(b, DOWN, buff=0.15)))
        cap = Text("digits in each number", font_size=22, color=GREY_B).move_to([-3.1, -2.35, 0])
        lab = Text("how much it writes", font_size=22, color=AI_C).move_to([-4.3, 1.5, 0])
        self.show("see", bars, cap, lab, t=0.5)
        al = h["all"]
        rng = dots(al["right"], al["of"], cols=17, r=0.08).move_to([3.4, 0.05, 0])
        self.show("170", rng, t=0.5)
        ls = Text("Multiplications of 2 to 10 digits,\nshopping lists of 10 to 60 prices", font_size=22, color=GREY_B, line_spacing=0.7).move_to([3.4, 2.0, 0])
        self.show("shopping", ls)
        self.show("right", Text(f"{al['right']} of {al['of']} right", font_size=40, color=YES_C).move_to([3.4, -2.1, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 7
    def calculator(self):
        self.section(7)
        self.clear_stage()
        rows = [r for r in load("long.json") if r["size"] == 15 and not r["tool"]]
        r = next(r for r in rows if not r["right"])
        quote = "I computed it by hand, so I'd recommend checking it with a calculator before relying on it."
        assert quote in r["reply"]
        self.play(FadeIn(source("our test, 21 Dec 2026, Claude Haiku 5.5. 10 multiplications. The first part of the reply is left out (…).")), run_time=0.2)
        q = bubble(r["q"], "you", chars=60, font_size=24).move_to([0, 2.75, 0])
        self.show("15", q)
        a, b = S["long"]["15 digits, no tool"], S["long"]["15 digits, calculator"]

        def side(name, k, x):
            top = max(a["tokens_written"], b["tokens_written"])
            return VGroup(Text(name, font_size=28, color=GREY_A).move_to([x, 1.75, 0]), dots(k["right"], k["of"], r=0.16).move_to([x, 1.1, 0]),
                          Text(f"{k['right']} of {k['of']} right", font_size=30, color=YES_C).move_to([x, 0.5, 0])), \
                VGroup(Text("writes", font_size=22, color=GREY_B).move_to([x - 2.3, -1.95, 0]),
                       Rectangle(width=3.6 * k["tokens_written"] / top, height=0.35, stroke_width=0, fill_color=AI_C, fill_opacity=0.8).move_to([x - 1.7, -1.95, 0], aligned_edge=LEFT))
        (l, lb), (rr, rb) = side("on hidden paper", a, -3.4), side("with a calculator", b, 3.4)
        self.show("one", l)
        say = bubble("… " + quote, chars=70, font_size=23).move_to([0, -0.75, 0])
        self.show("told", say)
        self.show("real", rr)
        self.show("wrote", lb, rb)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def puppy(self):
        self.section(8)
        self.clear_stage()
        self.play(FadeIn(source("Omni Calculator, “The ORCA Benchmark”, Nov 2025. The chatbot was DeepSeek. The study accepts 52 to 63 pounds.")), run_time=0.2)
        self.show("wrong", Text("The right sum?", font_size=36).to_edge(UP, buff=0.8))
        q = bubble("What will the adult weight be in lbs of a 3 kg 6-week-old puppy?", "you", chars=66, font_size=25).move_to([0, 1.8, 0])
        self.show("how", q)

        def ans(who, n, how, c, x):
            return VGroup(Text(who, font_size=26, color=GREY_A), Text(n, font_size=48, color=c)).arrange(DOWN, buff=0.25).move_to([x, 0.1, 0]), \
                Text(how, font_size=24, color=GREY_A, line_spacing=0.75).move_to([x, -1.55, 0])
        l, lh = ans("chatbot", "26 pounds", "its rule: a puppy weighs\na quarter of the adult", NO_C, -3.4)
        r, rh = ans("study", "57 pounds", "its rule: weight ÷ age in weeks,\ntimes 52", YES_C, 3.4)
        self.show("26", l)
        self.show("57", r)
        self.show("picked", lh, rh)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("YES", "When a number matters, ask for a calculator, and check that it's doing the right sum.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("yes", v[1], t=0.4)
        self.show("when", v[2], t=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Ask a chatbot to multiply two 5-digit numbers", "Ask again, and add: “use a calculator”", "Check both on your phone"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "ask", "check")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

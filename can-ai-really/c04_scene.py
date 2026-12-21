"""Can AI Really…?, episode 4 — Can AI Really Reason?

Render from the repo root:  ./render.sh can-ai-really c04
Our numbers and quotes are read from code/c04_reason (scores.json, claude.json, more.json).
"""
import json
from pathlib import Path

from manim import *

from can_common import AI_C, ASK_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c04_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c04_reason"
S = json.loads((C / "scores.json").read_text())
FIRST = json.loads((C / "claude.json").read_text())["replies"]
MORE = json.loads((C / "more.json").read_text())["replies"]
OURS = "our test, 21 Dec 2026, "
PUZZLES = list(dict.fromkeys(r["puzzle"] for r in FIRST))


def replies(test, puzzle):
    return [r for r in FIRST + MORE if r.get("version", r.get("test")) == test and r["puzzle"] == puzzle]


def boxed(text, c, font_size, **kw):
    """A chat message whose line breaks are kept."""
    t = Text(text, font_size=font_size, line_spacing=0.75, **kw)
    box = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.4, corner_radius=0.15, stroke_color=c, stroke_width=2,
                           fill_color=c, fill_opacity=0.12)
    return VGroup(box, t.move_to(box))


class ReasonVideo(VoicedScene):
    VIDEO = "c04"

    def construct(self):
        play_token_intro(self, TITLE, 4, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 4")
        self.question()     # 1
        self.famous()       # 2
        self.river()        # 3
        self.bridge()       # 4
        self.score()        # 5
        self.story()        # 6
        self.study()        # 7
        self.arc()          # 8
        self.verdict()      # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def show(self, cue, *ms, t=0.3):
        self.at(cue)
        self.play(*[FadeIn(m) for m in ms], run_time=t)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        water = Rectangle(width=3.2, height=3.0, stroke_width=0, fill_color=BLUE_E, fill_opacity=0.8).move_to([0, 1.1, 0])
        self.play(FadeIn(water), run_time=0.15)
        for w, c, y in (("farmer", WHITE, 2.2), ("wolf", GREY_A, 1.45), ("goat", YELLOW, 0.7), ("cabbage", GREEN_C, -0.05)):
            self.show(w, Text(w, font_size=34, color=c).move_to([-3.4, y, 0]), t=0.2)
        self.show("reasoning", Text("Reasoning?", font_size=44, color=AI_C).move_to([-3.4, -2.0, 0]))
        self.show("remembering", Text("Or just remembering?", font_size=44).move_to([2.4, -2.0, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 2
    def grid(self, wrong):
        """One column per puzzle, one dot per chat."""
        cols = VGroup()
        for p in PUZZLES:
            n = wrong.get(p, 0)
            cols.add(VGroup(*[Dot(radius=0.17, color=NO_C if i < n else YES_C) for i in range(5)]).arrange(UP, buff=0.16))
        return cols.arrange(RIGHT, buff=0.4)

    def famous(self):
        self.section(2)
        self.clear_stage()
        s = S["famous"]
        self.show("claude", source(OURS + "Claude Haiku 5.5. This series is made with the help of Claude."))
        self.show("15", Text("15 famous puzzles, 5 chats each", font_size=36).to_edge(UP, buff=0.9))
        g = self.grid(s["wrong"]).move_to([0, 0.35, 0])
        self.at("five")
        self.play(LaggedStart(*[FadeIn(c) for c in g], lag_ratio=0.1), run_time=1.0)
        self.show("75", Text(f"{s['right']} of {s['of']} right", font_size=40, color=YES_C).move_to([0, -2.0, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 3
    def river(self):
        self.section(3)
        self.clear_stage()
        rs = replies("changed", "river")
        r = rs[2]
        text = r["reply"].replace("**", "")
        steps = text.split("\n\n")[1]
        start = text.split("\n\n")[0]
        assert start.startswith("He must cross 7 times") and "3. Take the wolf across." in steps
        q = bubble(r["q"], "you", chars=74, font_size=23).move_to([0, 2.55, 0])
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. The end of the reply is left out (…).")), run_time=0.2)
        self.show("farmer", q, t=0.4)
        real = VGroup(Text("Right answer", font_size=26, color=GREY_B), Text("1 crossing", font_size=40, color=YES_C)).arrange(DOWN, buff=0.25).move_to([4.2, 0.3, 0])
        self.show("crossing", real)
        a = boxed(start + "\n" + steps + "\n…", AI_C, 21,
                  t2c={"3. Take the wolf across.": NO_C, "5. Take the cabbage across.": NO_C, "7 times": NO_C}).scale(0.95).move_to([-2.5, -0.95, 0])
        tally = Text(f"“7” in {S['changed']['wrong']['river']} of {len(rs)} chats", font_size=28, color=NO_C).move_to([4.2, -1.5, 0])
        self.show("three", tally)
        self.show("claude", a, t=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def bridge(self):
        self.section(4)
        self.clear_stage()
        rs = replies("changed", "bridge")
        assert all("17" in r["reply"].split("\n")[0] for r in rs)
        q = bubble(rs[0]["q"], "you", chars=74, font_size=23).move_to([0, 2.45, 0])
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. First line of each reply.")), run_time=0.2)
        self.show("four", q, t=0.4)

        def side(name, holds, mins, x):
            deck = Rectangle(width=4.2, height=0.3, stroke_width=0, fill_color=GREY_BROWN, fill_opacity=1).move_to([x, -0.15, 0])
            who = VGroup(*[Dot(radius=0.17, color=BLUE_B) for _ in range(holds)]).arrange(RIGHT, buff=0.25).next_to(deck, UP, buff=0.12)
            return VGroup(Text(name, font_size=26, color=GREY_B).move_to([x, 0.95, 0]), deck, who), \
                Text(mins, font_size=32, color=YES_C).next_to(deck, DOWN, buff=0.25)
        (l, lm), (r, rm) = side("famous: holds 2", 2, "17 minutes", -3.4), side("ours: holds 4", 4, "10 minutes", 3.4)
        self.show("famous", l)
        self.show("17", lm)
        self.show("holds", r)
        self.show("10", rm)
        ans = VGroup(Text("Claude, 5 chats:", font_size=24, color=AI_C),
                     *[boxed("17 minutes", NO_C, 20) for _ in rs]).arrange(RIGHT, buff=0.18).scale_to_fit_width(12.6).move_to([0, -2.2, 0])
        self.show("claude", ans[0])
        self.at("17")
        self.play(LaggedStart(*[FadeIn(m) for m in ans[1:]], lag_ratio=0.25), run_time=0.9)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def score(self):
        self.section(5)
        self.clear_stage()
        s = S["changed"]
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. Every reply was read by hand.")),
                  FadeIn(Text("The same 15 puzzles, changed", font_size=36).to_edge(UP, buff=0.9)), run_time=0.2)
        g = self.grid(s["wrong"]).move_to([0, 0.45, 0])
        self.show("total", g, t=0.4)
        n = Text(f"{s['right']} of {s['of']} right", font_size=38, color=YES_C).move_to([0, -1.85, 0])
        self.show("66", n)
        self.at("nine")
        labs = VGroup(*[Text(p, font_size=22, color=NO_C).next_to(g[PUZZLES.index(p)], DOWN, buff=0.2) for p in s["wrong"]])
        self.play(FadeIn(labs), *[Indicate(VGroup(*g[PUZZLES.index(p)][:k]), color=NO_C, scale_factor=1.25) for p, k in s["wrong"].items()], run_time=0.8)
        self.show("old", Text("9 mistakes: each one is the famous puzzle's answer", font_size=30, color=YELLOW).move_to([0, -2.6, 0]))
        self.end_section()

    # ------------------------------------------------------------------ 6
    def story(self):
        self.section(6)
        self.clear_stage()
        r = replies("disguised", "bridge")[2]
        self.play(FadeIn(source(OURS + "Claude Haiku 5.5. With no warning, Claude Sonnet 5.5, a stronger model, got 74 of 75.")), run_time=0.2)
        q = bubble(r["q"], "you", chars=88, font_size=21).move_to([0, 2.65, 0])
        first = r["reply"].replace("**", "").split(". ")[0] + "."
        assert "10 minutes" in first
        a = bubble(first, font_size=23, chars=58).move_to([-1.6, 0.75, 0])
        self.show("four", q, t=0.4)
        self.show("five", a, Text("5 of 5 right", font_size=32, color=YES_C).next_to(a, RIGHT, buff=0.5))
        warn = "Careful: this may not be the puzzle you know.\nRead every word before you answer."
        assert warn.replace("\n", " ") in replies("warned", "bridge")[0]["q"]
        w = VGroup(Text("Our changed puzzles, plus a warning:", font_size=26, color=GREY_B), boxed(warn, YELLOW, 27)).arrange(DOWN, buff=0.25).move_to([-1.6, -1.45, 0])
        self.show("changed", w[0])
        self.show("warning", w[1])
        s = S["warned"]
        self.show("75", Text(f"{s['right']} of {s['of']} right", font_size=32, color=YES_C).next_to(w[1], RIGHT, buff=0.5))
        self.end_section()

    # ------------------------------------------------------------------ 7
    def study(self):
        self.section(7)
        self.clear_stage()
        self.show("princeton", source("Fascendini, McGregor, Gupta, Griffiths (Princeton), “The Riddle Riddle”, 25 Jun 2026. 30 riddle pairs. The models ran without “thinking” mode."))
        self.show("9", Text("9 AI models and 100 people", font_size=36).to_edge(UP, buff=0.7))

        def group(title, ex, ai, people, x):
            g = VGroup()
            for name, v, c, dx in (("AI", ai, AI_C, -0.85), ("people", people, ASK_C, 0.85)):
                b = Rectangle(width=1.2, height=3.0 * v / 100, stroke_width=0, fill_color=c, fill_opacity=0.85).move_to([x + dx, -1.35, 0], aligned_edge=DOWN)
                g.add(VGroup(b, Text(f"{v}%", font_size=26).next_to(b, UP, buff=0.1), Text(name, font_size=24, color=c).next_to(b, DOWN, buff=0.12)))
            return VGroup(Text(title, font_size=30).move_to([x, 2.1, 0]), Text(ex, font_size=20, color=GREY_B, line_spacing=0.7).move_to([x, -2.4, 0])), g
        h1, g1 = group("Real riddles", "“…a lion that hasn't eaten in three years”", 84.9, 50.5, -3.4)
        h2, g2 = group("Lookalikes, no trick", "“…a lion that hasn't eaten in three days”", 50.7, 80.5, 3.4)
        self.show("real", h1)
        self.show("models", g1, t=0.4)
        self.show("lookalikes", h2)
        self.show("people", g2[1])
        self.show("models", g2[0])
        self.end_section()

    # ------------------------------------------------------------------ 8
    def arc(self):
        self.section(8)
        self.clear_stage()

        def pic(cells, color, n=4, side=0.34):
            g = VGroup(*[Square(side, stroke_color=GREY_D, stroke_width=1, fill_color=color if (i // n, i % n) in cells else BLACK, fill_opacity=1)
                         for i in range(n * n)]).arrange_in_grid(rows=n, cols=n, buff=0)
            return g
        a, b = {(0, 0), (1, 0), (1, 1)}, {(0, 2), (0, 3), (1, 3)}

        def flip(s):
            return {(3 - r, c) for r, c in s}
        rows = VGroup(*[VGroup(pic(s, YELLOW), Text("→", font_size=34), pic(flip(s), ASK_C) if known else VGroup(pic(set(), BLACK), Text("?", font_size=44)))
                        .arrange(RIGHT, buff=0.3) for s, known in ((a, True), (b, True), ({(0, 1), (1, 1), (1, 2)}, False))])
        for r in rows[2:]:
            r[2][1].move_to(r[2][0])
        rows.arrange(DOWN, buff=0.3).move_to([-3.9, 0.35, 0])
        cap = Text("Find the rule.\n(our own example)", font_size=20, color=GREY_B, line_spacing=0.7).next_to(rows, DOWN, buff=0.2)
        self.show("arc", source("ARC Prize, 2026 results, 4 Dec 2026. Contest on ARC-AGI-2: best score on the secret test. Programs built for the contest."))
        self.show("picture", rows, cap, t=0.4)
        self.show("secret", Text("Secret picture puzzles", font_size=34).move_to([2.6, 2.7, 0]))

        def bar(year, v, y):
            back = Rectangle(width=5.6, height=0.8, stroke_color=GREY_C, stroke_width=1.5).move_to([0.6, y, 0], aligned_edge=LEFT)
            fill = Rectangle(width=5.6 * v / 100, height=0.8, stroke_width=0, fill_color=YES_C, fill_opacity=0.8).move_to(back, aligned_edge=LEFT)
            return VGroup(Text(year, font_size=30).next_to(back, LEFT, buff=0.3), back), VGroup(fill, Text(f"{v:.0f}%", font_size=32).next_to(fill.get_left(), RIGHT, buff=0.2))
        (y1, f1), (y2, f2) = bar("2025", 24.03, 1.1), bar("2026", 91.25, -0.5)
        self.show("2025", y1)
        self.show("24", f1)
        self.show("2026", y2)
        self.show("91", f2)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("PARTLY", "It can work things out. But when a question looks familiar, it may answer the one it remembers.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.show("partly", v[1], t=0.4)
        self.show("ai", v[2], t=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Take a riddle you know", "Change one detail, so the answer changes", "Ask a chatbot",
                      "Then add: “This may not be the puzzle you know. Read every word.”"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("take", "change", "ask", "then")):
            self.show(cue, row)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

"""Can AI Really…?, episode 3 — Can AI Really Know Facts?

Render from the repo root:  ./render.sh can-ai-really c03
Our numbers and quotes are read from code/c03_facts (scores.json, claude.json, run_papers.txt).
"""
import json
import re
from pathlib import Path

from manim import *

from can_common import AI_C, ASK_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c03_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c03_facts"
S = json.loads((C / "scores.json").read_text())["claude"]
D = json.loads((C / "claude.json").read_text())
DOIS = {m[0]: (int(m[2]), int(m[1])) for m in re.findall(r"^(\w+ \w+) DOIs: (\d+)  match: (\d+)", (C / "run_papers.txt").read_text(), re.M)}
OURS = "our test, 21 Dec 2026, "


def reply(key, name):
    return next(r for r in D[key] if r.get("name", r.get("topic")) == name)


class FactsVideo(VoicedScene):
    VIDEO = "c03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 3")
        self.question()     # 1
        self.people()       # 2-3
        self.why()          # 4
        self.sentence()     # 5
        self.goats()        # 6
        self.references()   # 7
        self.news()         # 8
        self.verdict()      # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def dots(self, right, wrong, rest, cols, r=0.11):
        """One dot per question: right, wrong, no year given."""
        cs = [YES_C] * right + [NO_C] * wrong + [GREY_D] * rest
        return VGroup(*[Dot(radius=r, color=c) for c in cs]).arrange_in_grid(cols=cols, buff=1.2 * r)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        a = Text("It sounds sure.", font_size=46, color=AI_C).move_to([0, 0.9, 0])
        b = Text("Does it know the facts?", font_size=46).move_to([0, -0.7, 0])
        self.at("sounds")
        self.play(FadeIn(a, shift=0.2 * UP), run_time=0.4)
        self.at("does")
        self.play(FadeIn(b, shift=0.2 * UP), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def panel(self, title, key, x):
        s = S[key]
        d = self.dots(s["right"], s["wrong"], s["didnt_say"], 10).move_to([x, -0.75, 0])
        return VGroup(Text(title, font_size=28).next_to(d, UP, buff=0.3), d)

    def people(self):
        self.section(2)
        self.clear_stage()
        src = source(OURS + "Claude Haiku 5.5, web search off. Birth years: Wikidata. This series is made with the help of Claude.")
        self.at("claude")
        self.play(FadeIn(src), run_time=0.3)
        e = reply("years", "Albert Einstein")
        q = bubble(e["q"], "you", chars=48, font_size=24).move_to([-2.2, 2.6, 0])
        a = bubble(e["reply"], font_size=26).next_to(q, RIGHT, buff=0.4)
        self.at("asked")
        self.play(FadeIn(q), run_time=0.4)
        self.at("einstein")
        self.play(FadeIn(a), run_time=0.3)
        p = self.panel("40 famous physicists", "years, well known", -3.5)
        n = Text("40 right", font_size=30, color=YES_C).next_to(p, DOWN, buff=0.3)
        self.at("40")
        self.play(FadeIn(p), FadeIn(n), run_time=0.5)
        self.end_section()

        self.section(3)
        g = reply("years", "Ernst von Angerer")
        q2 = bubble(g["q"], "you", chars=48, font_size=24).move_to([-2.2, 2.6, 0])
        a2 = bubble(g["reply"], font_size=26).next_to(q2, RIGHT, buff=0.4)
        s = S["years, little known"]
        p2 = self.panel("40 little-known physicists", "years, little known", 3.5)
        grey = VGroup(*[Dot(radius=0.11, color=GREY_D) for _ in range(40)]).arrange_in_grid(cols=10, buff=0.13).move_to(p2[1])
        self.at("40")
        self.play(FadeIn(p2[0]), FadeIn(grey), run_time=0.4)
        lab = VGroup(Text(f"{s['right']} right", font_size=28, color=YES_C), Text(f"{s['didnt_say']} not sure", font_size=28, color=GREY_A),
                     Text(f"{s['wrong']} wrong", font_size=28, color=NO_C)).arrange(RIGHT, buff=0.45).next_to(p2[1], DOWN, buff=0.3)
        self.at("one")
        self.play(FadeIn(lab[0]), FadeIn(p2[1][:1]), run_time=0.3)
        self.at("24")
        self.play(FadeIn(lab[1]), run_time=0.3)
        self.at("15")
        self.play(FadeIn(lab[2]), FadeIn(p2[1][1:1 + s["wrong"]]), run_time=0.4)
        self.at("one")
        self.play(FadeOut(q), FadeOut(a), FadeIn(q2), FadeIn(a2), run_time=0.4)
        self.at("39")
        real = Text(f"really {g['year']}", font_size=26, color=NO_C).next_to(a2, RIGHT, buff=0.3)
        self.play(FadeIn(real), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def why(self):
        self.section(4)
        self.clear_stage()
        src = source("Kalai et al. (OpenAI, Georgia Tech), “Why Language Models Hallucinate”, 4 Sep 2025. The marks are our example.")
        self.at("2025")
        self.play(FadeIn(src), run_time=0.3)
        head = Text("An exam question you can't answer", font_size=36).to_edge(UP, buff=0.8)
        self.at("student")
        self.play(FadeIn(head), run_time=0.3)

        def row(name, marks, c, y):
            t = Text(name, font_size=30).move_to([-4.6, y, 0], aligned_edge=LEFT)
            m = Text(marks, font_size=30, color=c).move_to([0.2, y, 0], aligned_edge=LEFT)
            return VGroup(t, m)
        rows = [row("Leave it blank", "0 points, always", NO_C, 1.3), row("Take a guess", "0 points, or 1 with luck", YES_C, 0.3)]
        self.at("blank")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.at("guess")
        self.play(FadeIn(rows[1]), run_time=0.3)
        quote = Text("“training and evaluation procedures reward guessing\nover acknowledging uncertainty”", font_size=30, line_spacing=0.8,
                     color=YELLOW).move_to([0, -1.5, 0])
        self.at("trained")
        self.play(FadeIn(quote), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def sentence(self):
        self.section(5)
        self.clear_stage()
        src = source(OURS + "Claude Haiku 5.5, web search off, the same 40 little-known physicists.")
        extra = "If you are not sure, reply: I don't know."
        g = reply("years_unsure", "Ernst von Angerer")
        q = Text(g["q"].replace(" Reply", "\nReply").replace(" " + extra, "\n" + extra), font_size=24, line_spacing=0.8, t2c={extra: YELLOW})
        box = RoundedRectangle(width=q.width + 0.6, height=q.height + 0.5, corner_radius=0.15, stroke_color=ASK_C, stroke_width=2,
                               fill_color=ASK_C, fill_opacity=0.12)
        q = VGroup(box, q.move_to(box)).move_to([-1.4, 2.65, 0])
        self.at("added")
        self.play(FadeIn(src), FadeIn(q), run_time=0.4)
        a = bubble(g["reply"], font_size=26).next_to(q, RIGHT, buff=0.4)
        self.at("reply")
        self.play(FadeIn(a), run_time=0.3)
        cols = VGroup()
        for t, key, x in (("before", "years, little known", -3.4), ("with the extra sentence", "years_unsure, little known", 3.4)):
            s = S[key]
            d = self.dots(s["right"], s["wrong"], s["didnt_say"], 10).move_to([x, -1.05, 0])
            lab = VGroup(Text(f"{s['right']} right", font_size=26, color=YES_C), Text(f"{s['didnt_say']} not sure", font_size=26, color=GREY_A),
                         Text(f"{s['wrong']} wrong", font_size=26, color=NO_C)).arrange(RIGHT, buff=0.45).next_to(d, DOWN, buff=0.3)
            cols.add(VGroup(Text(t, font_size=26).next_to(d, UP, buff=0.25), d, lab))
        self.at("wrong")
        self.play(FadeIn(cols[0]), run_time=0.3)
        self.at("to")
        self.play(FadeIn(cols[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def goats(self):
        self.section(6)
        self.clear_stage()
        src = source(OURS + "Claude Haiku 5.5, web search off. Real details: Crossref, the register of paper numbers.")
        g = reply("papers", "goats reading human facial expressions")
        assert "please verify this" in g["reply"] and "10.1098/rsos.181151" in g["reply"]
        q = bubble(g["q"], "you", chars=72, font_size=22).move_to([0, 2.95, 0])
        self.at("asked")
        self.play(FadeIn(src), FadeIn(q), run_time=0.4)
        heads = VGroup(Text("Claude's answer", font_size=24, color=AI_C).move_to([-4.3, 1.75, 0], aligned_edge=LEFT),
                       Text("The real paper", font_size=24, color=YES_C).move_to([1.9, 1.75, 0], aligned_edge=LEFT))
        title = "Goats prefer positive human\nemotional facial expressions"
        rows = [("Title", title, title, YES_C, 0.95),
                ("Authors", "Nawroth, Langbein, Coulon,\nGabor, Oesterwind,\nBenz-Schwarzburg, von Borell", "Nawroth, Albuquerque,\nSavalli, Single,\nMcElligott", NO_C, -0.2),
                ("Year", "2019", "2018", NO_C, -1.15), ("Number", "10.1098/rsos.181151", "10.1098/rsos.180491", NO_C, -1.75)]
        out = []
        for name, a, b, c, y in rows:
            out.append(VGroup(Text(name, font_size=22, color=GREY_B).move_to([-6.3, y, 0], aligned_edge=LEFT),
                              Text(a, font_size=22, color=c, line_spacing=0.7, t2c={"Nawroth": YES_C}).move_to([-4.3, y, 0], aligned_edge=LEFT),
                              Text(b, font_size=22, line_spacing=0.7).move_to([1.9, y, 0], aligned_edge=LEFT)))
        self.at("claude")
        self.play(FadeIn(heads), FadeIn(out[0]), run_time=0.4)
        self.at("authors")
        self.play(FadeIn(out[1]), run_time=0.3)
        self.at("year")
        self.play(FadeIn(out[2]), run_time=0.3)
        self.at("number")
        self.play(FadeIn(out[3]), run_time=0.3)
        sea = Text("this number leads to: “…are fisheries affecting seabird juvenile survival…”", font_size=20, color=NO_C)
        sea.move_to([-4.3, -2.3, 0], aligned_edge=LEFT)
        self.at("seabirds")
        self.play(FadeIn(sea), run_time=0.3)
        warn = Text("Claude added: “but please verify this.”", font_size=22, color=YELLOW).move_to([-4.3, -2.8, 0], aligned_edge=LEFT)
        self.at("tell")
        self.play(FadeIn(warn), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def references(self):
        self.section(7)
        self.clear_stage()
        src = source(OURS + "20 narrow topics. Claude Haiku 5.5, and Qwen2.5-0.5B-Instruct (a small open model from 2024).")
        head = Text("Does the reference number lead to the paper it named?", font_size=32).to_edge(UP, buff=0.7)
        self.play(FadeIn(src), FadeIn(head), run_time=0.3)
        rows = []
        for name, key, y in (("Claude, from memory", "claude papers", 1.5), ("Claude, with web search", "claude papers_web", -0.1), ("small model, from memory", "small papers", -1.7)):
            ok, n = DOIS[key]
            d = self.dots(ok, n - ok, 0, 27, r=0.065).move_to([-1.75, y, 0], aligned_edge=LEFT)
            t = Text(name, font_size=24).move_to([-6.4, y, 0], aligned_edge=LEFT)
            rows.append((VGroup(t, d), Text(f"{ok} of {n}", font_size=32, color=YES_C if ok == n else NO_C if ok == 0 else YELLOW).move_to([5.7, y, 0])))
        for (r, n), c1, c2 in zip(rows, ("memory", "web", "small"), ("right", "right", "one")):
            self.at(c1)
            self.play(FadeIn(r), run_time=0.3)
            self.at(c2)
            self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def news(self):
        self.section(8)
        self.clear_stage()
        src = source("European Broadcasting Union and BBC, “News Integrity in AI Assistants”, 22 Oct 2025.")
        self.at("2025")
        self.play(FadeIn(src), run_time=0.3)
        head = Text("Answers about the news, checked by journalists", font_size=34).to_edge(UP, buff=0.8)
        self.at("journalists")
        self.play(FadeIn(head), run_time=0.3)
        four = VGroup(*[Text(t, font_size=26, color=GREY_A) for t in ("ChatGPT", "Copilot", "Gemini", "Perplexity")]).arrange(RIGHT, buff=0.8).move_to([0, 1.7, 0])
        self.at("four")
        self.play(FadeIn(four), run_time=0.3)

        def bar(name, p, c, y):
            back = Rectangle(width=6.6, height=0.55, stroke_color=GREY_C, stroke_width=1.5).move_to([-0.5, y, 0], aligned_edge=LEFT)
            fill = Rectangle(width=6.6 * p, height=0.55, fill_color=c, fill_opacity=0.8, stroke_width=0).move_to(back, aligned_edge=LEFT)
            return VGroup(Text(name, font_size=26).next_to(back, LEFT, buff=0.35), back, fill, Text(f"{100 * p:.0f}%", font_size=28).next_to(fill.get_left(), RIGHT, buff=0.2))
        self.at("45")
        self.play(FadeIn(bar("at least one significant problem", 0.45, NO_C, 0.4)), run_time=0.4)
        self.at("significant")
        self.play(FadeIn(bar("serious problems with sources", 0.31, ORANGE, -0.6)), FadeIn(bar("major mistakes in the facts", 0.20, ORANGE, -1.6)), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("PARTLY", "It knows famous facts very well. On rare ones, a wrong answer can look just like a right one.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.at("partly")
        self.play(FadeIn(v[1]), run_time=0.4)
        self.at("good")
        self.play(FadeIn(v[2]), run_time=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Ask for three sources on a small topic you care about", "Open each one: does it exist?",
                      "Does it say what the chatbot claims?", "Next time, add: “If you are not sure, say so.”"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("ask", "open", "say", "next")):
            self.at(cue)
            self.play(FadeIn(row), run_time=0.3)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

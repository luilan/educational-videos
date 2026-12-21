"""Can AI Really…?, episode 2 — Can AI Really Understand?

Render from the repo root:  ./render.sh can-ai-really c02
Our numbers and quotes are read from code/c02_understand (scores.json, small.json, claude.json, kiwi.json).
"""
import json
import sys
from pathlib import Path

from manim import *

from can_common import AI_C, ASK_C, NO_C, YES_C, bubble, source, study_footer, try_card, verdict_card
from common import finish, next_up_card
from intro import play_token_intro
from voiced_scene import VoicedScene
from c02_script import NEXT, TAGLINE, TITLE

C = Path(__file__).parent / "code/c02_understand"
sys.path.insert(0, str(C))
from problems import make  # noqa: E402

S = json.loads((C / "scores.json").read_text())
SMALL = json.loads((C / "small.json").read_text())
KIWI = json.loads((C / "kiwi.json").read_text())
OURS = "our test, 21 Dec 2026, "
EX = 48                       # the example problem on screen: Ben's apples
P = make()[EX]
KIWI_Q = KIWI["replies"][0]["q"]


class UnderstandVideo(VoicedScene):
    VIDEO = "c02"

    def construct(self):
        play_token_intro(self, TITLE, 2, TAGLINE, label="CAN AI REALLY…?  ·  EPISODE 2")
        self.question()    # 1
        self.how()         # 2
        self.small()       # 3
        self.detail()      # 4
        self.kiwis()       # 5
        self.today()       # 6
        self.shared()      # 7
        self.gaps()        # 8
        self.verdict()     # 9-10

    def clear_stage(self, run_time=0.5):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    # ------------------------------------------------------------------ 1
    def question(self):
        self.section(1)
        a = Text("Does it understand?", font_size=46, color=YES_C).move_to([0, 0.9, 0])
        b = Text("Or is it a very good imitation?", font_size=46, color=NO_C).move_to([0, -0.7, 0])
        self.at("understand")
        self.play(FadeIn(a, shift=0.2 * UP), run_time=0.4)
        self.at("imitation")
        self.play(FadeIn(b, shift=0.2 * UP), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2
    def how(self):
        self.section(2)
        self.clear_stage()
        head = Text("How could we tell?", font_size=36).to_edge(UP, buff=0.8)
        self.play(FadeIn(head), run_time=0.3)
        a = bubble("What is half of 10?", "you", font_size=30).move_to([-3.4, 0.9, 0])
        b = bubble("Two friends share 10 euros equally. How much does each get?", "you", chars=28, font_size=30).move_to([3.2, 0.9, 0])
        five = Text("5", font_size=60, color=YES_C).move_to([0, -1.5, 0])
        self.at("same")
        self.play(FadeIn(a), run_time=0.3)
        self.at("different")
        self.play(FadeIn(b), run_time=0.3)
        self.at("wording")
        self.play(FadeIn(five), *[Create(Arrow(m.get_bottom(), five.get_center() + d, buff=0.35, color=GREY_B, stroke_width=4))
                                  for m, d in ((a, 0.1 * LEFT), (b, 0.1 * RIGHT))], run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3
    def grid(self, version, title, x):
        """100 dots, one per problem; the right ones lit."""
        s = S["small"][version]
        dots = VGroup(*[Dot(radius=0.085, color=YES_C if ok else GREY_D) for ok in sorted(s["ok"], reverse=True)])
        dots.arrange_in_grid(rows=10, cols=10, buff=0.1).move_to([x, -1.35, 0])
        n = Text(f"{s['right']} of 100", font_size=32, color=YES_C if s["right"] > 50 else NO_C).next_to(dots, UP, buff=0.22)
        t = Text(title, font_size=26).next_to(n, UP, buff=0.18)
        return VGroup(t, n, dots)

    def small(self):
        self.section(3)
        self.clear_stage()
        src = source(OURS + "Qwen2.5-0.5B-Instruct (a small open model), 100 made-up problems, steps written out.")
        q = bubble(P["original"], "you", chars=80, font_size=20).to_edge(UP, buff=0.4)
        self.at("small")
        self.play(FadeIn(src), FadeIn(q), run_time=0.4)
        cols = [self.grid(v, t, x) for v, t, x in (("original", "original", -4.2), ("spanish", "in Spanish", 0), ("reworded", "in other words", 4.2))]
        self.at("got")
        self.play(FadeIn(cols[0]), run_time=0.4)
        self.at("spanish")
        qs = bubble(P["spanish"], "you", chars=80, font_size=20).move_to(q)
        self.play(FadeOut(q), FadeIn(qs), run_time=0.3)
        self.at("again")
        self.play(FadeIn(cols[1]), run_time=0.3)
        self.at("other")
        qr = bubble(P["reworded"], "you", chars=80, font_size=20).move_to(q)
        self.play(FadeOut(qs), FadeIn(qr), run_time=0.3)
        self.at("only")
        self.play(FadeIn(cols[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def detail(self):
        self.section(4)
        self.clear_stage()
        t = Text(P["extra"].replace("others. ", "others.\n").replace("away. ", "away.\n"), font_size=26, line_spacing=0.8,
                 t2c={"5 of the apples are a bit smaller than the others.": YELLOW})
        box = RoundedRectangle(width=t.width + 0.6, height=t.height + 0.5, corner_radius=0.15, stroke_color=ASK_C, stroke_width=2,
                               fill_color=ASK_C, fill_opacity=0.12)
        q = VGroup(box, t.move_to(box))
        if q.width > 12.8:
            q.scale_to_fit_width(12.8)
        q.move_to([0, 2.1, 0])
        src = source(OURS + "Qwen2.5-0.5B-Instruct. Its working for this problem, shortened to the sums.")
        self.at("added")
        self.play(FadeIn(q), FadeIn(src), run_time=0.4)
        n = Text("6 of 100 right", font_size=34, color=NO_C).move_to([-3.6, -0.4, 0])
        self.at("six")
        self.play(FadeIn(n), run_time=0.3)
        half = Text("51 of 100: small ones taken away", font_size=26, color=GREY_A).move_to([-3.6, -1.3, 0])
        self.at("half")
        self.play(FadeIn(half), run_time=0.3)
        rows = VGroup(Text("49 + 34 = 83", font_size=30), Text("83 − 4 = 79", font_size=30), Text("79 − 5 = 74", font_size=30, color=NO_C),
                      Text("74 × 2 = 148", font_size=30), Text("(right answer: 158)", font_size=24, color=YES_C)).arrange(DOWN, buff=0.22).move_to([3.4, -1.05, 0])
        self.at("simply")
        self.play(FadeIn(rows), run_time=0.4)
        self.at("away")
        self.play(Create(SurroundingRectangle(rows[2], color=NO_C, buff=0.1)), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def kiwis(self):
        self.section(5)
        self.clear_stage()
        src = source("Mirzadeh et al. (Apple), “GSM-Symbolic”, Oct 2024: question and part of the reply, from Figure 7.")
        self.at("apple")
        self.play(FadeIn(src), run_time=0.3)
        q = bubble(KIWI_Q, "you", chars=74, font_size=24).move_to([0, 1.9, 0])
        self.at("boy")
        self.play(FadeIn(q), run_time=0.4)
        name = Text("o1-mini, 2024", font_size=22, color=GREY_B)
        a = bubble("However, on Sunday, 5 of these kiwis were smaller than average. We need to subtract them from the Sunday total: "
                   "88 (Sunday’s kiwis) - 5 (smaller kiwis) = 83 kiwis", chars=66, font_size=24).move_to([0, -0.7, 0])
        name.next_to(a, UP, buff=0.12).align_to(a, LEFT)
        self.at("leading")
        self.play(FadeIn(name), FadeIn(a), run_time=0.4)
        r = Text("It said 185. The right answer is 190.", font_size=28, color=NO_C).move_to([0, -2.3, 0])
        self.at("subtracted")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def today(self):
        self.section(6)
        self.clear_stage()
        src = source(OURS + "Claude Haiku 5.5, separate chats. This series is made with the help of Claude.")
        self.at("claude")
        reply = KIWI["replies"][0]["reply"].replace("**", "")
        t = Text(reply.replace("\n\n", "\n"), font_size=24, line_spacing=0.8)
        box = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.45, corner_radius=0.15, stroke_color=AI_C, stroke_width=2,
                               fill_color=AI_C, fill_opacity=0.12)
        b = VGroup(box, t.move_to(box)).move_to([0, 1.75, 0])
        self.play(FadeIn(src), FadeIn(b), run_time=0.4)
        ticks = VGroup(*[Text("190", font_size=30, color=YES_C) for _ in range(5)]).arrange(RIGHT, buff=0.6).move_to([0, -0.15, 0])
        self.at("correct")
        self.play(LaggedStart(*[FadeIn(k) for k in ticks], lag_ratio=0.3), run_time=0.8)
        self.at("famous")
        f = Text("Public since 2024: it may have seen this question before", font_size=24, color=YELLOW).move_to([0, -0.85, 0])
        self.play(FadeIn(f), run_time=0.3)
        rows = VGroup()
        for v, name in (("original", "original"), ("spanish", "in Spanish"), ("reworded", "in other words"), ("extra", "useless detail")):
            s = S["claude"][v]
            rows.add(VGroup(Text(name, font_size=24), Text(f"{s['right']} of {s['of']}", font_size=32, color=YES_C)).arrange(DOWN, buff=0.15))
        rows.arrange(RIGHT, buff=0.9, aligned_edge=DOWN).move_to([0, -2.3, 0])
        ours = Text("Our own problems:", font_size=22, color=GREY_B).next_to(rows, UP, buff=0.2)
        self.at("problems")
        self.play(FadeIn(ours), run_time=0.3)
        self.at("right")
        self.play(LaggedStart(*[FadeIn(r) for r in rows], lag_ratio=0.3), run_time=0.9)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def shared(self):
        self.section(7)
        self.clear_stage()
        src = source("Anthropic, “Tracing the thoughts of a large language model”, 27 Mar 2025. The company studied its own model.")
        head = Text("The opposite of “small”", font_size=34).to_edge(UP, buff=0.7)
        self.at("anthropic")
        self.play(FadeIn(src), FadeIn(head), run_time=0.4)
        ins, outs = VGroup(), VGroup()
        for lang, w, o, y in (("English", "small", "large", 1.4), ("French", "petit", "grand", -0.2), ("Chinese", "小", "大", -1.8)):
            f = {"font": "WenQuanYi Zen Hei"} if lang == "Chinese" else {}
            ins.add(VGroup(Text(lang, font_size=20, color=GREY_B), Text(w, font_size=36, color=ASK_C, **f)).arrange(DOWN, buff=0.1).move_to([-5, y, 0]))
            outs.add(Text(o, font_size=36, color=AI_C, **f).move_to([5, y, 0]))
        self.at("opposite")
        self.play(FadeIn(ins), run_time=0.4)
        mid = VGroup(*[VGroup(RoundedRectangle(width=2.5, height=0.8, corner_radius=0.2, stroke_color=YELLOW, fill_color=YELLOW, fill_opacity=0.15), Text(t, font_size=24))
                       for t in ("“small”", "“opposite”", "“large”")]).arrange(DOWN, buff=0.4).move_to([0, -0.2, 0])
        la = VGroup(*[Line(i.get_right() + 0.15 * RIGHT, [mid.get_left()[0] - 0.1, -0.2 + 0.35 * d, 0], color=GREY_B, stroke_width=3) for i, d in zip(ins, (1, 0, -1))])
        lb = VGroup(*[Line([mid.get_right()[0] + 0.1, -0.2 + 0.35 * d, 0], o.get_left() + 0.15 * LEFT, color=GREY_B, stroke_width=3) for o, d in zip(outs, (1, 0, -1))])
        self.at("same")
        self.play(Create(la), FadeIn(mid), run_time=0.6)
        self.at("whatever")
        self.play(Create(lb), FadeIn(outs), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def gaps(self):
        self.section(8)
        self.clear_stage()
        src = source("Mancoridis et al. (MIT, Harvard, Chicago), “Potemkin Understanding in Large Language Models”, Jun 2025.")
        self.at("2025")
        self.play(FadeIn(src), run_time=0.3)

        def bar(name, p, c, y):
            back = Rectangle(width=7, height=0.5, stroke_color=GREY_C, stroke_width=1.5).move_to([-0.9, y, 0], aligned_edge=LEFT)
            fill = Rectangle(width=7 * p, height=0.5, fill_color=c, fill_opacity=0.8, stroke_width=0).move_to(back, aligned_edge=LEFT)
            n = Text(f"{100 * p:.0f}%", font_size=28).next_to(back.get_left(), RIGHT, buff=0.2)
            return VGroup(Text(name, font_size=26).next_to(back, LEFT, buff=0.35), back, fill, n)
        a, b = bar("explained the idea correctly", 0.94, YES_C, 2.7), bar("then failed to give an example", 0.40, NO_C, 1.8)
        self.at("94")
        self.play(FadeIn(a), run_time=0.4)
        self.at("failed")
        self.play(FadeIn(b), run_time=0.4)
        who = Text("GPT-4o", font_size=22, color=GREY_B).move_to([-3.4, 0.95, 0])
        e = bubble("An ABAB scheme alternates rhymes: first and third lines rhyme, second and fourth rhyme.", chars=36, font_size=24).move_to([-3.4, -0.4, 0])
        self.at("explained")
        self.play(FadeIn(who), FadeIn(e), run_time=0.4)
        poem = VGroup(*[Text(t, font_size=26, t2c=c) for t, c in (("Wondrous winter calls out", {"out": YELLOW}), ("Shivering under the frost", {}),
                                                                  ("Lies a lonely cat, sitting soft", {"soft": NO_C}), ("Alone but hardly lost", {}))])
        poem.arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.4, -0.2, 0])
        self.at("finished")
        self.play(FadeIn(poem), run_time=0.4)
        no = Text("“out” and “soft” should rhyme", font_size=24, color=NO_C).next_to(poem, DOWN, buff=0.4)
        self.at("didnt")
        self.play(FadeIn(no), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9-10
    def verdict(self):
        self.section(9)
        self.clear_stage()
        v = verdict_card("PARTLY", "Good chatbots cope with new wording. But a good explanation doesn't prove understanding.")
        self.play(FadeIn(v[0]), run_time=0.2)
        self.at("partly")
        self.play(FadeIn(v[1]), run_time=0.4)
        self.at("good")
        self.play(FadeIn(v[2]), run_time=0.4)
        self.end_section()

        self.section(10)
        self.clear_stage()
        t = try_card(["Ask a question you know the answer to", "Ask it again in other words",
                      "Add a detail that changes nothing", "Does the answer still hold?"])
        self.at("try")
        self.play(FadeIn(t[0]), FadeIn(study_footer()), run_time=0.3)
        for row, cue in zip(t[1], ("take", "reword", "add", "does")):
            self.at(cue)
            self.play(FadeIn(row), run_time=0.3)
        self.end_section()
        self.wait(0.8)
        self.clear_stage()
        self.play(FadeIn(next_up_card(NEXT)), run_time=0.4)
        finish(self, hold=1.6)

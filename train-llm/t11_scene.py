"""Train Your Own LLM, episode 11 — What It Learned, and What It Didn't.

Render from the repo root:  ./render.sh train-llm t11
Numbers: code/t11_what_it_learned/{learned.json, learned_t06model.json, copies.json}.
"""
import json
import textwrap
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t11_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 11"
HERE = Path(__file__).parent / "code/t11_what_it_learned"
L = json.loads((HERE / "learned.json").read_text())
L6 = json.loads((HERE / "learned_t06model.json").read_text())
COP = json.loads((HERE / "copies.json").read_text())
EX = {e["name"]: e for e in L["consistency"]["examples"]}
CODE = """def windows(ids):                  # one 64-bit hash per 13-token window
    h = 0
    for k in range(13):
        h = h * P + ids[k:k + n]
    return h
IDX = np.sort(windows(train))      # once: 546M hashes, 4.4 GB
pos = np.searchsorted(IDX, h)      # each lookup: a binary search
found = IDX[pos] == h"""


def wrap(t, width=70, lines=6):
    t = " ".join(t.split())
    return "\n".join(textwrap.wrap(t, width)[:lines])


class LearnedVideo(VoicedScene):
    VIDEO = "t11"

    def construct(self):
        play_token_intro(self, TITLE, 11, TAGLINE, label=SERIES_LABEL)
        self.hook()          # 1
        self.names()         # 2-3
        self.limits()        # 4
        self.copy_measure()  # 5
        self.copy_result()   # 6-7
        self.longest()       # 8
        self.verdict()       # 9
        self.code()          # 10
        self.outro()         # 11

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def bar(self, lab, v, c, y, scale=6.0):
        r = Rectangle(width=scale * v, height=0.6, fill_color=c, fill_opacity=0.85, stroke_width=0).move_to([-0.6, y, 0], aligned_edge=LEFT)
        return VGroup(r, Text(lab, font_size=22, color=c).next_to([-0.6, y, 0], LEFT, buff=0.25),
                      Text(f"{100 * v:.0f}%", font_size=24).next_to(r, RIGHT, buff=0.15))

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        qs = VGroup(Text("Does it keep its characters straight?", font_size=34),
                    Text("Is it writing, or copying?", font_size=34)).arrange(DOWN, buff=0.6)
        self.at("characters")
        self.play(FadeIn(qs[0]), run_time=0.4)
        self.at("writing")
        self.play(FadeIn(qs[1]), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def names(self):
        self.section(2)
        self.clear_stage()
        p = Text("“Once upon a time, there was a girl named Lily.”  … 120 more tokens", font_size=24, color=GREY_A).to_edge(UP, buff=0.8)
        self.at("200")
        self.play(FadeIn(p), run_time=0.4)
        h = Text("the name is used again", font_size=24).move_to([0, 1.6, 0])
        self.play(FadeIn(h), run_time=0.3)
        for lab, v, c, cue, y in (("one day (episode 9)", L["consistency"]["name_again"], YELLOW, "99", 0.5),
                                  ("44 minutes (episode 6)", L6["consistency"]["name_again"], GREY_A, "85", -0.6)):
            g = self.bar(lab, v, c, y)
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        self.end_section()

        self.section(3)
        self.clear_stage()
        z = EX["Zoe"]["text"]
        t = Text(wrap("Zoe." + z, 64, 5), font=MONO, font_size=20, line_spacing=0.9,
                 t2c={" she ": GREEN_B, "She ": GREEN_B, " her ": GREEN_B, "Her ": GREEN_B}).move_to([0, 1.2, 0])
        n = Text(f"he/she words matching the character: {100 * L['consistency']['pronoun_match']:.0f}%", font_size=28, color=YELLOW).move_to([0, -1.2, 0])
        self.at("96")
        self.play(FadeIn(t), FadeIn(n), run_time=0.5)
        c = Text("rough count: a mother in a boy's story also counts as a “wrong” she", font_size=20, color=GREY_A).next_to(n, DOWN, buff=0.4)
        self.at("rough")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def limits(self):
        self.section(4)
        self.clear_stage()
        txt = wrap(EX["Lily"]["text"], 64, 6)
        t = Text(txt, font=MONO, font_size=20, line_spacing=0.9, t2c={"found all her friends": RED_B}).move_to([0, 1.0, 0])
        self.at("lily")
        self.play(FadeIn(t), run_time=0.5)
        g = VGroup(Text("learned: grammar, names", font_size=26, color=GREEN_B),
                   Text("much less: how the world works", font_size=26, color=RED_B)).arrange(DOWN, buff=0.25).move_to([0, -2.1, 0])
        self.at("grammar")
        self.play(FadeIn(g[0]), run_time=0.3)
        self.at("world")
        self.play(FadeIn(g[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def copy_measure(self):
        self.section(5)
        self.clear_stage()
        words = "Lily opened the box and found a big , soft bear . She hugged it and smiled".split()
        toks = VGroup(*[Text(w, font=MONO, font_size=22) for w in words]).arrange(RIGHT, buff=0.18).move_to([0, 2.0, 0])
        self.play(FadeIn(toks), run_time=0.4)
        win = SurroundingRectangle(toks[0:13], color=YELLOW, buff=0.1)
        lab = Text("13 tokens", font_size=20, color=YELLOW).next_to(win, DOWN, buff=0.12)
        self.at("13")
        self.play(Create(win), FadeIn(lab), run_time=0.4)
        win2 = SurroundingRectangle(toks[1:14], color=YELLOW, buff=0.1)
        win3 = SurroundingRectangle(toks[2:15], color=YELLOW, buff=0.1)
        self.play(Transform(win, win2), lab.animate.next_to(win2, DOWN, buff=0.12), run_time=0.4)
        self.play(Transform(win, win3), lab.animate.next_to(win3, DOWN, buff=0.12), run_time=0.4)
        idx = VGroup(RoundedRectangle(width=6.4, height=1.4, corner_radius=0.15, color=BLUE_C),
                     Text("training data: 546,039,024 windows", font_size=24, color=BLUE_B)).move_to([0, -1.2, 0])
        idx[1].move_to(idx[0])
        ar = Arrow(lab.get_bottom(), idx.get_top(), color=GREY_B, buff=0.15)
        self.at("546")
        self.play(GrowArrow(ar), FadeIn(idx), run_time=0.5)
        s = Text("a sorted index of 64-bit hashes (4.4 GB)", font_size=20, color=GREY_A).next_to(idx, DOWN, buff=0.25)
        self.at("hashes")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6-7
    def copy_result(self):
        self.section(6)
        self.clear_stage()
        h = Text("share of 13-token windows found in the training data", font_size=24).to_edge(UP, buff=0.8)
        self.play(FadeIn(h), run_time=0.3)
        g = self.bar("unseen test stories (baseline)", L["copying"]["test_stories"]["share"], GREY_A, 1.0, scale=20)
        self.at("15")
        self.play(FadeIn(g), run_time=0.4)
        self.end_section()

        self.section(7)
        for lab, v, c, cue, y in (("one-day model's samples", L["copying"]["samples"]["share"], YELLOW, "21", -0.1),
                                  ("episode 6 model's samples", L6["copying"]["samples"]["share"], GREY_B, "14", -1.2)):
            g = self.bar(lab, v, c, y, scale=20)
            self.at(cue)
            self.play(FadeIn(g), run_time=0.4)
        t = Text("longer training: more fluent, and more repetition of what it read", font_size=22, color=YELLOW).move_to([0, -2.6, 0])
        self.at("longer")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def longest(self):
        self.section(8)
        self.clear_stage()
        best = COP["longest"][0]
        h = Text(f"longest copied stretch: {best['tokens']} tokens", font_size=28, color=YELLOW).to_edge(UP, buff=0.8)
        self.at("58")
        self.play(FadeIn(h), run_time=0.3)
        t = Text(wrap("Once upon a time" + best["text"], 64, 6), font=MONO, font_size=20, line_spacing=0.9).move_to([0, 0.4, 0])
        n = Text("every 13-token piece of it appears somewhere in the training data", font_size=20, color=GREY_A).next_to(t, DOWN, buff=0.5)
        self.at("every")
        self.play(FadeIn(t), FadeIn(n), run_time=0.5)
        g = Text("the most generic story there is", font_size=24, color=GREEN_B).next_to(n, DOWN, buff=0.4)
        self.at("generic")
        self.play(FadeIn(g), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def verdict(self):
        self.section(9)
        self.clear_stage()
        g = VGroup(Text("mostly recombines familiar phrases", font_size=32),
                   Text("memorises the commonest ones", font_size=32),
                   Text("no secret text · no originality", font_size=28, color=YELLOW)).arrange(DOWN, buff=0.45)
        for x, cue in zip(g, ("recombines", "memorizes", "secret")):
            self.at(cue)
            self.play(FadeIn(x), run_time=0.35)
        self.end_section()

    # ------------------------------------------------------------------ 10
    def code(self):
        self.section(10)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("hash")
        self.play(Create(hl), run_time=0.2)
        self.at("sort")
        self.play(highlight(hl, code, 5), run_time=0.2)
        self.at("binary")
        self.play(highlight(hl, code, 6), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 11
    def outro(self):
        self.section(11)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        part = Text("PART 4 · FROM MODEL TO CHATBOT", font_size=22, color=GREY_B).next_to(card, UP, buff=0.6)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), FadeIn(part), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

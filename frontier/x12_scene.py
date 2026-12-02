"""The Frontier, episode 12 — Memory the Agent Manages.

Render from the repo root:  ./render.sh frontier x12
Numbers come from code/x12_memory_the_agent_manages (results.json, results_lookup.json, results_exact.json) and
episodes 10-11.
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from x12_script import NEXT, TAGLINE, TITLE
from frontier_common import BAD, EDIT_C, GOOD, MODEL_C, paper_card, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "THE FRONTIER  ·  EPISODE 12"
D = "code/x12_memory_the_agent_manages"
RUNS = json.load(open(f"{D}/results.json"))["runs"]
RUNS.update(json.load(open(f"{D}/results_lookup.json"))["runs"])
RUNS.update(json.load(open(f"{D}/results_exact.json"))["runs"])
X11 = json.load(open("code/x11_memory_by_retrieval/results.json"))["runs"]["retrieve 3"]
SMALL, BIG, FACTS, LOOK, EXACT = (RUNS[k] for k in ("agent notes", "agent notes, 4B manager", "agent facts",
                                                    "agent facts + lookup", "agent facts + exact lookup"))
NOTE_C, KEY_C, RET_C = EDIT_C, TEAL_C, GREY_B
CODE = """facts[(a, b)] = f"1 {a} = {n} {b}s"     # store: file the rule under its unit pair
target, source = parse(question)         # "How many crinths is 7 crints?"
recalled = [facts[(source, target)]]     # recall: look up the question's own pair"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


def adapt(r):
    return r["score"]["adaptation"]["accuracy"]


class AgentNotesVideo(VoicedScene):
    VIDEO = "x12"

    def construct(self):
        play_token_intro(self, TITLE, 12, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.the_notebook()   # 2
        self.small()       # 3
        self.big()         # 4
        self.keyed()       # 5
        self.lookup()      # 6
        self.task151()     # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def notebook(self, lines, pos, width=7.6, font=16, title="notebook", marks=None):
        box = RoundedRectangle(corner_radius=0.12, width=width, height=0.34 * 12 + 0.7, color=NOTE_C)
        t = Text(title, font_size=20, color=NOTE_C).next_to(box, UP, buff=0.1)
        rows = VGroup()
        for i in range(12):
            s = lines[i] if i < len(lines) else ""
            txt = Text(f"{i + 1:>2}. {s}", font=MONO, font_size=font, color=(marks or {}).get(i, GREY_A))
            if txt.width > width - 0.4:
                txt = Text(f"{i + 1:>2}. {s[:int(len(s) * (width - 0.6) / txt.width)]}…", font=MONO, font_size=font, color=(marks or {}).get(i, GREY_A))
            rows.add(txt)
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.1).move_to(box).align_to(box, LEFT).shift(0.2 * RIGHT)
        return VGroup(box, t, rows).move_to(pos)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        a = Text("episode 11: retrieval recalled rules that had changed (94% of post-change questions)", font_size=22, color=GREY_B).move_to([0, 2.8, 0])
        self.at("retrieval")
        self.play(FadeIn(a), run_time=0.4)
        card = paper_card("MemGPT: Towards LLMs as Operating Systems", "Packer et al. · UC Berkeley · arXiv 2310.08560 · Oct 2023",
                          ["the model moves information in and out of its memory by function calls"], width=10.6).move_to([0, 1.0, 0])
        self.at("memgpt", "berkeley")
        self.play(FadeIn(card), run_time=0.5)
        chips = VGroup(*[RoundedRectangle(corner_radius=0.1, width=3.8, height=0.7, color=NOTE_C).add(Text(t, font=MONO, font_size=20, color=NOTE_C))
                         for t in ("add_note(text)", "replace_note(n, text)", "delete_note(n)")]).arrange(RIGHT, buff=0.4).move_to([0, -1.0, 0])
        for c in chips:
            c[1].move_to(c[0])
        for c, cue in zip(chips, ("write", "replace", "delete")):
            self.at(cue)
            self.play(FadeIn(c), run_time=0.3)
        m = Text("memory as a tool, not a cache", font_size=28, color=MODEL_C).move_to([0, -2.3, 0])
        self.at("tool")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. setup
    def the_notebook(self):
        self.section(2)
        self.clear_stage()
        nb = self.notebook([], [-3.2, -0.2, 0], width=5.0)
        q = Text("question", font_size=26).move_to([3.4, 1.0, 0])
        ar = Arrow([-0.5, 1.0, 0], q.get_left(), buff=0.2, color=GREY_B)
        lab = Text("put before every question", font_size=18, color=GREY_B).next_to(ar, UP, buff=0.1)
        self.at("notebook")
        self.play(FadeIn(nb), run_time=0.5)
        self.at("before", "question")
        self.play(GrowArrow(ar), FadeIn(q), FadeIn(lab), run_time=0.4)
        k = VGroup(Text("after each lesson, a keeper makes one tool call:", font_size=20, color=GREY_A),
                   Text("add · replace · delete · no change", font=MONO, font_size=20, color=NOTE_C)).arrange(DOWN, buff=0.15).move_to([3.4, -1.2, 0])
        self.at("keeper")
        self.play(FadeIn(k), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 3. small keeper
    def small(self):
        self.section(3)
        self.clear_stage()
        lines = SMALL["recalled"][119]
        nb = self.notebook(lines, [-2.0, -0.3, 0], width=8.6, font=14, title="the 0.5B model's notebook at question 120")
        self.at("small")
        self.play(FadeIn(nb), run_time=0.6)
        ops = SMALL["ops"]
        c1 = Text(f"add: {ops['add']}", font_size=26, color=NOTE_C).move_to([4.8, 1.2, 0])
        c2 = Text(f"replace: {ops['replace']}", font_size=26, color=NOTE_C).move_to([4.8, 0.5, 0])
        self.at("180")
        self.play(FadeIn(c1), run_time=0.3)
        self.at("19")
        self.play(FadeIn(c2), run_time=0.3)
        w = Text("= the last 12 lessons", font_size=22, color=GREY_A).move_to([4.8, -0.4, 0])
        self.at("became")
        self.play(FadeIn(w), run_time=0.3)
        s = Text(pct(SMALL["overall"]), font_size=44, color=BAD).move_to([4.8, -1.5, 0])
        self.at("percent")
        self.play(FadeIn(s), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. 4B keeper
    def big(self):
        self.section(4)
        self.clear_stage()
        lines = BIG["recalled"][239]
        marks = {i: BAD for i, l in enumerate(lines) if l.strip() == "1 farn = 5 farms"}
        nb = self.notebook(lines, [-2.2, -0.3, 0], width=7.6, font=16, title="Qwen3-4B's notebook at the end", marks=marks)
        self.at("larger")
        self.play(FadeIn(nb), run_time=0.6)
        c = Text("clean rules", font_size=24, color=GOOD).move_to([4.6, 1.6, 0])
        self.at("clean")
        self.play(FadeIn(c), run_time=0.3)
        r = Text(f"replace: {BIG['ops']['replace']}\n(often the wrong note)", font_size=22, color=NOTE_C, line_spacing=0.85).move_to([4.6, 0.6, 0])
        self.at("wrong")
        self.play(FadeIn(r), run_time=0.3)
        d = Text("4 copies of one rule", font_size=22, color=BAD).move_to([4.6, -0.4, 0])
        self.at("copies")
        self.play(FadeIn(d), run_time=0.3)
        s = VGroup(Text(pct(BIG["overall"], 1), font_size=44, color=BAD), Text("last 5 lines: 22.5%", font_size=20, color=GREY_B)).arrange(DOWN, buff=0.15).move_to([4.6, -1.7, 0])
        self.at("22")
        self.play(FadeIn(s[0]), run_time=0.3)
        self.at("window")
        self.play(FadeIn(s[1]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. keyed facts
    def keyed(self):
        self.section(5)
        self.clear_stage()
        h = Text("the model only writes the rule; the tool files it under its two units", font_size=24, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("bookkeeping")
        self.play(FadeIn(h), run_time=0.4)
        rows = [("(glorp, glorb)", "1 glorp = 5 glorbs"), ("(blen, crint)", "1 blen = 4 crints"), ("(crint, crinth)", "1 crint = 6 crinths")]
        tab = VGroup(*[VGroup(Text(k, font=MONO, font_size=20, color=KEY_C), Text(v, font=MONO, font_size=20)).arrange(RIGHT, buff=0.6) for k, v in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.25).move_to([-3.0, 0.9, 0])
        self.at("files")
        self.play(FadeIn(tab), run_time=0.5)
        new = Text("1 crint = 4 crinths", font=MONO, font_size=20, color=GOOD).move_to(tab[2][1])
        self.at("replaces")
        self.play(Transform(tab[2][1], new), run_time=0.6)
        hit = Text(f"right rule in memory: {pct(FACTS['hit_rate'])} of questions", font_size=24, color=KEY_C).move_to([3.4, 1.2, 0])
        self.at("85")
        self.play(FadeIn(hit), run_time=0.3)
        allf = VGroup(Text("shown every stored fact (~18, some wrong):", font_size=22, color=GREY_A),
                      Text(f"overall {pct(FACTS['overall'])}", font_size=30, color=BAD),
                      Text(f"after the change {pct(adapt(FACTS))}", font_size=30, color=BAD)).arrange(DOWN, buff=0.2).move_to([0, -1.8, 0])
        self.at("every")
        self.play(FadeIn(allf[0]), run_time=0.3)
        self.at("22")
        self.play(FadeIn(allf[1]), run_time=0.3)
        self.at("three")
        self.play(FadeIn(allf[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. lookup
    def lookup(self):
        self.section(6)
        self.clear_stage()
        base_y, unit = -2.3, 4.2
        line = Line([-6.2, base_y, 0], [6.2, base_y, 0], color=GREY_C)
        items = [("facts about\neither unit", LOOK, NOTE_C, "19"), ("the question's\nown pair", EXACT, KEY_C, "65"), ("retrieval\n(episode 11)", X11, RET_C, "39")]
        h = VGroup(Text("solid: overall", font_size=20, color=GREY_A), Text("faded: after the change", font_size=20, color=GREY_B)).arrange(RIGHT, buff=0.8).to_edge(UP, buff=0.5)
        self.play(Create(line), FadeIn(h), run_time=0.3)
        for i, (lab, r, col, cue) in enumerate(items):
            x = -4.2 + i * 4.2
            o = Rectangle(width=1.1, height=r["overall"] * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x - 0.65, base_y, 0], aligned_edge=DOWN)
            a = Rectangle(width=1.1, height=adapt(r) * unit, stroke_width=0, fill_color=col, fill_opacity=0.45).move_to([x + 0.65, base_y, 0], aligned_edge=DOWN)
            g = VGroup(o, a, Text(pct(r["overall"]), font_size=22, color=col).next_to(o, UP, buff=0.08),
                       Text(pct(adapt(r)), font_size=22, color=col).next_to(a, UP, buff=0.08),
                       Text(lab, font_size=18, color=col, line_spacing=0.8).next_to([x, base_y, 0], DOWN, buff=0.15))
            self.at(cue)
            self.play(FadeIn(g), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. task 151
    def task151(self):
        self.section(7)
        self.clear_stage()
        q = Text("task 151: How many crinths is 7 crints?   (new rule: 1 crint = 4 crinths → 28)", font_size=22).to_edge(UP, buff=0.6)
        self.at("151")
        self.play(FadeIn(q), run_time=0.4)
        def panel(y, title, line, reply, ok, col):
            t = Text(title, font_size=22, color=col).move_to([-4.6, y, 0])
            l = Text(line, font=MONO, font_size=16, color=GREY_A).move_to([0.6, y, 0])
            r = Text(f"→ {reply} " + ("✓" if ok else "✗"), font_size=26, color=GOOD if ok else BAD).move_to([5.6, y, 0])
            return VGroup(t, l, r)
        a = panel(0.8, "retrieval", "How many crinths is 7 crints? The answer was 42, ...", 42, False, RET_C)
        b = panel(-1.0, "keyed memory", "1 crint = 4 crinths.", 28, True, KEY_C)
        self.at("42")
        self.play(FadeIn(a), run_time=0.5)
        self.at("keyed")
        self.play(FadeIn(b[:2]), run_time=0.4)
        self.at("28")
        self.play(FadeIn(b[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("managing memory = writing + reading", font_size=30),
                       Text("a key makes both exact: overwrite by key, recall by key", font_size=26, color=KEY_C),
                       Text("here code chose the key, not the model", font_size=26, color=EDIT_C),
                       Text("a small model couldn't keep free notes in order", font_size=26, color=BAD)).arrange(DOWN, buff=0.45).move_to([0, 0.2, 0])
        for it, cue in zip(items, ("writing", "key", "code", "small")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=20)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("file")
        self.play(Create(hl), run_time=0.2)
        self.at("look")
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

"""Evaluating LLMs, Hands-On, episode 5 — Multiple Choice Two Ways.

Render from the repo root:  ./render.sh evals e05
Numbers come from code/e05_multiple_choice (mc.json, mc_results.json).
"""
import json
import re

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e05_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 5"
D = "code/e05_multiple_choice/"
R = json.load(open(D + "mc_results.json"))
ITEMS = json.load(open(D + "mc.json"))
BASE_C = "#E8A33D"
METHODS = [("generated letter", "letter\nwritten"), ("letter probability", "most probable\nletter"),
           ("option probability", "option text\nprobability"), ("per token", "per token\n(normalised)")]
MCOL = [SCORE_C, SCORE_C, CHECK_C, NOISE_C]
CODE = """for shift in range(4):                                   # every option in every position
    opts = options[shift:] + options[:shift]
    right[shift] = ask(model, question, opts) == opts.index(answer)
consistent = all(right)                                  # right in every order"""


def pct(x):
    return f"{100 * x:.1f}%".replace(".0%", "%")


class MCVideo(VoicedScene):
    VIDEO = "e05"

    def construct(self):
        play_token_intro(self, TITLE, 5, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.two_ways()    # 2
        self.easy()        # 3
        self.length()      # 4
        self.hard()        # 5
        self.rotate()      # 6
        self.copies()      # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def prompt_box(self, text, size=18):
        t = Text(text, font=MONO, font_size=size, color=GREY_A, line_spacing=0.8)
        return VGroup(SurroundingRectangle(t, color=GREY_D, buff=0.2), t)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        it = ITEMS[0]
        p = self.prompt_box(f"Question: {it['question']}\n" + "".join(f"{'ABCD'[i]}. {o}\n" for i, o in enumerate(it["options"])) + "Answer:", 22).move_to([0, 0.4, 0])
        self.at("multiple")
        self.play(FadeIn(p), run_time=0.5)
        q = Text("how do we read the model's choice?", font_size=28, color=SCORE_C).move_to([0, -2.4, 0])
        self.at("read")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. two ways
    def two_ways(self):
        self.section(2)
        self.clear_stage()
        it = ITEMS[0]
        left = VGroup(Text("1. with the letters", font_size=24, color=SCORE_C),
                      self.prompt_box(f"Question: {it['question']}\n" + "".join(f"{'ABCD'[i]}. {o}\n" for i, o in enumerate(it["options"])) + "Answer:", 15),
                      Text("→ the letter written, or\n   the most probable letter", font_size=18, color=GREY_A, line_spacing=0.8)).arrange(DOWN, buff=0.3).move_to([-3.4, 0.0, 0])
        sc = R["predictions"]["base"]["cloze_sum"]["0"]
        right = VGroup(Text("2. without the letters", font_size=24, color=CHECK_C),
                       self.prompt_box(f"Question: {it['question']}\nAnswer: ____", 15),
                       VGroup(*[Text(f"{o:<8} log-probability {s:6.1f}", font=MONO, font_size=15, color=GOOD if k == it["answer"] else GREY_B) for k, (o, s) in enumerate(zip(it["options"], sc))]).arrange(DOWN, aligned_edge=LEFT, buff=0.08)).arrange(DOWN, buff=0.3).move_to([3.4, 0.0, 0])
        self.at("letters")
        self.play(FadeIn(left[:2]), run_time=0.4)
        self.at("writes")
        self.play(FadeIn(left[2]), run_time=0.3)
        self.at("hide")
        self.play(FadeIn(right), run_time=0.5)
        self.end_section()

    def method_bars(self, setname, x0, base_y=-2.2, unit=3.6):
        g = VGroup()
        for mi, (m, mc) in enumerate((("instruct", MODEL_C), ("base", BASE_C))):
            for k, ((key, lab), col) in enumerate(zip(METHODS, MCOL)):
                v = R["models"][m][setname][key]["accuracy"]
                x = x0 + k * 2.2 + mi * 0.75
                r = Rectangle(width=0.65, height=max(0.04, v * unit), stroke_width=0, fill_color=mc, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(pct(v), font_size=13, color=mc).next_to(r, UP, buff=0.05)))
        labs = VGroup(*[Text(lab, font_size=14, color=col, line_spacing=0.7).next_to([x0 + k * 2.2 + 0.375, base_y, 0], DOWN, buff=0.12) for k, ((_, lab), col) in enumerate(zip(METHODS, MCOL))])
        bl = Line([x0 - 0.6, base_y, 0], [x0 + 3 * 2.2 + 1.4, base_y, 0], color=GREY_C)
        leg = VGroup(Text("instruct", font_size=16, color=MODEL_C), Text("base", font_size=16, color=BASE_C)).arrange(RIGHT, buff=0.4)
        return VGroup(bl, g, labs, leg)

    # ------------------------------------------------------------------ 3. easy
    def easy(self):
        self.section(3)
        self.clear_stage()
        t = Text(f"capitals: {sum(1 for i in ITEMS if i['set'] == 'capitals')} questions, each in 4 orders", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        b = self.method_bars("capitals", -3.9)
        b[3].next_to(t, DOWN, buff=0.15)
        self.at("capital")
        self.play(FadeIn(t), FadeIn(b[0]), FadeIn(b[2]), FadeIn(b[3]), FadeIn(VGroup(*[b[1][i] for i in (0, 1, 2, 4, 5, 6)])), run_time=0.7)
        self.at("dividing")
        self.play(FadeIn(b[1][3]), FadeIn(b[1][7]), run_time=0.4)
        self.at("83")
        self.play(Indicate(b[1][7]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 4. length
    def length(self):
        self.section(4)
        self.clear_stage()
        it = next(i for i in ITEMS if i["question"] == "What is the capital of Spain?")
        P = R["predictions"]["base"]
        s, t_, L = P["cloze_sum"][str(it["id"])], P["cloze_per_token"][str(it["id"])], P["lens"][str(it["id"])]
        hdr = Text(f"{it['question']}   (base model)", font_size=24, color=GREY_A).to_edge(UP, buff=0.7)
        self.at("spain")
        self.play(FadeIn(hdr), run_time=0.3)
        rows = VGroup(VGroup(*[Text(h, font_size=18, color=GREY_B) for h in ("option", "tokens", "log-probability", "per token")]))
        for o, a, n, p in zip(it["options"], s, L, t_):
            col = GOOD if o == "Madrid" else (BAD if o == "Ulaanbaatar" else GREY_A)
            rows.add(VGroup(Text(o, font_size=22, color=col), Text(str(n), font_size=22, color=col), Text(f"{a:.2f}", font_size=22, color=col), Text(f"{p:.2f}", font_size=22, color=col)))
        for r in rows:
            for j, c in enumerate(r):
                c.move_to([-4.0 + j * 2.8, 0, 0])
        for i, r in enumerate(rows):
            r.shift((1.4 - i * 0.6) * UP)
        self.at("unlikely")
        self.play(FadeIn(rows[0]), FadeIn(VGroup(*[r[:3] for r in rows[1:]])), run_time=0.6)
        self.at("tokens")
        self.play(Indicate(rows[2][1]), run_time=0.5)
        self.at("per")
        self.play(FadeIn(VGroup(*[r[3] for r in rows[1:]])), run_time=0.5)
        n = Text("averaging per token favours long names", font_size=24, color=NOISE_C).to_edge(DOWN, buff=0.6)
        self.at("rewards")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. hard
    def hard(self):
        self.section(5)
        self.clear_stage()
        it = next(i for i in ITEMS if i["set"] == "arithmetic")
        t = Text(f"arithmetic: {it['question']}   options: {', '.join(it['options'])}", font_size=17, color=GREY_A).scale_to_fit_width(12.5).to_edge(UP, buff=0.5)
        self.at("harder")
        self.play(FadeIn(t), run_time=0.4)
        G = R["models"]["base"]["arithmetic"]["letter probability"]
        base_y, unit = -2.2, 5.0
        g = VGroup()
        for k in range(4):
            v = G["picked_letter"][k]
            x = 1.4 + k * 1.3
            r = Rectangle(width=0.9, height=max(0.04, v * unit), stroke_width=0, fill_color=BASE_C, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v), font_size=17, color=BASE_C).next_to(r, UP, buff=0.06), Text("ABCD"[k], font_size=22, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
        quarter = DashedLine([0.8, base_y + 0.25 * unit, 0], [6.2, base_y + 0.25 * unit, 0], color=CTRL_C)
        ql = Text("25% each, if no letter\nwere favoured", font_size=14, color=CTRL_C, line_spacing=0.8).next_to(quarter, LEFT, buff=0.1)
        acc = VGroup(Text("base model, reading the letter:", font_size=20, color=GREY_A),
                     Text(pct(G["accuracy"]), font_size=44, color=BASE_C),
                     Text("guessing: 25%", font_size=18, color=CTRL_C)).arrange(DOWN, buff=0.2).move_to([-3.8, 0.0, 0])
        self.at("39")
        self.play(FadeIn(acc), run_time=0.4)
        bl = Line([0.8, base_y, 0], [6.2, base_y, 0], color=GREY_C)
        h = Text("which letter it picks", font_size=18, color=GREY_A).move_to([3.4, 1.6, 0])
        self.at("letters")
        self.play(Create(bl), FadeIn(h), FadeIn(g), FadeIn(quarter), FadeIn(ql), run_time=0.6)
        self.at("61")
        self.play(Indicate(g[3]), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 6. rotate
    def rotate(self):
        self.section(6)
        self.clear_stage()
        G = R["models"]["base"]["arithmetic"]["letter probability"]
        t = Text("every question in all 4 orders: accuracy by where the right answer sits", font_size=21, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("rotate")
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -2.0, 3.8
        g = VGroup()
        for k in range(4):
            v = G["accuracy_by_position"][k]
            x = -5.0 + k * 1.3
            r = Rectangle(width=0.9, height=max(0.04, v * unit), stroke_width=0, fill_color=BASE_C, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            g.add(VGroup(r, Text(pct(v), font_size=17, color=BASE_C).next_to(r, UP, buff=0.06), Text(f"right\nanswer {'ABCD'[k]}", font_size=14, color=GREY_B, line_spacing=0.7).next_to([x, base_y, 0], DOWN, buff=0.12)))
        bl = Line([-5.7, base_y, 0], [-0.6, base_y, 0], color=GREY_C)
        self.play(Create(bl), FadeIn(g), run_time=0.5)
        res = VGroup(Text(f"right in every order: {pct(G['right_in_all_4_orders'])}", font_size=26, color=BAD),
                     Text(f"right in at least one order: {pct(G['right_in_some_order'])}", font_size=26, color=GREY_A),
                     Text("the score is mostly a favourite letter", font_size=22, color=CHECK_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([3.3, 0.0, 0])
        self.at("every")
        self.play(FadeIn(res[0]), run_time=0.3)
        self.at("least")
        self.play(FadeIn(res[1]), run_time=0.3)
        self.at("favorite")
        self.play(FadeIn(res[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. copies
    def copies(self):
        self.section(7)
        self.clear_stage()
        it = next(i for i in ITEMS if i["set"] == "arithmetic")
        sc = R["predictions"]["base"]["cloze_sum"][str(it["id"])]
        acc = R["models"]["base"]["arithmetic"]["option probability"]["accuracy"]
        t = Text(f"scoring the option text (no letters): {pct(acc)}", font_size=26, color=CHECK_C).to_edge(UP, buff=0.6)
        self.at("scoring")
        self.play(FadeIn(t), run_time=0.3)
        q = Text(it["question"], font_size=20, color=GREY_A).scale_to_fit_width(12).move_to([0, 1.5, 0])
        qnums = set(re.findall(r"\d+", it["question"]))
        rows = VGroup(*[Text(f"{o:>4}   log-probability {s:6.2f}" + ("   ← in the question" if o in qnums else ("   ← right" if k == it["answer"] else "")),
                             font=MONO, font_size=18, color=BAD if o in qnums else (GOOD if k == it["answer"] else GREY_B)) for k, (o, s) in enumerate(zip(it["options"], sc))]).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to([0, 0.0, 0])
        self.play(FadeIn(q), FadeIn(rows), run_time=0.5)
        ar = [i for i in ITEMS if i["set"] == "arithmetic"]
        def pick(i):
            return max(range(4), key=lambda k: R["predictions"]["base"]["cloze_sum"][str(i["id"])][k])
        n_copy = sum(1 for i in ar if pick(i) != i["answer"] and i["options"][pick(i)] in set(re.findall(r"\d+", i["question"])))
        c = Text(f"the most probable option is a number from the question: {n_copy} of {len(ar)}", font_size=22, color=BAD).move_to([0, -1.8, 0])
        self.at("199")
        self.play(FadeIn(c), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        rows = [("letter", R["models"]["base"]["arithmetic"]["letter probability"]["accuracy"], SCORE_C),
                ("right in every order", R["models"]["base"]["arithmetic"]["letter probability"]["right_in_all_4_orders"], BAD),
                ("option text", R["models"]["base"]["arithmetic"]["option probability"]["accuracy"], CHECK_C)]
        tbl = VGroup(*[VGroup(Text(a, font_size=26, color=c), Text(pct(v), font_size=26, color=c)).arrange(RIGHT, buff=0.6) for a, v, c in rows]).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([0, 1.2, 0])
        h = Text("the same model, the same arithmetic questions:", font_size=20, color=GREY_B).next_to(tbl, UP, buff=0.3)
        self.at("same")
        self.play(FadeIn(h), FadeIn(tbl), run_time=0.5)
        m = VGroup(Text("rotate the options", font_size=26, color=GOOD), Text("compare with guessing", font_size=26, color=GOOD),
                   Text("report right-in-every-order", font_size=26, color=GOOD)).arrange(RIGHT, buff=0.6).move_to([0, -1.6, 0])
        m.scale_to_fit_width(min(m.width, 12.5))
        self.at("rotate")
        self.play(FadeIn(m), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=19)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("every")
        self.play(Create(hl), run_time=0.2)
        self.at("orders")
        self.play(highlight(hl, code, 3), run_time=0.2)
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

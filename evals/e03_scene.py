"""Evaluating LLMs, Hands-On, episode 3 — The Prompt Changes the Score.

Render from the repo root:  ./render.sh evals e03
Numbers come from code/e03_prompt_sensitivity (formats.json, analysis.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e03_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 3"
D = "code/e03_prompt_sensitivity/"
F = json.load(open(D + "formats.json"))
A = json.load(open(D + "analysis.json"))
BENCH = json.load(open(D + "bench.json"))
INS = F["scores"]["instruct"]
BASE_C = "#E8A33D"
CODE = """for wrapper in ("chat", "plain"):
    for shots in (0, 3):
        for q_label, a_label in [("Q:", "A:"), ("Question:", "Answer:"), ("Problem:", "Solution:")]:
            score(model, [build(q, q_label, a_label, shots, wrapper) for q in bench])"""


def pct(x):
    return f"{100 * x:.1f}%".replace(".0%", "%")


class PromptVideo(VoicedScene):
    VIDEO = "e03"

    def construct(self):
        play_token_intro(self, TITLE, 3, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.formats()     # 2
        self.labels()      # 3
        self.examples()    # 4
        self.wrapper()     # 5
        self.models()      # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        line = NumberLine(x_range=[0, 100, 10], length=11, color=GREY_C).move_to([0, -0.3, 0])
        labs = VGroup(*[Text(f"{v}%", font_size=16, color=GREY_B).next_to(line.n2p(v), DOWN, buff=0.15) for v in range(0, 101, 20)])
        t = Text("Qwen2.5-0.5B-Instruct · 200 questions · 12 prompt formats", font_size=24, color=GREY_A).move_to([0, 2.4, 0])
        self.at("same")
        self.play(FadeIn(t), Create(line), FadeIn(labs), run_time=0.5)
        seen, dots = {}, VGroup()
        for v in sorted(INS.values()):
            j = seen.get(round(v, 2), 0)
            seen[round(v, 2)] = j + 1
            dots.add(Dot(line.n2p(100 * v) + (0.22 + 0.2 * j) * UP, radius=0.08, color=SCORE_C))
        self.at("wording")
        self.play(LaggedStart(*[FadeIn(d, scale=0.5) for d in dots], lag_ratio=0.1), run_time=1.2)
        r = Text(f"{pct(min(INS.values()))} to {pct(max(INS.values()))}", font_size=34, color=SCORE_C).move_to([0, -1.8, 0])
        self.at("60")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. formats
    def formats(self):
        self.section(2)
        self.clear_stage()
        dims = VGroup(Text("labels:  Q: … A:   ·   Question: … Answer:   ·   Problem: … Solution:", font_size=22, color=SCORE_C),
                      Text("examples:  none   ·   three solved problems", font_size=22, color=CHECK_C),
                      Text("wrapper:  the chat template   ·   plain text", font_size=22, color=MODEL_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 1.6, 0])
        for d, cue in zip(dims, ("label", "examples", "chat")):
            self.at(cue)
            self.play(FadeIn(d), run_time=0.3)
        ex = Text("Q: Lena has 14 cards. Lena gets 9 more cards. How many cards does Lena have now?\nA: 23\n\n"
                  "…\n\nQ: Noor has 65 pencils in a case. Noor gets 7 more pencils. How many pencils does Noor have now?\nA:",
                  font=MONO, font_size=15, color=GREY_A, line_spacing=0.8).scale_to_fit_width(11.5).move_to([0, -1.2, 0])
        box = SurroundingRectangle(ex, color=GREY_D, buff=0.2)
        cap = Text("plain text · 3 examples · Q:/A:   (3 × 2 × 2 = 12 formats; at most 12 tokens; greedy)", font_size=16, color=GREY_B).next_to(box, DOWN, buff=0.15)
        self.at("tokens")
        self.play(FadeIn(ex), Create(box), FadeIn(cap), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 3. labels
    def labels(self):
        self.section(3)
        self.clear_stage()
        L = A["labels_zero_shot"]
        t = Text("plain text, no examples, same question", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.play(FadeIn(t), run_time=0.3)
        oa = F["outputs"]["instruct"][L["a"]]
        ob = F["outputs"]["instruct"][L["b"]]
        import re
        def first(o):
            m = re.findall(r"-?\d+", o)
            return int(m[0]) if m else None
        i = next(k for k, (x, y, bb) in enumerate(zip(oa, ob, BENCH)) if first(x) == bb["answer"] and x.strip()[:1].isdigit() and not y.strip()[:1].isdigit())
        q = BENCH[i]["question"]

        def panel(label_q, label_a, out, score, col, x):
            prompt = Text(f"{label_q} {q[:34]}…\n{label_a}", font=MONO, font_size=15, color=GREY_A, line_spacing=0.8)
            o = Text("→ " + out.strip().split("\n")[0][:30] + ("…" if len(out.strip()) > 30 else ""), font_size=18, color=col)
            s_ = Text(pct(score), font_size=40, color=col)
            return VGroup(prompt, o, s_).arrange(DOWN, buff=0.35).move_to([x, 0.0, 0])
        pa = panel("Q:", "A:", oa[i], L["score_a"], GOOD, -3.5)
        pb = panel("Question:", "Answer:", ob[i], L["score_b"], BAD, 3.5)
        self.at("31")
        self.play(FadeIn(pa), run_time=0.5)
        self.at("question")
        self.play(FadeIn(pb[:2]), run_time=0.4)
        n = Text(f"right only with Q/A: {L['only_a']} questions; only with Question/Answer: {L['only_b']}", font_size=19, color=GREY_B).move_to([0, -2.4, 0])
        self.at("1")
        self.play(FadeIn(pb[2]), FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 4. examples
    def examples(self):
        self.section(4)
        self.clear_stage()
        fm = F["formats"]
        base_y, unit = -2.0, 4.0
        g = VGroup()
        order = [f for f in fm if "0 examples" in f] + [f for f in fm if "3 examples" in f]
        for i, f in enumerate(order):
            v = INS[f]
            x = -5.6 + i * 0.95 + (0.5 if i >= 6 else 0)
            col = CHECK_C if "3 examples" in f else CTRL_C
            r = Rectangle(width=0.6, height=max(0.04, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
            lab = f.split(" · ")[2].replace("Question:/Answer:", "Quest./Ans.").replace("Problem:/Solution:", "Prob./Sol.")
            g.add(VGroup(r, Text(pct(v), font_size=14, color=col).next_to(r, UP, buff=0.05),
                         Text(f"{f.split(' · ')[0]}\n{lab}", font_size=11, color=GREY_B, line_spacing=0.7).next_to([x, base_y, 0], DOWN, buff=0.1)))
        bl = Line([-6.1, base_y, 0], [6.1, base_y, 0], color=GREY_C)
        h0 = Text("no examples", font_size=20, color=CTRL_C).move_to([-3.2, 1.6, 0])
        h3 = Text("three solved examples", font_size=20, color=CHECK_C).move_to([3.2, 1.6, 0])
        self.play(Create(bl), FadeIn(g[:6]), FadeIn(h0), run_time=0.5)
        self.at("examples")
        self.play(FadeIn(g[6:]), FadeIn(h3), run_time=0.5)
        sp = A["spread"]["instruct"]["3 examples"]
        r = Text(f"with examples: {pct(sp[0])} to {pct(sp[1])}", font_size=24, color=CHECK_C).move_to([3.2, 2.3, 0])
        self.at("53")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. wrapper
    def wrapper(self):
        self.section(5)
        self.clear_stage()
        PC = A["plain_vs_chat"]
        t = Text("three examples, averaged over the three labels", font_size=22, color=GREY_A).to_edge(UP, buff=0.6)
        self.at("wrapper")
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -1.6, 4.5
        g = VGroup()
        for gi, (m, mc) in enumerate((("instruct", MODEL_C), ("base", BASE_C))):
            for j, (key, lab, col) in enumerate((("a", "plain text", GOOD), ("b", "chat template", mc))):
                v = PC[m][key]
                x = -4.6 + gi * 3.6 + j * 1.5
                r = Rectangle(width=1.1, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(pct(round(v, 3)), font_size=18, color=col).next_to(r, UP, buff=0.08),
                             Text(lab, font_size=15, color=GREY_B).next_to([x, base_y, 0], DOWN, buff=0.12)))
            g.add(Text("instruct" if m == "instruct" else "base", font_size=20, color=mc).move_to([-3.85 + gi * 3.6, base_y - 0.8, 0]))
        bl = Line([-5.4, base_y, 0], [1.6, base_y, 0], color=GREY_C)
        self.at("averaged")
        self.play(Create(bl), FadeIn(g), run_time=0.6)
        s = VGroup(*[Text(f"{m}: plain − chat = {100 * PC[m]['diff']:+.1f} points\n95% interval {100 * PC[m]['ci95'][0]:+.1f} to {100 * PC[m]['ci95'][1]:+.1f}",
                          font_size=19, color=GOOD, line_spacing=0.8) for m in ("instruct", "base")]).arrange(DOWN, aligned_edge=LEFT, buff=0.4).move_to([4.4, 0.3, 0])
        n = Text("(bootstrap over the 200 questions)", font_size=15, color=GREY_B).next_to(s, DOWN, buff=0.25)
        self.at("interval")
        self.play(FadeIn(s), FadeIn(n), run_time=0.4)
        self.end_section()

    # ------------------------------------------------------------------ 6. two models
    def models(self):
        self.section(6)
        self.clear_stage()
        t = Text("two models of the same size, the six formats with examples", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        leg = VGroup(Text("Qwen2.5-0.5B-Instruct (chat-tuned)", font_size=18, color=MODEL_C), Text("Qwen2.5-0.5B (base)", font_size=18, color=BASE_C)).arrange(RIGHT, buff=0.6).next_to(t, DOWN, buff=0.2)
        self.at("second")
        self.play(FadeIn(t), FadeIn(leg), run_time=0.4)
        base_y, unit = -1.7, 4.4
        g = VGroup()
        for i, row in enumerate(A["model_vs_model"]):
            x = -5.0 + i * 2.0
            pair = VGroup()
            for j, (v, col) in enumerate(((row["instruct"], MODEL_C), (row["base"], BASE_C))):
                r = Rectangle(width=0.7, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x - 0.38 + 0.76 * j, base_y, 0], aligned_edge=DOWN)
                pair.add(VGroup(r, Text(pct(v), font_size=13, color=col).next_to(r, UP, buff=0.05)))
            f = row["format"].replace("3 examples · ", "").replace("Question:/Answer:", "Quest./Ans.").replace("Problem:/Solution:", "Prob./Sol.")
            pair.add(Text(f.replace(" · ", "\n"), font_size=13, color=GREY_B, line_spacing=0.7).next_to([x, base_y, 0], DOWN, buff=0.12))
            d = row["instruct"] - row["base"]
            pair.add(Text(f"{100 * d:+.1f}", font_size=16, color=MODEL_C if d > 0 else BASE_C).move_to([x, base_y + 0.65 * unit + 0.5, 0]))
            g.add(pair)
        bl = Line([-6.0, base_y, 0], [6.0, base_y, 0], color=GREY_C)
        self.play(Create(bl), FadeIn(VGroup(*[p[:3] for p in g])), run_time=0.8)
        self.at("point")
        self.play(FadeIn(g[0][3]), Circumscribe(g[0][:2], color=BASE_C), run_time=0.6)
        self.at("six")
        self.play(FadeIn(g[2][3]), Circumscribe(g[2][:2], color=MODEL_C), run_time=0.6)
        IB = A["instruct_vs_base"]
        r = Text(f"averaged over the six: instruct {100 * IB['diff']:+.1f} points, 95% interval {100 * IB['ci95'][0]:+.1f} to {100 * IB['ci95'][1]:+.1f}",
                 font_size=20, color=CHECK_C).to_edge(DOWN, buff=0.35)
        self.at("averaged")
        self.play(*[FadeIn(p[3]) for k, p in enumerate(g) if k not in (0, 2)], FadeIn(r), run_time=0.5)
        self.end_section()

    # ------------------------------------------------------------------ 7. lesson
    def lesson(self):
        self.section(7)
        self.clear_stage()
        items = VGroup(Text("try several formats", font_size=30, color=SCORE_C),
                       Text("report the spread", font_size=30, color=NOISE_C),
                       Text("compare models across all of them", font_size=30, color=CHECK_C)).arrange(DOWN, buff=0.45)
        for it, cue in zip(items, ("several", "spread", "compare")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8. code
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=18)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("encode")
        self.play(Create(hl), run_time=0.2)
        self.play(highlight(hl, code, 3), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9. outro
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card_ = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card_, shift=0.2 * UP), FadeIn(study_footer()), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

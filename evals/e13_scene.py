"""Evaluating LLMs, Hands-On, episode 13 — Evaluating Agents.

Render from the repo root:  ./render.sh evals e13
Numbers come from code/e13_agents (agent.json, reliability.json).
"""
import json

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from e13_script import NEXT, TAGLINE, TITLE
from evals_common import BAD, CHECK_C, CTRL_C, GOOD, MODEL_C, NOISE_C, SCORE_C, study_footer
from voiced_scene import VoicedScene

SERIES_LABEL = "EVALUATING LLMs, HANDS-ON  ·  EPISODE 13"
AG = json.load(open("code/e13_agents/agent.json"))
RL = json.load(open("code/e13_agents/reliability.json"))
CODE = """from math import comb
def pass_hat_k(n, c, k):       # all k of k runs succeed (c of n runs did)
    return comb(c, k) / comb(n, k)"""


def pct(x, d=0):
    return f"{100 * x:.{d}f}%"


class AgentVideo(VoicedScene):
    VIDEO = "e13"

    def construct(self):
        play_token_intro(self, TITLE, 13, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.harness()     # 2
        self.claude()      # 3
        self.qwen()        # 4
        self.behaviour()   # 5
        self.done()        # 6
        self.reliability() # 7
        self.lesson()      # 8
        self.code()        # 9
        self.outro()       # 10

    def clear_stage(self, *keep, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects if m not in keep], run_time=run_time)

    def grid(self, model, title, col_ok=GOOD):
        d = AG["models"][model]
        rows = VGroup()
        for t, runs in d["runs"].items():
            row = VGroup(*[Square(0.26, stroke_width=0.5, stroke_color=GREY_D, fill_color=col_ok if e["success"] else BAD, fill_opacity=0.9) for e in runs]).arrange(RIGHT, buff=0.04)
            rows.add(VGroup(Text(t, font_size=12, color=GREY_B).next_to(row, LEFT, buff=0.12), row))
        for r in rows:
            r[0].align_to(rows[0][0], RIGHT)
        rows.arrange(DOWN, buff=0.05, aligned_edge=RIGHT)
        s = sum(e["success"] for v in d["runs"].values() for e in v)
        n = sum(len(v) for v in d["runs"].values())
        hd = Text(f"{title}: {s} of {n}", font_size=20, color=col_ok if s else BAD).next_to(rows, UP, buff=0.2)
        return VGroup(hd, rows)

    # ------------------------------------------------------------------ 1. hook
    def hook(self):
        self.section(1)
        loop = VGroup()
        for name, col in (("agent", MODEL_C), ("action", SCORE_C), ("harness", CHECK_C), ("result", GOOD)):
            c = Circle(radius=0.7, color=col)
            loop.add(VGroup(c, Text(name, font_size=20, color=col).move_to(c)))
        for i, p in enumerate(([-2.2, 1.2, 0], [2.2, 1.2, 0], [2.2, -1.4, 0], [-2.2, -1.4, 0])):
            loop[i].move_to(p)
        arrows = VGroup(*[CurvedArrow(loop[i].get_center() + 0.75 * (loop[(i + 1) % 4].get_center() - loop[i].get_center()) / np.linalg.norm(loop[(i + 1) % 4].get_center() - loop[i].get_center()),
                                      loop[(i + 1) % 4].get_center() - 0.75 * (loop[(i + 1) % 4].get_center() - loop[i].get_center()) / np.linalg.norm(loop[(i + 1) % 4].get_center() - loop[i].get_center()),
                                      angle=-0.4, color=GREY_B) for i in range(4)])
        self.at("agent")
        self.play(FadeIn(loop), Create(arrows), run_time=0.8)
        q = Text("success one run, failure the next", font_size=22, color=NOISE_C).move_to([0, -2.8, 0])
        self.at("succeed")
        self.play(FadeIn(q), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2. harness
    def harness(self):
        self.section(2)
        self.clear_stage()
        acts = VGroup(*[VGroup(RoundedRectangle(width=2.4, height=0.8, corner_radius=0.1, color=SCORE_C), Text(a, font_size=20, color=SCORE_C))
                        for a in ("read a file", "write a file", "run the tests", "finish")])
        for a in acts:
            a[1].move_to(a[0])
        acts.arrange(RIGHT, buff=0.3).move_to([0, 1.6, 0])
        self.at("harness")
        self.play(LaggedStart(*[FadeIn(a) for a in acts], lag_ratio=0.2), run_time=0.8)
        notes = VGroup(Text("our code carries out each action in a sandbox (a fresh folder; tests in a separate, limited process)", font_size=18, color=GREY_A),
                       Text("hidden tests: the agent sees only which tests pass or fail", font_size=18, color=GREY_A),
                       Text(f"10 small coding tasks · each run {AG['runs_per_task']} times · at most {AG['max_steps']} steps", font_size=20, color=CHECK_C)).arrange(DOWN, buff=0.25).move_to([0, -0.4, 0])
        self.at("sandbox")
        self.play(FadeIn(notes[:2]), run_time=0.4)
        self.at("eight")
        self.play(FadeIn(notes[2]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 3. claude
    def claude(self):
        self.section(3)
        self.clear_stage()
        h = self.grid("haiku", "Claude Haiku").move_to([-3.4, 0.2, 0])
        s = self.grid("sonnet", "Claude Sonnet").move_to([3.0, 0.2, 0])
        self.at("haiku")
        self.play(FadeIn(h), run_time=0.5)
        self.at("sonnet")
        self.play(FadeIn(s), run_time=0.5)
        n = Text("first, easier task set: Claude Haiku 80 of 80 too", font_size=18, color=GREY_B).to_edge(DOWN, buff=0.7)
        m = Text("a benchmark every agent passes can't tell them apart", font_size=22, color=CHECK_C).to_edge(DOWN, buff=0.25)
        self.at("easier")
        self.play(FadeIn(n), run_time=0.3)
        self.at("apart")
        self.play(FadeIn(m), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4. qwen
    def qwen(self):
        self.section(4)
        self.clear_stage()
        a = self.grid("qwen", "Qwen2.5-0.5B, hidden tests").move_to([-3.3, 0.5, 0])
        b = self.grid("qwen-easy", "Qwen, easier tasks, visible tests").move_to([3.3, 0.5, 0])
        self.at("none")
        self.play(FadeIn(a), run_time=0.4)
        self.at("visible")
        self.play(FadeIn(b), run_time=0.4)
        q = RL["agents"]["qwen-easy"]["actions"]
        n = Text(f"easier tasks, 40 runs: {q.get('test', 0)} test runs, {q.get('write', 0)} writes", font_size=20, color=BAD).to_edge(DOWN, buff=0.4)
        self.at("over")
        self.play(FadeIn(n), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5. behaviour
    def behaviour(self):
        self.section(5)
        self.clear_stage()
        t = Text("actions per run (average over 80 runs)", font_size=22, color=GREY_A).to_edge(UP, buff=0.5)
        self.at("differ")
        self.play(FadeIn(t), run_time=0.3)
        base_y, unit = -1.8, 0.9
        g = VGroup()
        acts = ("read", "write", "test", "finish")
        for mi, (m, col) in enumerate((("haiku", SCORE_C), ("sonnet", CHECK_C))):
            d = RL["agents"][m]
            for k, a in enumerate(acts):
                v = d["actions"].get(a, 0) / d["runs"]
                x = -5.4 + k * 1.5 + mi * 0.6
                r = Rectangle(width=0.5, height=max(0.03, v * unit), stroke_width=0, fill_color=col, fill_opacity=0.85).move_to([x, base_y, 0], aligned_edge=DOWN)
                g.add(VGroup(r, Text(f"{v:.1f}", font_size=14, color=col).next_to(r, UP, buff=0.05)))
        labs = VGroup(*[Text(a, font_size=16, color=GREY_B).move_to([-5.1 + k * 1.5, base_y - 0.25, 0]) for k, a in enumerate(acts)])
        leg = VGroup(Text("Claude Haiku", font_size=18, color=SCORE_C), Text("Claude Sonnet", font_size=18, color=CHECK_C)).arrange(RIGHT, buff=0.4).move_to([-3.0, 2.3, 0])
        bl = Line([-6.0, base_y, 0], [0.0, base_y, 0], color=GREY_C)
        self.play(Create(bl), FadeIn(g), FadeIn(labs), FadeIn(leg), run_time=0.6)
        H, S_ = RL["agents"]["haiku"], RL["agents"]["sonnet"]
        facts = VGroup(Text(f"Sonnet: {S_['mean_steps']:.1f} steps; finishes in {S_['called_finish']} of 80", font_size=18, color=CHECK_C),
                       Text("Haiku: passes after its first write (step 2), every run", font_size=18, color=SCORE_C),
                       Text(f"  then rewrites; {H['mean_steps']:.1f} steps; finishes in {H['called_finish']} of 80", font_size=18, color=SCORE_C),
                       Text(f"cost per solved task: Haiku ${H['cost_per_success']:.4f}, Sonnet ${S_['cost_per_success']:.4f}", font_size=18, color=GREY_A)).arrange(DOWN, aligned_edge=LEFT, buff=0.22).move_to([3.6, 0.0, 0])
        self.at("first")
        self.play(FadeIn(facts[:2]), run_time=0.4)
        self.at("47")
        self.play(FadeIn(facts[2]), run_time=0.3)
        self.at("cent")
        self.play(FadeIn(facts[3]), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6. done
    def done(self):
        self.section(6)
        self.clear_stage()
        t = Text("never trust an agent's own “done”", font_size=30, color=BAD).move_to([0, 1.6, 0])
        self.at("trust")
        self.play(FadeIn(t), run_time=0.3)
        e, h = RL["agents"]["qwen-easy"], RL["agents"]["qwen"]
        f = VGroup(Text(f"Qwen said “finish” with failing tests: {e['finished_but_failed']} times (easier tasks), {h['finished_but_failed']} (hidden tests)", font_size=20, color=GREY_A),
                   Text(f"… {e['finish_at_step_1'] + h['finish_at_step_1']} of them before doing anything at all", font_size=20, color=GREY_A)).arrange(DOWN, buff=0.2).move_to([0, 0.2, 0])
        self.at("17")
        self.play(FadeIn(f), run_time=0.4)
        r = Text("the harness runs the tests itself after every run", font_size=24, color=GOOD).move_to([0, -1.5, 0])
        self.at("reruns")
        self.play(FadeIn(r), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 7. reliability
    def reliability(self):
        self.section(7)
        self.clear_stage()
        defs = VGroup(Text("pass@k: at least one of k runs succeeds", font_size=20, color=SCORE_C),
                      Text("pass^k: all k runs succeed (what deployment needs)", font_size=20, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.12).to_edge(UP, buff=0.4)
        self.at("reliability")
        self.play(FadeIn(defs[0]), run_time=0.3)
        self.at("hat")
        self.play(FadeIn(defs[1]), run_time=0.3)
        ks = ["1", "2", "5", "10"]
        ax = Axes(x_range=[0, 3, 1], y_range=[0, 1, 0.25], x_length=6.0, y_length=3.6, tips=False, axis_config={"color": GREY_C}).move_to([-1.6, -0.9, 0])
        xl = VGroup(*[Text(k, font_size=15, color=GREY_B).next_to(ax.c2p(i, 0), DOWN, buff=0.1) for i, k in enumerate(ks)])
        yl = VGroup(*[Text(f"{int(v * 100)}%", font_size=14, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.08) for v in (0, 0.5, 1)])
        xt = Text("k", font_size=15, color=GREY_B).next_to(xl, DOWN, buff=0.08)
        st = Text("episode 12's code samples (30 tasks, 20 samples each)", font_size=16, color=GREY_B).next_to(ax, UP, buff=0.15)
        self.play(FadeIn(VGroup(ax, xl, yl, xt, st)), run_time=0.4)
        C = RL["code_samples"]
        lines = VGroup()
        for T, col, dash in (("T=0.8", SCORE_C, False), ("T=0.2", MODEL_C, True)):
            for key, c2 in (("pass_at_k", col), ("pass_hat_k", BAD if T == "T=0.8" else NOISE_C)):
                pts = [ax.c2p(i, C[T][k][key]) for i, k in enumerate(ks)]
                m = VMobject(color=c2, stroke_width=4).set_points_as_corners(pts)
                lines.add(DashedVMobject(m) if dash else m)
        leg = VGroup(Text("pass@k, temperature 0.8", font_size=16, color=SCORE_C), Text("pass^k, temperature 0.8", font_size=16, color=BAD),
                     Text("pass@k, temperature 0.2 (dashed)", font_size=16, color=MODEL_C), Text("pass^k, temperature 0.2 (dashed)", font_size=16, color=NOISE_C)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([4.3, -0.4, 0])
        self.play(Create(lines[0]), Create(lines[1]), FadeIn(leg[:2]), run_time=0.8)
        r = VGroup(Text("k = 5, temperature 0.8:", font_size=18, color=BAD), Text(f"pass@5 {pct(C['T=0.8']['5']['pass_at_k'])}, pass^5 {pct(C['T=0.8']['5']['pass_hat_k'])}", font_size=20, color=BAD)).arrange(DOWN, aligned_edge=LEFT, buff=0.08).move_to([4.3, -2.0, 0])
        self.at("78")
        self.play(FadeIn(r), run_time=0.3)
        self.play(Create(lines[2]), Create(lines[3]), FadeIn(leg[2:]), run_time=0.6)
        self.end_section()

    # ------------------------------------------------------------------ 8. lesson
    def lesson(self):
        self.section(8)
        self.clear_stage()
        items = VGroup(Text("run every task many times", font_size=26, color=GREY_A),
                       Text("report pass^k next to pass@k", font_size=26, color=BAD),
                       Text("count steps and cost", font_size=26, color=SCORE_C),
                       Text("check the outcome yourself", font_size=26, color=GOOD),
                       Text("choose tasks some agents pass and others fail", font_size=26, color=CHECK_C)).arrange(DOWN, buff=0.32)
        for it, cue in zip(items, ("run", "report", "count", "yourself", "choose")):
            self.at(cue)
            self.play(FadeIn(it), run_time=0.25)
        self.end_section()

    # ------------------------------------------------------------------ 9. code
    def code(self):
        self.section(9)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=22)
        code.move_to([0, 0.3, 0])
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.3)
        self.at("hat")
        self.play(Create(hl), run_time=0.2)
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

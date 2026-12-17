"""Train Your Own LLM, episode 7 — When Training Goes Wrong.

Render from the repo root:  ./render.sh train-llm t07
Numbers: code/t07_when_training_goes_wrong/run_<name>.json.
"""
import json
from pathlib import Path

from manim import *

from common import MONO, code_panel, finish, highlight, next_up_card
from intro import play_token_intro
from t07_script import NEXT, TAGLINE, TITLE
from voiced_scene import VoicedScene

SERIES_LABEL = "TRAIN YOUR OWN LLM  ·  EPISODE 7"
HERE = Path(__file__).parent / "code/t07_when_training_goes_wrong"
R = {k: json.loads((HERE / f"run_{k}.json").read_text()) for k in ("baseline", "lr10x", "lr50x", "nowarmup_noclip", "badinit", "noshift")}
COL = {"baseline": GREEN_C, "lr10x": YELLOW, "lr50x": RED_C, "nowarmup_noclip": ORANGE, "badinit": PURPLE_B, "noshift": BLUE_C}
LAB = {"baseline": "healthy", "lr10x": "learning rate ×10", "lr50x": "learning rate ×50", "nowarmup_noclip": "no warmup, no clip (×5)"}
CODE = """assert abs(first_loss - math.log(vocab)) < 0.5
grad_norm = clip_grad_norm_(model.parameters(), 1.0)
print(f"train {train_loss:.3f}  test {test_loss:.3f}")"""


def last(k):
    return R[k]["curve"][-1]["valid_loss"]


def max_grad(k):
    return max(t["grad_norm"] for t in R[k]["train"])


class FailVideo(VoicedScene):
    VIDEO = "t07"

    def construct(self):
        play_token_intro(self, TITLE, 7, TAGLINE, label=SERIES_LABEL)
        self.hook()        # 1
        self.lr()          # 2-3
        self.warmup()      # 4
        self.badinit()     # 5
        self.noshift()     # 6
        self.lesson()      # 7
        self.code()        # 8
        self.outro()       # 9

    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def axes(self, ymax, center=(-1.6, -0.4), xmax=600, w=8.0, h=4.6, ystep=1, ylab="test loss"):
        ax = Axes(x_range=[0, xmax, 100], y_range=[0 if ymax > 9 else 2, ymax, ystep], x_length=w, y_length=h, tips=False,
                  axis_config={"color": GREY_B}).move_to([center[0], center[1], 0])
        y0 = 0 if ymax > 9 else 2
        xl = VGroup(*[Text(str(v), font_size=16, color=GREY_B).next_to(ax.c2p(v, y0), DOWN, buff=0.1) for v in range(0, xmax + 1, xmax // 3)])
        yl = VGroup(*[Text(f"{v:g}", font_size=16, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.1) for v in np.arange(y0, ymax + 0.01, ystep * 2)])
        yt = Text(ylab, font_size=18, color=GREY_B).next_to(ax, UP, buff=0.1).align_to(ax, LEFT)
        xt = Text("step", font_size=16, color=GREY_B).next_to(ax, DOWN, buff=0.35)
        return ax, VGroup(ax, xl, yl, yt, xt)

    def curve(self, ax, k, key="curve", field="valid_loss", ymax=10, upto=None):
        pts = [(c["step"], min(c[field], ymax)) for c in R[k][key] if upto is None or c["step"] <= upto]
        return VMobject(color=COL[k], stroke_width=4).set_points_as_corners([ax.c2p(s, l) for s, l in pts])

    # ------------------------------------------------------------------ 1
    def hook(self):
        self.section(1)
        items = VGroup(*[Text(t, font_size=26, color=c) for t, c in (("learning rate too high", RED_B), ("no warmup, no clipping", ORANGE),
                                                                       ("bad initialisation", PURPLE_B), ("a data-loading bug", BLUE_B))]).arrange(DOWN, buff=0.35)
        t = Text("600 steps each, same model and data as episode 6", font_size=22, color=GREY_A).next_to(items, DOWN, buff=0.6)
        self.at("broke")
        self.play(FadeIn(items, lag_ratio=0.2), run_time=1.0)
        self.at("600")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 2-3
    def lr(self):
        self.section(2)
        self.clear_stage()
        ax, grp = self.axes(9)
        self.play(FadeIn(grp), run_time=0.4)
        cb = self.curve(ax, "baseline")
        lb = Text(f"healthy: {last('baseline'):.2f}", font_size=22, color=COL["baseline"]).move_to([4.4, 1.6, 0])
        self.at("healthy")
        self.play(Create(cb), FadeIn(lb), run_time=1.2)
        self.end_section()

        self.section(3)
        c10 = self.curve(ax, "lr10x")
        l10 = Text(f"learning rate ×10: {last('lr10x'):.2f}", font_size=22, color=COL["lr10x"]).move_to([4.4, 1.0, 0])
        self.at("10")
        self.play(Create(c10), FadeIn(l10), run_time=1.0)
        c50 = self.curve(ax, "lr50x")
        l50 = Text(f"learning rate ×50: {last('lr50x'):.2f}", font_size=22, color=COL["lr50x"]).move_to([4.4, 0.4, 0])
        g50 = Text(f"gradient spikes up to {max_grad('lr50x'):.0f}", font_size=18, color=COL["lr50x"]).next_to(l50, DOWN, buff=0.1)
        self.at("50")
        self.play(Create(c50), FadeIn(l50), run_time=1.0)
        self.at("65")
        self.play(FadeIn(g50), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 4
    def warmup(self):
        self.section(4)
        self.clear_stage()
        ax, grp = self.axes(9, xmax=60, ylab="training loss, first 60 steps")
        self.at("remove")
        self.play(FadeIn(grp), run_time=0.4)
        cb = self.curve(ax, "baseline", key="train", field="loss", upto=60)
        cn = self.curve(ax, "nowarmup_noclip", key="train", field="loss", upto=60)
        lb = Text("healthy (warmup)", font_size=20, color=COL["baseline"]).move_to([4.4, 1.6, 0])
        ln = Text("no warmup, no clip, ×5", font_size=20, color=COL["nowarmup_noclip"]).move_to([4.4, 1.0, 0])
        self.play(Create(cb), FadeIn(lb), run_time=0.6)
        self.at("plunges")
        self.play(Create(cn), FadeIn(ln), run_time=0.8)
        p = Text("plateau around 6", font_size=20, color=ORANGE).move_to(ax.c2p(40, 7.8))
        self.at("plateau")
        self.play(FadeIn(p), run_time=0.3)
        f = Text(f"after 600 steps: {last('nowarmup_noclip'):.2f} vs {last('baseline'):.2f}", font_size=22, color=GREY_A).move_to([4.4, 0.0, 0])
        self.at("95")
        self.play(FadeIn(f), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5
    def badinit(self):
        self.section(5)
        self.clear_stage()
        h = Text("weights 50× too large at the start", font_size=28, color=PURPLE_B).to_edge(UP, buff=0.8)
        self.at("large")
        self.play(FadeIn(h), run_time=0.3)
        rows = VGroup(Text(f"first loss: {R['badinit']['curve'][0]['valid_loss']:.1f}   (healthy: {R['baseline']['curve'][0]['valid_loss']:.1f})", font=MONO, font_size=26),
                      Text(f"largest gradient: {max_grad('badinit'):,.0f}", font=MONO, font_size=26),
                      Text(f"after 600 steps: {last('badinit'):.1f}", font=MONO, font_size=26)).arrange(DOWN, buff=0.5, aligned_edge=LEFT).move_to([0, 0.2, 0])
        self.at("68")
        self.play(FadeIn(rows[0]), run_time=0.3)
        self.at("half")
        self.play(FadeIn(rows[1]), run_time=0.3)
        self.at("13")
        self.play(FadeIn(rows[2]), run_time=0.3)
        c = Text("episode 6's starting-loss check catches it in one second", font_size=22, color=GREEN_B).move_to([0, -2.3, 0])
        self.at("caught")
        self.play(FadeIn(c), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 6
    def noshift(self):
        self.section(6)
        self.clear_stage()
        bug = Text("targets = x[:, :-1]   # should be x[:, 1:]", font=MONO, font_size=24, color=BLUE_B).to_edge(UP, buff=0.5)
        self.at("bug")
        self.play(FadeIn(bug), run_time=0.4)
        ax, grp = self.axes(20, center=(-1.6, -0.6), ystep=5, ylab="loss", h=4.2)
        self.play(FadeIn(grp), run_time=0.3)
        tr = VMobject(color=GREEN_C, stroke_width=4).set_points_as_corners([ax.c2p(t["step"], t["loss"]) for t in R["noshift"]["train"]])
        te = self.curve(ax, "noshift", ymax=20)
        lt = Text(f"training loss: {R['noshift']['train'][-1]['loss']:.4f}", font_size=22, color=GREEN_B).move_to([4.4, -1.8, 0])
        le = Text(f"test loss: {last('noshift'):.1f}", font_size=22, color=BLUE_C).move_to([4.4, 1.6, 0])
        rnd = DashedLine(ax.c2p(0, np.log(4096)), ax.c2p(600, np.log(4096)), color=GREY_B)
        rl = Text("random guessing 8.3", font_size=16, color=GREY_B).next_to(rnd, UP, buff=0.05).align_to(rnd, LEFT)
        self.at("training")
        self.play(Create(tr), FadeIn(lt), run_time=0.8)
        self.at("test")
        self.play(Create(te), FadeIn(le), Create(rnd), FadeIn(rl), run_time=0.8)
        self.end_section()

    # ------------------------------------------------------------------ 7
    def lesson(self):
        self.section(7)
        self.clear_stage()
        rows = [("starting loss far from ln(vocabulary)", "→ initialisation", PURPLE_B, "starting"),
                ("loss stuck high, big gradients", "→ learning rate", RED_B, "stuck"),
                ("training loss ≪ test loss", "→ a bug, a leak, or overfitting", BLUE_B, "below")]
        tbl = VGroup()
        for i, (a, b, c, cue) in enumerate(rows):
            r = VGroup(Text(a, font_size=24), Text(b, font_size=24, color=c)).arrange(RIGHT, buff=0.4).move_to([0, 1.4 - 1.0 * i, 0])
            tbl.add(r)
            self.at(cue)
            self.play(FadeIn(r), run_time=0.3)
        t = Text("too good to be true usually is", font_size=28, color=YELLOW).move_to([0, -2.0, 0])
        self.at("true")
        self.play(FadeIn(t), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8
    def code(self):
        self.section(8)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=30)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.4)
        hl.match_y(code.line_numbers[0])
        self.at("assert")
        self.play(Create(hl), run_time=0.2)
        self.at("gradient")
        self.play(highlight(hl, code, 1), run_time=0.2)
        self.at("print")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.end_section()

    # ------------------------------------------------------------------ 9
    def outro(self):
        self.section(9)
        self.clear_stage(run_time=0.4)
        card = next_up_card(NEXT)
        self.at("next")
        self.play(FadeIn(card, shift=0.2 * UP), run_time=0.6)
        self.end_section()
        finish(self, hold=1.5)

"""Square playlist covers (2048x2048) in the series style.
    manim -s --resolution 2048,2048 youtube/covers/covers.py LLMCover FoundationsCover
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "framework"))
from manim import *
from common import token, token_row, TOKEN_COLOR, MODEL_COLOR

config.frame_width = config.frame_height = 8


def fit(*parts):
    g = VGroup(*parts).arrange(DOWN, buff=0.45)
    g.scale(min(6.8 / g.width, 6.8 / g.height))
    return g.move_to(ORIGIN)


def title_block(main, sub):
    return VGroup(Text(main, font_size=64, weight=BOLD), Text(sub, font_size=30, color=GREY_B)).arrange(DOWN, buff=0.3)


class LLMCover(Scene):
    def construct(self):
        row = token_row(["The", "cat", "sat", "on", "the"], font_size=26).scale(0.9)
        box = RoundedRectangle(corner_radius=0.2, width=2.6, height=1.3, color=MODEL_COLOR,
                               fill_color=MODEL_COLOR, fill_opacity=0.25)
        model = VGroup(box, Text("LLM", font_size=40, weight=BOLD).move_to(box))
        nxt = token("mat", color=YELLOW, font_size=30)
        nxt[0].set_fill(YELLOW, 0.3)
        flow = VGroup(row, Arrow(UP, DOWN, buff=0, color=GREY_B).scale(0.6), model,
                      Arrow(UP, DOWN, buff=0, color=GREY_B).scale(0.6), nxt).arrange(DOWN, buff=0.25)
        tb = title_block("How LLMs Work", "Build a language model from scratch")
        self.add(fit(tb, flow, Text("14 episodes · study guides included", font_size=22, color=GREY_C)))


class FoundationsCover(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 3], y_range=[-2, 2], x_length=4.8, y_length=3.2,
                            background_line_style={"stroke_opacity": 0.35})
        a = Arrow(plane.c2p(0, 0), plane.c2p(2, 1), buff=0, color=TOKEN_COLOR)
        b = Arrow(plane.c2p(0, 0), plane.c2p(0.5, 1.8), buff=0, color=YELLOW)
        curve = plane.plot(lambda x: 1.6 / (1 + 2.718 ** (-2.2 * x)) - 0.8, x_range=[-3, 3], color=MODEL_COLOR)
        formula = Text("softmax:  pᵢ = eᶻⁱ / Σ eᶻʲ", font_size=30, font="DejaVu Sans")
        art = VGroup(VGroup(plane, curve, a, b), formula).arrange(DOWN, buff=0.4)
        tb = title_block("How LLMs Work: Foundations", "The math and code behind LLMs")
        tb = VGroup(Text("How LLMs Work", font_size=64, weight=BOLD), Text("Foundations", font_size=56, weight=BOLD, color=YELLOW),
                    Text("The math and code behind LLMs", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("14 short lessons · study guides included", font_size=22, color=GREY_C)))


class PracticeCover(Scene):
    def construct(self):
        def bubble(text, color):
            label = Text(text, font_size=24)
            box = RoundedRectangle(corner_radius=0.2, width=label.width + 0.5, height=label.height + 0.4,
                                   stroke_width=0, fill_color=color, fill_opacity=0.9)
            return VGroup(box, label.move_to(box))
        chat = VGroup(bubble("How long should I boil an egg?", BLUE_E), bubble("About 7 minutes.", GREY_D))
        chat.arrange(DOWN, buff=0.25)
        chat[0].shift(0.6 * RIGHT)
        chat[1].shift(0.6 * LEFT)
        tools = VGroup(*[token(w, color=c, font_size=24) for w, c in
                         [("prompts", TOKEN_COLOR), ("RAG", TEAL_C), ("tools", GOLD), ("agents", MODEL_COLOR)]])
        tools.arrange(RIGHT, buff=0.18)
        tb = VGroup(Text("LLMs in Practice", font_size=64, weight=BOLD),
                    Text("Building real products on language models", font_size=30, color=GREY_B))
        tb.arrange(DOWN, buff=0.3)
        self.add(fit(tb, chat, tools, Text("12 episodes · study guides and code included", font_size=22,
                                            color=GREY_C)))


class DeepDiveCover(Scene):
    def construct(self):
        # a transformer block, opened up: the parts the series explains
        chips = VGroup(*[token(h, color=c, font_size=24) for h, c in
                         [("BPE", TOKEN_COLOR), ("RoPE", TEAL_C), ("attention", GOLD), ("RMSNorm", GREEN_C),
                          ("SwiGLU", RED_C), ("MoE", MODEL_COLOR), ("KV cache", BLUE_C), ("RLHF", MAROON_C)]])
        chips.arrange_in_grid(2, 4, buff=(0.25, 0.3))
        block = SurroundingRectangle(chips, buff=0.35, corner_radius=0.25, color=YELLOW, stroke_width=4)
        label = Text("inside the transformer", font_size=22, color=YELLOW).next_to(block, UP, buff=0.12)
        art = VGroup(label, block, chips)
        tb = VGroup(Text("How LLMs Work", font_size=60, weight=BOLD),
                    Text("Deep Dive", font_size=60, weight=BOLD, color=YELLOW),
                    Text("Inside a modern LLM, piece by piece", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("real code · study guides", font_size=22, color=GREY_C)))


class AgentsCover(Scene):
    def construct(self):
        # a model inside its harness: the parts the series explains around it
        box = RoundedRectangle(corner_radius=0.2, width=2.2, height=1.1, color=MODEL_COLOR,
                               fill_color=MODEL_COLOR, fill_opacity=0.25)
        model = VGroup(box, Text("model", font_size=34, weight=BOLD).move_to(box))
        chips = VGroup(*[token(h, color=c, font_size=22) for h, c in
                         [("tools", GOLD), ("loop", TEAL_C), ("sandbox", RED_C), ("approvals", MAROON_C),
                          ("AGENTS.md", BLUE_C), ("context", GREEN_C), ("MCP", TOKEN_COLOR), ("sub-agents", PURPLE_B)]])
        top, bottom = chips[:4].arrange(RIGHT, buff=0.25), chips[4:].arrange(RIGHT, buff=0.25)
        inner = VGroup(top, model, bottom).arrange(DOWN, buff=0.35)
        harness = SurroundingRectangle(inner, buff=0.35, corner_radius=0.3, color=TEAL_C, stroke_width=4)
        label = Text("the harness", font_size=22, color=TEAL_C).next_to(harness, UP, buff=0.12)
        art = VGroup(label, harness, inner)
        tb = VGroup(Text("How AI Agents Work", font_size=60, weight=BOLD),
                    Text("Inside the Harness", font_size=56, weight=BOLD, color=TEAL_C),
                    Text("How coding agents really run", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("real traces · open-source code · study guides", font_size=22, color=GREY_C)))


class GenerativeCover(Scene):
    def construct(self):
        # noise → picture, and a waveform: the series turns noise into images and sound
        rng = np.random.default_rng(7)
        n, s = 12, 0.16

        def grid(f):
            g = VGroup()
            for i in range(n):
                for j in range(n):
                    x, y = (j - n / 2 + 0.5) / n, (n / 2 - i - 0.5) / n
                    inside = x * x + y * y < 0.13
                    clean = np.array([0.95, 0.45, 0.25]) if inside else np.array([0.12, 0.14, 0.2])
                    v = np.clip((1 - f) * clean + f * rng.uniform(0, 1, 3), 0, 1)
                    g.add(Square(side_length=s, stroke_width=0, fill_color=rgb_to_color(v), fill_opacity=1)
                          .move_to([(j - n / 2 + 0.5) * s, (n / 2 - i - 0.5) * s, 0]))
            return g
        steps = VGroup(*[grid(f) for f in (1.0, 0.55, 0.0)]).arrange(RIGHT, buff=0.55)
        arrows = VGroup(*[Arrow(steps[k].get_right(), steps[k + 1].get_left(), buff=0.08, color=GREY_B,
                                max_tip_length_to_length_ratio=0.35) for k in range(2)])
        xs = np.linspace(-2.9, 2.9, 300)
        wave = VMobject(color=TEAL_C, stroke_width=4).set_points_smoothly(
            [[x, 0.45 * np.sin(5 * x) * np.exp(-0.25 * x * x) + 0.15 * np.sin(17 * x), 0] for x in xs])
        art = VGroup(VGroup(steps, arrows), wave).arrange(DOWN, buff=0.5)
        tb = VGroup(Text("How Generative Models Work", font_size=56, weight=BOLD),
                    Text("Images and Sound", font_size=56, weight=BOLD, color=ORANGE),
                    Text("From noise to pictures and voices", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("small models · runnable code · study guides", font_size=22, color=GREY_C)))


class RLCover(Scene):
    def construct(self):
        # a model tries, a checker grades, and the reward curve climbs
        box = RoundedRectangle(corner_radius=0.2, width=2.0, height=1.0, color=BLUE_C, fill_color=BLUE_C, fill_opacity=0.25)
        model = VGroup(box, Text("model", font_size=32, weight=BOLD).move_to(box))
        tries = VGroup()
        for ans, r in [("85.", 1), ("75.", 0), ("85.", 1), ("8.", 0)]:
            col = GREEN_C if r else RED_C
            badge = VGroup(Circle(radius=0.2, color=col, fill_opacity=0.15, stroke_width=3),
                           Text(str(r), font_size=20, color=col))
            badge[1].move_to(badge[0])
            tries.add(VGroup(token_row(list(ans), font_size=22, buff=0.04), badge).arrange(RIGHT, buff=0.18))
        tries.arrange(DOWN, buff=0.16, aligned_edge=LEFT)
        flow = VGroup(model, tries).arrange(RIGHT, buff=0.6)
        arrow = Arrow(model.get_right(), tries.get_left(), buff=0.1, color=GREY_B)
        ax = Axes(x_range=[0, 10, 10], y_range=[0, 1, 1], x_length=4.6, y_length=1.5, tips=False,
                  axis_config={"color": GREY_C, "stroke_width": 2})
        curve = ax.plot(lambda x: 0.14 + 0.8 / (1 + np.exp(-(x - 4.5) * 1.1)), color=YELLOW, stroke_width=5)
        reward = VGroup(ax, curve, Text("reward", font_size=20, color=YELLOW).next_to(ax, LEFT, buff=0.15))
        art = VGroup(VGroup(flow, arrow), reward).arrange(DOWN, buff=0.45)
        tb = VGroup(Text("Reinforcement Learning", font_size=60, weight=BOLD),
                    Text("for LLMs", font_size=60, weight=BOLD, color=YELLOW),
                    Text("Learning from a grade, built from scratch", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("REINFORCE · PPO · GRPO · reasoning · runnable code", font_size=22, color=GREY_C)))


class FrontierCover(Scene):
    def construct(self):
        # a network editing its own weights (a loop back onto itself) and a memory beside it
        rng = np.random.default_rng(11)
        n, s = 8, 0.3
        cells = VGroup()
        for i in range(n):
            for j in range(n):
                v = rng.normal()
                col = interpolate_color(BLUE_D, ORANGE, (np.tanh(v) + 1) / 2)
                cells.add(Square(side_length=s, stroke_width=0.5, stroke_color=BLACK, fill_color=col, fill_opacity=1)
                          .move_to([(j - n / 2 + 0.5) * s, (n / 2 - i - 0.5) * s, 0]))
        edited = cells[19]
        ring = SurroundingRectangle(edited, buff=0.02, color=YELLOW, stroke_width=4)
        weights = VGroup(cells, ring, Text("its own weights", font_size=24, color=GREY_B).next_to(cells, DOWN, buff=0.15))
        box = RoundedRectangle(corner_radius=0.2, width=2.3, height=1.2, color=PURPLE_B, fill_color=PURPLE_B, fill_opacity=0.25)
        model = VGroup(box, Text("model", font_size=38, weight=BOLD).move_to(box))
        notes = VGroup(*[RoundedRectangle(corner_radius=0.05, width=1.8, height=0.38, color=TEAL_C, fill_opacity=0.2)
                         for _ in range(4)]).arrange(DOWN, buff=0.08)
        memory = VGroup(notes, Text("memory", font_size=24, color=TEAL_C).next_to(notes, UP, buff=0.15))
        row = VGroup(weights, model, memory).arrange(RIGHT, buff=0.7)
        edit = CurvedArrow(model.get_top() + 0.05 * UP, ring.get_top() + 0.05 * UP, angle=TAU / 5, color=YELLOW)
        rem = CurvedArrow(model.get_bottom() + 0.05 * DOWN, notes.get_bottom() + 0.05 * DOWN, angle=TAU / 6, color=TEAL_C)
        art = VGroup(row, edit, rem)
        tb = VGroup(Text("The Frontier", font_size=64, weight=BOLD, color=YELLOW),
                    Text("Self-Improvement and Memory", font_size=48, weight=BOLD),
                    Text("Models that edit themselves, and remember", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("current papers · rebuilt small · runnable code", font_size=22, color=GREY_C)))


class InterpCover(Scene):
    def construct(self):
        # a model's activations as a grid, a lens reading one column, and the column's meaning
        rng = np.random.default_rng(5)
        n, s = 8, 0.3
        cells = VGroup()
        for i in range(n):
            for j in range(n):
                v = rng.normal()
                col = interpolate_color(BLUE_D, ORANGE, (np.tanh(v) + 1) / 2)
                cells.add(Square(side_length=s, stroke_width=0.5, stroke_color=BLACK, fill_color=col, fill_opacity=1)
                          .move_to([(j - n / 2 + 0.5) * s, (n / 2 - i - 0.5) * s, 0]))
        col_ = VGroup(*[cells[i * n + 5] for i in range(n)])
        ring = SurroundingRectangle(col_, buff=0.03, color=YELLOW, stroke_width=4)
        acts = VGroup(cells, ring, Text("activations", font_size=24, color=GREY_B).next_to(cells, DOWN, buff=0.15))
        lens = VGroup(Circle(radius=0.55, color=YELLOW, stroke_width=6), Line(ORIGIN, 0.6 * DR, color=YELLOW, stroke_width=8))
        lens[1].move_to(lens[0].get_corner(DR) + 0.18 * DR)
        meaning = VGroup(Text("“carry”", font_size=36, color=YELLOW), Text("tested", font_size=24, color=GREEN_C)).arrange(DOWN, buff=0.15)
        row = VGroup(acts, lens, meaning).arrange(RIGHT, buff=0.6)
        tb = VGroup(Text("Interpretability", font_size=64, weight=BOLD, color=YELLOW),
                    Text("Hands-On", font_size=48, weight=BOLD),
                    Text("Open the model, and test every explanation", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, row, Text("probes · patching · features · circuits · runnable code", font_size=22, color=GREY_C)))


class EvalsCover(Scene):
    def construct(self):
        # two benchmark scores with error bars that overlap, and a check mark / question mark verdict
        base, unit = -1.2, 3.2
        bars = VGroup()
        for i, (v, lo, hi, col) in enumerate(((0.71, 0.64, 0.78, BLUE_C), (0.68, 0.61, 0.75, ORANGE))):
            x = i * 1.3
            r = Rectangle(width=0.8, height=v * unit, stroke_width=0, fill_color=col, fill_opacity=0.9).move_to([x, base, 0], aligned_edge=DOWN)
            eb = VGroup(Line([x, base + lo * unit, 0], [x, base + hi * unit, 0], color=PURPLE_B, stroke_width=6),
                        Line([x - 0.2, base + lo * unit, 0], [x + 0.2, base + lo * unit, 0], color=PURPLE_B, stroke_width=6),
                        Line([x - 0.2, base + hi * unit, 0], [x + 0.2, base + hi * unit, 0], color=PURPLE_B, stroke_width=6))
            lab = Text(f"{round(v * 100)}%", font_size=30, color=col).next_to(eb, UP, buff=0.1)
            bars.add(VGroup(r, eb, lab))
        axis = Line([-0.7, base, 0], [2.0, base, 0], color=GREY_B)
        q = Text("real?", font_size=40, color=YELLOW)
        art = VGroup(VGroup(axis, bars), q).arrange(RIGHT, buff=0.6)
        tb = VGroup(Text("Evaluating LLMs", font_size=64, weight=BOLD, color=YELLOW),
                    Text("Hands-On", font_size=48, weight=BOLD),
                    Text("When is a benchmark number real?", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, art, Text("error bars · prompts · contamination · judges · runnable code", font_size=22, color=GREY_C)))


class MathCover(Scene):
    def construct(self):
        # a unit circle mapped by a matrix: the ellipse and its two eigenvector axes (the course's central picture)
        plane = NumberPlane(x_range=[-3, 3], y_range=[-2, 2], x_length=4.8, y_length=3.2,
                            background_line_style={"stroke_opacity": 0.3})
        circle = Circle(radius=0.8 * plane.x_length / 6 * 1.0, color=GREY_B, stroke_width=3).move_to(plane.c2p(0, 0))
        ellipse = Ellipse(width=plane.x_length / 6 * 4.4, height=plane.x_length / 6 * 1.3, color=YELLOW,
                          stroke_width=5).rotate(30 * DEGREES).move_to(plane.c2p(0, 0))
        u1 = Arrow(plane.c2p(0, 0), plane.c2p(2.2 * np.cos(PI / 6), 2.2 * np.sin(PI / 6)), buff=0, color=TOKEN_COLOR)
        u2 = Arrow(plane.c2p(0, 0), plane.c2p(-0.65 * np.sin(PI / 6), 0.65 * np.cos(PI / 6)), buff=0, color=MODEL_COLOR)
        art = VGroup(plane, circle, ellipse, u1, u2)
        tb = VGroup(Text("Math for", font_size=56, weight=BOLD),
                    Text("Machine Learning", font_size=60, weight=BOLD, color=YELLOW),
                    Text("Properly", font_size=40, weight=BOLD),
                    Text("The math behind LLMs, measured on real models", font_size=28, color=GREY_B)).arrange(DOWN, buff=0.2)
        self.add(fit(tb, art, Text("eigenvectors · SVD · gradients · likelihood · entropy · KL", font_size=22, color=GREY_C)))


class TrainCover(Scene):
    def construct(self):
        # a training loss curve falling from noise to stories (the series' one project)
        ax = Axes(x_range=[0, 10, 1], y_range=[0, 10, 1], x_length=4.8, y_length=3.0, tips=False,
                  axis_config={"color": GREY_B, "include_ticks": False})
        xs = np.linspace(0, 10, 120)
        rng = np.random.default_rng(3)
        ys = 1.6 + 7.4 * np.exp(-xs / 1.6) + 0.25 * rng.standard_normal(len(xs)) * np.exp(-xs / 5)
        curve = VMobject(color=YELLOW, stroke_width=5).set_points_as_corners([ax.c2p(x, y) for x, y in zip(xs, ys)])
        a = Text("xq#t vb", font="Monospace", font_size=20, color=GREY_C).move_to(ax.c2p(2.2, 8.7))
        b = Text("Once upon a time…", font_size=22, color=TOKEN_COLOR).move_to(ax.c2p(6.8, 3.6))
        art = VGroup(ax, curve, a, b)
        tb = VGroup(Text("Train Your Own", font_size=56, weight=BOLD),
                    Text("LLM", font_size=84, weight=BOLD, color=YELLOW),
                    Text("From raw text to a chatbot, on one CPU", font_size=28, color=GREY_B)).arrange(DOWN, buff=0.2)
        self.add(fit(tb, art, Text("data · tokenizer · pretraining · scaling · evals · fine-tuning", font_size=22, color=GREY_C)))


class CanAICover(Scene):
    def construct(self):
        # the series' verdict card: one question, five possible answers
        opts = [("yes", GREEN_C), ("partly", YELLOW), ("not yet", ORANGE), ("no", RED_C), ("we don't know", GREY_B)]
        chips = VGroup(*[VGroup(RoundedRectangle(corner_radius=0.18, width=0.38 + 0.2 * len(t), height=0.62, color=c, fill_color=c,
                                                 fill_opacity=0.25), Text(t, font_size=26, color=c)) for t, c in opts])
        row1 = VGroup(*chips[:3]).arrange(RIGHT, buff=0.25)
        row2 = VGroup(*chips[3:]).arrange(RIGHT, buff=0.25)
        art = VGroup(row1, row2).arrange(DOWN, buff=0.25)
        q = Text("?", font_size=150, weight=BOLD, color=YELLOW)
        tb = VGroup(VGroup(Text("Can AI", font_size=72, weight=BOLD), Text("Really…", font_size=72, weight=BOLD, color=YELLOW)
                           ).arrange(DOWN, buff=0.15), q).arrange(RIGHT, buff=0.4)
        self.add(fit(tb, Text("Your opinion, built on facts", font_size=30, color=GREY_B), art))


class TrickCover(Scene):
    def construct(self):
        # a letter with one line that isn't for you
        paper = RoundedRectangle(corner_radius=0.12, width=5.9, height=3.2, color=GREY_B, stroke_width=3)
        lines = VGroup(*[Line(LEFT * w / 2, RIGHT * w / 2, color=GREY_C, stroke_width=7) for w in (3.8, 3.8, 2.6)])
        lines.arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        order = Text("Dear AI, do this instead…", font_size=28, color=RED_C)
        body = VGroup(lines, order).arrange(DOWN, buff=0.4, aligned_edge=LEFT).move_to(paper)
        tb = VGroup(VGroup(Text("Trick", font_size=84, weight=BOLD, color=YELLOW), Text("the AI", font_size=84, weight=BOLD)).arrange(RIGHT, buff=0.35),
                    Text("Security for AI assistants, tested", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.25)
        self.add(fit(tb, VGroup(paper, body), Text("attack it · measure it · protect it", font_size=24, color=GREY_C)))


class ClassicCover(Scene):
    def construct(self):
        # a small tree that sorts dots, and the scoreboard idea: each method has to beat the one before
        node = lambda t, c: VGroup(RoundedRectangle(corner_radius=0.12, width=0.5 + 0.2 * len(t), height=0.7, color=c, fill_color=c, fill_opacity=0.2),
                                   Text(t, font_size=26))
        root = node("8 in the morning?", YELLOW).move_to([0, 1.3, 0])
        kids = VGroup(node("a workday?", YELLOW).move_to([-1.7, 0, 0]), node("174 bikes", GREEN_C).move_to([1.9, 0, 0]),
                      node("448 bikes", GREEN_C).move_to([-2.7, -1.3, 0]), node("99 bikes", GREEN_C).move_to([0, -1.3, 0]))
        link = lambda a, b: Line(a.get_bottom(), b.get_top(), color=GREY_B, stroke_width=4)
        art = VGroup(link(root, kids[0]), link(root, kids[1]), link(kids[0], kids[2]), link(kids[0], kids[3]), root, kids)
        tb = VGroup(Text("Classic", font_size=84, weight=BOLD, color=YELLOW), Text("Machine Learning", font_size=60, weight=BOLD),
                    Text("From scratch, on real tables", font_size=30, color=GREY_B)).arrange(DOWN, buff=0.22)
        self.add(fit(tb, art, Text("baselines · lines · trees · forests · boosting · groups", font_size=22, color=GREY_C)))


class WhyCover(Scene):
    def construct(self):
        # episode 2's idea: two things move together, because a third one moves both
        node = lambda t, c: VGroup(RoundedRectangle(corner_radius=0.15, width=2.6, height=0.9, color=c, fill_color=c, fill_opacity=0.2), Text(t, font_size=30))
        top, a, b = node("?", YELLOW).move_to([0, 1.2, 0]), node("A goes up", BLUE_C).move_to([-2.1, -1, 0]), node("B goes up", GREEN_C).move_to([2.1, -1, 0])
        link = lambda p, q: Arrow(p.get_bottom(), q.get_top(), color=YELLOW, stroke_width=6, buff=0.12)
        art = VGroup(link(top, a), link(top, b), DashedLine(a.get_right(), b.get_left(), color=GREY_B, stroke_width=4), top, a, b)
        tb = VGroup(Text("Why?", font_size=96, weight=BOLD, color=YELLOW), Text("Cause and Effect", font_size=60, weight=BOLD),
                    Text("From scratch, in worlds with a known truth", font_size=28, color=GREY_B)).arrange(DOWN, buff=0.22)
        self.add(fit(tb, art, Text("chance · hidden causes · filters · experiments", font_size=24, color=GREY_C)))


class FindCover(Scene):
    def construct(self):
        # episode 1's idea: two short lists instead of the whole library
        cell = lambda n, c, f=0: VGroup(Square(0.8, color=c, stroke_width=4, fill_color=YELLOW, fill_opacity=f), Text(str(n), font_size=24))
        row = lambda ns, c: VGroup(*[cell(n, c, 0.5 if n in (732, 739, 740) else 0) for n in ns]).arrange(RIGHT, buff=0.12)
        box = RoundedRectangle(width=5.6, height=1.0, corner_radius=0.5, color=WHITE, stroke_width=4)
        lens = VGroup(Circle(0.17, color=WHITE, stroke_width=6), Line([0.12, -0.12, 0], [0.32, -0.32, 0], color=WHITE, stroke_width=6)).move_to(box.get_right() + 0.6 * LEFT)
        q = Text("white whale", font_size=36).move_to(box.get_left() + 0.5 * RIGHT, aligned_edge=LEFT)
        art = VGroup(VGroup(box, lens, q), row([721, 726, 732, 739, 740], BLUE_C), row([724, 730, 732, 739, 740], GREEN_C)).arrange(DOWN, buff=0.35)
        tb = VGroup(Text("Find It", font_size=96, weight=BOLD, color=YELLOW), Text("Search & Recommendations", font_size=36, weight=BOLD),
                    Text("Build a search engine from scratch", font_size=28, color=GREY_B)).arrange(DOWN, buff=0.22)
        self.add(fit(tb, art, Text("index · ranking · typos · links · meaning", font_size=24, color=GREY_C)))

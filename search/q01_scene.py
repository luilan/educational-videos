"""Find It: Search and Recommendations, episode 1 — Don't Read Everything.

Render from the repo root:  ./render.sh search q01
Our numbers: code/q01_index/results.json.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

from common import code_panel, finish, highlight
from intro import play_token_intro
from q01_script import NEXT, TAGLINE, TITLE
from search_common import A_C, B_C, BAD, GOOD, THIRD, SearchScene, study_footer

SERIES_LABEL = "FIND IT: SEARCH AND RECOMMENDATIONS  ·  EPISODE 1"
R = json.loads((Path(__file__).parent / "code/q01_index/results.json").read_text())
Q = R["white whale"]
CODE = """for page, words in enumerate(library):
    for w in set(words):
        index[w].append(page)

both(index["white"], index["whale"])"""
COLS = 172


class IndexVideo(SearchScene):
    VIDEO = "q01"

    def construct(self):
        play_token_intro(self, TITLE, 1, TAGLINE, label=SERIES_LABEL)
        for f in (self.hook, self.library, self.scan, self.bigger, self.index, self.lists, self.result, self.price, self.exact, self.the, self.code, self.outro):
            f()

    def box(self, text="white whale", y=2.9, w=7.0):
        b = RoundedRectangle(width=w, height=0.8, corner_radius=0.4, color=GREY_B, stroke_width=2).move_to([0, y, 0])
        lens = VGroup(Circle(0.13, color=GREY_A, stroke_width=4), Line([0.09, -0.09, 0], [0.24, -0.24, 0], color=GREY_A, stroke_width=4)).move_to(b.get_right() + 0.5 * LEFT)
        return VGroup(b, lens, Text(text, font_size=32).move_to(b.get_left() + 0.45 * RIGHT, aligned_edge=LEFT))

    def map(self, upto=0, hits=False):
        """One small square for each page of the library; the books in two shades of gray."""
        n = R["pages"]
        rows = -(-n // COLS)
        k = np.zeros(n, int)
        for s in R["map"]["first page of each book"][1:]:
            k[s:] += 1
        px = np.where(k[:, None] % 2 == 0, [[70, 70, 78]], [[105, 105, 115]])
        px[:upto] = np.where(k[:upto, None] % 2 == 0, [[40, 90, 120]], [[60, 120, 150]])
        if hits:
            px[[h for h in R["map"]["white whale"] if h < upto]] = [255, 235, 60]
        full = np.zeros((rows * COLS, 4), np.uint8)
        full[:n] = np.concatenate([px, np.full((n, 1), 255)], 1)
        big = np.repeat(np.repeat(full.reshape(rows, COLS, 4), 7, 0), 7, 1)
        big[::7] = 0
        big[:, ::7] = 0
        im = ImageMobject(big)
        im.width = 11.6
        return im.move_to([0, -0.2, 0])

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=0.4)

    # ------------------------------------------------------------------ 1-4
    def hook(self):
        self.section(1)
        self.at("type")
        self.play(FadeIn(self.box(y=1.8)), run_time=0.3)
        self.at("answer")
        L = VGroup(*[VGroup(Rectangle(width=5.5 - 0.7 * i, height=0.16, stroke_width=0, fill_color=A_C, fill_opacity=0.9), Rectangle(width=6.6, height=0.1, stroke_width=0, fill_color=GREY_D, fill_opacity=1)).arrange(DOWN, aligned_edge=LEFT, buff=0.12) for i in range(3)]).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, -0.1, 0])
        self.play(FadeIn(L), run_time=0.2)
        self.at("almost")
        self.play(FadeIn(Text("It read almost nothing.", font_size=36, color=THIRD).move_to([0, -2.3, 0])), run_time=0.3)
        self.end_section()

    def library(self):
        self.section(2)
        self.clear_stage()
        self.at("20", "twenty")
        self.im = self.map()
        self.cap = self.title("20 novels")
        self.play(FadeIn(self.im), FadeIn(self.cap), run_time=0.4)
        self.at("pages")
        t = self.title("20 novels  ·  10,964 pages (one square each)")
        self.play(FadeOut(self.cap), FadeIn(t), run_time=0.2)
        self.at("million")
        t2 = self.title("20 novels  ·  10,964 pages (one square each)  ·  2.7 million words")
        self.play(FadeOut(t), FadeIn(t2), run_time=0.2)
        self.cap = t2
        self.at("looking")
        self.q = self.box(y=-3.1, w=5.5)
        self.play(FadeIn(self.q), run_time=0.3)
        self.end_section()

    def scan(self):
        self.section(3)
        self.at("open")
        n = R["pages"]
        for k in range(1, 21):
            new = self.map(n * k // 20, True)
            self.add(new)
            self.remove(self.im)
            self.im = new
            self.wait(0.1)
        self.at("142")
        t = self.title(f"{Q['pages']} pages with both words, {Q['books']['Moby-Dick']} of them in Moby-Dick")
        self.play(FadeOut(self.cap), FadeIn(t.set_color(THIRD)), run_time=0.3)
        self.at("almost")
        self.play(FadeOut(self.q), FadeIn(Text(f"words read: {Q['words read by the scan']:,}", font_size=32, color=BAD).move_to([0, -3.1, 0])), run_time=0.3)
        self.end_section()

    def bigger(self):
        self.section(4)
        self.clear_all()

        def line(a, b, y, c):
            return VGroup(Text(a, font_size=30, color=GREY_A).move_to([-5.2, y, 0], aligned_edge=LEFT), Text(b, font_size=40, color=c).move_to([1.6, y, 0], aligned_edge=LEFT))
        self.at("computer")
        self.play(FadeIn(line("our 20 novels", "0.025 seconds", 1.2, GOOD)), run_time=0.3)
        self.at("thousand")
        self.play(FadeIn(line("1,000 times as many", "about 25 seconds", -0.2, BAD)), run_time=0.3)
        self.at("every")
        self.play(FadeIn(Text("for every single search (calculated, not measured)", font_size=26, color=GREY_B).move_to([0, -1.6, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 5-7
    def index(self):
        self.section(5)
        self.clear_stage()
        self.at("index")
        self.play(FadeIn(self.title("the index")), run_time=0.2)
        self.at("each")
        ex = R["example list"]
        rows = [("harpoon", ", ".join(str(p) for _, p in ex["harpoon"]) + ", …"), ("whale", "1, 2, 3, 4, …"), ("white", "9, 30, 39, 50, …")]
        g = VGroup(*[VGroup(Text(w, font_size=32, color=A_C).move_to([-3.6, 1.7 - 0.95 * i, 0], aligned_edge=LEFT), Text(p, font_size=32).move_to([-0.6, 1.7 - 0.95 * i, 0], aligned_edge=LEFT)) for i, (w, p) in enumerate(rows)])
        self.play(LaggedStart(*[FadeIn(r) for r in g], lag_ratio=0.5), run_time=0.9)
        self.at("whole")
        self.play(FadeIn(Text(f"{R['different words']:,} different words, each with its list of pages", font_size=28, color=GREY_A).move_to([0, -1.4, 0])), run_time=0.3)
        self.at("quarter")
        self.play(FadeIn(Text("built once: a quarter of a second", font_size=32, color=THIRD).move_to([0, -2.4, 0])), run_time=0.3)
        self.end_section()

    def lists(self):
        self.section(6)
        self.clear_stage()
        W, H = R["window"]["white"], R["window"]["whale"]
        cell = lambda n, c, x, y: VGroup(Square(0.95, color=c, stroke_width=2), Text(str(n), font_size=26)).move_to([x, y, 0])
        a = VGroup(*[cell(n, A_C, -4.0 + 1.1 * i, 1.6) for i, n in enumerate(W)])
        b = VGroup(*[cell(n, B_C, -4.0 + 1.1 * i, -0.2) for i, n in enumerate(H)])
        self.at("white")
        self.play(FadeIn(Text("white", font_size=32, color=A_C).move_to([-5.8, 1.6, 0])), FadeIn(a), FadeIn(Text("… 962 pages", font_size=24, color=GREY_B).next_to(a, RIGHT, buff=0.3)), run_time=0.3)
        self.at("whale")
        self.play(FadeIn(Text("whale", font_size=32, color=B_C).move_to([-5.8, -0.2, 0])), FadeIn(b), FadeIn(Text("… 505 pages", font_size=24, color=GREY_B).next_to(b, RIGHT, buff=0.3)), run_time=0.3)
        self.at("order")
        self.play(FadeIn(self.title("a piece of both lists: pages 720 to 740 of the library")), run_time=0.2)
        self.at("walk")
        i = j = k = 0
        p = Triangle(color=THIRD, fill_opacity=1).scale(0.13).rotate(PI).next_to(a[0], UP, buff=0.1)
        q = Triangle(color=THIRD, fill_opacity=1).scale(0.13).next_to(b[0], DOWN, buff=0.1)
        self.play(FadeIn(p), FadeIn(q), run_time=0.15)
        keep = Text("in both:", font_size=28, color=THIRD).move_to([-5.6, -2.2, 0])
        self.add(keep)
        while i < len(W) and j < len(H):
            if W[i] == H[j]:
                self.play(a[i][0].animate.set_fill(THIRD, 0.45), b[j][0].animate.set_fill(THIRD, 0.45), FadeIn(cell(W[i], THIRD, -4.0 + 1.1 * k, -2.2)), run_time=0.2)
                i, j, k = i + 1, j + 1, k + 1
            elif W[i] < H[j]:
                a[i][0].set_stroke(opacity=0.35), a[i][1].set_opacity(0.4)
                i += 1
            else:
                b[j][0].set_stroke(opacity=0.35), b[j][1].set_opacity(0.4)
                j += 1
            self.play(p.animate.next_to(a[min(i, len(W) - 1)], UP, buff=0.1), q.animate.next_to(b[min(j, len(H) - 1)], DOWN, buff=0.1), run_time=0.14)
        self.end_section()

    def result(self):
        self.section(7)
        self.clear_stage()
        self.at("same")
        self.play(FadeIn(self.title(f"the same {Q['pages']} pages", size=34)), run_time=0.3)

        def row(name, v, show, y, c):
            r = Rectangle(width=max(7.4 * v, 0.02), height=0.55, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([-2.6, y, 0], aligned_edge=LEFT)
            return VGroup(r, Text(name, font_size=26, color=GREY_A).move_to([-2.85, y, 0], aligned_edge=RIGHT), Text(show, font_size=28).next_to(r, RIGHT, buff=0.25) if v < 0.5 else Text(show, font_size=28, color=BLACK).move_to(r))
        n, s = sum(Q["list lengths"]), Q["words read by the scan"]
        self.at("million")
        self.play(FadeIn(row("read every page", 1, f"{s:,} words", 1.5, BAD)), run_time=0.3)
        self.at("fewer")
        self.play(FadeIn(row("two lists", n / s, f"{n:,} numbers", 0.6, GOOD)), run_time=0.3)
        self.at("180")
        self.play(FadeIn(Text("about 180 times faster", font_size=40, color=THIRD).move_to([0, -1.0, 0])), run_time=0.3)
        self.at("300")
        self.play(FadeIn(Text("300 other searches with two words: about 50 times", font_size=28, color=GREY_A).move_to([0, -2.1, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 8-10
    def price(self):
        self.section(8)
        self.clear_stage()
        S = R["300 searches"]
        ax = Axes(x_range=[0, 20, 5], y_range=[0, 0.55, 0.1], x_length=9.5, y_length=4.6, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to([0, 0, 0])
        lab = VGroup(*[Text(str(v), font_size=20, color=GREY_B).next_to(ax.c2p(v, 0), DOWN, buff=0.15) for v in (5, 10, 15, 20)], *[Text(f"{v:.1f}", font_size=20, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in (0.1, 0.2, 0.3, 0.4, 0.5)], Text("searches", font_size=24, color=GREY_A).next_to(ax.c2p(10, 0), DOWN, buff=0.55), Text("time together (seconds)", font_size=24, color=GREY_A).next_to(ax.c2p(0, 0.55), UP, buff=0.15).shift(1.2 * RIGHT))
        self.at("building")
        self.play(FadeIn(ax), FadeIn(lab), run_time=0.3)
        b = R["build seconds"]
        idx = Line(ax.c2p(0, b), ax.c2p(20, b + 20 * S["index seconds"]), color=GOOD, stroke_width=5)
        self.play(Create(idx), FadeIn(Text("with an index", font_size=24, color=GOOD).next_to(ax.c2p(17, b), DOWN, buff=0.15)), run_time=0.4)
        self.at("reading")
        self.play(Create(Line(ax.c2p(0, 0), ax.c2p(20, 20 * S["scan seconds"]), color=BAD, stroke_width=5)), FadeIn(Text("just reading", font_size=24, color=BAD).next_to(ax.c2p(15.5, 15.5 * S["scan seconds"]), UP, buff=0.2).shift(1.1 * LEFT)), run_time=0.4)
        self.at("10th", "tenth")
        x = R["searches until the index pays"]
        self.play(FadeIn(Dot(ax.c2p(x, x * S["scan seconds"]), radius=0.12, color=THIRD)), FadeIn(Text("from the tenth search on", font_size=28, color=THIRD).move_to([0, 3.3, 0])), run_time=0.3)
        self.end_section()

    def exact(self):
        self.section(9)
        self.clear_stage()
        self.at("only")
        self.play(FadeIn(self.box("whale", y=2.3, w=5)), run_time=0.3)
        self.at("47")
        a = self.note("505 pages with “whale”", GOOD, w=6, size=30).move_to([0, 0.6, 0])
        b = self.note(f"{R['whales, but not whale']} pages with “whales”, but never “whale”", BAD, w=6, size=30).move_to([0, -0.7, 0])
        self.play(FadeIn(a), FadeIn(b), run_time=0.3)
        self.at("show")
        self.play(FadeIn(Text("not found", font_size=34, color=BAD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    def the(self):
        self.section(10)
        self.clear_stage()
        self.at("word")
        n = dict((w, p) for w, _, p in R["common"])["the"]

        def row(name, v, y, c):
            r = Rectangle(width=8.0 * v / R["pages"], height=0.5, stroke_width=0, fill_color=c, fill_opacity=0.9).move_to([-3.4, y, 0], aligned_edge=LEFT)
            t = Text(f"{v:,} pages", font_size=26)
            return VGroup(r, Text(name, font_size=30, color=GREY_A).move_to([-3.65, y, 0], aligned_edge=RIGHT), t.set_color(BLACK).move_to(r) if v > 5000 else t.next_to(r, RIGHT, buff=0.2))
        self.play(FadeIn(row("the", n, 1.6, BAD)), run_time=0.3)
        self.play(FadeIn(row("white", 962, 0.7, A_C)), FadeIn(row("whale", 505, -0.2, B_C)), run_time=0.3)
        self.at("tells")
        self.play(FadeIn(Text("a long list that tells us almost nothing", font_size=32, color=THIRD).move_to([0, -1.8, 0])), run_time=0.3)
        self.end_section()

    # ------------------------------------------------------------------ 11-12
    def code(self):
        self.section(11)
        self.clear_stage()
        code, hl = code_panel(CODE, font_size=24)
        code.move_to([0, 0.3, 0])
        hl.align_to(code.code_lines, LEFT).shift(0.12 * LEFT)
        self.play(FadeIn(code, shift=0.2 * UP), run_time=0.2)
        self.at("page")
        hl.match_y(code.line_numbers[0])
        self.play(Create(hl), run_time=0.2)
        self.at("add")
        self.play(highlight(hl, code, 2), run_time=0.2)
        self.at("search")
        self.play(highlight(hl, code, 4), run_time=0.2)
        self.end_section()

    def outro(self):
        self.section(12)
        self.clear_stage()
        self.at("which")
        self.play(FadeIn(Text("Next: " + NEXT, font_size=40, color=YELLOW).move_to([0, 1.6, 0])), FadeIn(study_footer()), run_time=0.4)
        self.at("found")
        self.play(FadeIn(Text(f"{Q['pages']} pages.  Which one comes first?", font_size=34).move_to([0, 0.1, 0])), run_time=0.3)
        self.end_section()
        finish(self, hold=1.5)

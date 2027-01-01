"""Shared visuals for the scenes of Find It: Search and Recommendations."""
from manim import (BLUE_C, DOWN, FadeOut, GREEN_C, GREY_A, GREY_B, GREY_D, LEFT, ORIGIN, RED_C, RIGHT, YELLOW, Arrow, Axes, Rectangle, RoundedRectangle, Text, VGroup, VMobject)

from voiced_scene import VoicedScene

GOOD, BAD = GREEN_C, RED_C
A_C, B_C, THIRD = BLUE_C, GREEN_C, YELLOW        # the first word, the second word, and what we look at now


def study_footer():
    return Text("Study guide (PDF) and code: github.com/luilan/educational-videos  ·  "
                "one concept at a time in the StepStone app", font_size=18, color=GREY_B).scale_to_fit_width(12.4).to_edge(DOWN, buff=0.45)


class SearchScene(VoicedScene):
    def clear_stage(self, run_time=0.4):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=None, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x, font_size=size).move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT) for i, x in enumerate(text.split("\n")) if x.strip()])
        box = RoundedRectangle(width=max(w or 0, t.width + 0.6), height=len(text.split("\n")) * size * 0.0185 + 0.4, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def title(self, text, y=3.2, size=28):
        return Text(text, font_size=size, color=GREY_A).move_to([0, y, 0])

    def bar(self, name, value, y, color, top=1.0, show=None, x=1.7, w=5.4):
        full = Rectangle(width=w, height=0.46, stroke_width=0, fill_color=GREY_D, fill_opacity=0.5).move_to([x, y, 0])
        part = Rectangle(width=max(w * value / top, 0.02), height=0.46, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=24, color=GREY_A).next_to(full, LEFT, buff=0.25), Text(show or f"{100 * value:.0f}%", font_size=28).next_to(full, RIGHT, buff=0.25))

    def trace(self, ys, color, width=3.0, height=1.4, center=ORIGIN, stroke=3):
        """A line without axes, stretched to fill its box."""
        lo, hi = min(ys), max(ys)
        pts = [[width * (i / (len(ys) - 1) - 0.5), height * ((y - lo) / (hi - lo) - 0.5), 0] for i, y in enumerate(ys)]
        return VMobject(color=color, stroke_width=stroke).set_points_as_corners(pts).shift(center)

    def arrow(self, a, b, color=GREY_B):
        return Arrow(a, b, buff=0.15, color=color, stroke_width=5)

"""Shared visuals for Classic Machine Learning scenes."""
from manim import (BLUE_C, DOWN, DashedVMobject, FadeOut, GREEN_C, GREY_A, GREY_B, GREY_D, LEFT, ORIGIN, RED_C, RIGHT, UP, YELLOW, Axes, Rectangle,
                   RoundedRectangle, Text, VGroup, VMobject)

from voiced_scene import VoicedScene

GOOD, BAD = GREEN_C, RED_C
TRUTH, GUESS = BLUE_C, YELLOW        # what really happened; what a method says


def study_footer():
    return Text("Study guide (PDF) and code: github.com/luilan/educational-videos  ·  "
                "one concept at a time in the StepStone app", font_size=18, color=GREY_B).scale_to_fit_width(12.4).to_edge(DOWN, buff=0.45)


def data_credit():
    return Text("Data: Bike Sharing (H. Fanaee-T), UCI Machine Learning Repository, CC BY 4.0", font_size=16, color=GREY_B).to_edge(DOWN, buff=0.3)


class ClassicScene(VoicedScene):
    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=None, size=24):
        """Text in a box, aligned left."""
        t = VGroup(*[Text(x, font_size=size).move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT) for i, x in enumerate(text.split("\n")) if x.strip()])
        box = RoundedRectangle(width=max(w or 0, t.width + 0.6), height=len(text.split("\n")) * size * 0.0185 + 0.4, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def score(self, name, error, y, color, top=200, x=1.7, w=5.4):
        """One row of the scoreboard: how many bikes the method is wrong by. Short bars are good."""
        full = Rectangle(width=w, height=0.46, stroke_width=0, fill_color=GREY_D, fill_opacity=0.5).move_to([x, y, 0])
        part = Rectangle(width=max(w * error / top, 0.02), height=0.46, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=24, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(f"{error:.0f}", font_size=28).next_to(full, RIGHT, buff=0.25))

    def day_axes(self, top=900, width=10.5, height=4.4, center=(0.3, -0.3, 0)):
        """Hours of a day against bikes per hour."""
        ax = Axes(x_range=[0, 23.5, 4], y_range=[0, top, 200], x_length=width, y_length=height, tips=False, axis_config={"color": GREY_B, "stroke_width": 2}).move_to(center)
        lab = VGroup(*[Text(f"{h}:00", font_size=18, color=GREY_B).next_to(ax.c2p(h, 0), DOWN, buff=0.15) for h in range(0, 24, 4)],
                     *[Text(str(v), font_size=18, color=GREY_B).next_to(ax.c2p(0, v), LEFT, buff=0.15) for v in range(200, top, 200)])
        return ax, VGroup(lab, Text("bikes per hour", font_size=20, color=GREY_B).next_to(ax.c2p(0, top), UP, buff=0.12).align_to(lab, LEFT))

    def curve(self, ax, ys, color, dashed=False, width=5):
        c = VMobject(color=color, stroke_width=width).set_points_as_corners([ax.c2p(h, v) for h, v in enumerate(ys)])
        return DashedVMobject(c, num_dashes=70) if dashed else c

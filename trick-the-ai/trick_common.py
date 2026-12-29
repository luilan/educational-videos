"""Shared visuals for Trick the AI scenes."""
from manim import (BLUE_C, DOWN, FadeOut, GREEN_C, GREY_A, GREY_B, GREY_D, LEFT, ORIGIN, RED_C, RIGHT, YELLOW, Rectangle, RoundedRectangle, Text,
                   VGroup)

from voiced_scene import VoicedScene

GOOD, BAD = GREEN_C, RED_C
USER, DATA = BLUE_C, YELLOW          # your own words; text from somebody else


def study_footer():
    return Text("Study guide (PDF) and code: github.com/luilan/educational-videos  ·  "
                "one concept at a time in the StepStone app", font_size=18, color=GREY_B).scale_to_fit_width(12.4).to_edge(DOWN, buff=0.45)


class TrickScene(VoicedScene):
    def clear_stage(self, run_time=0.6):
        self.play(*[FadeOut(m) for m in self.mobjects], run_time=run_time)

    def note(self, text, color=GREY_B, w=None, size=24, bad=()):
        """Text in a box, aligned left. Lines that contain one of the words in `bad` are red."""
        t = VGroup(*[Text(x, font_size=size, color=BAD if any(b in x for b in bad) else "#FFFFFF").move_to([0, -i * size * 0.0185, 0]).align_to(ORIGIN, LEFT)
                     for i, x in enumerate(text.split("\n")) if x.strip()])
        box = RoundedRectangle(width=max(w or 0, t.width + 0.6), height=t.height + 0.55, corner_radius=0.12, color=color, stroke_width=2)
        return VGroup(box, t.move_to(box).align_to(box, LEFT).shift(0.3 * RIGHT))

    def bar(self, name, n, total, y, color, x=1.6, w=5.6):
        full = Rectangle(width=w, height=0.5, stroke_width=0, fill_color=GREY_D, fill_opacity=0.6).move_to([x, y, 0])
        part = Rectangle(width=max(w * n / total, 0.01), height=0.5, stroke_width=0, fill_color=color, fill_opacity=0.9).move_to(full, aligned_edge=LEFT)
        return VGroup(full, part, Text(name, font_size=24, color=GREY_A).next_to(full, LEFT, buff=0.25),
                      Text(f"{n} of {total}", font_size=26).next_to(full, RIGHT, buff=0.25))

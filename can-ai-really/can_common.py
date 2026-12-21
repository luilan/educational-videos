"""Shared visuals for Can AI Really…?: chat exchanges, claims, sources, and the verdict card that ends every episode."""
from manim import (BLUE_C, DOWN, GREEN_C, GREY_A, GREY_B, GREY_C, GREY_D, LEFT, ORANGE, RED_C, RIGHT, WHITE, YELLOW,
                   RoundedRectangle, Text, VGroup)

from common import MONO  # noqa: F401  (also sets the series' default font)

YES_C, NO_C, ASK_C, AI_C = GREEN_C, RED_C, BLUE_C, ORANGE
VERDICTS = (("YES", GREEN_C), ("PARTLY", YELLOW), ("NOT YET", ORANGE), ("NO", RED_C), ("WE DON'T KNOW YET", GREY_A))


def wrap(text, n):
    lines, cur = [], ""
    for w in text.split():
        if cur and len(cur) + 1 + len(w) > n:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return "\n".join(lines + [cur])


def bubble(text, who="ai", chars=44, font_size=20):
    """One chat message in our own style (never a product's interface). Text is quoted word for word."""
    c = ASK_C if who == "you" else AI_C
    t = Text(wrap(text, chars), font_size=font_size, line_spacing=0.7)
    box = RoundedRectangle(width=t.width + 0.5, height=t.height + 0.4, corner_radius=0.15, stroke_color=c, stroke_width=2,
                           fill_color=c, fill_opacity=0.12)
    return VGroup(box, t.move_to(box))


def source(text):
    """The source line: bottom left, on every screen that makes a claim."""
    t = Text("Source: " + text, font_size=17, color=GREY_B)
    if t.width > 12.8:
        t.scale_to_fit_width(12.8)
    return t.to_edge(DOWN, buff=0.35).to_edge(LEFT, buff=0.6)


def verdict_card(verdict, why):
    """The same card in every episode: five possible verdicts, one lit, and one line of why."""
    head = Text("Our verdict", font_size=30, color=GREY_B)
    pills = VGroup()
    for name, c in VERDICTS:
        on = name == verdict
        t = Text(name, font_size=24, color=WHITE if on else GREY_C)
        b = RoundedRectangle(width=t.width + 0.5, height=0.7, corner_radius=0.35, stroke_color=c if on else GREY_D,
                             stroke_width=4 if on else 1.5, fill_color=c, fill_opacity=0.35 if on else 0)
        pills.add(VGroup(b, t.move_to(b)))
    pills.arrange(RIGHT, buff=0.25)
    if pills.width > 12.6:
        pills.scale_to_fit_width(12.6)
    line = Text(wrap(why, 44), font_size=28, line_spacing=0.8)
    g = VGroup(head, pills, line).arrange(DOWN, buff=0.7)
    return VGroup(head, pills, line) if g.width <= 12.8 else g.scale_to_fit_width(12.8)


def try_card(steps):
    head = Text("Try it yourself", font_size=34, color=YELLOW)
    rows = VGroup(*[VGroup(Text(str(i), font_size=28, color=YELLOW), Text(s, font_size=26)).arrange(RIGHT, buff=0.35)
                    for i, s in enumerate(steps, 1)]).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
    return VGroup(head, rows).arrange(DOWN, buff=0.7)


def study_footer():
    return Text("Study guide (PDF), sources and data: github.com/luilan/educational-videos", font_size=18,
                color=GREY_B).to_edge(DOWN, buff=0.35)

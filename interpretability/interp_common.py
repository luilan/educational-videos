"""Shared visuals for Interpretability, Hands-On scenes."""
from manim import (BLUE_C, DOWN, GREEN_C, GREY_B, ORANGE, PURPLE_B, RED_C, YELLOW, Text)

GOOD, BAD = GREEN_C, RED_C
MODEL_C = BLUE_C            # the model and its activations
PROBE_C = YELLOW            # probes, lenses, readouts (our instruments)
CAUSE_C = ORANGE            # interventions: patching, ablation, steering
FEAT_C = PURPLE_B           # features and directions
CTRL_C = GREY_B             # controls and baselines


def study_footer():
    return Text("Study guide (PDF) and code: github.com/luilan/educational-videos  ·  "
                "one concept at a time in the StepStone app", font_size=18, color=GREY_B).scale_to_fit_width(12.4).to_edge(DOWN, buff=0.45)

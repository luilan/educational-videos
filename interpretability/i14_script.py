"""Interpretability, Hands-On, episode 14 — Do We Understand It? (series finale). One entry per narration section.

Every number comes from code/i14_do_we_understand_it (understand.py, midlayer.py; 2026-12-03) and, for compression,
code/i11_circuit_for_addition.
"""
TITLE = "Do We Understand It?"
TAGLINE = "Predict, control, compress: scoring our explanation of the adder"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "Thirteen episodes of tools for looking inside a model. So, do we understand our adder? Three tests of an "
    "explanation: can it predict, can it control, can it compress?",
    # 2. Predict
    "Predict first. Our story says the adder computes the digits, the carry and the answer digits. On new sums, those "
    "variables explain ninety-eight percent of its activation after layer one, and ninety-five after layer two.",
    # 3. Control fails
    "Control next. Our probes read the carry after layer one, at the equals sign. Copy that whole activation from a sum "
    "with the opposite carry, and the answer almost never changes.",
    # 4. Control works
    "Layer two reads the digits again and recomputes the carry. So we push there, after layer two's attention, by the "
    "average difference between sums with and without a carry. The tens digit of every answer moves by exactly one. A "
    "random push of the same size: nine percent.",
    # 5. Compress
    "And compress: all eight heads and two hundred and eighteen of five hundred and twelve neurons keep ninety-seven "
    "percent of the sums. The heads tell a clean story. The neurons don't.",
    # 6. Scoreboard
    "So: prediction, yes. Control, yes, once we found the right place. Compression, partly. Our own explanation failed "
    "a test first, and the failure showed us where the carry really lives.",
    # 7. Series recap
    "Every method in this series came with a test that could prove it wrong: control tasks for probes, random vectors "
    "for steering, held-out sums for circuits, neighbours for edits.",
    # 8. Lesson
    "Understanding a model isn't one picture. It's an explanation that predicts, controls and compresses, and survives "
    "the checks that could break it.",
    # 9. Code
    "In code: push the carry, at the place where the model reads it.",
    # 10. Thanks
    "That completes Interpretability, Hands-On: looking inside, features, and circuits and editing. Thanks for "
    "watching.",
]

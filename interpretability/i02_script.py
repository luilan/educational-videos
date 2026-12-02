"""Interpretability, Hands-On, episode 2 — Linear Probes. One entry per narration section.

Every number comes from code/i02_linear_probes (probes.py; 2026-12-02) and episode 1.
"""
TITLE = "Linear Probes"
TAGLINE = "Read a property from the activations, then test the reader"
NEXT = "The Logit Lens, Hands-On"
SECTIONS = [
    # 1. Hook
    "Last time we asked whether a neuron is the carry. A probe asks a better question: can a simple classifier read the "
    "carry from the activations?",
    # 2. Method
    "Record the residual stream where the model writes its first digit, for seven thousand one hundred sums. Train a linear "
    "classifier to predict the carry. Then test it on a thousand sums it never saw.",
    # 3. By layer
    "Before layer one, the probe gets fifty-five percent: no better than always guessing no carry. After layer one: one "
    "hundred percent. By the end of layer one, the carry is in the residual stream, as a direction.",
    # 4. Probe vs readout
    "Compare episode one. Read through the output layer, the first digit was eleven percent after layer one. A probe "
    "reads it at ninety-three and a half. The information is there before it is in the output's format.",
    # 5. Control
    "But can we trust the probe? The control: give each pair of units digits a random label, with the same balance as "
    "the carry. The model never computed it. A linear probe still gets sixty-seven percent. So the carry's selectivity "
    "is thirty-three points.",
    # 6. MLP probe
    "Now a more powerful probe, a small neural network. It reads the carry perfectly, and it also reads the random "
    "label: ninety-eight and a half percent. A probe this strong learns the task itself. It could find anything.",
    # 7. Lesson
    "So a probe shows that information can be decoded, not that the model uses it. Keep probes simple, always run a "
    "control, and to show use, intervene. That comes in episode four.",
    # 8. Code
    "In code: one linear layer trained on recorded activations, and the same probe on random labels.",
    # 9. Next
    "Next: the logit lens, on a real model.",
]

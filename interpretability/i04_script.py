"""Interpretability, Hands-On, episode 4 — Activation Patching. One entry per narration section.

Every number comes from code/i04_activation_patching (patching.py; 2026-12-02).
"""
TITLE = "Activation Patching"
TAGLINE = "Not where information can be read, but where it is used"
NEXT = "Attribution Patching"
SECTIONS = [
    # 1. Hook
    "Probes and lenses show where information can be read. But does the model use it there? To find out, we have to "
    "intervene. That's activation patching.",
    # 2. Setup
    "Two prompts: the capital of France is, answer Paris; the capital of Germany is, answer Berlin. Run the Germany "
    "prompt, but paste in one activation from the France run. If Paris comes back, that activation carried the "
    "difference. We score the recovery, from zero to one, over twenty-three pairs of countries.",
    # 3. Map
    "Patch the residual stream, layer by layer, position by position. At the country's position, patching restores "
    "the answer completely, up to layer seventeen, and still seventy-five percent at layer twenty-one. Then nothing. "
    "At the last position, almost nothing until layer eighteen, a little up to twenty-one, and at layer "
    "twenty-two, everything.",
    # 4. The move
    "So between layers twenty-one and twenty-two, the answer moves from the country to the last word. Which part moves "
    "it? Patching only the attention output of layer twenty-two, at the last position, restores seventy-five percent.",
    # 5. MLPs
    "And the fact itself? Patching the MLPs at the country: layer one restores everything, but it is mostly rewriting "
    "the token. After that, no single MLP restores more than thirty percent. The lookup is spread out.",
    # 6. Control and caveats
    "The other positions restore nothing, as they must: their words are the same in both prompts. And patching has "
    "limits: one template, one site at a time, and the answer depends on which corrupted prompt we chose.",
    # 7. Lesson
    "So patching turns where it's readable into where it matters: here, the country's position carries the answer "
    "until a late attention layer moves it to the end.",
    # 8. Code
    "In code: a hook that overwrites one position of one layer with the clean run's value, and the logit difference.",
    # 9. Next
    "Next: attribution patching. Estimating every patch at once, with one gradient.",
]

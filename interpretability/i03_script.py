"""Interpretability, Hands-On, episode 3 — The Logit Lens, Hands-On. One entry per narration section.

Every number comes from code/i03_logit_lens (lens.py; 2026-12-02).
"""
TITLE = "The Logit Lens, Hands-On"
TAGLINE = "When does a real model's answer appear?"
NEXT = "Activation Patching"
SECTIONS = [
    # 1. Hook
    "In the adder, the answer was readable only after the last layer. Now a real model: Kwen, half a billion "
    "parameters, twenty-four layers. When does its answer appear?",
    # 2. Logit lens
    "The logit lens: take the residual stream after each layer, and decode it with the model's own output layer, as if "
    "that layer were the last. Prompt: the capital of France is. The top token, every four layers: is, then "
    "punctuation, junk, underscores, and only at the end: Paris.",
    # 3. Rank
    "Follow the rank of Paris across thirty capitals. In the middle layers the logit lens puts it around fifty "
    "thousandth. By layer fourteen, three thousandth. By layer twenty-two, seventh. And first only at the end.",
    # 4. Tuned lens
    "But maybe the middle layers speak a different language. The tuned lens learns one small linear translation per "
    "layer, so that the decoded guess matches the final one. Trained on our own narration texts, it cuts the mismatch "
    "from about twelve to about three in the middle layers.",
    # 5. Earlier
    "Through the tuned lens, the right capital ranks about five hundred and fiftieth already at layer two, and thirty-"
    "sixth by layer fourteen. The answer is taking shape long before the logit lens can see it.",
    # 6. Arithmetic
    "Now sums: thirty-four plus thirty-six. The first digit of the answer comes out on top at layer twenty-one, for "
    "ninety-two percent of the prompts, with either lens. Before that, the tuned lens ranks the right digit about "
    "sixth: where a random digit would sit. It knows a digit is coming, not which one.",
    # 7. Lesson
    "So the logit lens assumes every layer speaks the output's language, and early layers don't. The tuned lens "
    "translates, but brings its own learned guess, so it needs a baseline too. In this model, the answers appear in the "
    "last few layers.",
    # 8. Code
    "In code: the final norm and the output layer, applied to any layer; the tuned lens adds one linear map first.",
    # 9. Next
    "Next: activation patching. Not where the answer can be read, but where it is caused.",
]

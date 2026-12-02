"""Interpretability, Hands-On, episode 5 — Attribution Patching. One entry per narration section.

Every number comes from code/i05_attribution_patching (attribution.py; 2026-12-02) and episode 4.
"""
TITLE = "Attribution Patching"
TAGLINE = "Every patch at once, from one gradient"
NEXT = "Superposition in a Toy Model"
SECTIONS = [
    # 1. Hook
    "Last time, one patching map took two thousand nine hundred and twenty-one forward passes, for a five-word prompt and a small "
    "model. Real models have far more sites. Can we estimate every patch at once?",
    # 2. Idea
    "Attribution patching: instead of swapping each activation, take one gradient. The change in the output is about the "
    "difference between the clean and corrupted activation, times the gradient there. One backward pass gives that for "
    "every site.",
    # 3. Result
    "Same twenty-three pairs. The estimated map looks just like the real one. Across all residual sites the correlation "
    "is zero point nine six; for the attention outputs, zero point nine nine eight. Sixty-nine forward passes instead "
    "of two thousand nine hundred and twenty-one: twenty-one seconds.",
    # 4. Where it fails
    "But look at the biggest effects. At the country's position in the early layers, the real patch restores one "
    "hundred percent; the estimate says thirty to fifty. The first MLP: thirty-six against one hundred. A gradient is "
    "a local slope, and swapping a whole word is not a small change.",
    # 5. How to use it
    "So use it to rank, then confirm. Layer twenty-two's attention stands out in both: sixty-three percent estimated, "
    "seventy-five measured. Estimate everything cheaply, then patch the top few for real.",
    # 6. Lesson
    "Attribution patching trades accuracy for speed. It finds where to look; real interventions decide how much it "
    "matters.",
    # 7. Code
    "In code: the activation difference times its gradient, summed over the hidden dimension.",
    # 8. Next
    "Next, part two: features. Superposition, in a toy model.",
]

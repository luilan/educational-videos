"""Math for Machine Learning, Properly, episode 7 — Gradient Descent, Properly. One entry per narration section.

Numbers come from code/m07_gradient_descent/gd.py (1-D steps; quadratic bowls; least squares on GPT-2's embeddings;
11 Dec 2026).
"""
TITLE = "Gradient Descent, Properly"
TAGLINE = "Why the step size and the curvature decide everything"
NEXT = "Momentum and Adam"
SECTIONS = [
    # 1. Hook
    "Gradient descent: step downhill, repeat. But how big a step? Too small and training crawls. Too big and it blows "
    "up. The exact boundary is set by the curvature.",
    # 2. One dimension
    "Take a parabola, one half x squared. Each step multiplies x by one minus the learning rate. At zero point five, x "
    "halves every step. At one, it lands in a single step. At one point nine, it overshoots and flips sign, but still "
    "shrinks. At two point one, it flips and grows. The limit is two divided by the curvature.",
    # 3. Bowl
    "Now a bowl with two directions: one steep, one ten times flatter. That ratio is the condition number. The step has "
    "to be small enough for the steep direction, so along the flat one it crawls, zigzagging down the valley.",
    # 4. Condition numbers
    "Even with the best fixed step, cutting the loss a million times takes one step when the condition number is one, "
    "thirty-five steps at ten, and three hundred forty-six at a hundred. Speed falls with the condition number.",
    # 5. Sweep
    "Sweep the step size on the bowl with condition ten. Five hundred sixty-nine steps at zero point one, fifty-five at "
    "one, thirty-one at one point seven. Just below two it slows again, and at two it never converges.",
    # 6. Real problem
    "Now a real problem: predict how many characters each GPT-2 token has, from its embedding, with least squares. The "
    "curvature is the matrix X transpose X over n. Its top eigenvalue is five point two nine, so the largest stable step "
    "is two divided by that: zero point three seven eight.",
    # 7. Test it
    "At ninety-nine percent of that step, the loss falls from twenty-four to one point one seven in a thousand steps. "
    "At a hundred and one percent, it explodes: over a thousand after a hundred steps. The boundary is exactly where "
    "the math says.",
    # 8. Code
    "In code: build the curvature matrix, take its largest eigenvalue, and the step must stay below two divided by it.",
    # 9. Outro
    "Next: momentum and Adam. Two ways to stop the zigzag and move faster along the flat directions.",
]

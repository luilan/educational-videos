"""Math for Machine Learning, Properly, episode 10 — Landscapes and Minima. One entry per narration section.

Numbers come from code/m10_landscapes/land.py (a character-level model on Tiny Shakespeare; 11 Dec 2026).
"""
TITLE = "Landscapes and Minima"
TAGLINE = "Walking straight lines through a network's loss"
NEXT = "Expectation and Variance"
SECTIONS = [
    # 1. Hook
    "A network's loss is a surface over thousands or billions of weights. We can't look at it, but we can walk straight "
    "lines through it, and those lines say a lot about how training works.",
    # 2. By hand
    "First, two shapes. X squared minus y squared is flat at the centre, but it's a saddle: uphill one way, downhill the "
    "other. In many dimensions, most flat points are saddles, not traps. A double well is different: two minima, with a "
    "hill between them.",
    # 3. Model
    "Our model predicts the next character of Shakespeare from the previous three: fifteen thousand weights, trained "
    "for fifteen hundred steps. Loss on held-out text falls from four point two four to two point one five.",
    # 4. Init to trained
    "Walk the straight line from the starting weights to the trained ones. The loss falls smoothly almost all the way. "
    "No hills to climb.",
    # 5. Different starts
    "Now train a second copy from a different random start. It ends just as good: two point one five. But halfway "
    "between the two, the loss climbs to three point one eight. A barrier of one point zero four: two separate "
    "valleys.",
    # 6. Same start
    "Start both copies from the same weights, and only shuffle the batches differently: the barrier shrinks to zero "
    "point zero two. Share the first three hundred steps, then split: no barrier at all. The midpoint is even "
    "slightly better.",
    # 7. Meaning
    "So the start picks the valley, and the rest of training explores inside it. That's why averaging weights works "
    "for runs that share a start, and fails between independent ones. Reordering hidden units to match only lowers "
    "this barrier to zero point nine two.",
    # 8. Code
    "In code: mix the two weight vectors with a weight alpha, load them into the model, and measure the loss.",
    # 9. Outro
    "That ends calculus and optimisation. Next: expectation and variance, and why weights start out scaled by one over "
    "the square root of n.",
]

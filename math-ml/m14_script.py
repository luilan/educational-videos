"""Math for Machine Learning, Properly, episode 14 — High Dimensions. One entry per narration section.

Numbers come from code/m14_high_dimensions/hd.py (random vectors; GPT-2 small's token embeddings; 11 Dec 2026).
"""
TITLE = "High Dimensions"
TAGLINE = "Why almost everything is at right angles"
NEXT = "Entropy and Cross-Entropy"
SECTIONS = [
    # 1. Hook
    "Our intuition comes from two and three dimensions, and it fails badly in the seven hundred sixty-eight dimensions "
    "of a language model. Three surprises.",
    # 2. Right angles
    "First: pick two random directions. In two dimensions, any angle is common, and the cosine between them spreads "
    "out by zero point seven. In seven hundred sixty-eight dimensions, the spread is zero point zero three six, and "
    "ninety-nine and a half percent of pairs are within a whisker of a right angle. The spread is one over root d.",
    # 3. Lengths
    "Second: lengths concentrate. A random vector's length, divided by root d, varies wildly in two dimensions. In "
    "seven hundred sixty-eight it's zero point nine nine nine, give or take three percent. And almost all of a ball's "
    "volume sits in a thin shell at its surface.",
    # 4. GPT-2
    "Now GPT-2's token embeddings. Two random tokens have cosine zero point two seven on average: the shared offset "
    "from episode one. Remove the average vector, and the cosines centre on zero with a spread of zero point zero five, "
    "close to random vectors. Most tokens are nearly at right angles to each other.",
    # 5. Exceptions
    "The meaning lives in the exceptions. Cat and dog: zero point four nine. King and queen: zero point five seven. "
    "Monday and Tuesday: zero point eight six. But cat and Tuesday: zero point zero six.",
    # 6. Packing
    "Third: how much fits. There are only seven hundred sixty-eight exactly perpendicular directions. But fifty "
    "thousand random directions are still all at least seventy-seven degrees apart.",
    # 7. Superposition
    "That's how a model can store far more features than it has dimensions. Each feature gets an almost perpendicular "
    "direction, and the overlap between them stays small. It's called superposition.",
    # 8. Code
    "In code: the cosine is the dot product divided by both lengths. Normalise the rows once, and one matrix product "
    "gives every pair.",
    # 9. Outro
    "Next: entropy and cross-entropy. How many bits a prediction really costs.",
]

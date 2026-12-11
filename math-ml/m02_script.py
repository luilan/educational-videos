"""Math for Machine Learning, Properly, episode 2 — Matrices as Maps. One entry per narration section.

Numbers come from code/m02_matrices_as_maps/maps.py (2x2 examples; GPT-2 small layer 0 attention; 11 Dec 2026).
"""
TITLE = "Matrices as Maps"
TAGLINE = "What a matrix does to space, and what an attention head can see"
NEXT = "Eigenvectors"
SECTIONS = [
    # 1. Hook
    "A matrix isn't just a table of numbers. It's a map: it moves every point in space. Seeing it that way explains "
    "what an attention head can, and cannot, see.",
    # 2. Three maps
    "Take the unit square and apply three matrices. A shear slides it sideways. A rotation turns it. A stretch scales "
    "it, and its area grows three times. That factor is the determinant: one for the shear, one for the rotation, "
    "three for the stretch.",
    # 3. Squash
    "Now a matrix whose second row is half the first. Its determinant is zero, and the whole plane lands on a single "
    "line: rank one. Points that differed along the lost direction now land in the same place. That information is "
    "gone.",
    # 4. Composition
    "Applying one map after another is matrix multiplication. Rotate the point one, two, then shear it, and you reach "
    "minus one, one: the same as one multiplication by the product. But order matters. Shear then rotate is a "
    "different map.",
    # 5. Attention as a map
    "Now attention. A head scores how much a query token should look at a key token by multiplying through the query "
    "matrix and the key matrix. Each is seven hundred sixty-eight by sixty-four. Their product is seven hundred "
    "sixty-eight by seven hundred sixty-eight, but its rank is at most sixty-four. In GPT-2's first layer, all twelve "
    "heads: exactly sixty-four.",
    # 6. What a head sees
    "So a head reads only sixty-four directions of each token. Changes in the other seven hundred and four are "
    "invisible to it. In GPT-2's first layer, a head's sixty-four directions hold between nine and fifteen percent of "
    "the variation in token embeddings. Random directions would hold eight. Heads look where it matters, but each sees "
    "only a slice.",
    # 7. Many heads
    "That's why there are many heads. Twelve slices of sixty-four, each a different low-rank comparison. Together "
    "they reach seven hundred and sixty-six of the seven hundred and sixty-eight directions: two are left almost "
    "unused.",
    # 8. Code
    "In code: multiply the query and key matrices, count the singular values above zero, and project the embeddings "
    "onto the key directions to see how much they keep.",
    # 9. Outro
    "Next: eigenvectors. The directions a matrix only stretches, and why repeated multiplication explodes or fades.",
]

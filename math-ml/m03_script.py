"""Math for Machine Learning, Properly, episode 3 — Eigenvectors. One entry per narration section.

Numbers come from code/m03_eigenvectors/eigen.py (2x2 example; 50 random layers; Qwen2.5-0.5B's RoPE config;
GPT-2 small's embedding covariance; 11 Dec 2026).
"""
TITLE = "Eigenvectors"
TAGLINE = "The directions a matrix only stretches"
NEXT = "The SVD"
SECTIONS = [
    # 1. Hook
    "Most vectors get turned by a matrix. A few special directions are only stretched. They're called eigenvectors, "
    "and they decide what happens when you multiply by the same kind of matrix again and again, as a deep network does.",
    # 2. By hand
    "Take the matrix two, one, one, two. The vector one, one comes out as three, three: same direction, three times "
    "longer. Eigenvalue three. One, minus one comes out unchanged: eigenvalue one. But one, zero comes out as two, one: "
    "turned. Not an eigenvector.",
    # 3. Power iteration
    "Now multiply one, zero by the matrix again and again, rescaling each time. The angle to one, one goes forty-five "
    "degrees, eighteen, six, two, under one. Each step divides the error by three, the ratio of the eigenvalues. This "
    "is power iteration: it finds the largest eigenvector.",
    # 4. Deep products
    "The same thing happens in a deep network. Push a vector through fifty random layers. If each layer's eigenvalues "
    "are about zero point nine in size, the length fades to a two-hundredth. At one point one, it grows a hundred "
    "times. Only near one does it survive. That's why initialisation is scaled so carefully.",
    # 5. Rotation
    "Some matrices have no real eigenvectors at all. A rotation turns every direction. Its eigenvalues are complex "
    "numbers, of size exactly one. Size one means lengths never change, however many times you apply it.",
    # 6. RoPE
    "Language models use this. Rotary position embeddings rotate each pair of numbers in a query and a key by the "
    "token's position times a frequency. In Qwen two point five, thirty-two pairs, with periods from six tokens to four "
    "million.",
    # 7. Relative position
    "Because rotations only change angles, the attention score depends only on the distance between two tokens. "
    "Positions five and two, or one thousand and three and one thousand: the same score, exactly.",
    # 8. Real matrix + code
    "Power iteration works on real matrices too. On the covariance of GPT-2's token embeddings, it finds the top "
    "eigenvalue to six digits in ten steps, fast because the second eigenvalue is less than half the first. In code: "
    "multiply, normalise, repeat.",
    # 9. Outro
    "Next: the SVD. Every matrix, even a rectangular one, is a rotation, a stretch and another rotation.",
]

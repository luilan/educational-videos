"""Math for Machine Learning, Properly, episode 1 — Bases and Dimension. One entry per narration section.

Numbers come from code/m01_bases_and_dimension/bases.py (GPT-2 small's token embeddings, NumPy SVD; 11 Dec 2026).
"""
TITLE = "Bases and Dimension"
TAGLINE = "How many directions does a model really use?"
NEXT = "Matrices as Maps"
SECTIONS = [
    # 1. Hook
    "GPT-2 gives every token a list of seven hundred and sixty-eight numbers: a point in a space with seven hundred "
    "and sixty-eight directions. Does it really use all of them? To answer, we need the idea of dimension, properly.",
    # 2. Span, by hand
    "Start small. Three vectors in three dimensions: one, zero, one. Zero, one, one. And one, one, two. The third is "
    "just the sum of the first two. So all three together only reach a flat plane, not the whole space.",
    # 3. Basis and rank
    "The set of everything you can reach by adding and scaling vectors is their span. A basis is a set of independent "
    "vectors that spans it, and the dimension is how many it takes. Here: two. The rank of a set of vectors is the "
    "dimension of its span.",
    # 4. Measuring it
    "To measure rank on real data, use the singular value decomposition, which we'll meet properly in episode four. "
    "For now: it gives one number per direction, how much the vectors use it. Our three vectors give three, one, "
    "and zero. The zero is the missing direction.",
    # 5. GPT-2
    "Now GPT-2: fifty thousand two hundred and fifty-seven token embeddings, each seven hundred and sixty-eight numbers "
    "long. The rank is seven hundred and sixty-eight. Every direction is used.",
    # 6. But unevenly
    "But not equally. Ninety percent of the variation sits in five hundred and fifty-eight directions, ninety-nine "
    "percent in seven hundred and twelve. Random vectors of the same size need six hundred and seventy-four and seven "
    "hundred and fifty-nine. GPT-2 leans on some directions much more than others.",
    # 7. A shared offset
    "And there's one direction every token shares: the average embedding is about half as long as a typical one. All "
    "tokens point partly the same way, an offset the model has to live with.",
    # 8. Why it matters
    "Rank decides what a layer can tell apart. A matrix of low rank squashes space onto fewer directions, and that idea "
    "comes back everywhere: attention heads, low-rank fine-tuning, and principal components.",
    # 9. Code
    "In code: take the singular values, square them, and count how many you need to reach ninety percent of the total.",
    # 10. Outro
    "Next: matrices as maps. What a matrix does to space, and what attention's low-rank matrices can and cannot see.",
]

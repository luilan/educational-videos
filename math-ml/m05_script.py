"""Math for Machine Learning, Properly, episode 5 — PCA. One entry per narration section.

Numbers come from code/m05_pca/pca.py (2-D cloud; GPT-2 small's embeddings and layer-6 activations; 11 Dec 2026).
"""
TITLE = "PCA"
TAGLINE = "The directions where data spreads out most"
NEXT = "Derivatives as Linear Maps"
SECTIONS = [
    # 1. Hook
    "Data is a cloud of points. Principal component analysis finds the directions the cloud spreads out most. It's "
    "the eigenvectors and the SVD again, pointed at data.",
    # 2. By hand
    "Two hundred points, stretched along a slanted line. Centre them and compute the covariance matrix. Its top "
    "eigenvector points at thirty-one degrees, along the stretch, and its eigenvalue holds ninety-one percent of the "
    "variance. The second direction holds nine.",
    # 3. Same answer
    "Three routes, one answer. The eigenvectors of the covariance are the singular vectors of the centred data, and "
    "each eigenvalue is a squared singular value divided by the number of points. On GPT-2's embeddings, both give zero "
    "point two one one, then zero point zero nine six.",
    # 4. Words map
    "Now a picture. Take forty words: numbers, colours, days and months, countries. Project their embeddings onto their "
    "top two directions. Those two hold only a third of the variation, yet every word lands nearest its own group: "
    "forty out of forty.",
    # 5. Activations: outlier
    "Now activations. Run Shakespeare through GPT-2 and collect the vectors after layer six. The first direction holds "
    "ninety percent of the variance. That's not meaning: the first token of every window is thirty-five times longer "
    "than the rest, and PCA chases it.",
    # 6. Without the outlier
    "Drop those first positions. Now the first direction holds six percent and the top ten hold thirty. At one end of "
    "it sit line breaks; at the other, content words like senators, malice and revenge.",
    # 7. Lesson
    "So PCA finds variance, not meaning. A single outlier can take over, so look at what the top directions actually "
    "separate before you trust them.",
    # 8. Code
    "In code: centre the data, take the SVD, project onto the top rows of V, and the squared singular values give each "
    "direction's share.",
    # 9. Outro
    "That ends linear algebra. Next: derivatives as linear maps, and why backpropagation is just multiplying matrices.",
]

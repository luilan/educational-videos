"""Math for Machine Learning, Properly, episode 9 — Curvature and the Hessian. One entry per narration section.

Numbers come from code/m09_hessian/hess.py (2-D example; a 247-parameter net; a character-level model trained with
full-batch gradient descent; 11 Dec 2026).
"""
TITLE = "Curvature and the Hessian"
TAGLINE = "Second derivatives, sharpness, and the edge of stability"
NEXT = "Landscapes and Minima"
SECTIONS = [
    # 1. Hook
    "The gradient says which way is downhill. The Hessian says how the slope itself changes: the curvature. Its top "
    "eigenvalue, the sharpness, decides how big a step you can take.",
    # 2. By hand
    "Take x squared plus three x y plus five y squared. Its second derivatives form the Hessian: two, three, three, "
    "ten. Its eigenvalues are eleven and one: curvature eleven along the steep direction, one along the flat one. The "
    "sharpness is eleven, so steps must stay below two over eleven.",
    # 3. HVP
    "A network with a million weights has a trillion Hessian entries. You never need them. The Hessian times a vector "
    "is the gradient of the gradient dotted with that vector: two backward passes. On a small network, it matches the "
    "full Hessian to fifteen decimal places.",
    # 4. Power iteration
    "Feed those products into power iteration, and you get the top eigenvalue without ever building the matrix. For a "
    "character model with fifteen thousand weights, the sharpness at the start is zero point three one.",
    # 5. Edge of stability
    "Now train it with plain gradient descent at learning rate one. The stability limit is two over the learning rate: "
    "two. The sharpness climbs from zero point three to two point seven, then settles just above two, and stays there.",
    # 6. Other rates
    "At learning rate two, the limit is one, and the sharpness hovers around one point four. At zero point five, the "
    "limit is four, and the sharpness is still climbing, three point five after a thousand steps. Training drifts to "
    "the sharpest place its step size allows.",
    # 7. Meaning
    "This is called the edge of stability. The learning rate doesn't just set the speed. It decides which regions the "
    "network can settle in: bigger steps keep it in flatter ones.",
    # 8. Code
    "In code: take the gradient with a graph kept, dot it with v, and differentiate again. That's a Hessian-vector "
    "product.",
    # 9. Outro
    "Next: landscapes and minima. What the loss looks like along straight lines between trained networks.",
]

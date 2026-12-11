"""Math for Machine Learning, Properly, episode 6 — Derivatives as Linear Maps. One entry per narration section.

Numbers come from code/m06_jacobians/jac.py (2-D example; a tanh layer; a 1000-input MLP; GPT-2 small; 11 Dec 2026).
"""
TITLE = "Derivatives as Linear Maps"
TAGLINE = "The Jacobian, and why backpropagation is cheap"
NEXT = "Gradient Descent, Properly"
SECTIONS = [
    # 1. Hook
    "When a function takes many numbers to many numbers, its derivative is a matrix: the Jacobian. It's the best "
    "linear map near a point, and backpropagation is nothing but multiplying these matrices in the right order.",
    # 2. By hand
    "Take f of x and y equals x squared y, and x plus three y. At one, two, each row of the Jacobian is the gradient "
    "of one output: four, one, and one, three. Step by zero point one and minus zero point zero five. The matrix "
    "predicts a change of zero point three five; the true change is zero point three six. Close, for a small step.",
    # 3. A layer
    "Now a network layer: tanh of W x plus b. Its Jacobian is W, with each row scaled by one minus the output "
    "squared. Wiggling each input by hand agrees to ten decimal places, and autograd agrees to rounding.",
    # 4. Chain rule
    "Chain two layers, and the Jacobian of the whole is the product of the two Jacobians: two by four times four by "
    "three gives two by three. A deep network's derivative is one Jacobian per layer, multiplied together.",
    # 5. Order
    "The order you multiply in decides the cost. A loss is a single number, so the last Jacobian is a single row. "
    "Start from that row and multiply backwards: every step is a row times a matrix. That's reverse mode, "
    "backpropagation. Start from the input instead, and you need one pass per input number.",
    # 6. Measure
    "On a network with a thousand inputs, one reverse pass takes half a millisecond. Forward mode needs a thousand "
    "passes: over a second, more than two thousand times slower, for the same gradient.",
    # 7. GPT-2
    "For GPT-2, the gradient has a hundred twenty-four million numbers. One forward pass takes zero point one eight "
    "seconds; adding the backward pass, zero point five nine. Every partial derivative for three times the cost of "
    "running the model. Forward mode would take about two hundred fifty days.",
    # 8. Code
    "In code: vjp runs the function and hands back a backward function. Call it with one, and you get the whole "
    "gradient. jvp pushes one input direction forward.",
    # 9. Outro
    "Next: gradient descent, properly. Why the step size and the curvature decide how fast training goes, or whether "
    "it blows up.",
]

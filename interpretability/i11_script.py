"""Interpretability, Hands-On, episode 11 — A Circuit for Addition. One entry per narration section.

Every number comes from code/i11_circuit_for_addition (circuit.py, mask.py, carry.py; 2026-12-03).
"""
TITLE = "A Circuit for Addition"
TAGLINE = "Which parts of the adder does addition actually use?"
NEXT = "Editing a Fact"
SECTIONS = [
    # 1. Hook
    "Our adder gets all one thousand held-out sums right. Which of its parts does that? A circuit is the answer: the "
    "smallest piece of the model that still does the job.",
    # 2. Mean ablation
    "To remove a part, we replace its output with its average over many sums. It stops knowing which sum it's looking "
    "at, but the rest of the model still gets the kind of signal it expects.",
    # 3. Heads
    "Remove one head at a time. Seven of the eight heads are essential: without one of them, accuracy falls to between "
    "seventeen and seventy-one percent. From the equals sign, each of them looks at a matching pair of digits, both "
    "units or both tens. They line up the columns.",
    # 4. Neurons
    "Now the five hundred and twelve neurons, one at a time. Not one of them matters: the worst costs less than one "
    "point. But remove a whole layer of neurons, and accuracy falls to eight percent, or to zero.",
    # 5. Greedy search
    "So we search for a circuit. First, greedily: switch off the least important neuron, then the next, as long as "
    "accuracy stays above ninety-five percent. That keeps three hundred and thirty-three neurons, and ninety-two "
    "percent on new sums.",
    # 6. Learned mask
    "Better: give every neuron a dial from on to off, and train the dials to switch off as many as possible while the "
    "model still adds. Two hundred and eighteen neurons, about four in ten, keep ninety-seven percent on new sums. "
    "Random sets of the same size: two percent.",
    # 7. The carry
    "And the carry? The best single neuron predicts it eighty-nine percent of the time, and removing it changes "
    "nothing. Ten random neurons together do better, ninety-four percent. The carry isn't in a neuron. It's spread "
    "across many.",
    # 8. Lesson
    "So the heads form a clean circuit, one job each. The neurons don't: the arithmetic is spread across hundreds of "
    "them. A circuit can be real, and still not small.",
    # 9. Code
    "In code: a gate between zero and one for every neuron, and a penalty for every gate left open.",
    # 10. Next
    "Next: we edit a single fact inside Kwen, with one small change to its weights.",
]

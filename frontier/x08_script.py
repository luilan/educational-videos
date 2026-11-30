"""The Frontier: Self-Improvement and Memory, episode 8 — Rewriting Its Own Harness. One entry per narration section.

Every number comes from code/x08_rewriting_its_own_harness (harness.py self / random, 2026-11-29/30) and the
Darwin Gödel Machine abstract (arXiv 2505.22954).
"""
TITLE = "Rewriting Its Own Harness"
TAGLINE = "Keep the weights. Change everything around them"
NEXT = "Can It Keep Going?"
SECTIONS = [
    # 1. Hook
    "Editing its own weights gave our model small, fragile gains. There's another lever: keep the weights, and "
    "change everything around them. The Darwin Gerdel Machine, in twenty twenty-five, let a coding agent rewrite its "
    "own code, and took it from twenty to fifty percent on a coding benchmark. We let our small model rewrite its "
    "harness.",
    # 2. The harness
    "Our harness has four settings: instructions before each question, a scratchpad for working or not, an output "
    "budget, and a number of votes. It starts bare: no instructions, just the number, twelve tokens. Twenty-three "
    "percent on practice, twenty-six on held-out problems.",
    # 3. The loop
    "The loop is the same as for weights. The model reads its harness, its score and its wrong answers, and writes a "
    "new harness. We keep it if the practice score goes up. Twenty rounds, three tries each.",
    # 4. Round one
    "Round one: new instructions, nothing else. Practice jumps to fifty percent, held-out to thirty-seven. Just "
    "words.",
    # 5. Round nine
    "Round nine: it turns on its scratchpad, with a hundred tokens, and tells itself: be precise with arithmetic, "
    "don't show intermediate steps. Ninety-four percent on practice, eighty-nine on held-out.",
    # 6. Final
    "By round sixteen: every practice problem right, and ninety-five and a half percent held-out. The price is "
    "compute: from six generated tokens per problem to about a hundred.",
    # 7. The odd parts
    "Not everything it wrote made sense. Its final harness says: if the answer is off by ten or twenty, round it. "
    "Nonsense for exact sums, kept anyway. Scratchpads with ten-token budgets scored zero. And one reply was in "
    "Chinese.",
    # 8. Random baseline
    "And the random baseline? It picks settings from a menu of plausible ones. In round one it drew: think step by "
    "step, with a scratchpad and four hundred tokens. Ninety-three and a half percent held-out, and ninety-six by "
    "round nineteen. As good as our model. Our model needed nine rounds to find the idea, but its version uses about "
    "half the tokens.",
    # 9. Lesson
    "So the model could already add. The harness just gave it room to work. Most of the gain is one well-known "
    "trick, and a random pick from a human menu finds it. But unlike weight edits, harness changes are cheap to try, "
    "easy to read, and easy to undo.",
    # 10. Code
    "In code, the harness is a small dictionary. The model writes a new one, we run it, and keep it if it scores "
    "higher.",
    # 11. Next
    "Next: can it keep going? Where self-improvement stops.",
]

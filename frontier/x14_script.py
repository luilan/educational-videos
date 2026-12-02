"""The Frontier, episode 14 — Memory in the Weights. One entry per narration section.

Every number comes from code/x14_memory_in_the_weights (weights.py, sweep.py; 2026-12-02).
"""
TITLE = "Memory in the Weights"
TAGLINE = "Keep training the model, and watch what it forgets"
NEXT = "A Model That Designs Its Own Memory"
SECTIONS = [
    # 1. Hook
    "Every memory so far sat outside the model. The other option: keep training the model itself, and write new facts "
    "into its weights. The danger has a name: catastrophic forgetting.",
    # 2. Setup
    "We teach Kwen the nine unit rules, asked with no context. Then only the three rules that change. Old knowledge: "
    "eighty-nine questions it already answered right, capitals and times tables. Every run trains until it answers "
    "every new fact right.",
    # 3. Learning rate cliff
    "First, full fine-tuning. It learns the same nine facts at every learning rate. But at three times ten to the minus "
    "five it keeps none of its old knowledge. At ten to the minus five, sixty-two percent. At three times ten to the "
    "minus six, eighty-five.",
    # 4. Three methods
    "Now three methods, each at its best rate, after both phases. Full fine-tuning keeps seventy-six percent of old "
    "knowledge. Low-rank adapters, ninety-one. Sparse updates, ninety-eight.",
    # 5. Sparse
    "Sparse updates pick the neurons that fire much more on the new facts than on ordinary text: one thousand out of a "
    "hundred and seventeen thousand. Only those change. That's the idea of sparse memory fine-tuning, from Meta, in "
    "October 2025: on a large stream of facts, old answers dropped eighty-nine percent with full fine-tuning, and eleven "
    "with sparse updates.",
    # 6. Trade-off
    "But changing less stores the fact more narrowly. Asked another way, full fine-tuning answers every fact. Adapters "
    "and sparse updates, fifty-six percent. And using a fact, three glorps in glorbs, failed for all of them.",
    # 7. Newest go first
    "Then phase two. Only the three changed rules were trained, and all three were learned. But of the six rules from "
    "phase one that did not change, full fine-tuning and adapters kept none. Sparse kept two. The newest memories went "
    "first.",
    # 8. Lesson
    "So memory in the weights is compact and needs no prompt. But every update risks what is already there. Small, "
    "targeted updates forget less, and remember more narrowly. Replaying old facts is the usual remedy; we did not test "
    "it.",
    # 9. Code
    "In code: score each neuron, keep the top thousand, and mask every other gradient.",
    # 10. Next
    "Next: a model that designs its own memory.",
]

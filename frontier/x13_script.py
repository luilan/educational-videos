"""The Frontier, episode 13 — A Memory That Learns While It Runs. One entry per narration section.

Every number comes from code/x13_a_memory_that_learns_while_it_runs (neural_memory.py, tune.py; 2026-12-02).
"""
TITLE = "A Memory That Learns While It Runs"
TAGLINE = "Write by surprise, not by appending"
NEXT = "Memory in the Weights"
SECTIONS = [
    # 1. Hook
    "So far our agent kept its memory as text: lines, notes, facts. Titans, from Google Research, keeps memory in a "
    "small network that keeps training while the model runs.",
    # 2. Titans idea
    "Every new fact is a training example. The memory makes a guess. The error is the surprise. One gradient step on "
    "the surprise writes the fact. Momentum carries surprise forward, and a forget gate makes room.",
    # 3. Toy
    "Our test: facts as vectors. A key names a rule, a value is its content, sixty-four numbers each. Four hundred "
    "facts arrive three thousand times. Halfway through, eighty of them change.",
    # 4. Adding vs correcting
    "A memory that only adds keeps old facts: forty-three percent. But when a fact changes, it gets one percent right. "
    "The old value never leaves. Writing only the surprise, the difference between the value and the memory's guess, "
    "fixes that: thirty percent. That's the delta rule, a linear Titans memory.",
    # 5. Capacity
    "Same size: about four thousand numbers. A context window holds thirty-two facts. The learned memory holds sixty-four "
    "perfectly. At two hundred fifty-six facts it still gets fifty-eight percent. The window, twelve.",
    # 6. Generalization
    "Now facts that follow a hidden rule. Ask about keys that were never written. The window answers eight and a half percent. The "
    "learned memories, ninety-two to ninety-seven. A memory that learns can answer what it never saw. In episode ten, "
    "every memory scored about six percent on transfer.",
    # 7. Depth
    "But the deep memory, Titans' small network, did no better than the linear one here. Neither learned a rule with no "
    "linear part. And a window as large as the network did best on our stream: fifty-six percent. Titans learns its "
    "keys and values inside a large model. Fixed random vectors are a much weaker test.",
    # 8. Lesson
    "So a memory that learns writes by surprise, can overwrite, packs many facts into fixed weights, and generalizes. "
    "But its size still limits what it can hold.",
    # 9. Code
    "In code, the delta rule: make a guess, measure the surprise, and add it.",
    # 10. Next
    "Next: memory in the weights. What happens when we keep fine-tuning the model itself.",
]

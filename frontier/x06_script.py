"""The Frontier: Self-Improvement and Memory, episode 6 — Repairing a Broken Copy. One entry per narration section.

Every number comes from code/x06_repairing_a_broken_copy (damage_test.py, self_rewrite.py, confirm.py, 2026-11-28)
and the abstract of arXiv 2611.21885.
"""
TITLE = "Repairing a Broken Copy"
TAGLINE = "Can a damaged model fix itself, without retraining or the original?"
NEXT = "Does It Understand Its Edits?"
SECTIONS = [
    # 1. Hook
    "The preprint on models that rewrite their own weights has a second striking result. A damaged copy of its model, which solves almost "
    "nothing, repairs itself to over eighty percent of its original accuracy, on image tasks it never saw. No retraining, and "
    "no access to the original.",
    # 2. The damage
    "We broke our small model: random noise, three times the size of the weights, in one layer's MLP. It now solves "
    "none of our problems. The noise is outside what the model can edit, but there is a way back: switch that MLP off "
    "through its normalization layer. So we added one edit, fill, which sets a whole vector to one value.",
    # 3. Self-repair
    "Then the copy tried to repair itself, with last episode's loop. It couldn't even write. Its diagnosis, every round: "
    "I am now ready to start the conversation. Not one of its hundred replies was an edit. Damage the model, and you "
    "damage the editor.",
    # 4. Intact editor
    "So we let an intact copy do the repair, reading the broken one's answers and probe. It wrote eighty-nine valid "
    "edits, diagnosed the wrong problem, and touched the broken layer six times, but never switched it off. Zero "
    "percent.",
    # 5. Random
    "Random edits got lucky. In round twenty, a random fill nearly switched the broken MLP off. On a thousand fresh "
    "problems: twenty percent, against thirty-five for the intact model.",
    # 6. Mild damage
    "Then a milder break: a third of the noise. The copy still solves twenty-one percent, and it can still write. It "
    "repaired itself in seven edits, the first one on the damaged layer. On fresh problems: thirty-five percent, all "
    "the way back.",
    # 7. Lesson
    "So a model can repair itself only while the damage leaves the repairer working. The preprint saw the same with "
    "size: its smaller models made no edit, or broke themselves. Only its largest repaired itself.",
    # 8. Code
    "In code, the damage is one line of noise, and the repair is the same diagnose, probe and edit loop as before.",
    # 9. Next
    "Next: does the model understand its edits? We take them apart one by one.",
]

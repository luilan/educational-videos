"""The Frontier: Self-Improvement and Memory, episode 9 — Can It Keep Going? One entry per narration section.

Every number comes from code/x09_can_it_keep_going (harness.py, base_test.py, 2026-12-01) and episodes 4–8.
"""
TITLE = "Can It Keep Going?"
TAGLINE = "Where self-improvement loops stop, and what they cost"
NEXT = "The Agent That Forgets"
SECTIONS = [
    # 1. Hook
    "The dream of recursive self-improvement is a loop that never stops getting better. So we ran our harness loop "
    "longer, on a harder task, and watched where it stops.",
    # 2. Task
    "The task: multiply a three-digit number by a two-digit one. With the bare harness, our small model gets ten "
    "percent of the practice problems and eighteen percent of the held-out ones.",
    # 3. Round one
    "Round one took five minutes. Practice jumped to sixty-five percent, held-out to sixty-six. Its new instructions? "
    "It had copied its own task description: rewrite your harness parameters. It scored, so it stayed.",
    # 4. The plateau
    "Then fourteen rounds of nothing: almost seven hours and over two hundred thousand tokens. It kept proposing "
    "scratchpads far too short for its working, and most scored close to zero.",
    # 5. Round sixteen
    "Round sixteen alone took four hours. A scratchpad of four hundred tokens, and five votes. Ninety percent on "
    "practice, eighty-eight on held-out. But each answer now costs over fourteen hundred tokens, about a hundred times "
    "round one.",
    # 6. Stopped
    "Rounds seventeen to twenty: nothing. Round twenty-one was still running after four hours, so we stopped it. "
    "Fifteen hours and half a million tokens in all.",
    # 7. Three walls
    "So the loop hit three walls. In episode eight, the test ran out: once every practice problem was right, there was "
    "nothing left to climb. Here, the search ran out for long stretches. And each gain cost more, because the score "
    "never counted the cost.",
    # 8. Sign-off
    "That's why a loop needs a held-out test and a human sign-off. The test catches gains that don't transfer. A "
    "person catches what the score can't see: a copied prompt, a nonsense rule, a hundred times the compute.",
    # 9. Arc recap
    "That ends the first arc. Edits to weights: small and fragile. With a diagnosis: real, but not understood. Edits to "
    "the harness: large, but mostly one known trick. Every claim needed a held-out test and a random baseline.",
    # 10. Code
    "In code, the loop needs a stop rule: a round limit, a budget, and a person who signs off before anything ships.",
    # 11. Next
    "Next, the second arc: memory. We start with an agent that forgets everything.",
]

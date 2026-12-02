"""The Frontier: Self-Improvement and Memory, episode 10 — The Agent That Forgets. One entry per narration section.

Every number comes from code/x10_the_agent_that_forgets (memory_bench.py, agent.py, run_x10.py, 2026-12-02).
"""
TITLE = "The Agent That Forgets"
TAGLINE = "Every session starts blank. The context window is all it has"
NEXT = "Memory by Retrieval"
SECTIONS = [
    # 1. Hook
    "A language model forgets everything between sessions. Whatever it learned yesterday is gone, unless it's put back "
    "into its context. This second arc is about memory. We'll build one agent, and upgrade its memory every episode.",
    # 2. Benchmark
    "First, a test where memory matters. A made-up world of ten units: glorps, glorbs, blems, and so on, with "
    "look-alike names. Each neighbouring pair has a conversion rate. The agent answers two hundred and forty questions, "
    "and after each one, it's told the answer and the rule. Only memory can carry a rule forward.",
    # 3. Axes
    "We score three things. Retention: a rule it has seen before. Adaptation: at question one twenty, three rates "
    "change, and old memories become wrong. And transfer: chaining two rules it knows.",
    # 4. No memory
    "Our agent is a small Kwen model. With no memory at all, it gets seven percent. That's guessing.",
    # 5. Context window
    "Now give it the context window as memory. The last five lessons: twenty-two and a half percent. The last twenty: "
    "twenty. Everything up to fifteen hundred tokens: twenty-seven and a half, at thirty times the cost of no memory. "
    "More context barely helps a model this small.",
    # 6. Stale
    "And it holds on to old rules. After the change, how many crints is three blens? The new answer is nine. With the "
    "long context, it still says twelve: the old rate.",
    # 7. Oracle
    "For an upper bound, we hand it exactly the rules each question needs: seventy-five percent. Retention ninety-one, "
    "adaptation a hundred. But transfer, six percent. Even with both rules in front of it, it does one step and stops. "
    "For this model, transfer tests reasoning, not memory.",
    # 8. Lesson
    "So the gap between twenty-seven and a half and seventy-five percent is what a memory has to close. And a bigger "
    "window isn't the answer: the model needs the right lines, not more lines.",
    # 9. Code
    "In code, a memory is two methods: recall, before each question, and store, after each answer.",
    # 10. Next
    "Next: memory by retrieval. Find the right lines instead of the latest ones.",
]

"""The Frontier: Self-Improvement and Memory, episode 11 — Memory by Retrieval. One entry per narration section.

Every number comes from code/x11_memory_by_retrieval (retrieval.py, 2026-12-02) and episode 10.
"""
TITLE = "Memory by Retrieval"
TAGLINE = "Don't keep the latest lines. Find the right ones"
NEXT = "Memory the Agent Manages"
SECTIONS = [
    # 1. Hook
    "Last time, a bigger context window barely helped our small agent. It needs the right lines, not more lines. The "
    "classic answer is retrieval: store every lesson, and before each question, look up the closest ones.",
    # 2. How
    "Each lesson is turned into an embedding, a vector of three hundred and eighty-four numbers from a small sentence "
    "model. A new question is embedded the same way, and we recall the three lessons whose vectors point in the most "
    "similar direction.",
    # 3. Retention
    "Retention jumps: ninety percent of questions about rules it has seen, almost the oracle's ninety-one. Overall, "
    "sixty-three percent, from twenty-seven and a half with the long context, using a tenth of the tokens.",
    # 4. Stale
    "But adaptation is thirty-nine percent. After the rates change, the most similar lessons are the old ones. In "
    "ninety-four percent of those questions, retrieval brought back an out-of-date rate.",
    # 5. Example
    "Here's one. How many crinths is seven crints? The new answer is twenty-eight. Retrieval finds the exact same "
    "question from before the change, with the old answer, forty-two. And the agent copies it.",
    # 6. More lines
    "Recalling more doesn't help. With eight lines instead of three, the right rule is there more often, but so are "
    "more old ones. Fifty-five percent overall.",
    # 7. Recency
    "So we add a bonus for recent lessons. Stale recalls drop from ninety-four percent to seventeen, and adaptation "
    "rises to fifty-eight. But retention falls to seventy-seven: now old rules that never changed get pushed out.",
    # 8. Lesson
    "So retrieval finds the right lines, but it doesn't know which ones are still true. Similar isn't the same as "
    "current. A memory needs a way to update, not just to look up.",
    # 9. Code
    "In code: embed the question, compare it with every stored lesson, and recall the top three.",
    # 10. Next
    "Next: a memory the agent manages itself. It decides what to write, and what to overwrite.",
]

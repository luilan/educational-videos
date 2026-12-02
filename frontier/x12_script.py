"""The Frontier, episode 12 — Memory the Agent Manages. One entry per narration section.

Every number comes from code/x12_memory_the_agent_manages (notes.py: results.json, results_lookup.json,
results_exact.json; 2026-12-02) and episodes 10-11.
"""
TITLE = "Memory the Agent Manages"
TAGLINE = "Give the agent tools to keep its own notes"
NEXT = "A Memory That Learns While It Runs"
SECTIONS = [
    # 1. Hook
    "Retrieval kept recalling rules that had changed. Mem G P T, from Berkeley, in 2023, gives the agent tools to "
    "manage its own memory: write a note, replace a note, delete one. Memory as a tool, not a cache.",
    # 2. Setup
    "Our agent gets a notebook of twelve notes, put before every question. After each lesson, a keeper makes one tool "
    "call: add, replace, or delete.",
    # 3. Small keeper
    "First, the small model keeps its own notebook. It added a hundred and eighty notes, mostly whole lessons copied "
    "word for word, and replaced only nineteen. The notebook became the last twelve lessons. Seventeen percent.",
    # 4. 4B keeper
    "A model eight times larger, Kwen three with four billion parameters, writes clean rules. But it replaced the "
    "wrong notes, again and again, and kept four copies of one rule. Twenty-two and a half percent: no better than a "
    "window of five lines.",
    # 5. Facts with a key
    "So take the bookkeeping away. The model only writes the rule it learned. The tool files it under its two units, so "
    "a new number replaces the old one. Now the right rule is in memory for eighty-five percent of questions. Yet the "
    "small model, shown every fact, scores twenty-two percent. After the change, three.",
    # 6. Lookup
    "Showing only the facts that share a unit didn't help: nineteen percent. But recalling only the fact filed under "
    "the question's own pair of units: sixty-five percent overall, and ninety-two after the change, where retrieval "
    "got thirty-nine.",
    # 7. Task 151
    "Task one fifty-one: how many crinths is seven crints? Retrieval recalled the old answer, forty-two. The keyed "
    "memory recalls one line: one crint is four crinths. And the agent answers twenty-eight.",
    # 8. Lesson
    "So managing memory means writing and reading. A key makes both exact: overwrite by key, and recall by key. Here, "
    "code chose the key, not the model. A small model couldn't keep free notes in order.",
    # 9. Code
    "In code: file each fact under its pair of units, and look up the question's pair.",
    # 10. Next
    "Next: a memory that learns while it runs. Memory as a network, trained at test time.",
]

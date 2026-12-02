"""The Frontier, episode 16 — Does Memory Make It Better? (series finale). One entry per narration section.

Every number comes from code/x16_does_memory_make_it_better (scoreboard.py; 2026-12-02), which reads episodes 10-15,
and from episodes 4, 8, 13 and 14.
"""
TITLE = "Does Memory Make It Better?"
TAGLINE = "Fourteen memories, one benchmark"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "Six episodes, fourteen memories, one benchmark. Does memory make our small agent better? And which kind?",
    # 2. Scoreboard
    "The scoreboard. With no memory, seven percent. A long context, twenty-eight. Notes the agent keeps itself, about "
    "twenty. Retrieval, sixty-three. A keyed lookup, sixty-five. Our oracle, seventy-five. And the memory Claude "
    "designed, ninety-five: the ceiling.",
    # 3. Axes
    "Each kind fixed one thing. Retrieval keeps rules, but recalls stale ones after a change. A key makes changes "
    "clean. Only the designed memory chains two rules, and answers two-step questions.",
    # 4. Recall vs action
    "Now the surprise. The long context put the right rule in front of the agent ninety-five percent of the time, and "
    "scored twenty-eight. The designed memory also recalled it ninety-five percent of the time, and scored ninety-five. "
    "Judge memory by what the agent does next, not by what it recalls.",
    # 5. Cost
    "And more context is not more memory: thirteen hundred tokens for twenty-eight percent, against ninety-six tokens "
    "for ninety-five.",
    # 6. Outside the benchmark
    "Outside this benchmark: a memory that learns can overwrite and generalize. Memory in the weights forgets: full "
    "fine-tuning kept seventy-six percent of old knowledge, sparse updates ninety-eight.",
    # 7. Self-improvement meets memory
    "And where self-improvement meets memory. In part one, a model editing its own weights barely moved: twenty-five "
    "and a half to twenty-six. Rewriting what surrounds the model worked: its harness reached ninety-five and a half. Here too, "
    "the big gains came from the system around the small model, from seven percent to ninety-five.",
    # 8. Lesson
    "So yes, memory makes it better, but only memory with structure, measured by what the agent does. And the line "
    "between memory and agent blurs: the best memory did part of the thinking.",
    # 9. Code
    "In code: count both. Did the memory show the right rule? And did the agent get it right?",
    # 10. Thanks
    "That completes The Frontier: models that improve themselves, and agents that remember. Thanks for watching.",
]

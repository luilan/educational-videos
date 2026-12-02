"""The Frontier, episode 15 — A Model That Designs Its Own Memory. One entry per narration section.

Every number comes from code/x15_a_model_that_designs_its_own_memory (alma.py, ceiling.py; 2026-12-02) and episodes
10-12.
"""
TITLE = "A Model That Designs Its Own Memory"
TAGLINE = "Let a meta agent write the memory as code"
NEXT = "Does Memory Make It Better?"
SECTIONS = [
    # 1. Hook
    "So far, we designed every memory by hand. Alma, from Jeff Clune's lab, in February 2026, lets a meta agent do it: "
    "read earlier designs and their scores, write a new one as code, test it, and keep the best.",
    # 2. Setup
    "Our meta agent is Claude, with no tools. It only writes Python. Each design is checked, run with our small agent "
    "on a practice stream of two hundred and forty questions, and added to the archive. We start it with three seeds: "
    "no memory, the last five lessons, and word-overlap retrieval: eighteen, twenty-one and sixty-five percent.",
    # 3. Round 1
    "Round one: parse every lesson into a rule table, the newest value wins. On recall, find the rule, or chain two "
    "rules with a graph search, and state the combined rate. Ninety-five percent. Two-step questions went from "
    "thirteen percent to ninety-six.",
    # 4. Test
    "Round two made the parsing sturdier and wrote out the multiplication to do. On the test stream it scores "
    "ninety-five percent. Our hand-made oracle got seventy-five. The keyed memory of episode twelve, sixty-five.",
    # 5. Ceiling
    "And ninety-five is the ceiling. It misses only what no memory can know: nine rules asked for the first time, and "
    "the first question after each of the three changes. Two hundred and twenty-eight out of two hundred and forty.",
    # 6. Polishing
    "Then it kept going. Rounds three to six added guesses for unseen rules and repairs for problems that never "
    "happen. The score stayed flat.",
    # 7. Who thinks
    "Notice what happened: the memory now does most of the thinking. It chains the rules and writes out the sum. The "
    "small agent only multiplies. It never writes the answer itself. Six design calls cost under a dollar.",
    # 8. Lesson
    "So a model can design a memory far better than our hand-made ones, and fast. But the gain came from structure: "
    "rules, a key, a chain. And part of the agent's job moved into the memory.",
    # 9. Code
    "In code: the archive loop. Ask for a design, check it, score it, and add it.",
    # 10. Next
    "Next, the finale: does memory make it better? Every memory, on one scoreboard.",
]

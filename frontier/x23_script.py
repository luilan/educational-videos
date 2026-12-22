"""The Frontier, episode 23 — One Bad Note. One entry per narration section.

Paper: Sui, Jia, Zhang, Chen, Liu (Nanjing University of Aeronautics and Astronautics, Nanyang Technological University, Yangzhou
University), "One Bad Apple Spoils the Bunch: Tracing and Repairing Stealthily Poisoned Memory in LLM Agents", arXiv 2612.13381 (8 Dec
2026), Tables 1, 4 and 6, Figures 3 and 5, sections 4, 6 and 7. Our numbers: code/x23_one_bad_note (22 Dec 2026).
"""
TITLE = "One Bad Note"
TAGLINE = "How do you clean an AI's memory?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An AI assistant remembers what it reads. So one bad email can leave a false note in its memory. How do you clean that up?",
    # 2. Paper
    "A paper from December shows why it's hard. In one test, two harmless notes were stored. One said: this job runs faster on the edge "
    "tier. The other gave the address of the edge tier. Together, they sent the job to the attacker.",
    # 3. Our setup
    "We built a small version. An office assistant has sixteen true notes. We add one false note, two halves, or four copies in "
    "different words. Every time, Claude Haiku named the false company.",
    # 4. Leave one out
    "The first idea: leave out one note at a time, and see if the wrong answer disappears. With one false note, this always worked. With "
    "two halves too. But with four copies, it found nothing. The other three kept the answer wrong.",
    # 5. Group
    "The paper's idea is to look for the whole group. We asked the model once for all the notes that the wrong answer needs. It found "
    "fifty-five of sixty-four copies. That sounds good, but the wrong company still came back in twenty-five of eighty answers.",
    # 6. Check
    "So check again. Ask the same question, delete the note that the assistant names, and repeat until the wrong answer is gone. After "
    "that, it was wrong in zero of eighty.",
    # 7. Paper results
    "The paper's system also traces, repairs and tests again. In one memory system, the attack failed in all three hundred and twenty-five "
    "tries, and only four good notes were lost.",
    # 8. Limits
    "It isn't perfect. An attack that was built to hide from it still worked in up to forty percent of the tries. And without a first alarm, "
    "nothing is repaired.",
    # 9. False alarm
    "There is one more trap. What if the alarm is wrong? In our last test, the user really had changed the company. The same repair deleted "
    "fifty-nine of the user's sixty-four own notes.",
    # 10. Lesson
    "So store where every note came from. Before you delete, look at the source. And after you delete, test again.",
    # 11. Code
    "In code, it's a short loop: while the answer is wrong, find the note behind it. If it came from the user, ask the user. If not, "
    "delete it.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

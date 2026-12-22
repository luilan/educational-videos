"""The Frontier, episode 22 — The Wrong Notebook. One entry per narration section.

Paper: Yuan, Su, Xu, Tang, Lee, Vawda, Yilmaz, Shi, Lu (Scalable Worlds, UPenn, CUHK-Shenzhen, UCL), "FalseLead: Auditing Research
Records for Reliable AI Self-Improvement", arXiv 2612.23467 (14 Dec 2026), Table 3, Figures 2 and 5, sections 2, 4 and 6.
Our numbers: code/x22_wrong_notebook (22 Dec 2026).
"""
TITLE = "The Wrong Notebook"
TAGLINE = "Can an AI find its own false leads?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An AI that improves itself reads its own lab notebook, to decide what to try next. But what if the notebook is wrong?",
    # 2. Paper
    "A paper from December tested this on real records. A team trained a language model with the help of AI agents, and wrote down every "
    "experiment. The benchmark collects more than eight hundred mistakes in that notebook.",
    # 3. Example
    "One example. Two groups of weights grew at different speeds. A later entry called the difference noise, and set the "
    "idea aside. But the first entry had already shown the same group ahead in all eight setups.",
    # 4. Results
    "Six systems searched for such mistakes. The best one found thirty-nine percent in one run. Of the errors that the team later "
    "corrected itself, it found thirty-seven percent.",
    # 5. Our setup
    "What happens to the mistakes that nobody finds? We wrote twelve notebooks, and planted twelve false leads in each. Every one is a "
    "change that was adopted without good evidence.",
    # 6. Audit
    "Claude Haiku checked each notebook five times. It found almost every slip: a wrong baseline, or a run that trained twice as long. "
    "But when the gain was smaller than the noise, it found only fifty-nine percent.",
    # 7. Handover
    "Then a second agent got the notebook and the auditor's list, and chose what to build. It avoided everything on the list. But of the "
    "forty-two false leads that the auditor had missed, it built in thirty-six.",
    # 8. Quote
    "One answer even said why. The gain is within the noise, but the auditor did not flag it.",
    # 9. Doubt
    "Without any list, we added one sentence: some conclusions may be wrong. Now it built in none. It did lose six of "
    "about six hundred good changes.",
    # 10. Lesson
    "So a clean audit is not proof. Use the list, but check again whatever your next step depends on. Our notebooks are short and "
    "artificial. Real ones are much harder.",
    # 11. Code
    "In code: say what the auditor may have missed. That cut the thirty-six to thirteen. Better, but not zero.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

"""Classic Machine Learning, episode 10 — Learn from the Mistakes. One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b10_boosting/results.json (31 Dec 2026).
"""
TITLE = "Learn from the Mistakes"
TAGLINE = "Gradient boosting, tree after tree"
NEXT = "Groups Without Names"
SECTIONS = [
    # 1. Hook
    "In a forest, all trees answer the same question, and nobody listens to the others. Let's try a team. The first one makes a guess, and each new one "
    "only repairs what is still wrong.",
    # 2. First step
    "We start with the average of all known hours: one hundred and eighty-one bikes. For a busy hour with eight hundred and eighty-six, that's wrong by seven hundred and five. So the first tree learns "
    "to guess this mistake.",
    # 3. Small step
    "But we don't trust it completely. We add only three percent of its answer. Then we measure the mistakes again, and grow the next tree on what is left. This is called gradient "
    "boosting.",
    # 4. One hour
    "Watch our busy hour. After ten trees, the guess is three hundred and twenty-six. After one hundred: seven hundred and seventy-nine. After three hundred and thirty-two trees, it's eight hundred and "
    "thirty-eight.",
    # 5. Big steps
    "Why such small steps? Let's take the whole answer each time. On known hours, the error falls to zero. But on the test weeks, it's best after two trees. Then it "
    "goes up, to seventy-one.",
    # 6. Small steps
    "With small steps, it goes much lower. But here, too, more trees make it slowly worse. That's different from a forest. So the number of trees must "
    "be chosen, on the trial weeks.",
    # 7. Trial
    "And on the trial weeks, boosting looked great. It was wrong by thirty-nine bikes. The forest had forty-three. A new winner?",
    # 8. Test
    "On the test weeks, boosting is wrong by forty-five. The forest: forty-one. So the forest stays in the first place. We tried twenty settings for boosting, and "
    "took the best one. The best of many tries often looks better than it is.",
    # 9. Honest
    "This is one table, and one autumn. On other data, boosting can win. That's why we test, and don't just believe.",
    # 10. Code
    "In code: start with the average. Compute the mistakes. Grow a small tree on them, and add a small part of its answer.",
    # 11. Outro
    "Until now, we always knew the right answers. Next: a table without any answers. Can we still find groups?",
]

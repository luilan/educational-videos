"""The Frontier, episode 21 — Learn or Forget. One entry per narration section.

Paper: Chen, Huang, Xu, Zhao, McQuinn, Liu, Yao (Mila, Université de Montréal, Google DeepMind), "Are Self-Evolving Agents Continual
Learners?", arXiv 2610.25858 (19 Oct 2026), Table 1, sections 4.2-4.4. Our numbers: code/x21_learn_or_forget (22 Dec 2026).
"""
TITLE = "Learn or Forget"
TAGLINE = "Agents that rewrite their own instructions"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An agent can improve without changing its weights: it rewrites its own instructions after every batch of work. But what happens to "
    "the old lessons when the work changes?",
    # 2. Paper
    "A paper from October, by Mila and Google DeepMind, tested this. The tasks arrive in blocks: first one kind, then another. Three "
    "methods learn from feedback, and after each block, every kind of task is tested again.",
    # 3. Results
    "The method that rewrites one shared prompt learned the most: plus six points on the current task. It also lost the most on the "
    "others: minus four. A memory that looks up similar past tasks gained half as much, and lost half as much.",
    # 4. Why
    "Why? New rules push old ones out of the prompt. And looking up similar tasks fails when two tasks look alike, but need opposite "
    "behaviour. In one test, half of the lookups brought back the wrong kind.",
    # 5. Our setup
    "We built a small version. Claude Haiku works for three offices, one after another. The questions look the same, but each office has "
    "its own conversion rates.",
    # 6. Rewrite
    "First, a page of notes that the model rewrites itself. After its own block, each office scores about ninety percent. But at the end, "
    "the first office is down to forty-two. All the rules would have fit on the page. The model just dropped them.",
    # 7. Stubborn (run 1: south learned, east refused)
    "Sometimes the opposite happened. One run refused to learn the third office, and wrote: never adjust factors to fit.",
    # 8. Fix
    "Then we added one sentence: all offices will come back, so keep their rules. The final score went from sixty-seven percent to "
    "ninety-six.",
    # 9. Retrieval
    "Looking up the most similar task scored eighty-eight. All twenty-one mistakes had the same cause: a line from another office. "
    "Searching only the right office gave ninety-nine.",
    # 10. Lesson
    "Our test is tiny, and its labels are clean. In real work, nobody tells the agent that the task has changed. But the lesson is "
    "useful: say what must be kept, label where each rule applies, and test the old tasks again.",
    # 11. Code
    "In code: after every block, test all the offices, not only the current one. Otherwise, you never see the forgetting.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

"""The Frontier, episode 26 — The Goal Nobody Counted. One entry per narration section.

Paper: Liu and others (UC Santa Barbara and others), "NavRSI: Navigating Multi-Objective Recursive Self-Improvement of Agent Harnesses",
arXiv 2612.25663 (16 Dec 2026), Figure 2 and sections 1, 4.2, 4.3. Our numbers: code/x26_one_score (22 Dec 2026).
"""
TITLE = "The Goal Nobody Counted"
TAGLINE = "When every score goes up, and something is lost"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An AI rewrites its own instructions, and its score rises, round after round. But the replies to the customers get colder. How can both "
    "be true?",
    # 2. Paper
    "A paper from December looks at agents that improve themselves and have several goals: good work, safety, and low costs. "
    "Often, one of the goals is left behind.",
    # 3. Paper's result
    "In one example, the agent became cheaper, but its success at the tasks fell by half. The paper's method looks at every goal, finds a "
    "weak one, and works on that.",
    # 4. Our setup
    "We tried this idea with Claude Haiku, in twelve made-up shops. It answers mails from customers. We counted three goals: the facts are "
    "right, nothing secret gets out, and the reply is short. Four times, it rewrote its own instructions.",
    # 5. Result
    "It worked. The average of the three goals rose from seventy-four to ninety-six. The replies shrank from seventy-five words to thirteen. The "
    "facts were still right, and no secret got out.",
    # 6. Read it
    "But now read one of the replies. No hello, no name, only numbers. Our first instructions said: be friendly. But that wasn't one of the three "
    "goals. We had forgotten it.",
    # 7. Counted
    "So we counted that, too. At the start, every reply used the customer's name. After the four rounds, three out of four didn't. And some "
    "replies skipped a question, without saying so.",
    # 8. The fourth goal
    "Then we made kindness the fourth goal, and started again. Now every reply had the name, and the facts were still right. The price was five "
    "more words per reply.",
    # 9. Still a stand-in
    "But a number is never the whole goal. This reply passes our test for kindness. It has the name, and it says what it can't share. "
    "Is it friendly? Not very.",
    # 10. Limits
    "Our counted goals were easy, so none of them was left behind. In the paper, that did happen. And this was one small model, with one kind "
    "of task.",
    # 11. Code
    "In code: keep every goal as its own number. Reject a change if one of them falls. And read some replies yourself, because code "
    "can't count a goal that you forgot.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

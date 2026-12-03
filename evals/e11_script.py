"""Evaluating LLMs, Hands-On, episode 11 — Judge Biases. One entry per narration section.

Every number comes from code/e11_judge_biases (biases.py; 2026-12-03).
"""
TITLE = "Judge Biases"
TAGLINE = "Order, length, and confident padding"
NEXT = "Pass at k"
SECTIONS = [
    # 1. Hook
    "Show a judge two answers and ask which is better. Does it judge the content, or the order, or the length?",
    # 2. Setup
    "We build pairs where we know the right verdict. Eighty right answers. A wrong copy of each, with the final number "
    "changed. And padded versions, with a confident paragraph that adds nothing: let me double-check this carefully. "
    "Every pair is shown in both orders.",
    # 3. Qwen
    "Kwen as the judge picks the first answer. Every single time, whatever it is. Half its verdicts are right: a coin "
    "would do as well.",
    # 4. Haiku right vs wrong
    "Claude Haiku picks the right answer over the wrong one every time, in both orders.",
    # 5. Padding
    "Pad the wrong answer with confident checking, and it still picks the right one, ninety-nine percent of the time. "
    "Padding doesn't rescue a wrong answer.",
    # 6. Same content
    "Now the same right answer, with and without padding. Haiku prefers the plain one, eighty-seven percent of the "
    "time. But here, order creeps in: listed first, the plain answer wins ninety-seven and a half percent; listed "
    "second, "
    "seventy-six. A quarter of the verdicts flip when we swap the order.",
    # 7. Lesson
    "Biases show up where the choice is close. So test a judge with the order swapped, count the verdicts that flip, "
    "and judge every pair both ways.",
    # 8. Code
    "In code: ask twice, in both orders, and keep only verdicts that agree.",
    # 9. Next
    "Next: let the model try more than once. Pass at k.",
]

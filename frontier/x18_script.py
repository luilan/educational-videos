"""The Frontier, episode 18 — Ask Twice. One entry per narration section.

Paper numbers: Özcan, "Echo Distillation: Language Model Self-Improvement with Repeated Teacher Prompts", arXiv 2612.10980
(7 Dec 2026). Our numbers: code/x18_ask_twice (echo.py on Qwen2.5-0.5B-Instruct, 15 Dec; bigger.py on Qwen3-4B, 17 Dec).
"""
TITLE = "Ask Twice"
TAGLINE = "Why repeating the question helps, and when it doesn't"
NEXT = "Strategies That Rise and Fall"
SECTIONS = [
    # 1. Hook
    "Here's a strange trick. Write the question twice, and some language models answer better. A paper from the "
    "seventh of December turns this into a way for a model to improve itself: echo distillation.",
    # 2. Paper
    "The teacher sees the message twice. A student, starting from the same model, sees it once and is trained on the "
    "teacher's answers. No correct answers are used anywhere. On a list task, the paper's four billion parameter "
    "model goes from twenty-two percent to thirty-four, about eleven points better than a student trained without the "
    "repetition.",
    # 3. Our task
    "We built the same kind of task: a list of twenty names, then: at which position is Elena? First on a small "
    "model, half a billion parameters. With the question once: thirteen percent. With it written twice: ten. Worse.",
    # 4. Distil anyway
    "We distilled anyway. The student trained on the doubled-prompt answers scored three percent. The control "
    "student: thirteen. Training on worse answers makes a worse student. The method needs a teacher that actually "
    "benefits.",
    # 5. 4B
    "So we tried a four billion parameter model. Question once: thirty-four percent. Written twice: eighty-eight. A "
    "huge jump.",
    # 6. Why
    "Why? A language model reads left to right, and each word can only look back. With one copy, it reads the whole "
    "list before it knows which name matters. In the second copy, it already knows the question. Test that: write it "
    "once, with the question before the list. Seventy-five percent. Most of the gain.",
    # 7. Lesson
    "So the trick depends on the model, and on how the prompt is laid out. Sometimes the cheapest fix is to ask the "
    "question first. And before you distil a teacher's gain into a student, check that the gain is real.",
    # 8. Code
    "In code: the teacher's prompt is the message, a blank line, and the message again. The student is trained on the "
    "teacher's answers, but given the message once.",
    # 9. Outro
    "Next: strategies that rise and fall. What a model learns to do while it trains itself, and what it drops.",
]

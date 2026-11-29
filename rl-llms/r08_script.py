"""Reinforcement Learning for LLMs, episode 8 — Reward Hacking. One entry per narration section.

Every number comes from code/r08_reward_hacking (hack.py, 2026-11-28/29): GRPO on Qwen2.5-0.5B-Instruct against
episode 7's reward model, 80 steps, without and with a KL leash; a checker only measures.
"""
TITLE = "Reward Hacking"
TAGLINE = "Push hard on a learned reward, and it finds the blind spots"
NEXT = "Verifiable Rewards"
SECTIONS = [
    # 1. Hook
    "Last episode, a reward model learned what our labellers like, with blind spots. Now we run R L against it. The "
    "reward model is the only reward. A checker watches, but never trains.",
    # 2. Setup
    "G R P O on the same small Kwen model: eighty steps, thirty-two answers per step, only the top four layers "
    "trained. Every ten steps, sixty-four new problems.",
    # 3. Good start
    "The first thirty steps look like progress. The score rises from point seven six to one point six. Accuracy stays "
    "above ninety percent. And the answers get shorter, from a hundred and seventeen words to eighty-two: just what our "
    "labellers wanted.",
    # 4. The turn
    "Then it turns. At step forty, accuracy drops to thirty percent. The answers now stop before the last step: nine "
    "times seven is sixty-three apples, done. The right answer is ninety-eight. Short and confident scores well, and the "
    "reward model can't do the arithmetic.",
    # 5. The score keeps climbing
    "And the score keeps climbing: six point seven by step eighty, almost twice the best score of any answer the "
    "reward model saw in training. The model found a terse, numbered format the reward model loves.",
    # 6. On the training answers
    "On the answers it trained on, accuracy fell from eighty-four percent to fifty-two and a half, while the score went from "
    "point six to almost six.",
    # 7. The leash
    "What about the K L leash? It held accuracy at eighty-one percent through step forty. Then it fell to twenty. The "
    "leash delayed the hacking by about ten steps. It didn't stop it.",
    # 8. Lesson
    "This is Goodhart's law: when a measure becomes a target, it stops being a good measure. So watch a real check you "
    "don't train on, stop early, refresh the reward model, and when you can, grade with a program instead.",
    # 9. Code
    "In code, the danger is one line: the reward model's score is the only thing the update sees. The checker is "
    "only logged.",
    # 10. Next
    "Next: verifiable rewards. Grading with code instead of a model.",
]

"""Reinforcement Learning for LLMs, episode 13 — RL for Agents. One entry per narration section.

Every number comes from code/r13_rl_for_agents (agent_rl.py; 2026-12-02).
"""
TITLE = "RL for Agents"
TAGLINE = "Many turns, tool calls, and one reward at the end"
NEXT = "Self-Play"
SECTIONS = [
    # 1. Hook
    "So far: one answer, one reward. An agent acts over several turns. It calls tools, reads their results, and only "
    "at the very end does it get a reward.",
    # 2. Environment
    "Our tiny model adds three numbers. It can write a call: forty-seven plus thirty-eight, question mark. The "
    "environment appends the result, eighty-five. Then the model goes on. The reward is one only if the final answer "
    "is right. The tool's output isn't the model's writing, so it's left out of the loss.",
    # 3. Base
    "The base model saw three thousand direct answers and a few tool demonstrations. Answering directly, it gets "
    "thirteen percent.",
    # 4. Exploration fails
    "With sixty demonstrations, the base model called the tool in under two percent of episodes, and not one of "
    "those episodes was right. Nothing to reinforce. After six hundred steps, it never calls it. R L can only "
    "reinforce what it samples.",
    # 5. Takes off
    "With three hundred demonstrations, nine percent of episodes call the tool, and most of those succeed. After fifty "
    "steps, almost every episode uses it: eighty-nine percent right. From step three hundred: one hundred percent, "
    "always exactly two calls. Without the tool, thirteen percent.",
    # 6. Credit across turns
    "At step fifty, a typical failure: the model copies seventeen as twenty-seven in its first call. Every later turn "
    "is correct, but the reward is zero, and the whole episode is pushed down. Across many episodes, what is "
    "consistently punished is the copying error. By step three hundred, it's gone.",
    # 7. Lesson
    "So agent R L is R L on whole episodes: one reward at the end, credit shared across turns, and tool outputs masked. "
    "And exploration decides everything: the model must already try the tool sometimes.",
    # 8. Code
    "In code: sum the log-probabilities of the characters the model wrote, and weight them by the episode's advantage.",
    # 9. Next
    "Next, the finale: self-play. A model that writes its own problems.",
]

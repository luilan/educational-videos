"""Reinforcement Learning for LLMs, episode 11 — Learning to Think Longer. One entry per narration section.

Every number comes from code/r11_learning_to_think_longer (train.py plain / penalty, 2026-12-01/02) and episode 7.
"""
TITLE = "Learning to Think Longer"
TAGLINE = "Reward the right answer, and watch the answers grow"
NEXT = "Does RL Teach New Skills?"
SECTIONS = [
    # 1. Hook
    "Every question ends with: answer in one short sentence. Told to be brief, our small model is right sixteen percent "
    "of the time. Explaining step by step, it's right ninety-one percent. Can R L find that out by itself?",
    # 2. Setup
    "G R P O with a checker: reward one for the right answer, zero otherwise. Nothing about length. Sixty steps, top "
    "four layers, the same word problems as episode seven.",
    # 3. Plain
    "Accuracy climbs from sixteen percent to fifty-two in ten steps, and to eighty by step sixty. And the answers "
    "double, from twenty-two tokens to forty-five. Omar now has thirty-five apples became: twenty-five apples, plus "
    "four times seven is twenty-eight more, so fifty-three.",
    # 4. Budgets
    "Is the gain really in the extra words? Cap the output. At thirty-two tokens the trained model gets twenty-two "
    "percent. It needs sixty-four to reach eighty. It learned to spend tokens on thinking: test-time compute, learned, "
    "not prompted.",
    # 5. Penalty
    "Now subtract a small price per token: two thousandths. Twenty-five extra tokens cost five hundredths of a point, "
    "far less than a right answer. Yet for thirty steps the model stays short, and mostly wrong.",
    # 6. Compact
    "Then it finds compact working: twenty-five plus four times seven, equals fifty-three, in one line. Sixty-nine "
    "percent at twenty-seven tokens. With a cap of thirty-two, it beats the plain model: thirty-nine percent against "
    "twenty-two.",
    # 7. Lesson
    "So reward only correctness, and a model buys accuracy with tokens. Reasoning models like DeepSeek R1 showed the "
    "same: under R L, their answers grew. A length penalty slows the discovery, but teaches a shorter way to think.",
    # 8. Code
    "In code: the reward is one for a right answer, minus a small price for every token.",
    # 9. Next
    "Next: does R L teach new skills, or only pick better among the old ones?",
]

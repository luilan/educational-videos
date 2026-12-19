"""Train Your Own LLM, episode 13 — Preference Tuning. One entry per narration section.

Numbers come from code/t13_preference_tuning (pairs.jsonl, run_pairs.txt, run_dpo.txt, eval_dpo.json) and
code/t12_instruction_tuning/eval_sft2.json (19 Dec 2026).
"""
TITLE = "Preference Tuning"
TAGLINE = "Not the right answer: the better one"
NEXT = "Shipping It"
SECTIONS = [
    # 1. Hook
    "Instruction tuning showed the model good answers, and got it to thirty-one percent of the requested words. Now a "
    "different signal: not the right answer, but which of two answers is better.",
    # 2. Pairs
    "For a thousand new requests, the tuned model writes eight stories each. A simple judge counts the requested "
    "words. The best and the worst story become a pair: chosen, and rejected.",
    # 3. Pair stats
    "That gives nine hundred ninety-three pairs. Most are two words against none. No human labelled anything: the "
    "judge is a rule.",
    # 4. DPO
    "Then direct preference optimisation. Make the chosen story more likely and the rejected one less likely, measured "
    "against a frozen copy of the starting model.",
    # 5. Reference
    "That frozen copy is a leash. The loss only rewards moving away from it in the right direction, and beta sets how "
    "much each step of movement counts. The model changes its preferences without forgetting how to write.",
    # 6. Training
    "One pass over the pairs: a hundred twenty-five steps, five minutes. The margin between chosen and rejected grows "
    "slowly, and by the end the model prefers the chosen story in most pairs.",
    # 7. Result
    "On the three hundred test requests: forty-two percent of the words, up from thirty-one. All three words in "
    "twenty-five stories instead of twelve.",
    # 8. Example
    "And the stories stay stories. Coal, black, whistle: a black bird loves to whistle, and one day finds a big coal. "
    "Same length as before, no lists of words.",
    # 9. Caveat
    "One warning. The judge and the test measure the same thing. Push hard enough on a measure and the model learns "
    "to game it. Here we read the stories to check. And it is not uniform: a hundred thirteen requests got better, "
    "forty-four worse.",
    # 10. Code
    "In code: the difference of log probabilities, against the reference, times beta, through a log sigmoid.",
    # 11. Outro
    "Next, the finale: shipping it. Smaller, faster, and a chat script you can run yourself.",
]

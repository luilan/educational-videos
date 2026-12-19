"""Train Your Own LLM, episode 12 — Instruction Tuning. One entry per narration section.

Numbers come from code/t12_instruction_tuning (eval_base.json, eval_sft1.json, eval_sft2.json, run_sft1.txt,
run_sft2.txt; 19 Dec 2026).
"""
TITLE = "Instruction Tuning"
TAGLINE = "Teaching a storyteller to take requests"
NEXT = "Preference Tuning"
SECTIONS = [
    # 1. Hook
    "Our model tells stories, but it does not take requests. Ask it for a story with the words coal, black and "
    "whistle, and it wanders off about a magic passport. Today, instruction tuning.",
    # 2. Format
    "First, a format. Each example is the word Instruction, the request, then the word Story, and the answer. An "
    "end-of-text token marks where the answer stops.",
    # 3. Data
    "Next, examples. We made twenty thousand from the stories themselves: pick three uncommon words from a story, "
    "and write the request that this story fulfils. Every request can be met.",
    # 4. Masked loss
    "Then we train exactly as before, with one change. The loss counts only the answer tokens. The model should learn "
    "to answer requests, not to write them.",
    # 5. Base
    "Before tuning, on three hundred new requests, the base model uses fourteen percent of the requested words, "
    "mostly by chance, and all three in just one story.",
    # 6. Attempt one
    "First attempt: one pass over the data, at a small learning rate. Twenty-one percent, and still one story with "
    "all three. It learned the format, not the task.",
    # 7. Attempt two
    "Second attempt: three times the learning rate, and three passes. Thirty-one percent of the words, and all three "
    "in twelve stories out of three hundred.",
    # 8. Example
    "The same request, three models. The base model: nothing. The first attempt: whistle and coal. The second: once "
    "upon a time there was a black bird, who loved to whistle, and one day found a coal plant.",
    # 9. Why hard
    "Why so hard? Each requested word is a token or two in an answer of about a hundred seventy. Almost all of the loss is "
    "about telling a story, and only a sliver about obeying.",
    # 10. Code
    "In code: build a mask that is zero on the prompt and one on the answer, and average the loss only where it is "
    "one.",
    # 11. Outro
    "Next: preference tuning. Instead of showing the right answer, we show which of two answers is better.",
]

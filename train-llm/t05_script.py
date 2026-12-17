"""Train Your Own LLM, episode 5 — Sizing the Model. One entry per narration section.

Numbers come from code/t05_sizing (sizing.py, train_shapes.sh; 17 Dec 2026) and code/tinyllm/encode_meta.json.
"""
TITLE = "Sizing the Model"
TAGLINE = "Wide or deep, and where the memory goes"
NEXT = "The First Training Run"
SECTIONS = [
    # 1. Hook
    "Our budget is about fifteen million parameters. How should we spend them? A wide model with few layers, or a narrow "
    "one with many? And where do the parameters and the memory actually go?",
    # 2. Anatomy
    "Three shapes with about the same size: wide and shallow, five hundred twelve wide with four layers. Balanced, three "
    "eighty-four with eight. Narrow and deep, two fifty-six with sixteen. In all three, the MLPs hold almost sixty percent "
    "of the parameters, attention about thirty, and the vocabulary table the rest.",
    # 3. Memory
    "Training needs four numbers per parameter: the weight, its gradient, and Adam's two running averages. About two "
    "hundred forty megabytes. But the training process peaks at one point two to one point seven gigabytes. The rest is "
    "activations, saved for the backward pass, and deeper models save more.",
    # 4. Speed
    "Speed: the wide model reads four thousand tokens a second, the balanced one three thousand seven hundred, the deep "
    "one three thousand four hundred.",
    # 5. Race
    "Then a race: thirty minutes of training each, on our real data. Test loss: wide, two point two six. Balanced, two "
    "point four four. Deep, two point six eight.",
    # 6. Not only speed
    "It's not just speed. Even after the same four hundred steps, the wide model is ahead: three point one six, against "
    "three point three and three point five.",
    # 7. Caveat
    "But this was a short race, seven million tokens. Deep models often learn more slowly at first and can catch up "
    "later. We'll check at scale in episode eight.",
    # 8. Context
    "One more choice: the context. An average story is about two hundred tokens, so a context of two hundred fifty-six "
    "holds a whole story.",
    # 9. Code
    "In code: count the parameters of each part of the model, and multiply by sixteen bytes for training.",
    # 10. Outro
    "Next: the first real training run. And the checks to do before you trust it.",
]

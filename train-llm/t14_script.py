"""Train Your Own LLM, episode 14 — Shipping It (series finale). One entry per narration section.

Numbers come from code/t14_shipping (ship.py → ship.json on the DPO model of episode 13; chat.py samples in
chat_samples.txt; 19 Dec 2026).
"""
TITLE = "Shipping It"
TAGLINE = "Smaller, faster, and in your hands"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "Thirteen episodes ago we had a budget and a CPU. Now we have a model that writes stories on request. The last "
    "step: make it small and fast enough to hand to anyone.",
    # 2. Sizes
    "Twenty-two and a half million parameters at four bytes each: ninety megabytes. Store the weights of every linear "
    "layer as eight-bit integers with a scale, and the file drops to thirty-four. The embeddings stay in full precision.",
    # 3. Quality cost
    "The cost: loss per character rises by three percent, and the requested words drop from forty-two to thirty-eight "
    "percent. Small, but not free.",
    # 4. KV cache
    "Now speed. Without a cache, every new token runs the whole story so far through the model again. With a cache, "
    "each layer keeps the keys and values it has already computed, and a new token costs one position's work.",
    # 5. Speed numbers
    "On four threads, like a laptop: forty-one tokens a second plain, a hundred sixty-two with the cache, and five "
    "hundred fifty with the cache and eight-bit weights. Thirteen times faster.",
    # 6. Same output
    "And the cache changes nothing about the output. We checked, token for token, against the model without it.",
    # 7. Chat script
    "Then a tiny script: give it three words, and it writes. Dragon, cookie, brave: a brave dragon named Max helps a "
    "boy find a tree full of cookies. Familiar words are easy. Rarer ones still trip it up.",
    # 8. Recap
    "So, the whole journey: clean data, our own tokenizer, a scaling law that was too optimistic, a day of "
    "pretraining, two attempts at instruction tuning, and five minutes of preference tuning that did the most per minute.",
    # 9. Scale
    "It is tiny next to real chatbots: thousands of times fewer parameters, trained only on children's stories. But "
    "every stage is the same recipe.",
    # 10. Code
    "In code: one line to quantise the linear layers, and the cache is a pair of tensors per layer.",
    # 11. End
    "That's the end of Train Your Own LLM. All the code is on GitHub, from the first budget to the chat script. Thanks "
    "for building it with me.",
]

"""Math for Machine Learning, Properly, episode 15 — Entropy and Cross-Entropy. One entry per narration section.

Numbers come from code/m15_entropy/ent.py (coins and dice; character models, GPT-2 small and compressors on held-out
Tiny Shakespeare; 11 Dec 2026).
"""
TITLE = "Entropy and Cross-Entropy"
TAGLINE = "Bits, surprise, and why prediction is compression"
NEXT = "KL Divergence"
SECTIONS = [
    # 1. Hook
    "How surprised should a model be by the next character? Entropy measures that surprise in bits, and it shows that "
    "predicting text and compressing it are the same problem.",
    # 2. Bits
    "An outcome with probability p carries minus log two of p bits of surprise. Entropy is the average surprise. A fair "
    "coin: one bit. A coin that lands heads ninety percent of the time: zero point four seven bits. A die: two point "
    "five eight.",
    # 3. Cross-entropy
    "Cross-entropy is the average surprise when reality follows one distribution but you predict with another. It is "
    "never lower than the true entropy. The gap is the price of a wrong model.",
    # 4. Character models
    "Measure it on held-out Shakespeare, per character. Guessing uniformly among sixty-five characters costs six point "
    "zero two bits. Knowing letter frequencies: four point eight three. Knowing the previous character: three point "
    "five eight. The previous two: two point nine eight.",
    # 5. GPT-2
    "GPT-2 pays five point seven seven bits per token. A token here averages three point one characters, so that's one "
    "point eight six bits per character. Context is worth a lot.",
    # 6. Compression
    "Now compression. With arithmetic coding, a character the model gives probability p costs about minus log two p "
    "bits, so a better predictor writes a shorter file. On the same text, gzip needs three point one nine bits per "
    "character, xz two point nine four, bzip2 two point six four. GPT-2, used as a compressor, would need one point "
    "eight six.",
    # 7. Meaning
    "So a language model's loss is a compression rate. Every drop in loss is a shorter description of the text.",
    # 8. Code
    "In code: bits are minus log two of the probability given to what really came next, averaged. Or take the loss in "
    "nats and divide by the log of two.",
    # 9. Outro
    "Next: KL divergence. The gap between cross-entropy and entropy, and why it's not a distance.",
]

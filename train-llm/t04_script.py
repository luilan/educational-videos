"""Train Your Own LLM, episode 4 — Training a Tokenizer. One entry per narration section.

Numbers come from code/t04_tokenizer (tok.py, train_all.sh, evaluate.py, equal_time.py; 17 Dec 2026) and the byte
model of episode 3.
"""
TITLE = "Training a Tokenizer"
TAGLINE = "How big should the vocabulary be?"
NEXT = "Sizing the Model"
SECTIONS = [
    # 1. Hook
    "A model reads numbers, not letters. A tokenizer chops text into pieces and numbers them. Our first real design "
    "decision: how many different pieces?",
    # 2. BPE
    "We use byte-pair encoding. Start with the two hundred fifty-six possible bytes. Find the most common pair of "
    "neighbouring pieces, and merge it into a new piece. Repeat until the vocabulary is the size you want. We trained it "
    "on our three hundred thousand cleaned stories.",
    # 3. Sizes
    "With a thousand pieces, a piece averages three point two characters, and sunshine is split into sun, s, h, ine. "
    "With four thousand, four characters, and sunshine is one piece. Eight thousand, sixteen thousand: barely longer.",
    # 4. Cost
    "But every piece needs its own row of numbers in the model. Sixteen thousand pieces at our small width cost two "
    "million parameters: more than the rest of the model.",
    # 5. Fair comparison
    "To compare fairly, we score loss per character, not per token. Same model, same number of steps: bytes, one point "
    "two three bits per character. One thousand pieces: zero point eight seven. Four thousand: zero point seven eight. "
    "Sixteen thousand: zero point seven six. Bigger looks better.",
    # 6. Time
    "But the steps get slower. The model must score every piece in the vocabulary at every position: ninety-two "
    "milliseconds per step with bytes, a hundred ninety with four thousand, five hundred thirty-five with sixteen "
    "thousand.",
    # 7. Equal time
    "So give every tokenizer the same twelve and a half minutes of training. Four thousand pieces wins. Sixteen thousand "
    "comes last.",
    # 8. Decision
    "Our big model will use four thousand and ninety-six pieces. A wider model spends less of its time on the output, so "
    "bigger models can afford bigger vocabularies.",
    # 9. Code
    "In code: a byte-level BPE trainer with the vocabulary size, trained on the stories, then encode everything once and "
    "save it as numbers.",
    # 10. Outro
    "Next: sizing the model. Width, depth and context, and where the parameters and memory go.",
]

"""Train Your Own LLM, episode 3 — Cleaning and Deduplication. One entry per narration section.

Numbers come from code/t03_cleaning (scan.py, flags_check.py, build.py, train_all.sh, train_extra.sh, memo.py;
17 Dec 2026).
"""
TITLE = "Cleaning and Deduplication"
TAGLINE = "Does cleaning the data make a better model?"
NEXT = "Training a Tokenizer"
SECTIONS = [
    # 1. Hook
    "Training data is usually messy: duplicates, broken text, even test questions leaking in. The standard fix is "
    "cleaning. But does it actually make a better model? We measured.",
    # 2. Duplicates
    "We fingerprinted all two point seven million stories. Exact or near-exact copies: one. Then a smarter search for "
    "stories that are the same with small changes: twelve thousand suspicious pairs, one real copy. And no overlap with "
    "our test set. TinyStories was already deduplicated.",
    # 3. Quality
    "Quality checks flagged about nine thousand stories cut off mid-sentence, five thousand that repeat a sentence three "
    "or more times, and a few hundred with odd characters. Under one percent in total. And filters make mistakes: twelve "
    "hundred of the 'unfinished' stories just end with 'The End', without a full stop.",
    # 4. Experiment
    "Then the real test. The same small model, the same budget, trained on three versions of the same stories: as they "
    "are, cleaned, and a dirty version where thirty percent of the stories are copies of a thousand favourites.",
    # 5. First results
    "Test loss: as they are, zero point eight five three. Cleaned, zero point eight five nine. Dirty, zero point eight "
    "four seven. The dirty data wins?",
    # 6. Noise
    "Not so fast. Train on the very same data with a different random seed, and the loss moves by zero point zero one "
    "three: more than any of those differences. With the second seed, the cleaned data comes out best. No consistent "
    "effect at all.",
    # 7. Heavy
    "Make the duplication extreme, a hundred stories each copied nine hundred times, and the loss rises to zero point "
    "eight seven seven, worse than all four runs without duplication. That one is real: almost a third of the budget was "
    "spent rereading the same stories.",
    # 8. Memorisation
    "Did it learn those stories by heart? Given the first hundred characters, it matched only three or four more before "
    "going its own way. A model this small can't memorise. Our big model will be tested again in episode eleven.",
    # 9. Code
    "In code: a hash of the normalised text finds copies, MinHash finds near copies, and every comparison needs at least "
    "two random seeds.",
    # 10. Outro
    "Next: training a tokenizer. How to chop our stories into pieces the model can read.",
]

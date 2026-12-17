"""Train Your Own LLM, episode 2 — Getting the Data. One entry per narration section.

Numbers come from code/t02_getting_the_data/data.py (TinyStories V2, 17 Dec 2026). Dataset: Eldan & Li, "TinyStories:
How Small Can Language Models Be and Still Speak Coherent English?" (2023).
"""
TITLE = "Getting the Data"
TAGLINE = "What's inside two gigabytes of children's stories"
NEXT = "Cleaning and Deduplication"
SECTIONS = [
    # 1. Hook
    "A model can only learn what's in its data. So before we build anything, let's open our data and look inside.",
    # 2. Origin
    "TinyStories was made in twenty twenty-three by two Microsoft researchers. They had GPT-4 write millions of short "
    "stories using only words a small child would know, to find out how small a model can be and still write fluent "
    "English.",
    # 3. Size
    "The training file is two point two gigabytes: two point seven million stories, four hundred thirty-seven million "
    "words. A separate file of twenty-seven thousand stories is our test set. We never train on it.",
    # 4. Lengths
    "A typical story is a hundred forty-four words long. Ninety percent are between a hundred three and two hundred "
    "ninety-four words. The longest has nine hundred sixty-three.",
    # 5. Vocabulary
    "There are about forty-six thousand different words, but they're very unevenly used. The ten most common cover "
    "twenty-eight percent of the text, the top thousand cover ninety-two percent. Twelve thousand words appear only "
    "once.",
    # 6. Repetition
    "And the stories repeat themselves. Sixty percent begin with: once upon a time. Another nine percent with: one day "
    "a little. Our model will learn these openings first, and lean on them.",
    # 7. Clean?
    "It's almost all plain text: only two characters in ten thousand fall outside basic English, mostly curly quotes "
    "and dashes. But are some stories duplicated? That's next.",
    # 8. Code
    "In code: split the file on the end-of-text marker, then count stories, words and openings.",
    # 9. Outro
    "Next: cleaning and deduplication. And does cleaning actually make a better model?",
]

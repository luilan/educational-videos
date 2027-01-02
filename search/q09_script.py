"""Find It: Search and Recommendations, episode 9 — Same Meaning, Other Words. One entry per narration section.

Texts: 20 novels from Project Gutenberg, and the Cranfield test collection, 1,400 texts, 113 open questions. Our numbers: code/q09_meaning/results.json (2 Jan 2027).
"""
TITLE = "Same Meaning, Other Words"
TAGLINE = "Words with the same neighbours"
NEXT = "Almost the Nearest"
SECTIONS = [
    # 1. Hook
    "You search our novels for carriage. But this page says coach. It's nearly the same thing, and not one letter tells us so. How could a computer know?",
    # 2. Neighbours
    "Look at the words around them. Near carriage, you often find horses, road, waiting, and stopped. And near coach? The same ones. So here's the idea: words with the same neighbours often mean something similar.",
    # 3. Vectors
    "We count the neighbours of every word, and press these counts into a hundred numbers. That's a vector. Then we ask: whose numbers are the most similar? For carriage, it's coach. For ship: sail and boat. For bread: meat and cheese.",
    # 4. Twins
    "But how good is that? We need a test where we know the truth. So we invent twins. On half of the pages, we replace the word love with a new word that doesn't exist. Now both mean exactly the same. Do they find each other?",
    # 5. Twins, result
    "We did that with two hundred words. If a word is common, it works for forty-nine of fifty. But if it comes fewer than fifty times, only four of fifty find their twin. Rare words have too few neighbours.",
    # 6. Trap
    "And there's a trap. What's nearest to brother? Mother, and father. Nearest to supersonic is subsonic. And to laminar, it's turbulent, the opposite. The neighbours are the same, but the meaning isn't.",
    # 7. Texts
    "Now let's search with it. The vector of a text is the average of its words, and rare words count more. We do the same with the question, and take the nearest texts.",
    # 8. Result
    "Good texts in the first ten: three point zero with words, but only two point five with meaning. So it's worse? Yes, alone it is.",
    # 9. Different
    "But it finds other ones. Sixty-seven good texts are found only by meaning. A hundred and twenty-five only by words. Each one sees something that the other one misses.",
    # 10. Example
    "Here's one. The question is about re-entry motions. And this text is about a missile, descending through the atmosphere. They don't share a single word. For the word search, it's invisible. With meaning, it's on place eleven, of fourteen hundred.",
    # 11. Code
    "In code: add up the vectors of all words, each times its weight. Then compare the directions.",
    # 12. Outro
    "Next: almost the nearest. With a million texts, we can't compare them all. Is it okay to look at only a few?",
]

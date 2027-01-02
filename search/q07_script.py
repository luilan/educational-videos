"""Find It: Search and Recommendations, episode 7 — Side by Side. One entry per narration section.

Texts: 20 novels from Project Gutenberg, and the Cranfield test collection, 1,400 texts, 113 open questions. Our numbers: code/q07_phrases/results.json (2 Jan 2027).
"""
TITLE = "Side by Side"
TAGLINE = "Phrases, and what they cost"
NEXT = "Who Links to You?"
SECTIONS = [
    # 1. Hook
    "Search our twenty novels for red and house. You get eighty-six pages with both words. And how many of them have a red house? Not a single one.",
    # 2. Why
    "Our index knows which words are on a page, but not where. Look at this page of Moby Dick. It has the word whale, and it has the word white. But here, the water is white.",
    # 3. Places
    "So let's also write down the place of each word. On this page, white is word number two hundred and five, and whale is two hundred and six. They stand side by side. That's a phrase.",
    # 4. Result
    "Now search for white whale again. Both words: a hundred and forty-two pages. Side by side: eighty-four.",
    # 5. Price
    "But places cost memory. The list of pages needs one point eight megabytes. With all the places, it's five point three. Almost three times as much.",
    # 6. All pairs
    "Or should we simply store every pair of neighbours, like a word? No. We have forty-one thousand different words, but seven hundred and twenty-one thousand different pairs. And most of them come only once.",
    # 7. Missed
    "And a phrase is strict. This page tells of a whale that was white all over. A real white whale! But the words aren't side by side, so we miss it.",
    # 8. Questions
    "Do phrases also help with our questions about flight? We give extra points if two neighbours in the question are neighbours in the text, too. Good texts in the first ten: three point zero before, and three point zero after.",
    # 9. Too much
    "And if a pair counts twice as much as a word, it even gets worse: two point five. Why? Maybe because the pair says little that's new. If a text has the word layer, it nearly always has boundary layer.",
    # 10. Advice
    "So use a phrase if you know the exact words: a name, a title, or a quote. Many search engines do that if you put quotation marks around it. For a loose question, single words are often enough.",
    # 11. Code
    "In code: take the pages that have both words. Then keep a page if the second word is one place after the first.",
    # 12. Outro
    "Next: who links to you? So far, we only looked at the words on a page. But what do other pages say about it?",
]

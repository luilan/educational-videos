"""Find It: Search and Recommendations, episode 3 — Long Texts Cheat. One entry per narration section.

Texts and questions: the Cranfield test collection, 1,400 texts, 113 open questions. Our numbers: code/q03_length/results.json (1 Jan 2027). BM25: Robertson and others, 1990s.
"""
TITLE = "Long Texts Cheat"
TAGLINE = "How much should the length count?"
NEXT = "Is It Any Good?"
SECTIONS = [
    # 1. Hook
    "Take ten texts, and glue them together. Now you have a giant. It isn't about anything, but it has nearly every word. What will our search do with it?",
    # 2. Giants
    "We add a hundred giants to our fourteen hundred texts. And now look at the first ten results: nine or ten of them are giants. The good texts are nearly gone: from two point five down to zero point three.",
    # 3. Normal
    "That was our trick. But long texts have an advantage without it, too. An average text has a hundred and sixty-one words. The ones in our first ten have two hundred and sixty-six.",
    # 4. Divide
    "So let's divide the points by the length. All giants disappear. But now the very short texts win, with only eighty-five words. And without giants, this isn't better than before: two point three.",
    # 5. Why
    "What would be right? The good texts have a hundred and sixty words on average, just like all the others. So length is no sign, for or against. We need something between our two ways.",
    # 6. BM25
    "There's a famous formula for that, from the nineteen nineties: BM25. Many search engines still use it today. It compares each text with the average length.",
    # 7. Table
    "Say a word is there once. In a text of average length, that gives one point. In a short one, a bit more. In a text four times as long, zero point four. And in a giant, only zero point two.",
    # 8. Limit
    "And there's a limit. The same word, again and again, gives two and a half points at most. So repeating it a hundred times doesn't help.",
    # 9. Result
    "The result: three good texts in the first ten, instead of two point five. Forty-four questions got better, nine got worse. And of the hundred giants, on average less than one is still in the first ten.",
    # 10. Dial
    "How strongly should the length count? There's a dial for it. From zero to one half, it helps more and more. After that, it hardly matters. So you don't need the perfect number.",
    # 11. Code
    "In code, it's one line: how often, divided by how often plus a number that grows with the length.",
    # 12. Outro
    "Next: is it any good? We always count the good texts in the first ten. But is that the right way to measure a search?",
]

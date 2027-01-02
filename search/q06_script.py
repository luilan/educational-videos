"""Find It: Search and Recommendations, episode 6 — Did You Mean…? One entry per narration section.

Texts: 20 novels from Project Gutenberg. Typing mistakes: made up, so that we know the truth. Our numbers: code/q06_typos/results.json (2 Jan 2027).
"""
TITLE = "Did You Mean…?"
TAGLINE = "Typing mistakes, and who shouldn't be corrected"
NEXT = "Side by Side"
SECTIONS = [
    # 1. Hook
    "You search for Holmes, the detective. And the computer asks: did you mean holes? No, I didn't! Why does it do that?",
    # 2. Near
    "Let's build it. Somebody types this, and the word isn't in our dictionary. So we try every single mistake: a letter too many, one missing, one wrong, or two swapped. That gives two hundred and eighty-five strings.",
    # 3. Filter
    "Only three of them are words in our novels: whale, wheel, and wheal. Which one is it? We take the most common one. Whale it is.",
    # 4. Test
    "Is that a good idea? We made ten thousand typing mistakes ourselves, so we know the right answer. Choose one of the near words by chance, and sixty-two percent get repaired. Choose the most common one, and it's eighty-four.",
    # 5. Wrong
    "But common isn't always right. Lose the L in whale, and the computer says: what. Because what is used much more often.",
    # 6. Hidden
    "And some mistakes stay hidden. Type form, but mean from. Form is a real word, so nobody notices. That's about one mistake in thirty.",
    # 7. Names
    "Now the other side: words that are right, but new. We take one novel away, and build the dictionary from the other nineteen. Then Holmes becomes holes, Darcy becomes Darby, and Hong Kong becomes long long.",
    # 8. How many
    "We took fifteen words from each novel that no other novel has. They're mostly names. Of these three hundred words, a hundred and nine get changed. And every change is wrong.",
    # 9. Share
    "How bad is that in real life? Say one word in ten has a mistake. Then of ten words that the computer changes, about eight are right afterwards, and two are wrong. And of those two, often one was fine before.",
    # 10. Advice
    "So ask, and don't just replace. And build the dictionary from your own library. If Sherlock Holmes is on your shelf, then Holmes is a known word, and nobody touches it.",
    # 11. Code
    "In code: if we know the word, keep it. If not, take the most common word that is one mistake away.",
    # 12. Outro
    "Next: side by side. White whale is more than white, and whale. The two words belong together, and our search doesn't know that yet.",
]

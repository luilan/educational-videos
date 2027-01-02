"""Find It: Search and Recommendations, episode 5 — One Word, Many Forms. One entry per narration section.

Texts: 20 novels from Project Gutenberg (episode 1), and the Cranfield test collection, 1,400 texts, 113 open questions. Our numbers: code/q05_endings/results.json (2 Jan 2027).
"""
TITLE = "One Word, Many Forms"
TAGLINE = "Cutting off the endings, and what it costs"
NEXT = "Did You Mean…?"
SECTIONS = [
    # 1. Hook
    "You search for whales in our twenty novels. You get a hundred and eighty-two pages. But far more pages say whale, without the s. For our search, that's a different word.",
    # 2. Idea
    "So let's cut off the endings. Whale, whales, and whaling all become W, H, A, L. That isn't a real word, but it doesn't matter. It only has to be the same for all of them.",
    # 3. Rules
    "We wrote a few simple rules. Cut the s. Cut ing, and ed, and L, Y. Cut an e at the end. And do the same with the question, or nothing fits anymore.",
    # 4. Result
    "Search for whales again. Now it's five hundred and seventy-seven pages, three times as many.",
    # 5. False friends
    "But the scissors don't understand words. Evening loses its ing, and becomes even. So if you search for evening, you get two thousand pages with even. And news turns into new.",
    # 6. Missed
    "And some forms they miss. Knife and knives stay apart. So do mouse and mice, or run and ran.",
    # 7. Test
    "So does it help? We ask our hundred and thirteen questions about flight again. Good texts in the first ten: three point zero before, three point one after. Twenty-seven questions get better, but sixteen get worse. That could be luck.",
    # 8. Short
    "Why so little? These questions are whole sentences. If one word doesn't fit, others may. So we kept only the rarest word of each question. Now the endings help: from zero point nine to one point one. That's small, but clear.",
    # 9. Good and bad
    "One question asks about slabs. More texts say slab, and we find two more good ones. Another one asks about flows. That's a rare form, so it counted a lot. Mixed with flow, it's common, and we lose a good text.",
    # 10. Silly
    "And here's a surprise. Forget the rules, and just keep the first six letters of each word. That also gives three point one. But keep only three, and it gets much worse.",
    # 11. Code
    "In code: if the word has one of these endings, and enough is left, cut it off.",
    # 12. Outro
    "Next: did you mean? What if you type the word wrong? Then cutting the ending won't help you.",
]

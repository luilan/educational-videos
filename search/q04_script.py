"""Find It: Search and Recommendations, episode 4 — Is It Any Good? One entry per narration section.

Texts and questions: the Cranfield test collection, 1,400 texts, 113 open questions. Our numbers: code/q04_measure/results.json (1 Jan 2027).
"""
TITLE = "Is It Any Good?"
TAGLINE = "How to measure a search"
NEXT = "One Word, Many Forms"
SECTIONS = [
    # 1. Hook
    "Two searches. Each one finds three good texts in the first ten. So far, we'd say: a draw. But here, they're at the top, and there, they're at the bottom. Would you call that a draw?",
    # 2. Order
    "Most people look at the top first. So let's give points for the place. A good text on place one counts one. On place two, zero point six. And on place ten, only zero point three.",
    # 3. Best
    "Then we divide by the best possible list. If there are eight good texts, our first search gets zero point five four, and the second one only zero point two three. Not a draw anymore.",
    # 4. Ceiling
    "And there's another trap. Ten good texts out of ten? For most questions, there aren't even ten. A perfect search would get seven point one on average. So our three point zero is three of seven, not three of ten.",
    # 5. First
    "Or maybe you read only one text. Then only the first place counts. With BM25, it's a good one for seventy-eight of a hundred and thirteen questions.",
    # 6. Winner
    "Now it gets interesting. Take the two weaker searches from last time. Count the good texts in the first ten, and the blue one wins. Look only at the first place, and the orange one wins. Different measure, different winner.",
    # 7. Clear
    "Both differences are small, and could be luck. BM25 is another story. It wins with all five measures that we tried. That's a clear result.",
    # 8. One question
    "And how many questions do you need? If you try just one, the two searches are often equal. With five questions, the better search looks better in four of five tries. In the others, you'd see a draw, or even choose the wrong one.",
    # 9. Twenty
    "With twenty questions, it's nearly always right. But that was a big difference. For a small one, even our hundred and thirteen questions aren't enough.",
    # 10. Advice
    "So first decide what you need: one good answer, or all of them. Then choose the measure, and only then compare. If you choose it afterwards, you'll find one that you like.",
    # 11. Code
    "In code: each good text counts one, divided by the logarithm of its place plus one.",
    # 12. Outro
    "Next: one word, many forms. Whale or whales? Our search still thinks that these are two different words.",
]

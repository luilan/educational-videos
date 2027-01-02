"""Find It: Search and Recommendations, episode 11 — Better Together. One entry per narration section.

Texts: the Cranfield test collection, 1,400 texts, 113 open questions. Our numbers: code/q11_together/results.json (2 Jan 2027). Reader: Claude Haiku.
"""
TITLE = "Better Together"
TAGLINE = "Two searches, and a careful reader"
NEXT = "People Like You"
SECTIONS = [
    # 1. Hook
    "We have two searches. One compares words, the other one compares meaning. Each finds good texts that the other one misses. So let's put them together. That must be better, right?",
    # 2. Places
    "But how? Their points are very different, so we can't just add them. We take the places instead. This text is first in one list, but fiftieth in the other. And this one is fifth in both. Together, the second one wins.",
    # 3. Own vectors
    "Let's try it, with our own vectors from episode nine. Good texts in the first ten: three point zero with words alone. And together? Two point nine. It didn't help at all.",
    # 4. Trained
    "Our vectors learned from only fourteen hundred texts. So let's take a small model that learned from very many. Alone, it gets three point three. And together with the words, three point five.",
    # 5. Partner
    "So two are not always better than one. A good partner finds other things, but it also has to be good itself. A weak one pushes bad texts into your list.",
    # 6. Reader
    "Now one more step. We give the first twenty texts to a language model. It really reads them, and picks the best ten. We shuffle the texts, so it can't see which ones we liked.",
    # 7. Result
    "That gives four point zero. And the very first text is good for ninety-three of a hundred and thirteen questions. With words alone, it was seventy-eight.",
    # 8. Why not all
    "Then why not let it read everything? Because it's slow. Twenty texts take about ten seconds. So the fast search goes first, and finds a few. And the careful reader only looks at those.",
    # 9. Ceiling
    "But a reader can't find what isn't in front of it. Even a perfect one would only reach four point four here. The other good texts never made it into the first twenty.",
    # 10. Caution
    "And one warning. These questions are old and public. Maybe the language model has seen them before. So test it on your own questions, too.",
    # 11. Code
    "In code: each list gives a text one, divided by sixty plus its place. Add them up, take the first twenty, and let the reader choose.",
    # 12. Outro
    "Next: people like you. Sometimes, you don't search at all. The shop just shows you something. How does it know what you like?",
]

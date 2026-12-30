"""Classic Machine Learning, episode 9 — Ask a Crowd. One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b09_ask_a_crowd/results.json (30 Dec 2026).
"""
TITLE = "Ask a Crowd"
TAGLINE = "Two hundred bad trees, one good guess"
NEXT = "Learn from the Mistakes"
SECTIONS = [
    # 1. Hook
    "How many sweets are in this jar? One guess is too high, another one is too low. When you take the average, many of these mistakes cancel out. Can we do this with "
    "our trees?",
    # 2. The same tree
    "Let's grow five trees on our bike table, and take the average. Nothing changes. Five times the same data gives five times the same tree. A crowd of copies "
    "is no crowd.",
    # 3. Rows
    "So we make them different. First, each tree gets its own hours. We draw them at random from the table, some of them twice, and some not at all. Each tree "
    "misses about thirty-seven percent.",
    # 4. Columns
    "Second, at each question, a tree may only choose from six of the eight columns, again picked at random. So even the first question isn't always the same. This is "
    "a random forest.",
    # 5. One hour
    "Here is one hour: a Wednesday in September, at five in the afternoon. One tree says six hundred and eighty-three, another one nine hundred and sixty-eight. The average of all two "
    "hundred is eight hundred and fifty-eight. The truth: eight hundred and eighty-six.",
    # 6. All test weeks
    "Now all the test weeks. A single one of these trees is wrong by sixty-six bikes. That's worse than the simple average. Ten trees together: forty-four. Two hundred trees: "
    "forty-one.",
    # 7. More trees
    "And more trees don't make it worse. The curve just gets flat. After fifty trees, there's almost nothing left to win.",
    # 8. Scoreboard
    "The number to beat was forty-eight, from the line with the columns that we made by hand. The forest beats it, with the plain table. On our scoreboard, that's the first "
    "place.",
    # 9. Limits
    "But a forest has a price. You can read one tree. You can't read two hundred. And like every tree, it can't guess more than it has seen, so for a growing "
    "rental, it's still too low.",
    # 10. Code
    "In code: draw the rows. Grow a deep tree, with a few columns for each question. Do it two hundred times, and take the average.",
    # 11. Outro
    "In a forest, the trees don't know each other. Next: each new tree learns from the mistakes of the ones before.",
]

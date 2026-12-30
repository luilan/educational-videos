"""Classic Machine Learning, episode 7 — Ask Your Neighbours. One entry per narration section.

Data: Wine Quality (Cortez et al.), UCI 186, CC BY 4.0. Our numbers: code/b07_neighbours/results.json (30 Dec 2026).
"""
TITLE = "Ask Your Neighbours"
TAGLINE = "Guessing without any weights"
NEXT = "Twenty Questions"
SECTIONS = [
    # 1. Hook
    "Tasters gave each of these wines a grade. Can we guess the grade of a new wine, only from its chemistry? This time, our method has no weights, and it "
    "doesn't train at all.",
    # 2. Idea
    "It keeps all the wines that it knows. When a new wine comes, it looks for the five most similar ones. Their grades are six, six, five, five, and five. The average is five point "
    "four. The tasters said: five. This is called k nearest neighbours.",
    # 3. Similar
    "But what does similar mean? We have eleven measurements, so we take the distance between two wines. And here is a trap. Two percent more alcohol adds two. Forty milligrams more "
    "sulfur adds forty.",
    # 4. Scale
    "In our table, the two sulfur columns make up ninety-nine percent of the squared distance. Alcohol counts for almost nothing. So we scale each column, until all of them have the same "
    "spread.",
    # 5. Result
    "Always guessing the average is wrong by zero point six nine grades. Neighbours without scaling: zero point six three. With scaling: zero point five five. Same method, same wines.",
    # 6. How many
    "And how many neighbours? With only one, we copy the taste of one single wine: zero point six four. With a thousand, everybody gets almost the same grade. We try "
    "it on extra wines, and choose fifteen.",
    # 7. Useless columns
    "The second trap is useless columns. We add a hundred columns with random numbers. Now the nearest wine is almost as far away as a typical one. The error goes back up to zero point "
    "six three. More columns can make it worse.",
    # 8. The line
    "And the straight line from episode two? It is also wrong by zero point five five. The random columns hardly hurt it, because it can give them "
    "small weights. Neighbours can't do that.",
    # 9. Code
    "In code: scale the columns. Measure the distance to every known wine. Take the nearest, and average their grades.",
    # 10. Outro
    "Next: a method that can ignore useless columns. It plays twenty questions with your table.",
]

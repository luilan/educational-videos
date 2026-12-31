"""Classic Machine Learning, episode 12 — Which Column Matters? One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b12_which_column/results.json (31 Dec 2026).
"""
TITLE = "Which Column Matters?"
TAGLINE = "Shuffle it, and look"
NEXT = "Tables Against Neural Networks"
SECTIONS = [
    # 1. Hook
    "Our forest is the best method so far, but nobody can read its two hundred trees. So which columns does it really use? There's a simple trick to find out.",
    # 2. Shuffle
    "We take one column of the test table, for example the hour, and shuffle it. Now three in the morning says it's five in the afternoon. All other columns stay as they are. Then we ask the same forest "
    "again.",
    # 3. Result
    "If the forest needs this column, it gets worse. Without shuffling, it's wrong by forty-one bikes. With a shuffled hour, it's a hundred and ninety-two more. The workday: fifty-six more. Humidity and "
    "temperature: fourteen each. Wind: nothing.",
    # 4. The surprise
    "And the day number? Also nothing. Exactly zero. So we don't need it, right? Let's take it out, and grow a new forest. Now it's wrong by ninety-seven. That's more than "
    "twice as much.",
    # 5. Why
    "What happened? The day number tells the forest how much the rental has grown. But all test weeks come after the known hours. For the trees, they are all "
    "equally late. If you shuffle late days with late days, nothing changes.",
    # 6. Lesson
    "So the shuffle answers one question only: does this forest need the differences in this column, in these rows? It doesn't say that the column is useless.",
    # 7. Copies
    "Here's a second trap. We put a copy of the hour into the table. The forest is as good as before. But now each of the two seems only half as important, because the other one is still "
    "there.",
    # 8. Copies, temperature
    "With the temperature, it's even stronger. Alone: fourteen. With a copy: five and five. So shuffle columns that say the same together. Then it's "
    "seventeen.",
    # 9. Cause
    "And one more thing. Important for the guess doesn't mean that it's the cause. The clock doesn't rent any bikes. People do.",
    # 10. Code
    "In code: copy the table. Shuffle one column. Guess again, and compare the errors.",
    # 11. Outro
    "So far, all our methods were old ones. Next, a neural network and a language model try the same tables.",
]

"""Classic Machine Learning, episode 3 — Give It Better Columns. One entry per narration section.

Data: Bike Sharing (Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b03_better_columns/results.json (30 Dec 2026).
"""
TITLE = "Give It Better Columns"
TAGLINE = "The same method, a better table"
NEXT = "Too Good to Be True"
SECTIONS = [
    # 1. Hook
    "Last time, our line lost against a simple average. Today, we don't change the method at all. We only change the table. Is that enough to win?",
    # 2. Hours
    "The hour was one number, from zero to twenty-three. Now, each hour gets its own column: a one for the right hour, and a zero for all others. "
    "So each hour has its own weight. The error falls from one hundred and fifty-five to one hundred and ten.",
    # 3. Kind of day
    "But the rush hours exist only on workdays. On free days, the peak is in the early afternoon. So we use forty-eight columns: each hour of a workday, and "
    "each hour of a free day. Now it's eighty-eight.",
    # 4. Growth
    "Next, the growth. The rental got bigger, but not at three at night. So each hour gets its own growth, too. For eight in the morning, the line adds "
    "sixty-eight bikes every hundred days. For three at night, almost nothing. The error is fifty-two. For the first time, we beat the simple guess.",
    # 5. Weather
    "And rain? At night, it changes very little. In the late afternoon, the line takes away about a hundred bikes. So the weather gets its own columns for "
    "each part of the day. Forty-eight.",
    # 6. The curve
    "Look at a workday now. It's still the same method: one weight for each column, and everything is added up. But it can follow both peaks.",
    # 7. Rain hours
    "The biggest win is in the rain. There, the simple guess is wrong by one hundred and twenty-nine bikes. Our line, by sixty-eight.",
    # 8. Forgetting
    "And our trick from episode one, to forget old data? Now it hurts. With only the last eight weeks, the error is sixty-six. The growth has its own columns, "
    "so the old hours are useful again.",
    # 9. Trial
    "How did we choose these columns? Not on the test weeks. We tried them on eight earlier weeks, and opened the test only at the end. Otherwise, we "
    "could pick something that fits the test only by luck.",
    # 10. Limits
    "One thing isn't quite fair. We gave the line the real weather of each hour. In real life, you'd only have a weather forecast, and that can be wrong.",
    # 11. Code
    "In code: one column for each hour and kind of day. The same again, times the date. The weather for each part of the day. And then the old method.",
    # 12. Outro
    "Next: too good to be true. We add one column, and the error is almost zero. That should worry you.",
]

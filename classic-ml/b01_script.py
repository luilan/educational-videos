"""Classic Machine Learning, episode 1 — Beat the Average. One entry per narration section.

Data: Bike Sharing (Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b01_beat_the_average/results.json (30 Dec 2026).
"""
TITLE = "Beat the Average"
TAGLINE = "How good is good? Ask a simple guess first"
NEXT = "The Best Straight Line"
SECTIONS = [
    # 1. Hook
    "You rent out bikes, and a company offers you a forecast. It says: we're wrong by only seventy bikes an hour. Is that good?",
    # 2. Baseline
    "You can't know yet. First, you need a simple guess to compare it with. This is called a baseline. In this series, we build the classic methods of "
    "machine learning from scratch. And each one has to beat the simpler one before it.",
    # 3. Data
    "We start with a real table: a bike rental in Washington, two years, hour by hour. We learn from the past, and test on eight later "
    "weeks. In those weeks, people rent about two hundred and ninety bikes an hour.",
    # 4. Average
    "The simplest guess is the average of the whole past. It says one hundred and eighty-one, every hour, day and night. On average, it's wrong by "
    "about two hundred bikes.",
    # 5. By hour
    "But at four in the morning, almost nobody rides. At eight, many people go to work. So let's take one average for each hour, and split workdays "
    "from free days. Now it's wrong by one hundred and eighteen.",
    # 6. Too low
    "Look at a normal workday. The shape of our guess is right, but it's too low, almost everywhere. The rental was growing. And our average still "
    "remembers the quiet first year.",
    # 7. Forget
    "So let's forget. We take only the last eight weeks before the test. The error falls to fifty-eight. That's half, and all we did was throw old "
    "data away.",
    # 8. Last week
    "There's an even simpler guess: the same hour, one week ago. It's wrong by sixty-two. That's so close that we can't say which of the two is better.",
    # 9. Back to the company
    "And the company? On our weeks, an error of seventy would be worse than both. It sounds good, until you compare. So always ask: how good is the simplest guess?",
    # 10. Limits
    "But our guess is blind. On the thirtieth of October, a hurricane had just passed. For five in the afternoon, our guess said eight hundred and seven bikes. There "
    "were one hundred and twenty-four. An average doesn't know the weather.",
    # 11. Code
    "In code: keep the recent hours. Put them into groups, by hour and kind of day. And the guess is the average of the group.",
    # 12. Outro
    "Next: the best straight line. It knows the temperature. But can it beat fifty-eight?",
]

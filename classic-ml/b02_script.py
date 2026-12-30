"""Classic Machine Learning, episode 2 — The Best Straight Line. One entry per narration section.

Data: Bike Sharing (Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b02_straight_line/results.json (30 Dec 2026).
"""
TITLE = "The Best Straight Line"
TAGLINE = "Can it beat a simple average?"
NEXT = "Give It Better Columns"
SECTIONS = [
    # 1. Hook
    "On warm days, more people rent a bike. So we let the computer draw the best straight line through the data. Can it beat our simple guess? That "
    "one was wrong by fifty-eight bikes an hour.",
    # 2. The line
    "Each dot is one hour of the past. A line has only two numbers: where it starts, and how steep it is. At zero degrees, this one says fifty-one bikes. "
    "And each degree adds eight more.",
    # 3. Best
    "But why this line? For every dot, we measure the distance to the line, and square it. So big mistakes count much more than small ones. The best line "
    "has the smallest sum of squares.",
    # 4. Two ways
    "There are two ways to find it. We can start with a flat line at zero, and improve it step by step. That's gradient descent, and neural networks "
    "learn like this, too. Or we solve an equation, and have the answer at once. Both give the same line.",
    # 5. Test
    "Now the test. The average of the whole past was wrong by one hundred and ninety-nine. The line is wrong by one hundred and eighty-five. That's a bit better, "
    "but very far from fifty-eight.",
    # 6. More columns
    "So let's give it more: the hour, the workday, the month, the weather, and the date, so that it can see the growth. Now each column has its own weight. "
    "The error falls to one hundred and fifty-five. With recent data only, one hundred and fifty-one.",
    # 7. Why
    "What's wrong? Look at a workday. For our method, the hour is only a number. Each hour adds seven more bikes. So it goes up, from morning to "
    "evening. But real people ride to work at eight, and home at five.",
    # 8. Weights
    "And be careful with the weights. With recent data, worse weather gets plus thirty-six bikes. But on its own, worse weather means fewer bikes. "
    "The columns share the work, so one weight alone can fool you.",
    # 9. Verdict
    "So our first real method loses to an average. That can happen, and it's the reason why we compare. But the line isn't stupid. It did the best it could with the columns "
    "that we gave it.",
    # 10. Code
    "In code: put the columns next to each other. Solve for the weights. And the guess is columns times weights.",
    # 11. Outro
    "Next: give it better columns. The method stays the same. We only change the table.",
]

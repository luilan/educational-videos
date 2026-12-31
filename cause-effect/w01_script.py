"""Why? Cause and Effect, episode 1 — Two Lines Go Up. One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0; all other lines are chance. Our numbers: code/w01_two_lines/results.json (31 Dec 2026).
"""
TITLE = "Two Lines Go Up"
TAGLINE = "Is there a link, or only chance?"
NEXT = "The Hidden Third"
SECTIONS = [
    # 1. Hook
    "Two lines go up and down together. Does one cause the other? In this series, we look for real causes, and for the traps on the way. The first trap is pure chance.",
    # 2. A chance walk
    "Take a random number: a bit up, or a bit down. Every new step starts where the last one ended. After fifty steps, you have a line that looks like a story. But there's no story in it.",
    # 3. Twelve pairs
    "Now we make two such lines. Neither knows about the other. Here are our first twelve pairs. In seven of them, the correlation is stronger than zero point five. One would mean: exactly together.",
    # 4. Many pairs
    "Was that bad luck? We made twenty thousand pairs. Forty percent of them are over zero point five. With points that don't add up, just noise, it's less than one percent.",
    # 5. More data
    "And more data? Normally, that helps. Here, it doesn't. With a thousand steps, it's still forty percent. A line that adds up its past keeps wandering, so two lines often share a long rise or a long fall.",
    # 6. The hunt
    "It gets worse if you search. These are real numbers: bikes rented in Washington, for each month of twenty eleven. We make a thousand chance lines, and keep the best one. Its correlation is zero point nine three. Looks great.",
    # 7. Next year
    "But the search never saw twenty twelve. And there, the best line goes its own way. We repeated this hunt a thousand times. In the first year, typically zero point nine six. In the second year, about zero.",
    # 8. A real link
    "Now something real: the temperature. In twenty eleven, its correlation with the bikes is zero point nine three. And in twenty twelve, it holds: zero point nine one.",
    # 9. Repair
    "So here are two simple checks. First, compare the changes, not the levels. With only the steps, our chance pairs over zero point five disappear. Second, test it on new data that you didn't search in.",
    # 10. Not yet a cause
    "But careful. A link that survives isn't proof of a cause. It only means that chance is a bad explanation.",
    # 11. Code
    "In code: take the differences, then the correlation. Two lines, that's all.",
    # 12. Outro
    "Next: the hidden third. Two things really move together, and still, neither one causes the other.",
]

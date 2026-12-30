"""Classic Machine Learning, episode 6 — 88% Right, and Useless. One entry per narration section.

Data: Bank Marketing (Moro, Rita, Cortez), UCI 222, CC BY 4.0. Our numbers: code/b06_useless/results.json (30 Dec 2026).
"""
TITLE = "88% Right, and Useless"
TAGLINE = "How to score a yes-or-no method"
NEXT = "Ask Your Neighbours"
SECTIONS = [
    # 1. Hook
    "Here's a method that is right for eighty-eight percent of a bank's customers. For every customer, it says: no. That's the whole method.",
    # 2. Useless
    "It works because eighty-eight percent really say no to the offer. But it finds nobody who says yes, so the bank sells nothing. When one answer is rare, being "
    "right most of the time is easy.",
    # 3. Four boxes
    "Now the method from the last episode. It gives a percentage, and we call everybody with at least fifty percent. Four things can happen. We call, and get a "
    "yes: a hit. We call, and get a no: a false alarm. We don't call, and miss a yes. Or we don't call, and it was a no.",
    # 4. 89
    "This method is right for eighty-nine percent. That's only one point better than always no. And it misses more than four thousand customers who would say yes.",
    # 5. Two questions
    "So we ask two better questions. How many of all the yes customers do we find? Seventeen percent. This is called recall. And how many of our calls "
    "are a yes? Sixty-seven percent. This is called precision.",
    # 6. The limit
    "Fifty percent is only a limit that we chose. Let's go down to ten. Now we find seventy-three percent of them. But only twenty percent of our calls are "
    "a yes. More hits, and more false alarms.",
    # 7. Cost
    "Which limit is best? That depends on the cost of a mistake. Let's say a call costs five euros, and a yes brings fifty. Then a call is worth it from ten "
    "percent, because ten percent of fifty is five.",
    # 8. Money
    "With the limit at fifty percent, the bank earns thirty-eight thousand euros. At ten percent, it's ninety-four thousand. And yet, this method is right for only "
    "sixty-two percent. It's wrong more often, and it's worth more than twice as much.",
    # 9. Limits
    "But this needs true percentages. For customers from later months, all our guesses were too low. There, the ten percent limit earns seventy thousand. Simply calling "
    "everybody earns ninety-eight.",
    # 10. Code
    "In code: the limit is the cost, divided by the gain. Call everybody above it. Then count the hits, and the money.",
    # 11. Outro
    "Next: a method that has no weights at all. It just asks the neighbours.",
]

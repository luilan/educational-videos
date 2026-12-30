"""Classic Machine Learning, episode 4 — Too Good to Be True. One entry per narration section.

Data: Bike Sharing (Fanaee-T), UCI 275; Bank Marketing (Moro, Rita, Cortez), UCI 222; both CC BY 4.0. Our numbers: code/b04_too_good/results.json (30 Dec 2026).
"""
TITLE = "Too Good to Be True"
TAGLINE = "When the table knows the answer"
NEXT = "Yes or No"
SECTIONS = [
    # 1. Hook
    "Our line is wrong by forty-eight bikes an hour. Now we add two columns, and the error is zero. Zero, on all test weeks. Did we solve it?",
    # 2. Leak 1
    "No. The two columns count the riders with a subscription, and the riders without one. Together, they are the answer. We never know them before the hour is "
    "over. This is called leakage: the answer leaks into the table.",
    # 3. One is enough
    "With only one of them, the error is fifteen. That's more dangerous. Zero makes you suspicious. Fifteen just looks like great work.",
    # 4. Leak 2
    "The second leak is in the test itself. Let's pick the test hours at random. And here's a really stupid method: look at the hour before and the hour after, "
    "and take the average.",
    # 5. Result
    "It's wrong by only thirty-eight. That looks better than our honest line. But on later weeks, the same method is wrong by two hundred and twenty-nine. "
    "There, nobody knows the hour after.",
    # 6. Bank
    "The third leak is a column from the future. A bank calls its customers, and wants to know who will say yes. The table has "
    "the length of each call. Under one minute, almost nobody says yes. Over ten minutes, almost half of them do.",
    # 7. The question
    "A great column! But the bank wants to decide whom to call. And to know the length, it has to call first. In real life, this column is empty.",
    # 8. The test question
    "So for each column, ask one question: do I know this at the moment when I have to guess? If not, take it out, even if the score gets worse.",
    # 9. Signs
    "And there are warning signs. The score jumps after one small change. Or it's much better than everything before. Then don't celebrate. "
    "Look for the leak.",
    # 10. Limits
    "Some leaks are hard to see. Our own line uses the real weather of each hour. That's a small leak, too, and we told you about it last time.",
    # 11. Code
    "In code: remove what you can't know yet. Split by time, not at random. And if one column changes everything, stop and check.",
    # 12. Outro
    "Next: yes or no. The bank still wants to know whom to call. So we need a method that gives a probability.",
]

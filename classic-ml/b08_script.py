"""Classic Machine Learning, episode 8 — Twenty Questions. One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b08_twenty_questions/results.json (30 Dec 2026).
"""
TITLE = "Twenty Questions"
TAGLINE = "Decision trees, and when to stop asking"
NEXT = "Ask a Crowd"
SECTIONS = [
    # 1. Hook
    "Think of an animal, and I ask you yes-or-no questions, until I know it. A table can play this game, too. Back to our bikes: how many will be rented in "
    "this hour?",
    # 2. First question
    "The first question is: is it before half past six in the morning? If yes, thirty-one bikes on average. If no, two hundred and forty-two.",
    # 3. How it is found
    "Where does this question come from? The method tries every column, and every limit. It keeps the question that makes the error smallest. Then it does the same "
    "again, in each of the two groups.",
    # 4. The tree
    "After two questions, we have four groups. The answer is the average of the group. This is a decision tree. It found the night by itself, and also that the "
    "rental was growing.",
    # 5. Deeper
    "So let's ask more. With each question, the error on the known hours gets smaller. After thirty questions, it's zero. The tree is perfect.",
    # 6. New weeks
    "But on new weeks, the error goes down, and then up again. The deep tree has groups with only one hour. It doesn't learn the rule. It learns every accident by "
    "heart. This is overfitting. The best tree stops at ten questions.",
    # 7. Scoreboard
    "On the test weeks, this tree is wrong by fifty-four bikes. The simple average has fifty-eight. And our line? With the same plain table, it had one "
    "hundred and fifty-five. Only with better columns, made by hand, it came to forty-eight. That's still the number to beat.",
    # 8. Useless columns
    "Can a tree ignore useless columns? We add one hundred random ones. The first questions stay good. But deep in the tree, almost half of all questions are about noise. The error "
    "goes from fifty-four to fifty-seven.",
    # 9. Code
    "In code: find the best question. Split the hours. Grow a tree on each side, and stop at the right depth.",
    # 10. Outro
    "One tree makes strange mistakes. Next: we ask a hundred of them.",
]

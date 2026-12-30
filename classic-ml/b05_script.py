"""Classic Machine Learning, episode 5 — Yes or No. One entry per narration section.

Data: Bank Marketing (Moro, Rita, Cortez), UCI 222, CC BY 4.0. Our numbers: code/b05_yes_or_no/results.json (30 Dec 2026).
"""
TITLE = "Yes or No"
TAGLINE = "From a number to a probability"
NEXT = "88% Right, and Useless"
SECTIONS = [
    # 1. Hook
    "A bank calls its customers with an offer. Most of them say no. So before each call, it asks: how likely is a yes? Let's build a method that answers in "
    "percent.",
    # 2. The line fails
    "We could use our straight line again, with one for yes and zero for no. But for some customers, it says minus two percent. There's no such probability.",
    # 3. Squash
    "So we bend the line. We take the same sum, columns times weights, and squash it into this curve. A very small sum gives almost zero percent, a very large one almost one "
    "hundred. And zero gives fifty. This is called logistic regression.",
    # 4. Learning
    "It learns from its mistakes. If it says ninety percent, and the customer says yes, the penalty is small. If the customer says no, the penalty is big. Step by step, "
    "the weights change, until the sum of all penalties is as small as possible.",
    # 5. Two customers
    "Here are two customers. This manager said yes to an earlier offer: forty-four percent. This worker has a housing loan, and never got an offer before: two percent.",
    # 6. Are they true?
    "But are these numbers true? With one customer, we can't check. With many, we can. Of all new customers with about twelve percent, twelve percent really "
    "said yes. With about twenty-eight percent, it was thirty.",
    # 7. Later
    "Now the harder test: customers from later months. Here, with about thirteen percent, thirty-seven really said yes. All guesses are far too low. "
    "Many more people said yes than before, and the method couldn't know that.",
    # 8. Order
    "But the order still works. We call the ten percent with the highest guesses first. By chance, two hundred and eighty-six of them would say yes. With our method, it's six hundred "
    "and twenty-three.",
    # 9. Honest
    "To be fair: for the order alone, the old straight line is just as good. What we win is a real percentage. But we must check it again and again, "
    "because the world changes.",
    # 10. Code
    "In code: columns times weights. Squash it. The error is guess minus truth, and the weights take a small step against it.",
    # 11. Outro
    "Next: a method that is right for eighty-eight percent of all customers, and completely useless.",
]

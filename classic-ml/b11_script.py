"""Classic Machine Learning, episode 11 — Groups Without Names. One entry per narration section.

Data: Palmer Penguins (Horst, Hill, Gorman), CC0. Our numbers: code/b11_groups/results.json (31 Dec 2026).
"""
TITLE = "Groups Without Names"
TAGLINE = "k-means, and what a group means"
NEXT = "Which Column Matters?"
SECTIONS = [
    # 1. Hook
    "Here are three hundred and forty-two penguins. Somebody measured their bills, their flippers, and their weight. But nobody tells us the species. Can we still find "
    "groups?",
    # 2. The method
    "We put three centres somewhere. Each penguin goes to the nearest centre. Then each centre moves to the middle of its penguins. And again. After a few steps, nothing "
    "changes any more. This is called k-means.",
    # 3. Check
    "Now we look at the real species. Three hundred and thirteen of the penguins are in the right group. That's ninety-two percent, and the method never saw a single "
    "name.",
    # 4. A bad start
    "But the start matters. We tried a thousand random starts. About one in four ends like this. One species is cut into two, and the other two are thrown together. And the method doesn't "
    "notice. It's simply stuck.",
    # 5. Repeat
    "The cure is simple. Start many times, and keep the result where the penguins are closest to their centres.",
    # 6. How many
    "And why three groups? We chose this number, because we knew the answer. With more groups, the distances always get smaller. One popular score says that two groups are best. Then two "
    "of the species are one group.",
    # 7. Five
    "With five groups, something new happens. The heaviest species is cut into two groups again. But now look inside: one group is almost only males, the other one almost "
    "only females. That's not wrong. It's an answer to another question.",
    # 8. Noise
    "One last warning. We give the method pure random numbers, without any groups. It finds three groups there, too. It always finds as many as you ask for.",
    # 9. Code
    "In code: find the nearest centre for each row. Move each centre to the average of its rows. Repeat until nothing changes.",
    # 10. Outro
    "The groups come from the columns that we gave it. Next: which columns does a method really use?",
]

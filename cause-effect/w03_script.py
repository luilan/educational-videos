"""Why? Cause and Effect, episode 3 — When the Groups Disagree. One entry per narration section.

Data: palmerpenguins (Horst, Hill, Gorman; CC0); Charig et al., BMJ 1986, split by stone size in Julious and Mullee, BMJ 1994. Our numbers: code/w03_groups_disagree/results.json (31 Dec 2026).
"""
TITLE = "When the Groups Disagree"
TAGLINE = "Better in every group, worse in total"
NEXT = "Flip a Coin"
SECTIONS = [
    # 1. Hook
    "The blue treatment wins with the easy cases. It also wins with the hard cases. And in total, it loses. How can that be? And which answer is right?",
    # 2. Penguins
    "Let's start with penguins. Every dot is one bird: the length of its bill, and the depth. All together, the line goes down. Longer bills are less deep.",
    # 3. Species
    "Now we color the three species. Inside every species, the line goes up. All three disagree with the total. The groups just sit in different places. This is called Simpson's paradox.",
    # 4. Kidney stones
    "Now a famous case from nineteen eighty-six: two ways to remove kidney stones. In total, blue worked for seventy-eight percent of the patients, and orange for eighty-three. So orange looks better.",
    # 5. Split
    "But split the patients. Small stones: blue ninety-three, orange eighty-seven. Large stones: blue seventy-three, orange sixty-nine. Blue is ahead, both times.",
    # 6. Why
    "Here's the reason. Blue got mostly the large stones, the hard cases. Orange got mostly the small ones. So the total compares patients, not only treatments.",
    # 7. Same mix
    "Give both the same mix of stones, and blue has eighty-three percent, orange seventy-eight. With only seven hundred patients, even that could still be chance. But the total was clearly misleading.",
    # 8. The twist
    "So, always trust the groups? No. Take the same table again, with every number the same. But now, blue and orange are two plant foods. A coin decides who gets which. And the groups are: healthy leaves, or spotted leaves, a month later.",
    # 9. Why the total
    "Now the groups are a result. Orange keeps the leaves healthy, and that's how it helps. If you compare only plants with equal leaves, you hide exactly this help.",
    # 10. The test
    "We built both worlds, and gave everybody blue, then everybody orange. In the world of the stones, blue wins. In the world of the plants, orange wins. The same table, and two opposite answers.",
    # 11. The rule
    "So the numbers can't tell you. Ask what came first. If the group was there before the treatment, look inside the groups. If the treatment changed the group, look at the total.",
    # 12. Outro
    "Next: flip a coin. The simplest way to stop the hidden third.",
]

"""Why? Cause and Effect, episode 12 — Before and After, With a Twin. One entry per narration section.

Toy towns: our own. London: John Snow, On the Mode of Communication of Cholera, 2nd ed. 1855, Table XII; people with each water: his paper of 1856, Table VI. Our numbers: code/w12_twin/results.json (1 Jan 2027).
"""
TITLE = "Before and After, With a Twin"
TAGLINE = "Everything changes. Did this change more?"
NEXT = "Can an AI Tell Cause from Chance?"
SECTIONS = [
    # 1. Hook
    "A library opens on Sundays, too. After that, it has fifty-two more visitors a day than before. A big success? Maybe. Or maybe they would have come anyway.",
    # 2. Before and after
    "This is the library of our blue town. Eight years before the Sundays, and four years after. On average, two hundred twenty-five visitors before, and two hundred seventy-seven after. But look: the line was already going up.",
    # 3. Side by side
    "So let's compare with the orange town next door, which changed nothing. After the start, blue has seventy-two visitors more. But that's wrong, too. Blue always had more. It's just the bigger town.",
    # 4. Twin
    "Now use both ideas. In the same time, orange also grew, by forty. That's what happens without Sundays. So we take the fifty-two of blue, and subtract the forty of orange. Twelve are left.",
    # 5. Many worlds
    "We built this world, so we know the truth: fifteen. In two thousand worlds, before and after says fifty-two on average. Side by side says seventy-five. And with the twin: fifteen. This is called difference in differences.",
    # 6. Assumption
    "But it only works if the two are really twins. Without the Sundays, blue must have changed just like orange. Nobody can see that. But we can look at the years before.",
    # 7. Drift
    "Here's another pair of towns. Again, the twin method says fifteen. But this time, the truth is zero! The Sundays did nothing. Blue has simply been growing faster, all the time.",
    # 8. Check
    "And you can see it in the years before. With real twins, the gap stays about the same. Here, it grows every year. This check finds eighty-two percent of our false twins. So it helps, but it can miss some.",
    # 9. London
    "Now a real case: London again, and its two water companies. In eighteen forty-nine, both had dirty water. In eighteen fifty-four, only orange did. In areas with almost only orange water, cholera deaths went up by nine percent. In areas with both, they went down by thirty-five.",
    # 10. Expected
    "If the mixed areas had changed like their twin, we'd expect about forty-two hundred deaths. There were twenty-five hundred. That's forty percent fewer.",
    # 11. Dose
    "And every dot is one area. The more blue water it had, the more the deaths went down. That fits a real effect. But this table has only one epidemic before, so here, we can't check for drift.",
    # 12. Outro
    "So don't ask only what changed. Ask what changed more than for the twin. Next: can an AI tell cause from chance?",
]

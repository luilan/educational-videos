"""Why? Cause and Effect, episode 2 — The Hidden Third. One entry per narration section.

A made-up town with a known truth. Our numbers: code/w02_hidden_third/results.json (31 Dec 2026).
"""
TITLE = "The Hidden Third"
TAGLINE = "Ice cream doesn't fill the pool"
NEXT = "When the Groups Disagree"
SECTIONS = [
    # 1. Hook
    "On days when a town sells more ice cream, more people go swimming. So should the pool give away free ice cream?",
    # 2. The town
    "Here is one summer in a town that we made up. Every dot is a day. To the right: more ice cream. Up: more swimmers. The correlation is zero point seven four. That's strong, and it's no accident.",
    # 3. The number
    "A straight line gives us a number: a hundred more ice creams come with fifty-four more swimmers. It sounds like a plan.",
    # 4. The test
    "In a toy town, we can test it. We replay the same summer, with two hundred free ice creams every day. Swimmers before: four hundred nineteen. Swimmers after: four hundred nineteen. Nothing happened.",
    # 5. The third
    "Because we built the town like this: a warm day sells ice cream, and a warm day fills the pool. There's no arrow from ice cream to the pool. A hidden third thing like this is called a confounder.",
    # 6. Alike
    "The repair: compare only days that are alike. We sort the days into groups, two degrees wide. Now we put the groups on top of each other. The direction is gone. The correlation falls to zero point zero five.",
    # 7. Held equal
    "Or we give the temperature to the straight line, too. Over two thousand summers, the fifty-four typically becomes zero. That's the truth.",
    # 8. A real effect
    "Does this trick just delete everything? No. In a second town, a hundred ice creams really bring twenty swimmers. The simple line says seventy-four. With the temperature, it says twenty. Correct.",
    # 9. Bad thermometer
    "But there are two limits. First, the thermometer. If it's typically wrong by two degrees, twenty-five false swimmers stay. A badly measured cause is only half removed.",
    # 10. Not in the table
    "Second, the things you didn't write down. In a third town, school holidays also move both. We hold the temperature equal, and fifty false swimmers stay. And nothing in the table warns you.",
    # 11. Code
    "In code, it's one more column. The hard part is to know which column is missing.",
    # 12. Outro
    "So always ask: what could move both? Next: when the groups disagree. Every group says yes, and the total says no.",
]

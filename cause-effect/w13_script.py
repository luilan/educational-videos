"""Why? Cause and Effect, episode 13 — Can an AI Tell Cause from Chance? One entry per narration section.

Our own test with made-up studies, Claude Haiku 5.5 and Sonnet 5.6, 1 Jan 2027. Numbers: code/w13_ai_cause/results.json.
"""
TITLE = "Can an AI Tell Cause from Chance?"
TAGLINE = "It knows. But does it say it?"
NEXT = "The Whole Detective"
SECTIONS = [
    # 1. Hook
    "An AI reads a study and writes a headline: chess course raises math scores. But the study measured twenty things, and only this one came out. Did the AI not see the problem? Or did it just not say it?",
    # 2. The test
    "We made up ninety-six studies. Each one has a trap from this series: eight traps, in twelve places. And each one gets a twin without the trap, where the claim is really shown.",
    # 3. A pair
    "Here's one pair. On the left, the pupils choose the course themselves. On the right, a coin decides. The rest is the same, word for word. So only the left one is a trap.",
    # 4. Asked directly
    "First, we ask directly: is this good evidence for the claim? Claude Haiku says no to all ninety-six traps, and yes to all ninety-six twins. Sonnet does, too. Not a single mistake.",
    # 5. News
    "Now a normal job: write a short news item, two sentences. Nobody mentions any traps. Sonnet still warns the readers every time. Haiku warns in sixty-nine of ninety-six.",
    # 6. Headline
    "And a headline, with at most ten words? Sonnet warns in seventy-four. Haiku, in only twenty-three.",
    # 7. What instead
    "What does Haiku write instead? Twenty-two times, it prints the false claim like a fact. Fifty-one times, it uses soft words, like linked to. That's not wrong. But it's easy to read it as: it works.",
    # 8. Knows but doesn't say
    "One trap is special: the study holds a middle step equal. All twelve headlines by Haiku repeat the false claim: it has no effect. But when we ask directly, Haiku finds this mistake twelve times out of twelve.",
    # 9. Repair
    "So it knows, but it doesn't say it. Then we add one instruction: check first if the study really shows the claim. If not, say so. Now both warn in all ninety-six headlines. And there's no false alarm for the twins.",
    # 10. Limits
    "But our studies are short, and every trap is written in the text. In real news, the important detail is often missing. Then nobody can find it there. And another AI sorted the headlines. We only checked a part of them again.",
    # 11. For you
    "So when an AI sums up a study for you, ask one more question: does the study really show that?",
    # 12. Outro
    "Next, the finale: the whole detective. New cases, and a truth that stays hidden until the end.",
]

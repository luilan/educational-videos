"""Can AI Really…?, episode 4 — Can AI Really Reason? One entry per narration section.

Our tests: code/c04_reason (21 Dec 2026): scores.json, claude.json (Claude Haiku 5.5), more.json (Haiku and Sonnet 5.5).
Studies: Fascendini, McGregor, Gupta, Griffiths (Princeton), "The Riddle Riddle", arXiv 2606.27103 (25 Jun 2026; nine models,
none in thinking mode; 100 people); ARC Prize 2026 results, arcprize.org (4 Dec 2026): best ARC-AGI-2 contest score on the
private test, 24.03% in 2025 and 91.25% in 2026.
"""
TITLE = "Can AI Really Reason?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Do Maths?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "A farmer, a wolf, a goat, and a cabbage. Chatbots solve this famous puzzle with ease. But are they reasoning, or just "
    "remembering?",
    # 2. Famous puzzles
    "We gave Claude Haiku, one of today's chatbots, fifteen famous puzzles, five times each. It got all seventy-five right.",
    # 3. The river, changed
    "Then we changed each puzzle, and made it easier. Now the farmer only takes the goat. The wolf and the cabbage stay at "
    "home. So, one crossing. But three times out of five, Claude said seven, and moved the wolf and the cabbage too.",
    # 4. The bridge, changed
    "Another one. Four people must cross a bridge at night, with one torch. In the famous version, the bridge holds two, and "
    "the answer is seventeen minutes. Ours holds all four, so they cross together, in ten. Claude said seventeen, every time.",
    # 5. The score
    "In total, it got sixty-six of seventy-five right. Not bad. But look at the nine mistakes. Every one was the old "
    "answer, to the old puzzle.",
    # 6. New story, warning
    "Was the bridge too hard? No. We told it again, with four lorries and a tunnel. Five out of five. Then we went back to our "
    "changed puzzles, and added a warning: this may not be the puzzle you know. All seventy-five right.",
    # 7. The study
    "Researchers at Princeton tried this on nine AI models and a hundred people. On real riddles, the models did better. "
    "But on lookalikes, with the trick taken out, people got about eighty percent, and the models about fifty.",
    # 8. The other side
    "But AI can also solve puzzles it has never seen. The ARC Prize keeps its picture puzzles secret. In 2025, the best "
    "team's AI scored twenty-four percent. In 2026, ninety-one.",
    # 9. Verdict
    "Our verdict: partly. AI can work things out. But when a question looks familiar, it may answer the one it remembers.",
    # 10. Try it
    "Try it yourself. Take a riddle you know. Change one detail, so the answer changes. Ask a chatbot. Then add: this may "
    "not be the puzzle you know. Read every word.",
]

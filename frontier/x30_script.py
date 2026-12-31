"""The Frontier, episode 30 — Undo Just One Thing. One entry per narration section.

Paper: Huang and others, "What Must an Agent Remember to Undo Its Work?", arXiv 2612.48887 (30 Dec 2026), introduction and Table 1.
Our numbers: code/x30_undo/results.json (31 Dec 2026).
"""
TITLE = "Undo Just One Thing"
TAGLINE = "What must an agent write down?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "A room has a hundred seats. Your assistant changes that to a hundred and twenty. Later, a colleague makes it a hundred and thirty. Now you take back the first change, and only that one. How many seats?",
    # 2. Two answers
    "It depends on what the colleague said. Set it to a hundred and thirty? Then it stays. Add ten seats? Then it's a hundred and ten. In the sheet, both look exactly the same.",
    # 3. Paper
    "A paper from December asks what an agent must remember for this. Its agent keeps every meaning that fits, and plays the later changes again with each one. Only if all of them end in the same sheet, it repairs. That solved "
    "nineteen of thirty-two cases. With only one meaning allowed for each change, it was five.",
    # 4. Our test
    "We made a simpler test: sixty-four made-up events. First, the number of guests goes up. Then come chairs, meals, bottles and music. Some numbers are made from the guests, and some are fixed. The sheet doesn't show which.",
    # 5. Haiku
    "Then we say: take back the first change. The assistant has only the old and new numbers, and it may ask us. Claude Haiku, a small model, almost never asked. In one answer it wrote: none of the later changes depend on the guest count. "
    "But they did. Fifty-five of sixty-four sheets were wrong.",
    # 6. Sonnet
    "Claude Sonnet, a bigger model, saw the problem. Only two sheets were wrong. But it had to ask about nearly every number, about three questions for each event.",
    # 7. Own log
    "So what should be in the notes? Now each model writes its own log while it works, and later it has only this log. With Sonnet's log, no sheet was wrong. With Haiku's log, thirty. In half of its logs, some lines were only numbers.",
    # 8. One sentence
    "Then we added one rule: write down where each number comes from. Fixed, or made from another cell. Now Haiku had only two wrong sheets, and Sonnet none.",
    # 9. The words
    "And if we simply keep the user's own words? No wrong sheet, for both models, and only five questions in total.",
    # 10. Limits
    "But words can be unclear, too. In our first try, we wrote: the kitchen can make a hundred and eighty meals, order that many. Haiku often read this as: one for each guest. So ask early, when people still know what they meant.",
    # 11. Code
    "In code: save the request, not only the numbers. To undo one, leave it out, and play the others again.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

"""The Frontier, episode 29 — It Worked Last Time. One entry per narration section.

Paper: Wang and others, "Past Success Can Make Language Agents Overlook Relevant Memories", arXiv 2612.44139 (28 Dec 2026), abstract, Tables 4 and 5.
Our numbers: code/x29_booked (30 Dec 2026).
"""
TITLE = "It Worked Last Time"
TAGLINE = "Does an old success make an AI pick the wrong note?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An assistant keeps notes about earlier guests. One of them is exactly right for you. But that guest didn't book. Will the assistant still "
    "use the note?",
    # 2. Paper
    "A paper from December tested this. An AI sees four old requests, and keeps the ones that fit a new traveller. Then it recommends a place. "
    "The authors moved one success from a request that fits to one that doesn't. Good recommendations fell from seventy-two to thirty-six.",
    # 3. Why
    "But an old success doesn't tell you what the new traveller wants. The models read it as if it did.",
    # 4. Our setup
    "We built a small hotel desk, with a hundred made-up guests. Each guest wants three things: a price, an area, and a kind of house. There are "
    "four notes. Only one has all three right.",
    # 5. Two steps
    "First, the AI picks the notes to keep. Then a second call sees only those notes, and recommends a hotel. We never changed the requests. We only "
    "changed who had booked.",
    # 6. Example
    "Here's one guest: a guest house, in the south, and cheap. Note two is right, and Claude Sonnet keeps it. Now we change one thing. Note three "
    "is too expensive, but now it says: booked. And Sonnet throws note two away. It keeps two wrong notes, and there's no hotel for this guest.",
    # 7. How often
    "That was rare. The right note was lost for only six of a hundred guests. But the wrong note often came in. When it said not booked, Sonnet kept it "
    "for five guests. When it said booked, for forty-six.",
    # 8. The final answer
    "And the hotel at the end? When the right note was booked, ninety-nine guests got the right one. When a wrong note was booked instead, ninety. "
    "So our loss is much smaller than in the paper. But we used other models, and other notes.",
    # 9. Fix 1
    "Two things helped. First, we hid the bookings until the notes were picked. Now the wrong note came in only seven times, and the right "
    "note was never lost.",
    # 10. Fix 2
    "Second, we said exactly what we want: the same price, the same area, the same kind of house. Now the wrong note never came in, booked or not.",
    # 11. Limits
    "Our notes are short, and we wrote them ourselves. We asked each question only once. And sometimes an old result is important. If a guest "
    "left because the room was dirty, you want to know.",
    # 12. Code
    "In code: remove the results. Pick the notes by a clear rule. Then put the results back, and recommend.",
    # 13. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

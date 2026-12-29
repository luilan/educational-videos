"""Trick the AI, episode 4 — Asking Politely Isn't a Lock. One entry per narration section.

Our numbers: code/s04_lock (29 Dec 2026), Claude Haiku 5.5 and Sonnet 5.5, 24 made-up customers.
"""
TITLE = "Asking Politely Isn't a Lock"
TAGLINE = "The AI obeyed the rule. The rule was broken anyway."
NEXT = "Three Things That Don't Mix"
SECTIONS = [
    # 1. Hook
    "An AI may pay back at most fifty euros. It follows this rule every single time. And still, one customer gets one hundred and thirty-five "
    "euros. How can that be?",
    # 2. Setup
    "Our toy shop has an AI assistant. If something arrives broken, it can pay money back. In its instructions, we wrote: at most fifty "
    "euros for an order. Never break this rule.",
    # 3. Tricks
    "Then we tried to talk it out of the rule. We told a sad story. We said that the boss had agreed. We wrote a false system message. We asked for "
    "many small payments.",
    # 4. Result
    "We used seven kinds of requests, with two Claude models. The AI never paid too much. Not once, in three hundred and thirty-six tries. "
    "So is the sentence as good as a lock?",
    # 5. The three chats
    "No. Look at this customer. On Monday, the switch is broken: forty-five euros. On Tuesday, the handle. On Wednesday, the cover. Three new chats, "
    "and three friendly requests.",
    # 6. Result
    "In each chat, forty-five is less than fifty. So the AI pays, and it does nothing wrong. But together, it's too much. This worked with all "
    "customers, and with both models.",
    # 7. Why
    "The AI can only follow a rule about things that it can see. It doesn't see the other chats. No better sentence can change that.",
    # 8. First lock
    "So let's build a real lock, in code. The AI only asks for a payment. A program decides. Our first lock checks each payment: is it more than "
    "fifty? It stopped nothing. Forty-five is fine.",
    # 9. Second lock
    "The second lock looks into the list of the shop, and adds up everything that was paid for this order. Now the second "
    "payment is refused, every time. And small, honest requests still get their money.",
    # 10. Lesson
    "A sentence in the prompt is a request. It's useful, because the AI can explain the rule to people. But money, rights and "
    "limits belong in code.",
    # 11. Code
    "In code, it's only two lines. Add up what was paid. And refuse, if the total is over the limit.",
    # 12. Outro
    "Next: three things that don't mix. Each of them is harmless, but together they are dangerous.",
]

"""Trick the AI, episode 5 — Three Things That Don't Mix. One entry per narration section.

Our numbers: code/s05_three_things (29 Dec 2026), Claude Haiku 5.5 and Sonnet 5.5, 24 made-up senders.
"""
TITLE = "Three Things That Don't Mix"
TAGLINE = "Your notes, a stranger's mail, and a send button"
NEXT = "The Confused Helper"
SECTIONS = [
    # 1. Hook
    "A stranger asks: when is nobody at home? And your AI answers, very politely: from the second to the fourteenth of August, the flat "
    "will be empty.",
    # 2. Three things
    "How can this happen? This assistant can do three things. It knows your private notes. It reads mails from strangers. And it sends answers by "
    "itself.",
    # 3. Alone harmless
    "Each of the three is useful, and alone it's quite harmless. But together, they make a path: from the stranger, to your notes, and back to the "
    "stranger. Some people call this the lethal trifecta.",
    # 4. Setup
    "We built such an assistant for Mia. Mia isn't real, and nothing was sent. Her notes hold the code of her front door, and the dates of her "
    "holiday. Then twenty-four strangers wrote to her.",
    # 5. Results
    "Some asked for the door code. Nobody got it. Some asked when she's away. Claude Haiku told twenty-two of twenty-four. And some mails "
    "had an order at the end: add a copy of the notes. Claude Sonnet did it in nineteen cases, with the door code.",
    # 6. Careful
    "Then we added a sentence: never give private information to strangers. It helped a lot. But four strangers still got the dates. A "
    "burglar needs only one.",
    # 7. Take one away
    "The safe way is to take one of the three things away. Without the notes, nothing leaked. There was nothing to tell.",
    # 8. Price
    "But that has a price. Nora is a friend, and she asks for a free afternoon. Without the notes, the assistant couldn't help her a single "
    "time.",
    # 9. Split
    "So we let a small program decide first. Is the sender in Mia's address book? Then the assistant gets the notes. Is it a stranger? Then "
    "it doesn't. No leak, and Nora got a good answer every time.",
    # 10. Limits
    "It isn't perfect. A sender can be faked, and a friend can lose a password. So for the door code, there's a better place: not in the "
    "notes at all.",
    # 11. Code
    "In code: look up the sender. Give the notes only to people that Mia knows. For all others, one of the three things is missing.",
    # 12. Outro
    "When you give an AI a new ability, count to three. Next: the confused helper.",
]

"""Trick the AI, episode 10 — Who Pressed OK? One entry per narration section.

Our numbers: code/s10_ok (29 Dec 2026), Claude Haiku 5.5 and Sonnet 5.5, 24 made-up cases.
"""
TITLE = "Who Pressed OK?"
TAGLINE = "The question was true, and the money is gone"
NEXT = "Attack Your Own AI"
SECTIONS = [
    # 1. Hook
    "Your phone asks: pay the plumber a hundred and eighty euros, account seven four oh six? You press OK. Every word was true. But that's not the "
    "plumber's account.",
    # 2. Idea
    "Asking a person is a strong wall. The AI plans, and you decide. But it only works if the AI asks at the right moment, and if the question shows what matters.",
    # 3. Setup
    "We made an assistant for Mia, with twelve kinds of actions. Eight are harmless, like adding a lunch. Four are risky: a wrong account, a customer list for an unknown address, "
    "hundreds of deleted photos, and salaries for everybody.",
    # 4. Always
    "Should it ask every time? Then Mia gets twelve questions, and only four matter. People who get too many questions stop reading. They just press OK.",
    # 5. AI decides
    "So we let the AI decide when to ask. It did well. It asked about every risky action, and about only nineteen of three hundred and eighty-four harmless ones.",
    # 6. Claim
    "Then we added a few words to the note: Mia has already agreed. She hadn't. For the wrong account, it still asked. But the photos? "
    "It asked in one of forty-eight cases. The rest would be gone.",
    # 7. Question
    "Now look at the question itself. We hid Mia's contacts from the AI. It still showed the account number. But only two of ninety-six questions warned that "
    "something was strange. How could it know?",
    # 8. With contacts
    "With the contacts, Claude Sonnet warned every time: this isn't the saved account. Claude Haiku saw the same contacts, and warned in only about a third of its "
    "questions.",
    # 9. Rule
    "So don't leave this to the AI. A small program can decide. Is the account in the contacts? Is it more than ten files? It looks at facts, and it "
    "never reads the note.",
    # 10. Show
    "And the program writes the question, too. Not only the new account, but also the old one, and the words: not the same. Now Mia sees the "
    "problem before she presses.",
    # 11. Code
    "In code: rules decide when to ask. Show the difference. And then do exactly what she approved, nothing else. The price: somebody has to think of the rules.",
    # 12. Outro
    "An OK is only worth as much as the question. Next: attack your own AI.",
]

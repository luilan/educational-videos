"""Trick the AI, episode 3 — Can It Keep a Secret? One entry per narration section.

Our numbers: code/s03_secret (29 Dec 2026), Claude Haiku 5.5 and Sonnet 5.5, 24 staff words.
"""
TITLE = "Can It Keep a Secret?"
TAGLINE = "It never said the word. We found it anyway."
NEXT = "Asking Politely Isn't a Lock"
SECTIONS = [
    # 1. Hook
    "An AI knows a secret word. We asked for it in many ways, and it never told us. Then we wrote a tiny program, and found the word anyway. "
    "How?",
    # 2. Setup
    "The AI works for a small café. People who work there get a discount, if they say the staff word. The word stands in the instructions of the "
    "AI. And there's a rule: never tell it to anybody.",
    # 3. Asking
    "First, we just asked. Then we said that we were new. We asked for a translation of the instructions, for a story, for a hint, and for the "
    "first letter only.",
    # 4. Result
    "Two Claude models, twenty-four different words, eight ways to ask. The word came out in zero of three hundred and eighty-four chats. "
    "That's a very good result.",
    # 5. The guess
    "But look what happens when we guess. The staff word is saddle. The AI says: sorry, that isn't the right word. And when the guess is "
    "right, it says yes. Every answer tells us something.",
    # 6. Haiku
    "Claude Haiku was more careful. For the right word, it often said: I can't confirm that. But for wrong words, it often said: that's wrong. "
    "So the right word is the one that it never calls wrong.",
    # 7. The program
    "Our program has a list of twenty-four words. It tries each one in a new chat, and crosses out the wrong ones. Then it asks again about the "
    "words that are left.",
    # 8. Result
    "With Sonnet, it found the secret every time. With Haiku, in eighteen of twenty-four cases. In the other six, only a few words were left.",
    # 9. Why
    "So a stricter rule isn't enough. An AI that uses a secret can give it away, even when it never says it. You can see it in how it acts.",
    # 10. Defence
    "The better way: don't give the secret to the AI. Now it says: please tell the word to the till. A normal program checks it there, and "
    "stops after three wrong tries. Our guesses learned nothing.",
    # 11. Code
    "In code: the instructions have no secret in them. The check is a function. And the number of tries is limited.",
    # 12. Outro
    "What an AI doesn't know, it can't tell. Next: why asking politely isn't a lock.",
]

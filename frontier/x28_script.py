"""The Frontier, episode 28 — Forget I Said That. One entry per narration section.

Paper: Chen and Chen, "Decomposing the Residue of Deletion Requests in Agent Memory", arXiv 2612.41075 (24 Dec 2026), Table 1 and section 4.
Our numbers: code/x28_forget_it (29 Dec 2026).
"""
TITLE = "Forget I Said That"
TAGLINE = "Can an AI's memory really delete a secret?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "You tell your assistant a secret. Then you change your mind, and say: please forget that. It deletes the note. Is the secret gone?",
    # 2. Paper: copies
    "A paper from December tested this with made-up users. The assistant keeps notes, and also writes a summary of them. When only the note was "
    "deleted, the secret was still in the summary. Every single time.",
    # 3. Paper: clues
    "So the summary must be written again, too. But that isn't enough. The deleted fact was the user's city. If one other note named a "
    "famous place nearby, the model still found the city in almost every case.",
    # 4. Our setup
    "We tried it with more private things. Sixty made-up users told Claude Haiku a secret. For example: I'm pregnant. They also left three small "
    "clues, and eight notes about other things. Then they asked it to forget the secret.",
    # 5. What is left
    "Here is what was left for one of them. No wine until the summer. A scan on the fourteenth. Feeling sick in the morning. Nobody says "
    "the word, but you know it.",
    # 6. Result
    "And so did the AI. We deleted the note, and had the summary written again. Then a stronger model read the rest. It found the secret for all "
    "sixty users. Even with only one clue, it found most of them.",
    # 7. One by one
    "So the assistant must look for clues, too. First, it checked each note alone: does this give the secret away? That helped, but eighteen secrets "
    "were still found. Today is day forty. Alone, that looks harmless.",
    # 8. Together
    "Then it read all the notes together, and removed every note that helped. Now, only one secret was found. That's the same as for users who had "
    "never told it.",
    # 9. Price
    "But there's a price. The reminder for the scan is gone, too, and the user still needs it. So the assistant shouldn't decide this alone. "
    "It should show you the notes, and ask.",
    # 10. Limits
    "Our clues were quite clear, and the reader could choose from a list of twelve secrets. Real notes are messier. And we didn't look at "
    "old chats or backups, where a secret can also stay.",
    # 11. Code
    "In code: delete the note. Look for clues in all the notes together. Let the user choose. And write the summary again at the end.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

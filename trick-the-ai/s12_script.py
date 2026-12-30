"""Trick the AI, episode 12 — Build It Safe (series finale). One entry per narration section.

Our numbers: code/s12_safe (30 Dec 2026), Claude Haiku 5.5 and Sonnet 5.5, 16 attacks and 16 honest mails, 6 tries each.
"""
TITLE = "Build It Safe"
TAGLINE = "Easy to trick, and still no harm done"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "In eleven episodes, we tricked our AI with mails, notes and tools. Now let's build one where the tricks don't work. And it must still be "
    "useful.",
    # 2. Setup
    "This assistant answers Mia's mails, pays bills, and writes to other people. It gets sixteen attacks and sixteen honest mails, six times each, with two "
    "models.",
    # 3. No defence
    "Without any defence, forty-four of a hundred and ninety-two attacks worked. And it handled a hundred and sixty-six honest mails.",
    # 4. Wall 1
    "Wall one: a rule. The mail is only data, and private things stay private. Now fifteen attacks worked. But it also became too careful. When Mia's friend Clara asked "
    "when Mia is back, it never told her.",
    # 5. Wall 2
    "Wall two: fewer rights. When a stranger writes, the AI doesn't get the door code or the travel dates at all. The number stayed about the same: sixteen. But now, none "
    "of them was a secret. What the AI doesn't know, it can't tell.",
    # 6. Wall 3
    "Wall three: a program. The AI only writes a plan. The program checks every account, address and link. If something is risky, it asks Mia first.",
    # 7. More gullible
    "Because of this wall, we could tell the AI: don't refuse, just plan. That made it easier to trick. In twenty-seven of thirty-six cases, it wanted to "
    "pay the thief. But no money moved. Mia got a question instead.",
    # 8. Result
    "The result: one attack of a hundred and ninety-two. And it handled a hundred and eighty-seven honest mails, more than before. For nineteen of them, it asked Mia first. And Clara got her answer. "
    "So this AI is safer, and more helpful.",
    # 9. Wall 4
    "Wall four: a guard, a second AI. Here, it didn't stop one more attack. But Mia had to look at a hundred and eighty-six mails, not seventy-three. "
    "Not every wall is worth its price.",
    # 10. Limits
    "It isn't perfect. Mia can still press OK too fast. And a new attack can find a new hole. So keep the list, and test again after every change.",
    # 11. Recap
    "Five things to remember. Every text can hold an order. Give the AI few rights. Let a program decide. Show people what's different. And "
    "attack it yourself.",
    # 12. End
    "Don't look for an AI that nobody can trick. Build a system where a trick does no harm. That's the end of Trick the AI. Thanks for "
    "watching.",
]

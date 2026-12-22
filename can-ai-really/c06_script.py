"""Can AI Really…?, episode 6 — Can AI Really Write Code? One entry per narration section.

Our test: code/c06_code (22 Dec 2026): 20 spreadsheet requests, three chats each with Claude Haiku 5.5, run in LibreOffice.
Studies and results: SWE-bench, arXiv 2310.06770 (Oct 2023; Claude 2 solved 1.96% of 2,294 real issues); Vals AI, SWE-bench
Verified, 1 Sep 2026 (Claude Opus 5, 97.0% of a checked set of 500); OpenAI, "Why SWE-bench Verified no longer measures frontier
coding capabilities", 23 Feb 2026; METR, "Many SWE-bench-passing PRs would not be merged into main", 10 Mar 2026 (four
maintainers, 296 AI fixes, models up to late 2025; roughly half would not be merged, after adjusting for the 68% of human fixes
that the same people accepted).
"""
TITLE = "Can AI Really Write Code?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really See and Hear?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "Some people say software will soon write itself. Others say AI code falls apart as soon as you use it. Who is right?",
    # 2. The famous test
    "Code is a list of instructions for a computer. One famous test takes real problems from real programs, and asks AI to fix "
    "them. In 2023, the best AI fixed two percent. In 2026, ninety-seven percent.",
    # 3. The catch
    "But those problems are public. In 2026, OpenAI checked the leading models, and every one of them had already seen some of "
    "the test. So OpenAI stopped using it.",
    # 4. Passing is not enough
    "And passing a test isn't everything. Researchers showed AI fixes that had passed to the people who look after those "
    "programs. They would have turned down about half.",
    # 5. Our test
    "What about the rest of us? The smallest program most people use is a spreadsheet formula. We asked Claude Haiku for "
    "twenty, in plain words, three times each. We tried all sixty in a real spreadsheet. All sixty worked.",
    # 6. Awkward sheets
    "Then we made each sheet a little awkward, like real life. A night shift. A missing date. Now, seven of the sixty gave a "
    "wrong answer.",
    # 7. One example
    "Look at this one. The paid amounts add up to two hundred and twenty. The formula says one hundred. One amount was stored as "
    "text, so it was skipped. The spreadsheet showed no error. Two of the seven replies had warned us. Five had not.",
    # 8. Tell it
    "So we asked again, and this time we said what was odd in our sheet. Fifty-nine out of sixty were right. It could do it. It "
    "just didn't know.",
    # 9. Verdict
    "Our verdict: yes, AI can write code. But software doesn't write itself yet. Someone still has to say what it should do, and "
    "check that it does.",
    # 10. Try it
    "Try it yourself. Ask a chatbot for a formula you need. Test it on a row where you already know the answer. Then test it on "
    "the strangest row you have.",
]

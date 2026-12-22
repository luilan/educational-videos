"""Can AI Really…?, episode 14 — Can AI Really Keep Getting Better? One entry per narration section.

Our test: code/c14_better (22 Dec 2026: 100 clocks we drew, each shown once; at most one minute off counts as correct. Claude Haiku 4.5,
from Oct 2025: 3 of 100; Claude Haiku 5.5: 98 of 100; Claude Opus 5.5: 100 of 100).
Sources: ClockBench (The Decoder, 14 Sept 2025: best model 13.3%, people 89.1%; Stanford AI Index 2026: GPT-5.4 High 50.6% in March 2026;
clockbench.ai leaderboard, read 22 Dec 2026: best model 87.8%, average person 90.7%); Epoch AI, 1 Sept 2026 (best score on its index up 14
points a year since the first reasoning models in Sept 2024, 6 a year for non-reasoning models); OpenAI, 23 Feb 2026 (SWE-bench Verified:
59.4% of 138 audited problems had faulty tests or descriptions; every frontier model tested had seen some problems or solutions); Epoch AI,
16 Apr 2026 (three of four metrics sped up, all in programming and maths, where answers are easy to check); Stanford AI Index 2026 (best
team in the 2025 BEHAVIOR Challenge, simulated homes: 12.4% of household tasks fully done); Ge, Bastani and Bastani, arXiv 2602.04836, Feb
2026 (a plateau soon is plausible); METR, 20 Nov 2026 ("moderate evidence against a general deceleration"); Epoch AI, Trends in AI, 5 Nov
2026 (training cost up 3.5 times a year); Epoch AI, 20 Aug 2024 (power likely to be the first limit).
"""
TITLE = "Can AI Really Keep Getting Better?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Be Dangerous?"
SPEED = 0.9
SECTIONS = [
    # 1. Clock
    "What time is it on this clock? Easy, right? Last year, this question was too hard for almost every AI. Let's see what happened since.",
    # 2. ClockBench
    "There is a public test with difficult clocks. In September 2025, the best AI got thirteen percent right. In March 2026, fifty-one "
    "percent. In December, eighty-eight. That is almost as good as the average person.",
    # 3. Our test
    "We tried it too. We drew one hundred new clocks, and showed them to two small chatbots from the same company. The one from last year "
    "read three correctly. The new one read ninety-eight.",
    # 4. All tests
    "And it's not only clocks. The research group Epoch combines many tests into one score. Since late 2024, the best score has grown by "
    "fourteen points a year. The older kind of model gained six.",
    # 5. Broken test
    "But be careful with records. OpenAI looked closely at a famous programming test. It checked one hundred and thirty-eight problems "
    "that its AI often failed. More than half of them were faulty.",
    # 6. Seen the exam
    "It also found that every top model had already seen some of the problems or the answers in its training. So a higher score can mean "
    "a better student, or a student who has seen the exam.",
    # 7. Uneven
    "Progress is also uneven. The clearest jumps are in programming and maths, where a computer can check the answer. In a contest with "
    "simulated homes, the best robot software completed only twelve percent of the household tasks.",
    # 8. Slowing down?
    "So is it slowing down? In February, three researchers argued that the curve could soon become flat. In November, another group, METR, "
    "measured again. It found no general slowdown so far.",
    # 9. Limits
    "But nothing grows forever. The cost of training a top model has been rising three and a half times a year. It also takes huge amounts "
    "of electricity. New ideas could help, but nobody can put them on a calendar.",
    # 10. Verdict
    "Our verdict: we don't know yet. AI is still getting better, and quickly. But a line that went up until today doesn't tell you "
    "where it goes tomorrow.",
    # 11. Try it
    "Try it yourself. Find a headline about a new AI record. What did the test measure? Who ran it? And could the AI have seen the "
    "answers before?",
]

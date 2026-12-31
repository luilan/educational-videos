"""Classic Machine Learning, episode 14 — The Whole Scoreboard (finale). One entry per narration section.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0. Our numbers: code/b14_scoreboard/results.json and why.json (31 Dec 2026).
"""
TITLE = "The Whole Scoreboard"
TAGLINE = "Eight closed weeks, opened once"
NEXT = None  # series finale
SECTIONS = [
    # 1. Hook
    "This is the finale. We've built many methods, and we've kept eight weeks of bikes closed until now. Today we open them. Which method wins?",
    # 2. Rules
    "First, the rules. We wrote down every method and every setting, and put the plan online. Only then did we open the weeks. All methods learn from everything before.",
    # 3. Expectation
    "On the old test weeks, the simple guess was wrong by fifty-eight bikes. The line by forty-eight, boosting by forty-five, the forest by forty-one. And forest and network together by thirty-nine. So we expected this pair to win.",
    # 4. Closed weeks
    "Now the closed weeks. The simple guess: a hundred and eight. The line: sixty-eight. The pair: fifty-eight. The forest: fifty-eight. Boosting: fifty-seven. These three are level now, and everybody got worse.",
    # 5. The winner
    "And the big language model, that only reads two weeks as text? Thirty-five. It wins, and it's not even close.",
    # 6. Weeks
    "Why? Look at the weeks. In most of them, the forest keeps up. But in three weeks, it's far off. One is the week of Thanksgiving. The other two are the weeks around Christmas.",
    # 7. Thanksgiving
    "This is Thanksgiving. For the forest, it's just a free day, so it expects many bikes. But most of them stayed where they were. The language model expects far fewer, and comes closer. The table never says holiday. It seems to know the calendar.",
    # 8. Date test
    "Let's test this. We hide the month and the day number. Now it can't know which days these are, and its error jumps from thirty-five to fifty-three. That's almost as bad as our own methods.",
    # 9. Memory
    "Or does it remember this public table? We multiply all known bikes by one point seven again, and the error stays at thirty-six. So it doesn't just repeat numbers. But we can't be sure that it has never seen them.",
    # 10. Help
    "Can we help our own methods? We add one column: is it a holiday time? The network gets much better, from sixty-two to fifty-one. The forest hardly changes. And the known hours contain only one Christmas, so there's little to learn from.",
    # 11. Which one
    "So, which one would you use? Start with the simple guess. The line is small and easy to read. Forest and boosting need little work. And a language model can help when knowledge about the world counts. Here, it costs four cents a day.",
    # 12. End
    "Three things to remember. Always compare with a simple guess. Test on later weeks, not on random rows. And keep one test closed until the end. That was Classic Machine Learning. Thanks for watching.",
]

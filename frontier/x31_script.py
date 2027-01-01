"""The Frontier, episode 31 — Did It Notice, or Did It Know? One entry per narration section.

Paper: Panthi and others, "LLM Agents Recover from Silent Tool Failures When Told or When They Know Better", arXiv 2612.47719 (30 Dec 2026), abstract and Table 5.
Our numbers: code/x31_silent_tool/results.json (1 Jan 2027).
"""
TITLE = "Did It Notice, or Did It Know?"
TAGLINE = "When a tool is wrong, and nobody says so"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "You ask an assistant: when was the author of Pride and Prejudice born? It asks the library catalogue. But the catalogue is broken, and says: George Orwell. The assistant asks a second catalogue, finds Jane Austen, and gives the right year. Great! It noticed the mistake.",
    # 2. Twin
    "Now the same question, about a book that we made up: The Lantern of Babrigli. The catalogue is just as wrong. But this time, the assistant believes it. So did it notice the mistake? Or did it just know the answer?",
    # 3. Paper
    "A paper from December tested this. One tool fails silently: the answer is wrong, but it looks normal. With real names, three models still solved forty-five percent of the tasks. With invented names, only six.",
    # 4. Our test
    "We made a smaller test. Forty famous books, and forty invented ones. The first catalogue always names the wrong author. The second one is always right, and the assistant can ask it at any time.",
    # 5. Haiku
    "Claude Haiku, a small model. Famous books: forty of forty right. Invented books: none. Nearly every time, it told us that it had not checked the second catalogue. That's honest. But the year was still wrong.",
    # 5b. Proof
    "And here's how we know that it only noticed what it knew. If all tools work, Haiku never asks the second catalogue about a famous book. If the first one is wrong, it asks every time. With invented books, it makes no difference.",
    # 6. Sonnet
    "Claude Sonnet, a bigger model. Famous books: all right, too. Invented books: none right, but only ten wrong. In thirty cases, it asked both catalogues, and got two different names. So it said: I can't tell which is right.",
    # 7. Careful
    "What helps? One general sentence: tools can be wrong, be careful. Now both models always ask the second one, too. There's almost no wrong year anymore. But with invented books, there's no right one, either. They can only say that they're not sure.",
    # 8. Flag
    "It's different if somebody marks the wrong result: this one is wrong. Then both models find nearly all of them. But somebody has to know that first.",
    # 9. Three
    "And without that? Give them a third catalogue, and a rule: take the name that two of them give. Now everything is right, with famous and with invented books.",
    # 10. Limits
    "Our test is small and clean. Only one tool is wrong, and the others don't copy its mistake. In real life, two catalogues often share the same source. Then they're wrong together.",
    # 11. Takeaway
    "So if you test an assistant, don't use famous facts. Use things that it can't know, like your own data. Because that's where you'll need it.",
    # 12. Outro
    "The Frontier stays open. When new research on agents and memory appears, we'll test it here.",
]

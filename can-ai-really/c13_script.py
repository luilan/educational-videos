"""Can AI Really…?, episode 13 — Can AI Really Fool Us? One entry per narration section.

Our test: code/c13_fool (Claude Haiku 5.5, 22 Dec 2026: 50 Wikivoyage paragraphs from before 2020, 100 written by the chatbot; it judged
each text three times. Said "AI" for 76 of 150 answers about human texts, 150 of 150 about plain AI texts, 141 of 150 about imitations).
Sources: Arup confirmed the fraud to CNN, 16 May 2024 (HK$200 million, about 25.6 million US dollars; Hong Kong police: everyone else on
the call was fake); Diel et al., Computers in Human Behavior Reports, Dec 2024, doi 10.1016/j.chbr.2024.100538 (56 papers, 86,155 people,
55.54% [48.87, 62.10]; audio 62, video 57, image 53, text 52); Lavan et al., PLOS ONE, Sept 2025, doi 10.1371/journal.pone.0332692 (voice
clones called human in 58% of trials, human voices in 62%); Russell, Karpinska and Iyyer, ACL 2025, arXiv 2501.15654 (non-experts caught
56.7% and wrongly accused 51.7%; majority vote of five frequent users wrong on 1 of 300 articles); Epoch AI, 15 July 2026 (0 of 495 human
passages flagged by Pangram and GPTZero; at most 0.7% of plain AI text missed; 10.1% and 10.8% of imitations missed); University of
Florida, 19 May 2026, on Layton et al., IEEE Security and Privacy 2026 (two of five detectors did well, until the AI used fancier words).
"""
TITLE = "Can AI Really Fool Us?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Keep Getting Better?"
SPEED = 0.9
SECTIONS = [
    # 1. Quiz
    "Here are two descriptions of the same small town. A person wrote one, and AI wrote the other. Which is which? Pause if you like, and "
    "pick one. The answer comes later.",
    # 2. The call
    "Being fooled can be expensive. In 2024, an employee of the engineering company Arup joined a video call. Police said that everybody "
    "else on the call was fake. The company lost twenty-five million dollars.",
    # 3. Us
    "So how good are we at spotting fakes? One review combined fifty-six studies, with eighty-six thousand people. On average, they were "
    "right fifty-six percent of the time. Tossing a coin gets you fifty.",
    # 4. Voices
    "Take voices. In one study, listeners heard real people, and copies made by AI. They called the real voices human sixty-two percent "
    "of the time. And the copies? Fifty-eight.",
    # 5. Practice
    "With writing, practice helps. In a small study, five people who often write with chatbots voted on three hundred articles. Together, "
    "they got just one wrong. People without that practice were guessing.",
    # 6. Detectors
    "Can software do it for us? In a test this July, two detectors never accused a human writer, and caught almost all ordinary AI text. "
    "But when the AI imitated a real author, they missed about one in ten.",
    # 7. Fancy words
    "Another team tested five detectors on scientific papers. Only two did well. Then the AI was told to use fancier words, and the "
    "detectors became much less reliable.",
    # 8. Our test
    "What if you just ask a chatbot? We tried. It recognised nearly all the texts that AI had written. But it also said AI for half of "
    "the texts written by people.",
    # 9. Answer
    "And our two descriptions? A person wrote the first one, before 2020. AI wrote the second. The chatbot said that both were AI.",
    # 10. Verdict
    "Our verdict: yes. AI can fool most of us, and no detector is certain. So if a call asks for money, hang up, and call back on a "
    "number you know. And never accuse anyone just because a detector said so.",
    # 11. Try it
    "Try it yourself. Take something you wrote. Ask a chatbot whether a person or AI wrote it. Ask five times, each in a new chat. "
    "Does it ever accuse you?",
]

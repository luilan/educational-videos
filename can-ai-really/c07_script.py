"""Can AI Really…?, episode 7 — Can AI Really See and Hear? One entry per narration section.

Our test: code/c07_see (22 Dec 2026): 30 pictures and 20 puzzles that we drew, three chats each with Claude Haiku 5.5.
Studies and results: "Vision Language Models are Biased", arXiv 2505.23941 (May 2025; five models, 17.05% on average on changed
pictures, 100% on the originals) and its website, new results of Oct 2026 (GPT-6 Astra 84.10%); ClockBench (2025 launch: best AI
13.3%; clockbench.ai read on 22 Dec 2026: Claude Fable 5.2 Max 87.8%, average human 90.7%); Video-MME-v2, arXiv 2604.05015,
Apr 2026 (800 videos, 3,200 questions, average accuracy with sound: people 94.9%, Gemini 3 Pro 66.1%); IBM Granite Speech 4.1 2B
NAR model card, Apr 2026 (words wrong: LibriSpeech clean 1.29%, AMI headsets 7.91%, AMI one distant microphone 19.59%); Koenecke
et al., PNAS 2020 (five companies' systems, 42 white and 73 Black speakers in the US: 0.19 and 0.35).
"""
TITLE = "Can AI Really See and Hear?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Be Creative?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "Show a chatbot a photo, and it describes it in seconds. But you may have heard that it can't even count the legs on a dog. "
    "Is that still true?",
    # 2. Where that comes from
    "In 2025, researchers took well-known things and changed them. A dog with five legs. A flag with an extra stripe. Leading AI "
    "models were right only seventeen times in a hundred. Mostly, they gave the usual number.",
    # 3. Now
    "In 2026, the same researchers tried a newer model. Eighty-four. Reading clocks changed too. In 2025, the best AI got "
    "thirteen percent right. Now it's eighty-eight. The average person gets ninety-one.",
    # 4. Our test
    "We tried it ourselves. We drew ten familiar things, first the usual way, then with something extra. And we scattered apples, "
    "up to forty-six of them. Claude Haiku got eighty-seven out of ninety right.",
    # 5. The miss
    "All three misses were this guitar. It has seven strings. Claude said six, every time. Once, it added that six is the "
    "standard number for a guitar. It seems to have seen what it expected.",
    # 6. Puzzles
    "Then we tried puzzles. This clock shows eleven thirty-nine. Claude said seven fifty-eight, three times. It mixed up the "
    "hands. And when we asked it to follow a line through a tangle, it got twenty-two out of thirty.",
    # 7. Video
    "Video is harder still. In a 2026 test with eight hundred videos, people got ninety-five percent of the questions right. The "
    "best AI got sixty-six.",
    # 8. Hearing
    "And hearing? One 2026 system gets about one word in a hundred wrong when someone reads a book aloud. In a real meeting, with "
    "headsets, eight. With one microphone in the room, twenty.",
    # 9. Not equally
    "It may not hear everyone equally well, either. In 2020, a study in the United States tested five big companies. They got "
    "nineteen words in a hundred wrong for white speakers, and thirty-five for Black speakers.",
    # 10. Verdict
    "Our verdict: partly. AI sees far better than it did a year ago, and it hears clear speech well. But it can still miss what "
    "is really there.",
    # 11. Try it
    "Try it yourself. Take a photo of a full shelf or drawer. Ask a chatbot how many of one thing there are. Then count them "
    "yourself.",
]

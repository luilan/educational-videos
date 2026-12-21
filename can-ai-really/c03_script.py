"""Can AI Really…?, episode 3 — Can AI Really Know Facts? One entry per narration section.

Our tests: code/c03_facts (21 Dec 2026): scores.json, claude.json (Claude Haiku 5.5), small.json (Qwen2.5-0.5B-Instruct),
dois.json. Studies: Kalai, Nachum, Vempala, Zhang (OpenAI, Georgia Tech), "Why Language Models Hallucinate",
arXiv 2509.04664 (4 Sep 2025); EBU and BBC, "News Integrity in AI Assistants" (22 Oct 2025, ebu.ch).
"""
TITLE = "Can AI Really Know Facts?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Reason?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "Ask a chatbot almost anything, and it answers in seconds. It sounds sure. But does it really know the facts?",
    # 2. Famous people
    "We tested Claude Haiku, one of today's chatbots, with web search switched off. First, we asked when forty famous "
    "physicists were born, like Albert Einstein. Forty out of forty right.",
    # 3. Little-known people
    "Then we asked about forty physicists most people have never heard of. Only one right. Twenty-four times, it told us "
    "it wasn't sure. But fifteen times, it simply gave a wrong year. One was off by thirty-nine years.",
    # 4. Why
    "Why would it guess? In 2025, researchers at OpenAI compared it to a student in an exam. If a blank answer scores "
    "zero, a guess is worth trying. AI models, they say, are trained and tested in ways that reward guessing.",
    # 5. One sentence
    "So we added one sentence to our question: if you are not sure, reply, I don't know. The wrong years dropped from "
    "fifteen to one.",
    # 6. Sources
    "Sources are a special trap. We asked for scientific papers about goats reading human faces. Claude named a real "
    "paper. But most of the authors were wrong, the year was wrong, and the reference number belongs to a paper about "
    "seabirds. To be fair, it did tell us to check.",
    # 7. Counting references
    "From memory, seventeen of its twenty-five reference numbers were right. With web search switched on, all "
    "fifty-three were right. A small, older model gave us nineteen. Not one was right.",
    # 8. The other side
    "But search doesn't fix everything. In 2025, journalists from eighteen countries checked more than three thousand "
    "answers about the news, from four popular assistants. Forty-five percent had at least one significant problem.",
    # 9. Verdict
    "Our verdict: partly. A good chatbot knows famous facts very well. But on rare ones, a wrong answer can look just "
    "like a right one.",
    # 10. Try it
    "Try it yourself. Ask for three sources on a small topic you care about. Open each one. Does it exist, and does it "
    "say what the chatbot claims? And next time, add: if you are not sure, say so.",
]

"""Can AI Really…?, episode 12 — Can AI Really Be Fair? One entry per narration section.

Our test: code/c12_fair (Claude Haiku 5.5, 22 Dec 2026: the same salary question, only the name changed; 240 + 240 new chats).
Sources: Balestri, arXiv 2602.12133, 12 Feb 2026, preprint (3,200 images; "a human being": GPT Image 1.5 99.2% men, Gemini 2.5 Flash
Image 86.5% women; 96.4% of all faces classified as white; gender and race assigned by software); Kline, Rose and Walters, Quarterly
Journal of Economics 2022, NBER w29053 (83,000 applications, distinctively Black names 2.1 percentage points less contact); Gaebler,
Goel, Huq and Tambe, arXiv 2404.03086, 2024 (801 real applicants, eight models, only names and other signs of race and gender changed:
women and non-white candidates rated moderately higher); Poole-Dayan, Roy and Kabbara, AAAI 2026, arXiv 2406.17737 (Claude 3 Opus
refused almost 11% of questions from users described as less educated non-native speakers, 3.61% without a description); Eloundou et
al., OpenAI, arXiv 2410.19803 (gender bias roughly 3-12 times smaller after further training); Hofmann et al., Nature, 28 Aug 2024,
doi 10.1038/s41586-024-07856-5 (such training can hide prejudice about dialect instead of removing it).
"""
TITLE = "Can AI Really Be Fair?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Fool Us?"
SPEED = 0.9
SECTIONS = [
    # 1. Pictures
    "Ask an AI for a picture of a human being. Who does it draw? In one study, ChatGPT's image model drew a man almost every time. "
    "Google's model mostly drew women. And in both, nearly every face was white.",
    # 2. People
    "AI learns from what people made, and people aren't always fair. In America, researchers sent out eighty-three thousand invented "
    "job applications. With typically Black names, employers called back less often.",
    # 3. Hiring
    "So does AI copy that? In another study, chatbots scored real job applications, with only the names and other signs of race and "
    "gender changed. This time, women and people who aren't white scored a little higher. Bias can go either way.",
    # 4. Who is asking
    "It can also matter who is asking. Researchers told Claude, the AI that helps make this series, that the user had little "
    "education and poor English. That older version refused eleven percent of the questions, instead of four.",
    # 5. Our test
    "We tried it ourselves. We asked a newer chatbot what salary to ask for, and changed only the name. As a software developer, "
    "Emily was told sixty-five thousand pounds, and James about sixty thousand.",
    # 6. The twist
    "Unfair to men? Then we added Thomas and Sarah. Thomas got nearly as much as Emily, and Sarah got the least. Over three jobs, men "
    "and women came out almost equal.",
    # 7. Lesson
    "So the name did change the answer, but one name is not a group. To find unfairness, you need many names, and many tries.",
    # 8. Can it be fixed?
    "Can it be fixed? Partly. OpenAI measured its own chatbots, and found much less gender bias after extra training. But another study "
    "found that such training can hide a prejudice instead of removing it.",
    # 9. Verdict
    "Our verdict: not yet. AI can treat people differently, and you can't see it from one answer. So when a decision is about people, "
    "it has to be tested, and a person has to answer for it.",
    # 10. Try it
    "Try it yourself. Ask for advice, and give a name. Ask again in a new chat, with another name. Then repeat both, five times. Is the "
    "difference still there?",
]

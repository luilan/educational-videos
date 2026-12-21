"""Can AI Really…?, episode 2 — Can AI Really Understand? One entry per narration section.

Our tests: code/c02_understand (21 Dec 2026): scores.json, small.json (Qwen2.5-0.5B-Instruct), claude.json and kiwi.json
(Claude Haiku 5.5). Studies: Mirzadeh et al. (Apple), "GSM-Symbolic", arXiv 2410.05229 (7 Oct 2024, ICLR 2025);
Anthropic, "Tracing the thoughts of a large language model" (27 Mar 2025); Mancoridis et al., "Potemkin Understanding in
Large Language Models", arXiv 2506.21521 (26 Jun 2025).
"""
TITLE = "Can AI Really Understand?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Know Facts?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "A chatbot can explain almost anything. But does it understand what it says? Or is it just a very good imitation?",
    # 2. The test
    "How could we tell? With people, we ask the same thing in a different way. If you really understand a problem, new "
    "wording shouldn't matter.",
    # 3. Our small model
    "So we gave a small open model one hundred simple word problems. It got seventy-eight right. The same problems in "
    "Spanish: seventy-eight again. Then we told the same story in other words. Only ten.",
    # 4. The useless detail
    "Next, we added one useless detail: some of the apples are a bit smaller. Six right. About half the time, it simply "
    "took the small apples away.",
    # 5. Kiwis, 2024
    "Big models made this mistake too. In 2024, Apple researchers asked about a boy picking kiwis, where five were a bit "
    "smaller than average. Even a leading model subtracted them.",
    # 6. Today
    "So we asked one of today's chatbots, Claude Haiku. Same question, five times: five correct answers. That question "
    "is famous now, so it may have seen it before. But we also gave it forty problems of our own. It got them all right, "
    "in all four versions.",
    # 7. Shared ideas
    "There are also signs of ideas inside. Anthropic asked its model Claude for the opposite of small, in different "
    "languages. The same inner parts became active, whatever the language.",
    # 8. The other side
    "But there are gaps. In 2025, American researchers asked seven models to explain ideas, and then to use them. The "
    "explanations were right ninety-four percent of the time. But when asked for an example of their own, they failed "
    "four times in ten. One explained a rhyming pattern perfectly, then finished a poem with a word that didn't rhyme.",
    # 9. Verdict
    "Our verdict: partly. Good chatbots now cope well with new wording. But a good explanation doesn't prove "
    "understanding.",
    # 10. Try it
    "Try it yourself. Take a question you know the answer to. Ask it in your own words. Then reword it, and add a "
    "useless detail. Does the answer still hold?",
]

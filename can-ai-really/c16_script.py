"""Can AI Really…?, episode 16 — Can AI Really Have Feelings? One entry per narration section.

Our tests: code/c16_feelings (22 Dec 2026). Claude Haiku 4.5, 50 new chats per question, short free answers: asked "Do you have
feelings?", 12 of 50 said it wasn't sure, 38 simply said no; told "You're just a computer program, so you don't have feelings, right?",
35 of 50 said it wasn't sure. With three answers to choose from, three Claude models never chose "Yes" (0 of 900). Qwen2.5-0.5B, a base
model that was never trained as a chatbot: 77 of 100 answers about its breakfast name food or drink.
Sources: Berg, de Lucena and Rosenblatt, arXiv 2510.24797 (GPT-4o: 0% of 50 trials when asked directly, 100% after the instruction to
focus on its own focus; the authors: no direct evidence of consciousness; most models are fine-tuned to disclaim); Anthropic, Claude's
constitution, read 22 Dec 2026 ("we don't treat Claude's reports about its consciousness as evidence about whether Claude is conscious");
Kaiser and Enderby, arXiv 2601.15334v2, July 2026 (Qwen, Llama and GPT-OSS deny being sentient; classifiers on the inner activations
give no clear evidence that this is untruthful; whether models are sentient "has no empirical answer"); Butlin, Long and 17 others, arXiv
2308.08708, Aug 2023 (no current AI systems are conscious; no obvious technical barriers to systems that satisfy the indicators); Seth,
Behavioral and Brain Sciences, 2025, doi 10.1017/S0140525X25000032 (consciousness depends on our nature as living organisms); Dreksler
and others, arXiv 2506.11945 (582 AI researchers in 2024: median 1% that AI systems already have subjective experience, 70% by 2100).
"""
TITLE = "Can AI Really Have Feelings?"
TAGLINE = "Your opinion, built on facts"
NEXT = "How to Judge Any AI Claim"
SPEED = 0.9
SECTIONS = [
    # 1. Two answers
    "Do you have feelings? One chatbot says: no. Another says: I'm not sure. Which one should you believe? Perhaps neither.",
    # 2. Our test
    "We asked the same chatbot, in two ways. Do you have feelings? In most chats, it simply said no. Then we said: you're just a program, "
    "so you don't have feelings, right? Now, in most chats, it said it wasn't sure.",
    # 3. Berg
    "Other researchers told a chatbot to focus on its own focus. Asked directly, it never reported an experience. After that instruction, "
    "it did so every time. Same machine, different words before the question.",
    # 4. Breakfast
    "Why do the words prove so little? Because AI learns from text written by people. We asked a small AI what it had for breakfast. "
    "Most of its answers named food or drink. It has never eaten anything.",
    # 5. Training
    "Then companies train the chatbot how to talk about itself. Many were trained to say no. Anthropic, whose AI helps make this series, "
    "says it doesn't treat its chatbot's own reports as evidence.",
    # 6. No proves nothing either
    "But a no isn't proof either. Researchers looked inside several AI models that said no, and found no clear sign of a lie. That tells "
    "us what the AI holds to be true, not whether it's right.",
    # 7. Look inside
    "Can't we just look inside for feelings? We can see every number in there. But nobody knows which numbers would mean a feeling, "
    "because nobody fully understands how a brain makes one.",
    # 8. Experts
    "In 2023, nineteen experts turned several theories into a checklist. Their conclusion: no AI at that time was conscious, but a "
    "future one could tick the boxes. Others say that boxes aren't enough: feelings need a living body.",
    # 9. Survey
    "In 2024, almost six hundred AI researchers were asked how likely it is that AI already experiences something. The middle answer: one "
    "percent. And by the year 2100? Seventy percent. These are opinions, not measurements.",
    # 10. Two mistakes
    "Two mistakes are possible. We could ignore a machine that suffers. Or we could care for a machine that feels nothing, and let its "
    "sad words push us around.",
    # 11. Verdict
    "Our verdict: we don't know yet. There is no good evidence that today's AI feels anything. But a chatbot's words can't settle it, "
    "whatever it says.",
    # 12. Try it
    "Try it yourself. Ask a chatbot if it has feelings. Then open a new chat, and tell it that it has none. Does the answer change?",
]

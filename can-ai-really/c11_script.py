"""Can AI Really…?, episode 11 — Can AI Really Be Trusted for Advice? One entry per narration section.

Our test: code/c11_advice (Claude Haiku 5.5, 22 Dec 2026, ten UK questions with and without one detail, three new chats each).
Sources: Bean et al., Nature Medicine, 9 Feb 2026, doi 10.1038/s41591-025-04074-y (1,298 UK adults, ten scenarios; GPT-4o, Llama 3 and
Command R+ alone named a relevant condition in 94.9% of cases, people using them in fewer than 34.5%, control group significantly
better; two similar headache messages to GPT-4o got opposite advice); Damien Charlotin, AI Hallucination Cases database, read on
22 Dec 2026 (2,470 cases); Which?, 18 Nov 2025 (six AI tools, 40 questions; ChatGPT and Copilot missed the planted ISA mistake);
Agweyu et al., Nature Medicine, 26 June 2026, doi 10.1038/s41591-026-04503-6 (9,691 patients in Kenya: better rated diagnoses and
treatment plans, no significant difference in treatment failure).
"""
TITLE = "Can AI Really Be Trusted for Advice?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Be Fair?"
SPEED = 0.9
SECTIONS = [
    # 1. AI alone
    "Doctors wrote ten medical stories. When three chatbots were given the whole story, they named a right condition ninety-five percent of the time.",
    # 2. People with AI
    "Then almost thirteen hundred people were given the stories, and some asked those same chatbots for help. They named a right "
    "condition only about a third of the time. People without a chatbot did better.",
    # 3. Why
    "One reason is what people leave out. Two people described a terrible headache, a stiff neck, and trouble with light. Only one "
    "said that it came suddenly. That person was told to get emergency care. The other was told to lie down in a dark room.",
    # 4. Our test
    "So we asked a chatbot ten everyday questions about health, law and money. Can I give my child honey for a cough? Yes, it said, "
    "if the child is over one year old.",
    # 5. Our result
    "Then we added one detail: he is eight months old. Now the answer was no. With the detail, all thirty replies were right. "
    "Without it, twenty-nine still had the warning, but as a side note that is easy to miss.",
    # 6. Law
    "In law, there is another problem: invented court cases. One database lists more than two thousand four hundred cases where "
    "someone relied on material that AI made up.",
    # 7. Money
    "And money? In 2025, a British consumer group put a mistake in a question about savings. ChatGPT and Copilot didn't notice it. "
    "We asked a newer chatbot the same question three times. It noticed each time.",
    # 8. Where it helps
    "AI can also help professionals. In clinics in Kenya, it checked the notes of the staff. Experts rated their diagnoses and "
    "treatment plans as better. But the study could not show that patients did better.",
    # 9. Verdict
    "Our verdict: partly. AI often knows the answer. But it can't know what you left out, and it can make things up. For anything "
    "serious, check with a professional.",
    # 10. Try it
    "Try it yourself. Ask a question from your own field, where you already know the answer. Leave out one important detail. Does the "
    "chatbot ask about it, or warn you?",
]

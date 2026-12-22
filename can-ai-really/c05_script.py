"""Can AI Really…?, episode 5 — Can AI Really Do Maths? One entry per narration section.

Our tests: code/c05_maths (21 Dec 2026): scores.json, small.json (Qwen3-4B), haiku.json, long.json (Claude Haiku 5.5).
Studies and results: Google DeepMind, 21 Jul 2025 (35 of 42 points, five of six problems, graded by IMO coordinators);
imo-official.org, 2026 results (666 contestants, seven with 42 points); China Daily, 24 Jul 2026, and the dots team's own page
(dots-note-3.0 by Xiaohongshu, 42 of 42, marked by IMO graders; it could run Python code); Omni Calculator, "The ORCA
Benchmark", arXiv 2511.02589 (Nov 2025; 500 questions, five chatbots, 45 to 63% right; the puppy question is in its appendix).
"""
TITLE = "Can AI Really Do Maths?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Write Code?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "AI has won gold at the world's most famous maths contest for schools. So why do people tell you not to trust it with a "
    "simple sum?",
    # 2. The Olympiad
    "The Maths Olympiad has six very hard problems. In 2025, Google's AI solved five: enough for a gold medal. In 2026, an "
    "AI from China solved all six. Only seven students, out of six hundred and sixty-six, did the same.",
    # 3. Everyday problems
    "Now the other side. In 2025, a company that makes online calculators gave five chatbots five hundred everyday "
    "problems, about money, health, and building. The best one got sixty-three percent right.",
    # 4. In its head
    "How can both be true? Try this in your head. We made a small AI model do the same: answer at once, no working. With "
    "two digits, it was perfect. With three, half right. With five, all wrong. But look: its answers start well, then drift.",
    # 5. On paper
    "Then we let the same model work step by step, like you would on paper. With four digits, it went from one right out of "
    "twenty, to seventeen.",
    # 6. Today's chatbots
    "Many of today's chatbots do this before they reply, on paper you don't see. We gave Claude Haiku a hundred and seventy "
    "sums, some of them shopping lists with sixty prices. It got every one right.",
    # 7. Calculator
    "But paper is not a calculator. With fifteen digits, it made one mistake in ten. It even told us to check it. With a real "
    "calculator, it made none, and wrote about twenty times less.",
    # 8. The right sum
    "And a calculator can't help if it's the wrong sum. Asked how heavy a puppy will grow, one chatbot said twenty-six "
    "pounds. The study's answer was fifty-seven. It had picked the wrong rule.",
    # 9. Verdict
    "Our verdict: yes. At its best, it beats almost all of us. But when a number matters, ask for a calculator, and check that "
    "it's doing the right sum.",
    # 10. Try it
    "Try it yourself. Ask a chatbot to multiply two five-digit numbers. Ask again, and add: use a calculator. Then check both "
    "on your phone.",
]

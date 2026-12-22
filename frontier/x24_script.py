"""The Frontier, episode 24 — Test the Lesson. One entry per narration section.

Paper: Xu, Chen, Hussain, Xu, Hasan, Liu (University of Florida), "Experience Is Not Evidence: Toward Evidence-Governed Memory for Clinical
Diagnostic Agents", arXiv 2612.27408 (16 Dec 2026), Tables I and IV, Figure 2, sections IV, V and VII. Our numbers:
code/x24_test_the_lesson (22 Dec 2026).
"""
TITLE = "Test the Lesson"
TAGLINE = "When should an AI trust its own experience?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An AI agent repairs a machine. The lamp was red, and a new part helped. So it writes down a lesson: red lamp, replace that part. "
    "But was it really the lamp?",
    # 2. Paper
    "A paper from December says: experience is not evidence. Its agent asks simulated patients questions, and then names the illness. "
    "After one thousand cases, it had almost ninety lessons.",
    # 3. Paper's method and result
    "Then every lesson was tested on other patients, with and without the lesson. Only twenty-five were allowed. With no memory, the agent was "
    "right in fifty-five percent of new cases. With all lessons, fifty-six. With only the tested ones, sixty-two.",
    # 4. Our setup
    "We built a small repair shop. Each machine has five signs, but only one of them matters. We gave Claude Haiku fifteen lessons, each "
    "from a single case. Most of them were just luck.",
    # 5. All lessons
    "Without lessons, it was right in thirty-five percent of new repairs. That is guessing. With all fifteen lessons, forty-six. The good "
    "lessons were there, but the bad ones spoke just as loudly.",
    # 6. Two tests
    "So test them. First, a quick test: two other cases, and both must be right. Thirty-four lessons passed, but fourteen of them were useless. "
    "They were lucky again.",
    # 7. Eight tests
    "Now a longer test: eight cases, and at least six must be right. Twenty-seven lessons passed, and only one was useless. With these, the "
    "agent was right in seventy-five percent.",
    # 8. Control
    "Is that only because the list is shorter? No. With equally many lessons, picked at random, it was back at thirty-five.",
    # 9. Twist
    "But here is a surprise. We also showed the agent the forty-eight test cases themselves, without any lessons. It was right in eighty-two "
    "percent. A test can remove a bad lesson, but it can't add a good one that is missing.",
    # 10. Limits
    "The paper has limits too. The patients were simulated, and even tested lessons still caused some wrong answers. This isn't ready for "
    "real patients.",
    # 11. Code
    "In code: try each lesson on other cases, count how often it was right, and keep it only if it passes. And keep the cases, too.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

"""Can AI Really…?, episode 1 — Can AI Really Think? One entry per narration section.

Our tests: code/c01_think (21 Dec 2026): results.json (Qwen2.5-0.5B-Instruct), claude.json (Claude Haiku 5.5).
Studies: Anthropic, "On the Biology of a Large Language Model" and "Tracing the thoughts of a large language model"
(27 Mar 2025); Shojaee et al. (Apple), "The Illusion of Thinking", arXiv 2506.06941 (7 Jun 2025); Lawsen, "Comment on
The Illusion of Thinking", arXiv 2506.09250 (10 Jun 2025).
"""
TITLE = "Can AI Really Think?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Understand?"
SPEED = 0.9
SECTIONS = [
    # 1. The two claims
    "Some people say chatbots think. Others say they only predict the next word. Let's look at what happens inside, and "
    "then you can decide.",
    # 2. One word at a time
    "The sceptics are right about one thing: a chatbot writes one word at a time. We ran a small open model. After "
    "'The cat sat on the', it gives every possible next word a chance. Couch: eight percent. Bed: six. Window: five. One "
    "word is picked, added to the text, and it starts again.",
    # 3. Where the chances come from
    "It learned those chances by reading huge amounts of text and guessing what comes next. Then it was trained further, "
    "to answer questions and be helpful.",
    # 4. Three times
    "Because words are picked by chance, answers can change. We asked Claude for a short story in three separate chats, "
    "and got three different stories. But the capital of France was Paris, every time.",
    # 5. At once
    "So is it just guessing words? Here's a test. We gave our small model two hundred simple word problems, and made it "
    "answer straight away. It got one right.",
    # 6. With working
    "Then we let it write out the steps first. Same model, same problems: a hundred and sixty-three right. It was still "
    "predicting one word at a time. But the steps did real work.",
    # 7. Planning
    "Some of the work is hidden. In 2025, Anthropic looked inside its own model, Claude, as it wrote a rhyme. Before "
    "starting the second line, it had already planned to end on rabbit. When they blocked that idea, it wrote a new "
    "line, ending in habit.",
    # 8. The other side
    "Now the other side. The same year, Apple tested models that reason step by step on puzzles of growing size. Past "
    "a certain size, they collapsed completely. A critic replied that some of those puzzles were impossible, and some "
    "answers were too long to fit. That debate is still open.",
    # 9. What the word means
    "So it depends what you mean by thinking. Working through steps to reach an answer? Yes, and we can measure it. "
    "Having an inner experience, like yours? None of these tests can show that.",
    # 10. Verdict
    "Our verdict: partly. It does more than guess words. But that doesn't make it a mind like yours.",
    # 11. Try it
    "Now try it yourself. Ask any chatbot for a two-sentence story, in three new chats. Then ask for the capital of "
    "France, three times. See what changes, and what doesn't.",
]

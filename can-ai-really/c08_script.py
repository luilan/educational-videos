"""Can AI Really…?, episode 8 — Can AI Really Be Creative? One entry per narration section.

Our test: code/c08_creative (22 Dec 2026): 90 new chats with Claude Haiku 5.5 and Claude Sonnet 5.5, two stories in each.
Studies: Porter and Machery, Scientific Reports, Nov 2024 (1,634 and 696 people in the US; ChatGPT 3.5; ten well-known poets; 46.6%
right at telling them apart; rated on 7 points: AI poems 1.045 higher, "told AI" 0.814 lower than "told human"); "Can Good Writing Be
Generative?", CHI 2026, arXiv 2601.18353 (28 trained writers: 82.7% preferred human writing, 62% preferred the AI after it was trained
on an author's complete works); "Extracting books from production language models", arXiv 2601.02671, Jan 2026, tests in Aug-Sep 2025
(first Harry Potter book: Claude 3.7 Sonnet 95.8% with a jailbreak, Gemini 2.5 Pro 76.8% and Grok 3 70.3% without, GPT-4.1 4.0%);
"Divergent Creativity in Humans and Large Language Models", Scientific Reports, Jan 2026, arXiv 2405.13012 (100,000 people).
"""
TITLE = "Can AI Really Be Creative?"
TAGLINE = "Your opinion, built on facts"
NEXT = "Can AI Really Work on Its Own?"
SPEED = 0.9
SECTIONS = [
    # 1. The question
    "Ask a chatbot for a story, and you get one in seconds. But is it making something new? Or is it a remix of what it has read?",
    # 2. Poems
    "In a 2024 study, people read poems by famous poets, and poems by ChatGPT. They couldn't tell which was which. And on "
    "average, they rated ChatGPT's poems higher.",
    # 3. The label
    "But when people were told that a poem came from AI, they rated it lower, no matter who had really written it. So our opinion "
    "of AI changes what we see.",
    # 4. Trained writers
    "Trained writers judge differently. In a 2026 study, they preferred human writing eighty-three times out of a hundred. But when "
    "the AI was trained on all of an author's books, they preferred the AI, sixty-two times out of a hundred.",
    # 5. Our test
    "We tried something simple. We asked Claude Haiku for a short story, in thirty new chats. All thirty were about a lighthouse "
    "keeper. In twenty-four of them, his name was Elias.",
    # 6. Completely different
    "Then we said: now write a completely different one. Nineteen of the thirty were called The Clockmaker's Daughter. We "
    "tried a second model, Claude Sonnet. Thirty more lighthouses.",
    # 7. The fix
    "One of these stories looks original. Thirty together don't. So we added a line: surprise me, avoid the first ideas that come "
    "to mind. Not one lighthouse. Instead, a city where the echoes run late, and an office for lost sounds.",
    # 8. Copying
    "Can it also copy? In a 2025 test, two chatbots wrote out most of the first Harry Potter book, just by being asked to continue. "
    "A third gave almost all of it, once researchers got around its safety rules.",
    # 9. The best people
    "And the most creative people are still ahead. In a word test with a hundred thousand people, several AI models beat the average "
    "person. But the more creative half of the people beat every model.",
    # 10. Verdict
    "Our verdict: partly. AI can write things that people enjoy, and even prefer. But left alone, it often returns to the same "
    "few ideas.",
    # 11. Try it
    "Try it yourself. Ask a chatbot for a short story. Then ask for a completely different one. Do the same in a new chat, and "
    "compare.",
]

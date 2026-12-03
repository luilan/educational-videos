"""Interpretability, Hands-On, episode 12 — Editing a Fact. One entry per narration section.

Every number comes from code/i12_editing_a_fact (rome.py, analysis.py; 2026-12-03).
"""
TITLE = "Editing a Fact"
TAGLINE = "Change one thing a model knows, and check what else moved"
NEXT = "Interpretability Illusions"
SECTIONS = [
    # 1. Hook
    "Kwen knows that the Eiffel Tower is in Paris. Can we change just that one fact, by changing one weight matrix? A "
    "method called Rome, for rank-one model editing, from Meng and colleagues in twenty twenty-two, does exactly that.",
    # 2. Key and value
    "Read an MLP layer as a memory. The key is the activation at the subject's last token. The value is what the layer "
    "writes back. The edit adds one rank-one matrix: the Eiffel Tower's key now maps to a value that says Rome, and "
    "other keys change as little as possible.",
    # 3. It works
    "We make ten edits like this one, each on its own, at layer two. All ten work, and so do all thirty paraphrases. "
    "To see the Eiffel Tower, I booked a flight to: Rome.",
    # 4. Specificity and control
    "And the neighbours? The Louvre is still in Paris: seventeen of eighteen nearby landmarks keep their city. A random "
    "change of the same size edits nothing.",
    # 5. Later layers
    "Now the same edits at later layers. Every edit still works, every paraphrase too, and perplexity barely moves. But "
    "at layer sixteen, the Louvre is in Rome as well, and so are Big Ben and the Forbidden City. Only two of eighteen "
    "neighbours keep their city.",
    # 6. Why
    "Why? The edit fires on any key that looks like the Eiffel Tower's. At layer two, another landmark's key gets four "
    "percent of the edit. At layer sixteen, more than half. Plain fine-tuning shows the same pattern: where you edit "
    "matters more than how.",
    # 7. Lesson
    "So an edit can pass every test it was built for, the prompt, the paraphrases, fluency, and still change facts it "
    "was never meant to touch. Test what should stay the same.",
    # 8. Code
    "In code: the rank-one update, built from the key, its direction under the covariance, and the new value.",
    # 9. Next
    "Next: three more ways an explanation can look right and be wrong.",
]

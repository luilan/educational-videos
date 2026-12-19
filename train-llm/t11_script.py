"""Train Your Own LLM, episode 11 — What It Learned, and What It Didn't. One entry per narration section.

Numbers come from code/t11_what_it_learned (learned.py → learned.json, learned_t06model.json; copies.py →
copies.json; 19 Dec 2026).
"""
TITLE = "What It Learned, and What It Didn't"
TAGLINE = "Consistency, copying, and the limits of a small model"
NEXT = "Instruction Tuning"
SECTIONS = [
    # 1. Hook
    "Our model writes fluent little stories. But what has it actually learned? Does it keep its characters straight? "
    "And is it writing, or copying?",
    # 2. Names
    "Two hundred prompts introduce a girl or a boy by name, and the model writes on. The one-day model uses the name "
    "again in ninety-nine percent of its stories. The forty-four-minute model of episode six, only eighty-five.",
    # 3. Pronouns
    "And ninety-six percent of its he and she words match the character. That count is rough: a mother in a boy's "
    "story also gets a she, so the true figure is higher.",
    # 4. Limits
    "But keeping names is not understanding. In one story, Lily opens her box of toys and finds all her friends "
    "inside. Grammar and names, it has learned. How the world works, much less.",
    # 5. Copy measure
    "Now copying. We cut each sample into every run of thirteen tokens, and look each one up among all five hundred "
    "forty-six million positions of the training data, using a sorted index of hashes.",
    # 6. Baseline
    "But these stories are simple and repeat the same phrases. So we need a baseline: test stories the model never "
    "saw. Fifteen percent of their windows also appear in the training data.",
    # 7. Result
    "The one-day model's samples: twenty-one percent. The episode six model: fourteen. Training longer made the model "
    "fluent, and also made it repeat more of what it read.",
    # 8. Longest
    "The longest copied stretch is fifty-eight tokens, two or three sentences, every piece of which appears in "
    "training. It is the most generic story there is: a little girl named Lily, a big box, a soft bear.",
    # 9. Verdict
    "So it mostly recombines familiar phrases, and memorises the commonest ones. No secret text, but no originality "
    "either.",
    # 10. Code
    "In code: hash every window, sort the hashes once, and each lookup is a binary search.",
    # 11. Outro
    "Next, part four: instruction tuning. Teaching our storyteller to follow a request.",
]

"""Reinforcement Learning for LLMs, episode 12 — Does RL Teach New Skills? One entry per narration section.

Every number comes from code/r12_does_rl_teach_new_skills (tiny_passk.json, passk.json; 2026-12-01/02).
"""
TITLE = "Does RL Teach New Skills?"
TAGLINE = "New solutions, or the old ones picked more often?"
NEXT = "RL for Agents"
SECTIONS = [
    # 1. Hook
    "In every episode so far, R L raised accuracy on the first try. But did the model learn something new? Or did it "
    "only learn to pick, more often, answers it could already find?",
    # 2. pass@k
    "To tell them apart, use pass at k. Give the model k tries at a problem. It passes if any try is right. Pass at "
    "one is ordinary accuracy. Pass at a large k measures what the model can solve at all.",
    # 3. The test
    "If R L only sharpens, pass at one rises, but pass at large k stays put, or even falls. If R L teaches, problems "
    "that no try ever solved become solvable.",
    # 4. Tiny model
    "First, the tiny addition model from episode two. Two hundred fifty-six tries at each of a thousand new questions. "
    "Before R L, pass at one is fourteen percent, and pass at two hundred fifty-six is forty-three. After R L, "
    "seventy-one, and eighty-five. Four hundred fifty-two questions that no try had solved are solvable now. Only "
    "thirty-two went the other way.",
    # 5. Narrower
    "It also got narrower. The base model gave about six different answers per question. The trained model, fewer "
    "than three. Here, R L made the model both more focused and more capable.",
    # 6. Qwen
    "Now Kwen, with the two models from episode ten. Thirty-two hard problems, thirty-two tries each. With the "
    "process reward, pass at one rises, from twelve and a half percent to almost fifteen. But pass at thirty-two falls, from "
    "seventy-two to fifty-three. The curves cross after two tries. It solves three problems the original never did, "
    "and loses nine. The outcome model is worse at every k.",
    # 7. Debate
    "This is a live debate. Yue and colleagues, April 2025: R L with verifiable rewards raises pass at one, but at "
    "large k the base model wins. R L narrows what the model can solve. ProRL, from NVIDIA, May 2025: with long "
    "training, a KL leash and reference resets, R L solves problems the base never could, most of all where the base "
    "model was weak.",
    # 8. Lesson
    "Our two models sit on the two sides. The tiny model was weak, and R L taught it. Kwen already had more solutions "
    "than it showed, and a short run mostly reweighted them, and lost some. So before you call it a new skill, check "
    "pass at a large k, not just pass at one.",
    # 9. Code
    "In code, the unbiased estimate. With n samples and c of them right, pass at k is one minus the chance that k "
    "tries, drawn from the n, are all wrong.",
    # 10. Next
    "Next: R L for agents. Rewards that arrive only at the end of a whole episode of tool calls.",
]

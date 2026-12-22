"""The Frontier, episode 25 — Which Step Was It? One entry per narration section.

Paper: Zhao and others (Jilin University and others), "PinPatch: Self-Evolving Agent Procedures that Learn from Failure without
Self-Diagnosis", arXiv 2612.25716 (16 Dec 2026), Table 5, Figure 4, section 5.1. Our numbers: code/x25_which_step (22 Dec 2026).
"""
TITLE = "Which Step Was It?"
TAGLINE = "Can an AI explain its own failure?"
NEXT = None  # the series stays open: more episodes when new papers appear
SECTIONS = [
    # 1. Hook
    "An AI agent works through eight steps, and the result is bad. You ask it: what went wrong? It gives you a clear answer. But is the "
    "answer true?",
    # 2. Paper
    "Many agents learn like this. They read their own failed work, name the mistake, and change it. A paper from December tested that "
    "with small language models.",
    # 3. Paper's result
    "After a failure, there were several possible repairs. In random order, it took about four point four tries to find one that works. In the "
    "order that the model chose, four point two. That is almost no help.",
    # 4. Our setup
    "We tried it with Claude Haiku. A made-up workshop makes glue in eight steps. One setting, drawn at random, spoils the glue. The model sees "
    "a failed run, and says which step to change first.",
    # 5. Result: the failed run only
    "In sixty workshops, it blamed the heating fifty-three times. That sounds sensible. But the heating was guilty only six times. So it "
    "needed as many tries as random order.",
    # 6. Certainty
    "The fair answer is: I can't know. The model did say that it wasn't sure. But it still gave its first choice thirty-nine percent, and it was "
    "right in only eight percent.",
    # 7. A sign
    "Next, we added a clue: the step where the glue first looked grey. We also said that the cause can be earlier. That helped a bit. But most of "
    "the time, it blamed the step where the problem showed up.",
    # 8. Earlier runs
    "Then we showed it twelve earlier runs, good and bad, with all their settings. Now its first choice was right in all sixty workshops.",
    # 9. Counting
    "Was that clever thinking? Not really. We also just counted: which setting failed more often? That was right in fifty-nine. "
    "The answer was in the runs, not in the model.",
    # 10. Limits
    "Our workshop is simple, and its rules are random. When the log contains a real error message, a model can often do much better. "
    "We didn't test that here.",
    # 11. Code
    "In code: save the settings and the result of every run, also the good ones. Compare them, change one step, and run it again. Keep the change "
    "only if it works.",
    # 12. Outro
    "The Frontier stays open. When new research on self-improvement and memory appears, we'll test it here.",
]

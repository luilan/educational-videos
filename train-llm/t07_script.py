"""Train Your Own LLM, episode 7 — When Training Goes Wrong. One entry per narration section.

Numbers come from code/t07_when_training_goes_wrong (run.sh; 17-18 Dec 2026).
"""
TITLE = "When Training Goes Wrong"
TAGLINE = "Five ways to break a run, and how to spot each one"
NEXT = "Scaling on a Budget"
SECTIONS = [
    # 1. Hook
    "Broken training runs often look normal at first. So we broke ours on purpose, five different ways, six hundred "
    "steps each, to see what each failure looks like.",
    # 2. Baseline
    "The healthy run from last episode: learning rate six times ten to the minus four, warmup, clipping. After six "
    "hundred steps, test loss three point zero nine.",
    # 3. Learning rate
    "Make the learning rate ten times bigger, and surprisingly little happens: three point one four. Clipping and Adam "
    "absorb it. Fifty times bigger, and training stalls near four point seven, with gradient spikes of sixty-five.",
    # 4. No warmup
    "Remove the warmup and the clipping, at five times the rate. The loss plunges in four steps, then sits on a plateau "
    "around six. After six hundred steps: three point nine five, far behind.",
    # 5. Bad init
    "Start with weights fifty times too large, and the very first loss is sixty-eight instead of eight point four. "
    "Gradients reach half a million. After six hundred steps it's still at thirteen. Last episode's starting-loss check "
    "would have caught this in one second.",
    # 6. Data bug
    "The sneakiest one: a data-loading bug where the target is the current token, not the next. The model just copies. "
    "Training loss: zero point zero zero one five, perfect. Test loss: nineteen point eight, worse than random guessing.",
    # 7. Lesson
    "So read the signals together. Starting loss far from the log of the vocabulary: initialisation. Loss stuck high "
    "with big gradients: learning rate. Training loss far below test loss: a bug, a leak, or overfitting. Too good to be "
    "true usually is.",
    # 8. Code
    "In code: assert the starting loss, log the gradient norm every step, and always print training and test loss side "
    "by side.",
    # 9. Outro
    "Next: scaling on a budget. Bigger model, or more data? Our own mini scaling law.",
]

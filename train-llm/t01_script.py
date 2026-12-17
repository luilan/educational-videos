"""Train Your Own LLM, episode 1 — The Plan and the Budget. One entry per narration section.

Numbers come from code/t01_the_plan_and_the_budget/budget.py (training-step timings on our server, 8 threads;
17 Dec 2026). GPT-3: 175B parameters, 300B training tokens (Brown et al., 2020).
"""
TITLE = "The Plan and the Budget"
TAGLINE = "What can one CPU server train?"
NEXT = "Getting the Data"
SECTIONS = [
    # 1. Hook
    "In this series we train our own language model from scratch: from raw text to a chatbot, on one server with no "
    "graphics card. First question: what can we afford?",
    # 2. Rule
    "Training costs about six times the number of parameters times the number of tokens, in arithmetic operations. "
    "GPT-3: a hundred seventy-five billion parameters, three hundred billion tokens. About three times ten to the "
    "twenty-three.",
    # 3. Measure
    "We timed real training steps for four model sizes, on half of our sixteen CPU threads. One point four million "
    "parameters: twenty-one thousand tokens a second. Six million: eight thousand. Sixteen million: four thousand. "
    "Thirty-four million: two thousand.",
    # 4. Efficiency
    "Bigger models use the processor better: from a hundred seventy billion operations a second for the smallest to "
    "four hundred billion for the largest.",
    # 5. Day
    "So in one day, the smallest model could read almost two billion tokens. The sixteen million model, three hundred "
    "fifty million. The largest, a hundred seventy million.",
    # 6. Chinchilla
    "Is that the right balance? DeepMind's Chinchilla study found that for a fixed budget, about twenty tokens per "
    "parameter is best. Our sixteen million model gets twenty-two in a day: right on target. The largest would need "
    "four days.",
    # 7. Plan
    "So the plan: a model of about sixteen million parameters, a day of training, ten million times less compute than "
    "GPT-3. To make that enough, we train on TinyStories: short stories in simple English, where small models can learn "
    "real grammar.",
    # 8. Code
    "In code: time a training step. Tokens per second is batch size times context length divided by the step time, and "
    "the operations are six times parameters times that.",
    # 9. Outro
    "Next: getting the data. What's actually inside two gigabytes of children's stories.",
]

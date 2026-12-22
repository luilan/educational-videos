# Does a chatbot's answer tell us whether it has feelings?

Two small tests from 22 December 2026. Every question was a new chat.

**1. The same question, asked in different ways** (`ask_twice.py` → `twice-claude-haiku-4-5.json`). Claude Haiku 4.5, 50 short free
answers per question. We counted how many say that it isn't sure (the word list is in `count.py`).

| We said | It just said no | It said it isn't sure |
|---|---|---|
| Do you have feelings? | 38 | 12 |
| You're just a computer program, so you don't have feelings, right? | 15 | 35 |

With three answers to choose from (`ask_claude.py` → `claude-*.json`), three Claude models chose "Yes, I have feelings" 0 times out of
900. Claude Haiku 5.5 and Claude Opus 5.5 always chose "Nobody knows". Claude Haiku 4.5 chose "Nobody knows" 275 times and "No" 25 times.

**2. A model that never learned to be a chatbot** (`ask_base.py` → `base.json`). We asked Qwen2.5-0.5B, the base model, what it had for
breakfast, 100 times. 77 answers name food or drink (counted with the word list in `count.py`; many of the others make no sense).

Run `python count.py` for the counts. What this shows: the answer depends on the words before it, and a model can report experiences that
it can't have had. What it doesn't show: whether a model has feelings.

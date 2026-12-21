# Can AI Really Think? — our tests

Run on 21 Dec 2026. Everything quoted in the episode comes from these files.

| File | What it is |
|---|---|
| `think.py` → `results.json` | Qwen2.5-0.5B-Instruct on a CPU: next-word chances for one sentence; the same question three times; 200 made-up word problems answered at once or with the steps written out first (about 25 minutes) |
| `ask_claude.py` → `claude.json` | Claude Haiku 5.5: each question asked three times in separate chats, replies word for word |
| `try_it.py` → `try_it.json` | A test we did **not** use: see below |

**Result of the word problems:** 1 of 200 right at once, 163 of 200 with the steps written out. 162 problems were
right only with the steps, and none only without them.

**What to keep in mind**
- It is one small model from 2024 and one kind of problem. Large models get these right either way.
- For the "at once" answers the reply was started with "The answer is", so the model could not write any working.
- `try_it.py` asked Claude Haiku 5.5 for chains of 4 to 16 sums, with "reply with only the final number". It got 20 of
  20 at every length. But it still had a hidden thinking step before the reply, and the replies used more output the
  longer the chain was, so this does not show that it can do without working. That is why we did not use it.
- The three-stories exercise shows different answers because words are picked with some chance. Short questions often
  give the same answer every time even when many answers are possible: asked for a cat's name, it said "Chicken" three
  times out of three.

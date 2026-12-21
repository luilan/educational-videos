# Can AI Really Reason? — our tests

Run on 21 Dec 2026. Everything quoted in the episode comes from these files.

| File | What it is |
|---|---|
| `puzzles.py` | 15 famous puzzles, each with a changed version that has a different, easier answer |
| `ask_claude.py` → `claude.json` | Claude Haiku 5.5: both versions of every puzzle, in five separate chats each |
| `ask_more.py` → `more.json` | Three follow-ups: the changed puzzles with a warning sentence, two of them retold as a new story, and all of them on Claude Sonnet 5.5 |
| `small_model.py` → `small.json` | Both versions, once each, on Qwen2.5-0.5B-Instruct, a small open model (not in the episode) |
| `score.py` → `scores.json`, `run_scores.txt` | The counts |

**Right answers**

| | Model | Right |
|---|---|---|
| Famous puzzles | Haiku | 75 of 75 |
| Changed puzzles | Haiku | 66 of 75 |
| Changed puzzles, plus "Careful: this may not be the puzzle you know. Read every word before you answer." | Haiku | 75 of 75 |
| River and bridge puzzles, changed, retold as a new story | Haiku | 10 of 10 |
| Changed puzzles, no warning | Sonnet | 74 of 75 |

Haiku's nine mistakes: bridge 5 of 5, river 3 of 5, switches 1 of 5. Each one is the famous puzzle's answer. Sonnet's one
mistake (months) is too.

**What to keep in mind**
- We read every reply by hand. We wrote the changed puzzles ourselves, and 15 is a small set: 12 of them gave Haiku no
  trouble at all. The share of mistakes depends on which puzzles you pick.
- We count the final answer. In the famous "brothers" puzzle, Haiku twice said "2 sisters" first and corrected itself.
- "How many months have 28 days?" can be read in two ways. We accept a reply that gives 12 for either reading.
- In the changed surgeon riddle (the mother dies), Haiku answered "mother" twice out of five. The boy could have two
  mothers, so we don't count this as wrong, though "father" is the more likely answer. With the warning, all five said
  "father".
- One "right" river reply said "just once", and then listed the seven famous steps anyway.
- The small model got 2 of 15 famous and 4 of 15 changed puzzles right: too few to say anything about familiarity.

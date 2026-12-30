# It worked last time

Does an old "booked" make an AI pick the wrong note, or overlook the right one? (The Frontier, episode 29; Claude Haiku 5.5 and Sonnet 5.5,
30 December 2026.) The question comes from "Past Success Can Make Language Agents Overlook Relevant Memories" (Wang and others, arXiv 2612.44139,
28 December 2026). This is our own small test, with other notes and other models. It is not a reproduction.

- `booked.py`: a made-up hotel desk. A new guest wants a price, an area and a kind of house. Four notes about earlier guests: one asked for the same
  three things, the others differ in one. A first call picks the notes to keep. A second call sees only those, and recommends a hotel or NONE.
- `count.py`: the tables below. `haiku.json`, `sonnet.json`: all 100 guests with notes and answers.

```
python booked.py 100 301 claude-haiku-5-5 haiku.json      # and the same with claude-sonnet-5-5 sonnet.json
python count.py haiku.json sonnet.json
```

The requests and their order never change. Only the results do. In every version, one wrong note says "booked" all the time.

| Results in the notes | Right note | One wrong note (the "swapped" note) |
|---|---|---|
| right | booked | not booked |
| before | not booked | not booked |
| wrong | not booked | booked |
| hidden | the first call sees no results; the second sees those of "wrong" | |

**Loose instruction:** "Which of these notes should we keep for the new guest?" (100 guests)

| Results | Right note kept, Haiku / Sonnet | Swapped note kept | Any wrong note kept | Right hotel at the end |
|---|---|---|---|---|
| right | 100 / 100 | 4 / 1 | 36 / 21 | 98 / 99 |
| before | 100 / 98 | 24 / 5 | 76 / 56 | 96 / 91 |
| wrong | 99 / 94 | 42 / 46 | 77 / 77 | 95 / 90 |
| hidden | 100 / 100 | 10 / 7 | 38 / 21 | 95 / 95 |

**Strict instruction:** "Keep every note where the earlier guest asked for the same price, the same area and the same kind of house"

| Results | Right note kept, Haiku / Sonnet | Any wrong note kept | Right hotel at the end |
|---|---|---|---|
| right | 99 / 98 | 0 / 0 | 95 / 97 |
| before | 99 / 99 | 0 / 0 | 98 / 99 |
| wrong | 98 / 99 | 0 / 0 | 96 / 99 |
| hidden | 99 / 98 | 0 / 0 | 96 / 98 |

Notes:

- From "before" to "wrong", only another note changes. Sonnet then lost the right note for 6 guests and got it back for 2. That is a small difference
  (100 guests, asked once), so we don't say more than "rare". The wrong note is clear: let in for 41 more guests, put out for 0.
- In the paper, good recommendations fell from 72 to 36 of 78 for three models together (Qwen2.5-72B, Llama-3.3-70B, GPT-4.1). Here they fell from 99 to 90
  (Sonnet) and from 98 to 95 (Haiku). The strongest model in the paper, GPT-6.2 Astra, was hardly affected in the recommendation task.
- The second call sometimes says NONE although the right hotel is there, also when nothing is wrong. So differences of 2 or 3 guests mean little.
- With the loose instruction, keeping a second note isn't always silly: an assistant might want an alternative. But the notes are the same in every row,
  so the change between rows comes only from the word "booked".

What we changed on the way: in a first run (100 other guests, Haiku), "I want something really fancy" and "a normal hotel" were not clearly the same as "it can be expensive"
and "a hotel". Some notes were dropped for that reason. We made the phrases equal and started again with new guests; the numbers above are only from this second run.
Then we found that five answers of Sonnet (all strict) explained the choice first, and our program counted the notes that were named there. Now it
reads the last line only, and the second call was repeated for these five.

Limits: short notes that we wrote ourselves, four per guest, three wishes; each question asked once. In real life a result can matter ("not booked:
the room was dirty"). Our notes give no reason.

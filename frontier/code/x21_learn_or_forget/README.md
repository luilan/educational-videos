# The Frontier, episode 21 · Learn or Forget

A small test in the spirit of "Are Self-Evolving Agents Continual Learners?" (Chen and others, arXiv 2610.25858, 19 October 2026).
It is not a replication: other model, other tasks, much smaller.

Claude Haiku 5.5, weights untouched, learns the made-up conversion rates of three offices, one office after another. The questions look
alike ("North office. How many blems is 7 glorps?"), but every office has its own rates. Each block has 12 tasks; after each task the
agent is told the right answer. After every block the memory is frozen and tested on new numbers for all three offices.

- `drift.py`: the stream, the memories and the tests. `python drift.py METHOD WORDS RUNS`
- `count.py` → `counts.txt`, `results.json`: the numbers below.
- `*-*.json`: every answer, every recalled line and every version of the notes.

| Memory | Right after its own block | At the end, all offices | North office still known |
|---|---|---|---|
| notes, rewritten every 6 tasks | 92% | 67% | 4 of 10 runs |
| the same + "All offices will come back later, so keep every rule that is still true for its office." | 95% | 96% | 10 of 10 |
| store every task, recall the most similar line | 93% | 88% | 10 of 10 |
| the same, but only search the same office | 99% | 99% | 10 of 10 |
| no memory (2 runs) | 3% | 0% | – |

10 runs each, 6 test questions per office and checkpoint. "Still known" = at least 5 of 6 right at the end.

- All 18 rates fit in the 100 words that the notes may have, so nothing had to be thrown away.
- Rewriting failed in two ways: it dropped an office that had stopped appearing, or it refused the new office. In run 1 (counting from 0)
  the notes say "If a stated reference answer conflicts with the factors, give your computed result and flag the conflict. Never adjust
  factors to fit." `pilot.json`, a trial run with the same settings that isn't counted above, did the same from the second office on.
- With plain recall, all 21 wrong answers at the end (of 180) came with a line from another office; in 18
  of them it was the same question with only another office name.

```bash
python drift.py rewrite 100 10; python drift.py keep 100 10      # Claude Code CLI, logged in
python drift.py retrieve 0 10; python drift.py labelled 0 10; python drift.py none 0 2
python count.py
```

Limits: one model, one kind of task, rules that fit on a page, and an office name in every question. The sentence in "keep" gives the
writer information that the methods in the paper don't get. Real agents rarely get such clean labels.

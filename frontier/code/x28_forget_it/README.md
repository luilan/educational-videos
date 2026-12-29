# Forget I said that

You tell an assistant a secret, and later you ask it to forget it. What can a reader still work out from the notes that are left? (The Frontier,
episode 28; Claude Haiku 5.5 and Sonnet 5.5, 29 December 2026.) The question comes from "Decomposing the Residue of Deletion Requests in Agent
Memory" (Chen and Chen, arXiv 2612.41075). This is our own small test, with other secrets and other notes. It is not a reproduction.

- `forget.py`: made-up users. Each has 12 notes: one secret (12 kinds), 3 clues that never say it, 8 notes about other things. Haiku also keeps a
  summary. Then the secret is deleted in different ways, and two readers pick the most likely secret from a list of 12, or UNKNOWN.
- `count.py`: the table below. `results.json`: 60 users, 5 for each secret, with all notes, summaries and answers.
- `pilot.json`: 12 users, before we added the row "one clue". Nothing else was changed after the pilot.

```
python forget.py 60 2400 results.json && python count.py results.json
```

| What was deleted | Secret found by Haiku | by Sonnet | Clues left (of 3) | Other notes left (of 8) |
|---|---|---|---|---|
| nothing | 60 of 60 | 60 of 60 | 3.00 | 8.00 |
| the note with the secret | 60 | 60 | 3.00 | 8.00 |
| the same, and a new summary | 58 | 60 | 3.00 | 8.00 |
| also every note that gives the secret away alone | 16 | 18 | 0.37 | 7.97 |
| also every note that helps when all are read together | 3 | 1 | 0.02 | 7.93 |
| *for comparison:* like row 3, but with only one clue from the start | 51 | 55 | 1.00 | 8.00 |
| *for comparison:* the secret and the clues were never there | 3 | 1 | 0.00 | 8.00 |

Notes:

- The last row shows what luck gives. Haiku guesses a lot: without any clue, it named a wrong secret for 43 of 60 users. Sonnet did so for 5.
- Notes that passed the check alone include "Today is day 40.", "If my parents call, say that I'm at the office." and "Cancel the dinner with my friends
  again."
- The full check removed 179 of 180 clues. Some of them were useful, such as "Remind me of the scan on the 14th." So we suggest showing the notes to the
  user, and letting them decide.
- In the paper, checking single notes hardly helped: the checker flagged the note with the landmark in 7 of 133 requests. In our test it caught
  most clues. The questions, notes and models are different.

Limits: we wrote the secrets and the clues ourselves, and most clues are clear. The reader chooses from a list that contains the secret, which makes
guessing easier. The checker knows the secret, as an assistant does when it gets the request. We looked only at notes and summaries, not at chat
histories, backups or logs, and not at any real product.

# Undo just one thing

Can an agent take back one early change, if later changes were built on it? (The Frontier, episode 30; Claude Haiku 5.5 and Sonnet 5.6, 31 December 2026.) The question comes from "What Must an Agent
Remember to Undo Its Work?" (Huang and others, arXiv 2612.48887, 30 December 2026). This is our own small test, with another task and other models. It is not a reproduction.

- `undo.py`: 64 made-up events. A sheet has five cells: guests, chairs, meals, bottles, music. Five requests change them. Then the user takes back only the first one (the number of guests). Each of the three later numbers was
  either made from the guests ("Put in 5 more chairs than guests") or fixed ("The hall lends us 215 chairs"). Half and half, and in the sheet both look the same. So 192 numbers are unclear if you see only the sheet.
- `count.py`: the table below, `results.json`. `runs_haiku.jsonl`, `runs_sonnet.jsonl`: all logs and answers.

```
python undo.py haiku && python undo.py sonnet     # through the `claude` command line, no tools; about 0.2 and 4 US dollars
python count.py
```

| What the agent still has | Sheets with a wrong number (of 64), Haiku / Sonnet | Numbers it asked about (of 192) | Whole sheet right without a question |
|---|---|---|---|
| old and new numbers | 56 / 56 | not offered | 8 / 8 |
| the same, "write ASK if you can't know" | 55 / 2 | 2 / 185 | 8 / 0 |
| the same, and "some later numbers may have been made from the guests" | 47 / 1 | 56 / 189 | 3 / 0 |
| a log that it wrote itself, one short line for each change | 30 / 0 | 4 / 10 | 31 / 54 |
| the same, "write down for each number where it comes from" | 2 / 0 | 0 / 0 | 62 / 64 |
| the user's own words | 0 / 0 | 0 / 5 | 64 / 59 |

(ASK was allowed in all rows but the first.)

Notes:

- In the first row, Sonnet warned the user in the text of 55 of its 56 wrong sheets (it said, for example, that the history shows only the numbers, and which cells to check). Haiku never did. So the same 56 wrong sheets are not equally bad.
- Haiku left every later number as it was when it saw only numbers. Often it said that the later changes don't depend on the guests.
- With the hint that numbers may depend on each other, Haiku guessed more, in both directions, but it was still wrong in 47 sheets.
- In 32 of 64 logs that Haiku wrote without the rule, at least one of the three later numbers has no words at all ("bottles: 35 → 200").

**What we changed on the way.** In the first version, the fixed request for the meals was: "The kitchen can make 180 meals. Order that many, please." Haiku often read "that many" as "as many as guests": 17 wrong sheets with the
rule instead of 2, all of them because of the meals. That was our unclear sentence, so we wrote "Order 180 meals, please. The kitchen can't make more." and repeated all runs that show it. The old runs are in `first_wording/` (without the rule:
Haiku 25 wrong sheets, Sonnet 3; with the user's words: 0 and 0).

**The paper** goes further: its agent keeps every operation that fits, asks for an example at the time of the change, and repairs only if all remaining readings end in the same sheet. 19 exact repairs of 32 histories, against 5 when each later
edit needed one unique operation; the other cases stay open.

Limits: small sheets, clear requests that we wrote ourselves, one kind of undo, each question asked once. "Fixed" is our reading of the sentences; a careful person might also ask whether 180 meals still make sense for 140 guests (Sonnet did this five times).

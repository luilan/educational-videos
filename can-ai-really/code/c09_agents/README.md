# Can AI really work on its own? A guest list and up to 120 small steps

On 22 Dec 2026 we gave Claude a guest list of ten names and a list of small steps: swap two names, move one, sort by length,
replace one. It had to write the full list after every step. Every chat got its own random list and steps, and the script works
out the right answer. Each test is 30 new chats; every question and answer is in the `.json` files.

| Test | Every step right | Last list right | New mistakes |
|---|---|---|---|
| Claude Haiku 5.5, 10 steps | 28 of 30 chats | 29 of 30 | 3 in 300 steps |
| Claude Haiku 5.5, 40 steps | 26 of 30 | 28 of 30 | 7 in 1,200 steps |
| Claude Haiku 5.5, 120 steps | 14 of 30 | 24 of 30 | 32 in 3,600 steps |
| Claude Sonnet 5.5, 120 steps | 30 of 30 | 30 of 30 | none in 3,600 steps |

- A "new mistake" is a step done wrongly given the list Claude itself had written one step before.
- The last list can be right after a mistake in the middle, because a later sort can put the names back in place.
- If Claude wrote a step twice because it noticed a mistake, the last version counts.
- In chat 9 of `haiku_120.json`, Haiku noticed at the end that Ethan was on the list twice, and explained it with our step 104.
  Without its own mistake at step 56, Ethan would no longer have been on the list by then.
- One company's models and one kind of small task, with no computer or tools to use. Real jobs are messier.

```
CLAUDE_BIN=claude python ask_claude.py haiku 120        # then: haiku 10, haiku 40, sonnet 120
python count.py haiku_10.json haiku_40.json haiku_120.json sonnet_120.json
```

`metr.json` holds the job lengths measured by METR (metr.org/time-horizons, CC BY 4.0) that the chart in the video shows.

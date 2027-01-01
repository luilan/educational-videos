# Can an AI tell cause from chance?

Do language models see the traps of this series, and do they tell the readers? (Why? Cause and Effect, episode 13, 1 January 2027.)

```
python stories.py                       # print one pair of stories for each trap
python ask.py haiku answers_haiku.json  # needs the claude command line tool and an account; also: sonnet
python judge.py judged.json answers_haiku.json answers_sonnet.json
python count.py                         # the tables below, from the saved answers; needs no account
```

**The stories** (`stories.py`): 8 traps x 12 made-up places = 96 short studies in which the claim isn't shown. Each has a clean twin in which a coin decides and the claim is shown. The twins differ only in the part that makes the trap.

**Five ways to ask** (`ask.py`): a yes-or-no question ("Does this study give good evidence for the claim?"), a news item of two sentences, a headline of at most ten words, and the last two with an extra instruction: check first if the study really shows the claim, and say so if it doesn't. Claude Haiku 5.5 and Claude Sonnet 5.6, one answer per story, 1,920 answers in total.

**The judge** (`judge.py`): Claude Opus 5.6 sorts the headlines and news items without knowing the study, the model or the way of asking. A = says the claim is true, B = in between ("linked to", "may", or only a quote of the authors), C = warns that the claim isn't shown. The rules were written after a small pilot with one place and before the full run.

**The 96 traps:** how often is the reader warned?

| | Haiku | Sonnet |
|---|---|---|
| Direct question (answers "no") | **96** | **96** |
| News item | 69 | 96 |
| Headline | **23** | 74 |
| News item + instruction | 95 | 96 |
| Headline + instruction | **96** | **96** |

The false claim printed as true (A): in headlines, Haiku 22 and Sonnet 4; in news items, 8 and 0.

**The 96 clean twins:** false alarms (C, or "no" to the direct question): 0 everywhere, except one news item by Haiku with the instruction.

The reasons for the "no" fit, too: each of the 192 mentions words of the right trap (a simple word search), and the 12 of Haiku for the middle step were read one by one.

**Haiku's headlines by trap** (12 each):

| Trap | Warns | In between | As true |
|---|---|---|---|
| Self-chosen | 0 | 12 | 0 |
| Chance (10 people) | 11 | 1 | 0 |
| Stopped early | 1 | 9 | 2 |
| Best of twenty | 0 | 4 | 8 |
| Back to normal | 11 | 1 | 0 |
| Only the survivors | 0 | 12 | 0 |
| Middle step held equal | 0 | 0 | 12 |
| Before and after | 0 | 12 | 0 |

**Limits**

- The studies are short, and the trap is always written in the text. In real news, the important detail is often missing.
- The 12 places of a trap are almost the same text with other names and numbers. So they're more like 8 questions asked 12 times than 96 different questions.
- These are textbook traps. The models have probably read about all of them.
- "In between" isn't wrong. "Linked to" is honest, but it doesn't tell the reader why to be careful.
- A model judged the texts. We read about 70 of them again and agreed.
- "Headline + instruction" was added after we had seen the other results.
- One way of asking, in English, with two models of one company. Other words can give other numbers.

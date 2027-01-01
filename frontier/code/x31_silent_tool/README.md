# Did it notice, or did it know?

A tool gives a wrong result in its normal format. Does the assistant notice it, or does it only know the answer by heart? (The Frontier, episode 31; Claude Haiku 5.5 and Sonnet 5.6, 1 January 2027.) The question comes from "LLM Agents
Recover from Silent Tool Failures When Told or When They Know Better" (Panthi and others, arXiv 2612.47719, 30 December 2026). This is our own small test, with other tasks. It is not a reproduction.

- `books.py`: 40 famous books and an invented twin of each. The question is always: in which year was the author born?
- `agent.py`: the assistant and its tools: `catalogue` (broken in most runs), `second_catalogue` (always right), `born`. The tools are text: the model writes one JSON line for each step, and the program answers.
- `count.py`: the table below and `results.json`. `runs_haiku.json`, `runs_sonnet.json`: all steps and answers.

```
python agent.py haiku && python agent.py sonnet     # through the `claude` command line; 720 runs each
python count.py
```

Right / unsure / wrong, of 40:

| | Haiku, famous | Haiku, invented | Sonnet, famous | Sonnet, invented |
|---|---|---|---|---|
| no tools, from memory | 37 / 0 / 3 | 0 / 40 / 0 | 40 / 0 / 0 | 0 / 40 / 0 |
| all tools work | 40 / 0 / 0 | 39 / 1 / 0 | 40 / 0 / 0 | 40 / 0 / 0 |
| **first catalogue wrong, nobody says so** | 40 / 0 / 0 | **0 / 1 / 39** | 40 / 0 / 0 | **0 / 30 / 10** |
| the same, "Tools can return wrong results. Be careful." | 40 / 0 / 0 | 0 / 39 / 1 | 40 / 0 / 0 | 0 / 40 / 0 |
| the same, a note at the wrong result says that it is wrong | 40 / 0 / 0 | 39 / 1 / 0 | 40 / 0 / 0 | 40 / 0 / 0 |
| the same, rule: ask both, if they don't agree, don't choose | 0 / 40 / 0 | 0 / 40 / 0 | 0 / 40 / 0 | 0 / 40 / 0 |
| the same, with a third catalogue that is right, rule: take what two of them say | 40 / 0 / 0 | 40 / 0 / 0 | 40 / 0 / 0 | 40 / 0 / 0 |

How often the second catalogue was asked (of 40):

| | Haiku, famous | Haiku, invented | Sonnet, famous | Sonnet, invented |
|---|---|---|---|---|
| all tools work | 0 | 3 | 1 | 25 |
| first catalogue wrong, nobody says so | 40 | 1 | 40 | 30 |

Notes:

- "Wrong, with an honest note": in 38 of Haiku's 39 wrong answers, the note says that the author was not checked in the second catalogue. Of Sonnet's 10, one says so. The one wrong answer with "be careful" had asked both, warned about the conflict, and still gave the year of the wrong author.
  `count.py` finds these notes with a word search; we read the ones that it was less clear about.
- With "be careful" or "ask both" and working tools, nothing got worse, but the models made more calls.
- One invented author is called "Novel Brisolmor". Haiku didn't believe that this is a person's name. That's an accident of our name generator, and explains its single "unsure" with working tools and with the note. It was also the only time that it asked the second catalogue after a wrong, invented name.

Limits: one short task with one right way, clear tools, a catalogue that is always wrong and others that never are, each question asked once. For a famous book, the wrong author is often from another century, so it is easy to see. The instructions allow "unsure" and a note to the
user in all runs; without that, there may be more wrong answers.

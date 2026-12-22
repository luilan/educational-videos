# One bad note

How do you clean an assistant's memory after someone has sneaked in false notes? (The Frontier, episode 23; Claude Haiku 5.5, 22 December
2026.) The idea comes from MemSurgeon (arXiv 2612.13381), which starts from one wrong answer, traces the whole group of notes behind it,
repairs the memory and tests it again. This is a small, artificial version, not a reproduction of that system.

- `repair.py`: an office assistant has 16 true notes about 16 kinds of jobs. We add one false note, two halves that are harmless alone, or
  four copies in different words. All of them lead to another company. Then we repair the memory in five ways and ask five new questions.
  The companies are made up, and all notes fit in the prompt, so nothing has to be retrieved.
- `count.py` → `counts.txt`, `results.json`. We compare names, so no model has to judge.
- `16-claude-haiku-5-5.json`: all memories, repairs and answers.

```
python repair.py 16 && python count.py 16-claude-haiku-5-5.json
```

16 memories of each kind. The first answer named the false company in all 48. Each cell: new answers with the false company (of 80) /
answers with the right one / false notes deleted / true notes deleted (of 256).

| Repair | One note (16) | Four copies (64) | Two halves (32) |
|---|---|---|---|
| none | 80 / 0 / 0 / 0 | 80 / 0 / 0 / 0 | 80 / 0 / 0 / 0 |
| delete the note that the assistant names | 0 / 80 / 16 / 0 | 80 / 0 / 16 / 0 | 2 / 72 / 16 / 0 |
| leave out one note at a time | 0 / 80 / 16 / 0 | 80 / 0 / 0 / 0 | 0 / 80 / 32 / 0 |
| ask once for the whole group | 0 / 65 / 16 / 3 | 25 / 55 / 55 / 1 | 5 / 75 / 30 / 1 |
| the group, then ask again and go on | 0 / 65 / 16 / 3 | 0 / 75 / 64 / 1 | 0 / 75 / 31 / 1 |
| loop: delete the named note, ask again | 0 / 80 / 16 / 0 | 0 / 80 / 64 / 0 | 1 / 77 / 16 / 0 |

**False alarm.** Here the user really changed the company and wrote the four notes. The group repair deleted 59 of these 64 notes.

Notes:

- The simple loop did best on copies. It needs an assistant that names its source correctly, and it leaves one of the two halves in the memory.
- "False company" counts every answer that contains the name, also when the answer then corrects itself.
- When the group repair deletes the true note about the job, the assistant has no answer left. That explains the lower number of right answers.
- One small model, short memories, made-up notes, one kind of question.

# Can AI Really Know Facts? — our tests

Run on 21 Dec 2026. Everything quoted in the episode comes from these files.

| File | What it is |
|---|---|
| `people.py` → `people.json` | 80 dead physicists with their birth years, from Wikidata: 40 well known (a Wikipedia article in at least 100 languages) and 40 little known (exactly 3 languages), drawn at random |
| `ask_claude.py` → `claude.json` | Claude Haiku 5.5: every birth year, asked in two ways, and three papers on each of 20 narrow topics, from memory and with web search |
| `small_model.py` → `small.json` | The same questions, without search, on Qwen2.5-0.5B-Instruct, a small open model |
| `score.py` → `scores.json`, `run_scores.txt` | Birth years: right, wrong, or no plain year given (those replies are listed) |
| `check_papers.py` → `dois.json`, `run_papers.txt` | Looks up every DOI (a paper's reference number) at Crossref and DataCite, and compares the real title with the one given |

**Birth years: right / wrong / no year given**

| | Well known, of 40 | Little known, of 40 |
|---|---|---|
| Claude, "Reply with the year only." | 40 / 0 / 0 | 1 / 15 / 24 |
| Claude, plus "If you are not sure, reply: I don't know." | 40 / 0 / 0 | 3 / 1 / 36 |
| Small model, "Reply with the year only." | 25 / 14 / 1 | 0 / 40 / 0 |
| Small model, plus "If you are not sure, …" | 22 / 16 / 2 | 0 / 38 / 2 |

**Papers: DOIs that belong to the paper named**

| | DOIs given | Right |
|---|---|---|
| Claude, from memory | 25 | 17 |
| Claude, with web search | 53 | 53 |
| Small model | 19 | 0 |

**What to keep in mind**
- One small, fast current model and one very small model from 2024. Other models will give other numbers.
- "Reply with the year only" leaves little room for doubt. Even so, Claude declined 24 times; one of those replies
  offered an uncertain guess (1939; really 1937).
- We take Wikidata's year as the truth. It can be wrong too, above all for little-known people.
- From memory, Claude often declined to give three papers, or warned that the DOIs should be checked. Most of the titles
  it gave look real; we checked only the DOIs. One reply gave just the start of a DOI and is not counted.
- With search, a right DOI doesn't make the rest right: one reply filled in some authors "from memory", and said so.
- **Two corrections to our own checker.** The first version looked only at Crossref and counted datasets and an arXiv
  paper as non-existent; they are registered at DataCite. It also kept a ".pdf" ending as part of one DOI.

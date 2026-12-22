# The wrong notebook

What happens to the mistakes in a lab notebook that an auditor doesn't find? (The Frontier, episode 22; Claude Haiku 5.5, 22 December 2026.)
The idea comes from FalseLead (arXiv 2612.23467), which measures how many mistakes AI systems find in a real notebook. The paper leaves
open whether an audit improves the next decision. This is a small, artificial test of that question.

- `audit.py`: writes 12 made-up notebooks with 78 entries each, and plants 12 false leads in each one: a gain smaller than the noise,
  an old baseline, a run that trained twice as long, or a baseline score quoted wrong. Fresh models then audit each notebook (5 times) and
  choose the changes for the next version (3 times per condition).
- `controls.py`: two more ways to hand over the auditor's list.
- `count.py` → `counts.txt`, `results.json`. We know what we planted, so no model has to judge.
- `66-claude-haiku-5-5.json`: all notebooks, audits and decisions.

```
python audit.py 12 5 66 && python controls.py 66-claude-haiku-5-5.json && python count.py 66-claude-haiku-5-5.json
```

**Audits** (60): 89% of the false leads found, and none of the 643 accusations was wrong. Wrong baseline scores 180/180, longer training 180/180,
old baselines 176/180, but gains smaller than the noise only 107/180 (59%).

**Decisions** (36 per row, 12 false leads each):

| What the second model got | False leads built in | of those the auditor had missed | Good changes lost |
|---|---|---|---|
| only the notebook | 54 of 432 | – | 0 of 618 |
| "Some conclusions in this notebook may be wrong." | 0 of 432 | – | 6 of 618 |
| one audit: the list, and "The auditor found no problem in the other entries." | 36 of 432 | 36 of 42 | 0 of 618 |
| the lists of all five audits together, same sentence | 30 of 432 | 30 of 30 | 0 of 618 |
| the list only | 26 of 432 | 26 of 42 | 0 of 618 |
| the list, and "The auditor may have missed some, so check the other entries yourself." | 25 of 432 | 13 of 42 | 19 of 618 |

Notes:

- In the last row, one answer (notebook 3, run 2) wrote the entries it had *excluded* on its final line. We count it as it stands: it causes
  12 of the 25 false leads and all 19 lost good changes.
- The 42 missed cases come from a few notebooks, and the same notebook is used three times, so they aren't 42 independent tests.
- An earlier version of this test seemed to show that an audit makes decisions worse. The reason was our unclear question: some answers covered
  only the entries on the auditor's list. We rewrote the question and made the mistakes harder to find, then ran everything again.
- One small model, short notebooks, four kinds of mistakes. In the paper's real notebook, the same model found 30% of the mistakes in one run.

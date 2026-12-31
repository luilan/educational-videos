# When the groups disagree

Every group says one thing, and the total says the opposite: Simpson's paradox. Which one is right? The numbers alone can't tell. (Why? Cause and Effect, episode 3, 31 December 2026.)

```
python groups.py        # needs only NumPy, a few seconds; writes results.json
```

In the video, treatment A is called "blue", and treatment B "orange".

**1. Penguins.** Correlation between the length and the depth of the bill, 342 birds: **−0.24** all together, but +0.39 (Adelie), +0.65 (Chinstrap) and +0.64 (Gentoo) inside the species.

**2. Kidney stones, 1986.** How often the treatment worked:

| | A: open surgery | B: percutaneous nephrolithotomy |
|---|---|---|
| Small stones | **93%** (81 of 87) | 87% (234 of 270) |
| Large stones | **73%** (192 of 263) | 69% (55 of 80) |
| Total | 78% (273 of 350) | **83%** (289 of 350) |
| With the same mix of stones (our calculation) | **83%** | 78% |

With 700 patients, chance is still possible: A minus B with the same mix is +5 points, and the middle 95% of 100,000 redrawn tables goes from −1 to +12. For the total, it's −5 (−10 to +1).

**3. The same table, two worlds.** Both worlds are made up, 2 million cases for each number. They produce the table above, up to small rounding. Then everybody gets A, and everybody gets B:

| | World 1: the group comes first (stones) | World 2: a coin decides, the group comes after it (plants) |
|---|---|---|
| Everybody gets A | **83%** | 78% |
| Everybody gets B | 78% | **83%** |
| Right answer | inside the groups | the total |

In world 2, the groups are "healthy leaves" and "spotted leaves" one month after the plant food. B keeps 77% of the plants healthy, A 25%. This is how B helps, so a comparison of plants with equal leaves hides it.

Limits:

- "What came first?" is a good first question, not a complete rule. The total is right in world 2 because a coin decided who gets what. And a group that came first isn't always one to hold equal (episode 10).
- The patients of 1986 weren't assigned by a coin. So other things than the size of the stones can differ, too.
- This is history, not medical advice. Treatments have changed a lot since 1986.

Sources: penguins: Horst, Hill and Gorman, *palmerpenguins* (2020), CC0, file `penguins.csv` from their repository. Stones: Charig, Webb, Payne and Wickham, BMJ 292:879 (1986); by size: Julious and Mullee, BMJ 309:1480 (1994). We checked the totals in the
abstract of the paper of 1986. The counts by size are from a secondary source (the Wikipedia article on Simpson's paradox, which cites the paper of 1994), and they add up to these totals.

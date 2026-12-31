# Groups without names

k-means from scratch. (Classic Machine Learning, episode 11, 31 December 2026.)

```
python groups.py        # needs only NumPy; writes results.json (a few seconds)
```

Data: Palmer Penguins (A. Horst, A. Hill, K. Gorman, 2020), collected by Kristen Gorman and the Palmer Station LTER, CC0. `../data.py` downloads it. 342 of the 344 penguins have all four measurements
(bill length, bill depth, flipper length, body mass). We scale them as in episode 7. The method never sees the species; we use it only to look at the result.

**Three groups** (the best of 50 starts): 313 of 342 penguins (92%) are in the group of their species.

| Group | Adelie | Chinstrap | Gentoo |
|---|---|---|---|
| 1 | 0 | 0 | 123 |
| 2 | 24 | 63 | 0 |
| 3 | 127 | 5 | 0 |

**The start matters.** 1,000 starts at three random penguins:

| End (sum of squared distances) | Starts | Penguins in the right group |
|---|---|---|
| 379 (the best) | 499 | 313 or 314 |
| 381 | 253 | 326 to 330 |
| 486 (stuck: Gentoo cut in two, Adelie and Chinstrap together) | 248 | 218 or 221 |

- The second end is a little worse for the method, but better for the species. The method makes the distances small. It doesn't know what a species is.
- A smarter start (k-means++: the next centre is far away from the others) helps only a little here: 223 instead of 248 stuck. Starting many times solves the problem.
- **Without scaling**, only 198 penguins are right: the body mass in grams decides almost everything.

**How many groups?**

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| sum of squared distances | 1,368 | 566 | 379 | 300 | 233 | 204 | 187 | 171 |
| silhouette (higher is better) | | **0.53** | 0.45 | 0.40 | 0.38 | 0.37 | 0.34 | 0.30 |

The silhouette score prefers two groups: the Gentoo, and all others. With five groups, the Gentoo are cut into 55 males and 2 females, and 6 males and 56 females (4 more without an entry for the sex). The Adelie
are cut in a similar way (57 males and 3 females in one group).

**Noise:** 342 rows of random numbers also give three "groups", with 107, 116 and 119 rows. A hint that they aren't real: the silhouette is only 0.18, and three centres take away 32% of the squared distances
(penguins: 72%).

Limits: one small and very clean table. k-means likes round groups of similar size. We could check the groups only because somebody knew the species.

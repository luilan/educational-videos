# People like you

Recommend films from what similar people liked, in a made-up world where we know every taste. (Find It: Search and Recommendations, episode 12, 2 January 2027.)

`OPENBLAS_NUM_THREADS=4 python people.py` (about 45 seconds, needs numpy) writes `results.json`. The world is described at the top of `people.py`: 500 films of 8 kinds, 3,000 people in the shop, 1,000 new people, 20 worlds. No real users.

How many of ten recommended films do people really like?

| Films tried before | Random | Most popular | 50 similar people | Knows kinds and quality |
|---|---|---|---|---|
| 0 | 1.88 | 2.66 | 2.66 (the same list) | 8.56 |
| 1 | 1.86 | 2.65 | 3.28 | 8.56 |
| 2 | 1.86 | 2.63 | 3.76 | 8.56 |
| 5 | 1.86 | 2.59 | 4.60 | 8.55 |
| 10 | 1.86 | 2.52 | 5.26 | 8.55 |
| 20 | 1.82 | 2.40 | 5.82 (5.74 to 5.90) | 8.53 |
| 50 | 1.77 | 2.11 | 6.30 | 8.47 |
| 20, rarest taste (3% of the people) | 1.90 | 1.18 | 4.66 | 8.60 |
| 20, most common taste (30%) | 1.80 | 3.83 | 6.30 | 8.48 |

- Same favourite kind among the 50 similar people: 53%, by chance 18%.
- How many similar people (20 films tried): 5 → 3.78, 10 → 4.43, 50 → 5.82, 200 → 5.85, 1,000 → 5.41. The 50 was fixed before the first run.
- Size of the shop: 60 people 4.20, 100 people 4.55, 300 people 5.24, 1,000 people 5.66, 3,000 people 5.82.
- Different films shown to the 1,000 new people: 19 (popular), 289 (similar people).

The 20 films that people like most lose all their likes, and then n random people try each of them. How often are these films shown, per 1,000 people with ten films each?

| Before | n = 0 | 10 | 30 | 100 | 300 |
|---|---|---|---|---|---|
| 1,580 | 0 | 0.15 | 0.7 | 26 | 363 |

Limits: We made the world so that taste comes in kinds; that's why similar people exist at all. How much better the method is depends on our choices (chances 0.9, 0.5 and 0.1, and people who choose their own kinds three times as often). Tastes never change here, and everybody says honestly what they like. Only the likes are used, not the dislikes.

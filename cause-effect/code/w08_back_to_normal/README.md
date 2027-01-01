# Back to normal

After the worst day comes a better one, without any medicine. This is called regression to the mean. (Why? Cause and Effect, episode 8, 1 January 2027.)

```
python normal.py        # needs only NumPy, a few seconds; writes results.json
```

**1. A useless tea.** 100,000 made-up people. Each has a usual level of feeling well (average 60 of 100 points, spread 8), and good and bad days around it (spread 10). On a very bad day (under 40 points), they drink a tea.

| | Points |
|---|---|
| People with a very bad day today (5.9% of all) | **34** |
| The same people one week later | **50** |
| Their own usual level | 50 |
| Feel better after a week | **91%** |
| People with a very good day (over 80): today, and a week later | 85, 70 |

They don't come back to 60, but to *their own* usual level, 50: people with a low level have more very bad days.

**With a coin** (only half of the people with a bad day get the tea):

| | With tea | Without tea | Difference |
|---|---|---|---|
| The tea does nothing | +16 | +16 | **0** |
| The tea really brings 5 points | +21 | +16 | **5** |

**2. Shops.** 200 made-up shops in a town, sales are half skill and half luck. Average of 5,000 towns:

| | Year 1 | Year 2 |
|---|---|---|
| The worst 20 (get a coach who does nothing) | 75 | 88 |
| The best 20 (get a prize that does nothing) | 125 | 112 |

84% of the worst get better, and 83% of the best get worse. In the town on screen (seed 80): 75 → 86 and 127 → 114.

**3. Real bikes.** Bikes rented per day in Washington, 2011 and 2012. For each of the 24 months, the worst and the best day, and the day one week later (average of the 24 months):

| | That day | One week later |
|---|---|---|
| Worst day of the month | 2,026 | **4,366** |
| Best day of the month | 6,011 | **4,805** |
| Average day | 4,523 | |

So one week later, it's almost a normal day again. (It was better than the worst day, and worse than the best day, in all 24 months. But that's partly automatic: if the later day is in the same month, it can't be worse than the worst day. So we don't use it as evidence.)

Bad days have real causes here, for example rain. But the rain isn't there every week, so it works like bad luck.

**How far back?** As far as the share of luck: 0% luck, nothing comes back; 50% luck, half of the way; 100% luck, all the way to the average. This holds for the simple worlds here, where level and luck have bell-shaped distributions.

What was chosen: the one person on screen is seed 82 with a usual level of 60, and the 300 people are the first ones of seed 81. The week in between is long enough here, because good and bad days are independent of each other. In real life, a bad phase can last longer.

Data: Bike Sharing (H. Fanaee-T), UCI 275, CC BY 4.0 (loaded by `classic-ml/code/data.py`).

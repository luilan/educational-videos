# Before and after, with a twin

Everything changes over time. So compare the change with the change of a neighbor: *difference in differences*. (Why? Cause and Effect, episode 12, 1 January 2027.)

```
python twin.py          # needs only NumPy; writes results.json
```

**1. Toy towns.** The library of the blue town opens on Sundays, too. The truth: +15 visitors per day. Both towns also have a common slow rise, and good and bad years. Eight years before, four years after.

| | Before and after | Side by side | With the twin |
|---|---|---|---|
| The pair on screen (seed 120) | 52 | 72 | 12 |
| Average of 2,000 worlds (truth: **15**) | 52 | 75 | **15** |
| Middle 95% of the worlds | 20 to 83 | 70 to 81 | 8 to 22 |

**2. False twins.** The Sundays bring nothing (truth: **0**), but blue grows by 3 visitors a year more than orange, all the time.

| | With the twin |
|---|---|
| The pair on screen | 15 |
| Average of 2,000 worlds | **18** |

**The check.** Does the gap between the towns already grow in the eight years before? (Slope of the gap, 5% limit.) It finds **82%** of the false twins, and gives a false alarm for 5% of the real ones. It can't say what happens *after* the start: if something else comes to only one of the towns in the same year, no check of the years before will find it.

**3. London, 1849 and 1854.** In 1849, both water companies had dirty water. In 1854, only Southwark and Vauxhall ("orange") did. Cholera deaths from John Snow, *On the Mode of Communication of Cholera*, 2nd edition, 1855, Table XII ([Gutenberg 72894](https://www.gutenberg.org/ebooks/72894), public domain); our sums match the sums in his table.

| | 1849 | 1854 (to 21 October) | Change |
|---|---|---|---|
| 12 areas with (almost) only orange water | 2,261 | 2,458 | **+9%** |
| 16 areas with both | 3,905 | 2,547 | **−35%** |

With the same change as the twin, we'd expect 4,245 deaths in the second group. There were 2,547: **40% fewer**.

*Dose:* the share of people with blue water in an area (Snow 1856, Table VI) against the change of the deaths: correlation −0.80 (27 areas with at least 50 deaths in 1849, change on a doubling scale).

**Limits**

- *The ruler matters.* We compare percentages. With numbers (+197 in the first group), we'd expect 4,102 deaths, and the result is 38% instead of 40%. If the groups have very different sizes, that choice can change the answer, so make it before you look.
- There's only one epidemic before the change in this table, so the check for drift isn't possible. The two groups could have developed differently for other reasons.
- Snow calls the 12 areas "only" Southwark and Vauxhall. In his later paper, some of them have a few Lambeth houses (up to 9%), which he explains for several of them by streets on a border.
- These are deaths, not deaths per person. If more people moved into one group between 1849 and 1854, that's in the numbers, too.

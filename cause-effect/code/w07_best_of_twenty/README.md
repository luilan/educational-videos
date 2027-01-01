# The best of twenty

We test twenty teas, and none of them works. In most labs, at least one of them still "changes your memory". (Why? Cause and Effect, episode 7, 1 January 2027.)

```
python twenty.py        # needs only NumPy, about 3 seconds; writes results.json
```

A made-up lab. Each tea gets its own fair experiment with 200 people: a coin decides who drinks it, then a memory test (average 50 words, spread 10). A "find" is a difference that chance alone makes in fewer than 5 of 100 experiments (here: more than 2.8 words, up or down).
20,000 labs for each number.

**No tea works**

| Teas tested | Labs with at least one find | With the stricter limit | Typical best difference |
|---|---|---|---|
| 1 | 5% | 5% | 1.0 words |
| 5 | **23%** | 5% | 2.1 |
| 10 | 40% | 5% | 2.6 |
| 20 | **65%** | **5%** | 3.0 |
| 50 | 93% | 5% | 3.5 |
| 100 | **99%** | 5% | 3.8 |

By formula: 1 − 0.95^20 = 64%.

Stricter limit: 5% divided by the number of questions (the Bonferroni correction), here 4.3 words for twenty teas. If we test the winner again with 200 new people, **2.5%** of the false winners pass again in the same direction.

**One useless tea, twenty groups of people:** **43%** of 4,000 labs find something in at least one group. It's less than 65% because the groups overlap. In this simulation, every person belongs to each group with a chance of one half; real groups, such as "born in May", are often much smaller.

**One of the twenty teas really brings 5 more words**

| | Finds the real tea | Finds at least one false tea, too |
|---|---|---|
| Usual limit | 94% | 62% |
| Stricter limit | **70%** | 4% |
| Usual limit, and every find is tested again with 200 new people | **89%** | 2% |

The second test wins here, but it needs more people: about 200 more for each find. With the same extra people in the first experiment, the stricter limit would also do a little better.

What was chosen: the ten labs on screen are the first ten of seed 70 (five of them have a find), and the second tests are the next random numbers of the same seed. "Ginger" in the headline is only an example. The teas are all made up, and nothing here is about real teas.

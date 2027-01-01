# Only the survivors

If you only look at what is left, you can learn the opposite of the truth. (Why? Cause and Effect, episode 9, 1 January 2027.)

```
python survivors.py     # needs only NumPy; writes results.json
```

The question about the planes is from the Second World War. Abraham Wald worked on it in 1943: how do you learn where planes are weak, if you only see the ones that return? The worlds and all numbers here are our own, not his data.

**1. Planes.** Four areas (engine, cockpit, wings, tail) are hit equally often, on average 0.75 times each per flight. A hit in the engine brings the plane down with 50%, any other hit with 5%.

The 120 planes on screen (seed 90):

| Holes in the | Engine | Cockpit | Wings | Tail |
|---|---|---|---|---|
| 70 planes that came home | **29** | 45 | 51 | 45 |
| 50 planes that didn't | **61** | 37 | 48 | 42 |

200,000 planes:

| | Engine | Cockpit | Wings | Tail |
|---|---|---|---|---|
| Holes per plane, all planes | 0.75 | 0.75 | 0.75 | 0.75 |
| Holes per plane, only planes at home | **0.37** | 0.71 | 0.71 | 0.71 |
| Come home with armor there (without armor: 61%) | **74%** | 62% | 63% | 63% |

Armor means here: a hit in this area is half as dangerous.

**2. Shops.** 10,000 shops start with 100, half careful and half bold. Each year, the money of a careful shop changes by 0 ± 10%, of a bold one by −4 ± 40%. A shop that falls under 50 closes for good, and we count its money as 0. After 10 years (average of 300 repeats):

| | Bold | Careful |
|---|---|---|
| Among the best 100 | **100%** | 0% |
| Closed | **77%** | 3% |
| Average money, only the shops that are left | 209 | 102 |
| Average money, all that started | **48** | **99** |
| End with more than at the start | 16% | 44% |

The 60 shops on screen are seed 91: 20 of 30 bold ones closed, none of the careful ones.

**Limits.** We chose the worlds so that the trap is clear. The bold shops are worse on average because we made them so (−4% a year), and a closed shop counts as 0, which is hard: a real owner may keep something. If being bold paid off on average, the magazine could be right, but it still couldn't know it from the winners alone. This isn't advice about money. Real bullets don't hit all areas equally often, either.

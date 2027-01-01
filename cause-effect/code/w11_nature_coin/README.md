# Nature flips the coin

In London in 1854, two water companies had their pipes in the same streets, one with dirty water, one with cleaner water. John Snow used it as an experiment that nobody had planned. (Why? Cause and Effect, episode 11, 1 January 2027.)

```
python snow.py          # needs only NumPy; writes results.json
```

**Sources** (public domain; the numbers were read in the texts themselves, and Table IX also in a scan of the book):

- John Snow, *On the Mode of Communication of Cholera*, 2nd edition, 1855 ([Gutenberg 72894](https://www.gutenberg.org/ebooks/72894), [scan](https://archive.org/details/b28985266)): Tables VIII and IX
- John Snow, *Cholera and the Water Supply in the South Districts of London in 1854*, 1856 ([Gutenberg 66507](https://www.gutenberg.org/ebooks/66507)): Table I

**1. All houses** (Table IX, 9 July to 26 August 1854):

| | Houses | Deaths | Per 10,000 houses |
|---|---|---|---|
| Southwark and Vauxhall ("orange"), water from the middle of the city | 40,046 | 1,263 | **315** |
| Lambeth ("blue"), since 1852 from above the sewage | 26,107 | 98 | **37** |
| Rest of London | 256,423 | 1,422 | 55 |

If the water didn't matter, we'd expect about 537 deaths with Lambeth water, not 98. Two small things in the original: 98 of 26,107 is 37.5, which Snow prints as 37, and for the rest of London he prints 59, but his own numbers give 55.

**2. Only the same places.** Table IX isn't a comparison within the same streets: it counts all houses, and whole areas had only Southwark and Vauxhall water. In 1856, Snow had the number of people with each water per sub-district. We take the 15 sub-districts where each company supplied at least 1,000 people:

| | Orange | Blue |
|---|---|---|
| People | 106,309 | 139,472 |
| Deaths in the first seven weeks | 506 | 94 |
| Per 10,000 people | **48** | **7** |

Orange is higher in **15 of 15**. Within the same places, the risk is **6.3 times** as high (Mantel-Haenszel; 4.7 to 8.6 if we draw the 15 places again and again). 15 heads in a row happen once in 32,768 tries.

**3. A toy town where the water does nothing,** but the families choose the company, and crowded homes buy the orange one more often (average of 500 towns with 20,000 people):

| | Blue | Orange |
|---|---|---|
| Sick per 1,000 | 26 | **50** |
| People per room (before) | 1.8 | 2.2 |
| Sick per 1,000, equally crowded homes | 38 | 38 |
| Sick per 1,000, if a coin decides | 38 | 38 |

**Limits**

- "As good as a coin" is an argument, not a fact. The owners chose their company, but years earlier, when the companies were competing and both waters were dirty. Snow writes that there was no difference between the houses or the people, but he gives no table for it.
- Snow says himself that the numbers of people per sub-district leave out the streets without any death (about one ninth of the houses). So both rates are a bit too high. He expected the ratio to stay almost the same.
- Cholera passes from person to person, so the deaths aren't independent of each other. That's why we count places and not single deaths for the question of chance.
- The limit of 1,000 people is our choice.

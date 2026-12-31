# Classic Machine Learning, From Scratch (planned 30 Dec 2026)

Most of the machine learning that runs in companies isn't a language model. It is a table with rows and columns, and a method that is 20 to 100 years
old. This series builds the most important ones with NumPy only, tests them on real public tables, and asks each time: **is it better than the
simple thing we had before?** Every method goes on one scoreboard, and stays there until the finale.

About 2-2.5 minutes each, study guide and code as usual. Ids b01-b14, code in `code/bNN_<topic>/`. No machine learning library: every method is written in NumPy.
Prerequisites: Foundations (gradients, probability, train/validation data). PCA is already in Math for ML (m05), so it isn't repeated here.

## Data (downloaded by a script, not copied into the repo)

| Name | What | Source and licence |
|---|---|---|
| Bikes | 17,379 hours of a bike rental in Washington, 2011-2012: how many bikes in this hour? | UCI 275, Bike Sharing, CC BY 4.0 |
| Bank | phone calls of a Portuguese bank: does the customer say yes? (few do) | UCI 222, Bank Marketing, CC BY 4.0 |
| Wine | 6,497 wines, 11 measurements, a grade | UCI 186, Wine Quality, CC BY 4.0 |
| Penguins | 344 penguins, 3 species, 4 measurements | palmerpenguins, CC0 |

Rules for the scoreboard: bikes are split by time (train on the past, test on later weeks), never at random. The test part is used once per method. Columns
that give the answer away (in Bikes `casual` and `registered`, in Bank the length of the call) are left out, and b04 shows what happens if they aren't.

## Episodes

| Id | Title | Idea | Test |
|---|---|---|---|
| b01 | Beat the Average | A baseline first: the average, then the average for this hour of the day. A model is only good compared with something | Bikes: error of three guesses without any learning method |
| b02 | The Best Straight Line | Linear regression: squared error, solved in one step or by gradient descent | Bikes: line on temperature, then on all columns; both ways give the same weights |
| b03 | Give It Better Columns | An hour is not a number (23 is next to 0): categories, and columns that work together | Bikes: the same linear method with raw and with better columns |
| b04 | Too Good to Be True | Leakage: a column that knows the answer; a random split that shows the future | Bank and Bikes: score with and without the leak |
| b05 | Yes or No | Logistic regression: from a number to a probability | Bank: probabilities against what really happened |
| b06 | 88% Right, and Useless | Rare cases: accuracy, hits, false alarms, and where to put the limit | Bank: always "no" against a model; the limit from the cost of a call |
| b07 | Ask Your Neighbours | k nearest neighbours; distance needs scaling; many columns make everybody far away | Wine: k, scaling, and useless extra columns |
| b08 | Twenty Questions | Decision trees: the best question first; deep trees learn the noise | Bikes: depth against error on known and on new weeks |
| b09 | Ask a Crowd | Random forests: many different trees, averaged | Bikes: 1 to 200 trees; what happens if all trees are the same |
| b10 | Learn from the Mistakes | Gradient boosting: each small tree corrects the ones before | Bikes: the scoreboard's main candidate; when more trees make it worse |
| b11 | Groups Without Names | k-means: groups without labels, and why the start matters | Penguins: groups against the real species; bad starts; how many groups? |
| b12 | Which Column Matters? | Shuffle one column and look at the error; two columns that say the same hide each other | Bikes: importance, and a copy of a column that halves it |
| b13 | Tables Against Neural Networks | A small network, and a language model that reads rows, against boosting | Bikes and Bank: same split, same rules, with training time |
| b14 | The Whole Scoreboard | Finale: all methods, with error bars, time and size: which one would you use? | Everything on the last weeks, which no episode has used |

Notes for production:

- Keep the last eight weeks of Bikes unopened until b14, and write in every README which weeks were used.
- Error bars on every comparison (bootstrap over days, not over hours: hours of one day are alike).
- "88%" is checked: 88.3% of the 45,211 customers in bank-full.csv said no.
- The titles are questions of the test, not promises: if boosting doesn't win, the finale says so.

## Done

- **b01** (30 Dec 2026, 2:14): test weeks 11 Sept to 5 Nov 2012. Wrong by (bikes an hour): average of the past 199, by hour and kind of day 118, the same from the last 8 weeks
  58, same hour last week 62 (difference 4, range -4 to 12: no winner). The rental grew from 73 to 281 bikes an hour. **The number to beat: 58.** For b02: the line needs a column
  for growth, or only recent data, or it will be too low as well.
- **b02** (30 Dec 2026, 2:16): line on temperature 185, all columns 155, only the last 8 weeks 151; the simple guess (58) wins clearly. Normal equations and gradient descent give the same
  weights. "Bad weather" has the weight +36 next to humidity, but on its own worse weather means fewer bikes. For b03: hour as 24 columns, hour x workday, and growth; same method.
- **b03** (30 Dec 2026, 2:24): same linear method; each hour a column 110, by kind of day 88, growth for each hour 52, weather by part of the day **48** (better than the simple guess by 5 to 16).
  Columns chosen on trial weeks (17 July to 10 Sept 2012). With growth in the table, the last 8 weeks only are worse (66). **New number to beat: 48.** The line uses the real weather of each hour.
- **b04** (30 Dec 2026, 2:10): `registered` + `casual` give 0, one of them 15; "copy the neighbour hours" 38 on a random split and 229 on later weeks; bank: yes in 0.2% of the calls under a minute,
  48% over ten minutes. Yes among the first 904 of 9,043 later customers: chance 286, honest columns 631, only the call length 599. For b05: `bank()` in data.py, split by time (first 80%); the share of
  yes jumps from 7% (old) to 32% (new), so probabilities will be too low: show it.
- **b05** (30 Dec 2026, 2:16): logistic regression; same months: 12% guessed, 12% real; later months: 13% guessed, 37% real (yes went from 7% to 32%), but 623 yes among the first 904 (chance 286,
  straight line 622). One shift of all sums repairs it if the new share is known. For b06: "always no" is right for 88.3% of all customers, but only for 68% of the last 20%: say which customers.
- **b06** (30 Dec 2026, 2:16): all 45,211 customers, guesses from models that never saw them (five random parts). Always no: 88.3% right, 0 hits. Limit 50%: 89.3% right, recall 17%, precision 67%,
  37,975 euros. Limit 10% (= 5 euros a call / 50 a yes, our own example): 62% right, recall 73%, precision 20%, 93,840 euros. Later 20%: limit 10% earns 70,030, calling everybody 97,585.
- **b07** (30 Dec 2026, 2:08): Wine Quality without copies (6,497 rows, 5,320 different wines). Error in grades: average 0.69, neighbours raw 0.63, scaled **0.55** (k = 15), straight line 0.55 (no
  winner). 100 random columns: neighbours 0.63, line 0.56. With the copies left in, k = 1 looks like 0.47, really 0.61. For b08: check that a tree really ignores random columns (the outro says it can).
- **b08** (30 Dec 2026, 1:57): decision tree on the plain table of b02 (8 columns). Trial weeks: best depth 10 (47), deepest tree 0 on known hours and 57 on new ones. Test: tree **54** (49 to 59),
  simple guess 58 (4 worse, range 0 to 9), raw line 155, line with better columns 48 (still the number to beat). 100 random columns: 54 -> 57, 355 of 797 questions are about noise. `tree.py` has a
  `Tree` class with `columns`/`rng` for random columns at each question: use it in b09 and b10. A tree can't guess more than it has seen (largest answer 800, largest truth 977).
- **b09** (30 Dec 2026, 2:08): random forest on the plain table, 200 deep trees, rows drawn again, 6 of 8 columns at each question (chosen on the trial weeks: 42.7; few columns are bad here, because
  the hour is needed). Test: **41.3** (38 to 46), better than the line with better columns by 6.3 (3.0 to 9.6). One tree alone 66, five identical trees 58. **New number to beat: 41.** Half forest and half
  line: 42.5, no gain. Out-of-bag error is 25, far too good, because the unseen hours have known neighbours in time (b04's leak). For b10: boosting must beat 41.3 with settings from the trial weeks.
- **b10** (31 Dec 2026, 2:06): gradient boosting on the plain table, 20 settings on the trial weeks; best: depth 8, step 0.03, 332 trees (38.6; forest 42.7). Test: **44.9** (41 to 49), the forest (41.3) is
  better by 3.6 (1.6 to 5.7); against the line with better columns (47.7) no clear winner (-1.1 to 6.4). Step 1: best with 2 trees (56), then up to 71. Half boosting and half forest 41.7. **Number to
  beat is still 41.** For b13: use the same trial/test rule, and count how many settings were tried.
- **b11** (31 Dec 2026, 1:55): k-means on 342 penguins, 4 scaled measurements. k = 3: 313 right (92%), all 123 Gentoo right. 1,000 random starts: 499 best end, 253 almost as good (381 against 379, and even 326-330
  right), 248 stuck (486, 221 right); k-means++ helps little (223 stuck). Silhouette prefers k = 2 (0.53). k = 5 splits the Gentoo by sex (55/2 and 6/56). Not scaled: 198 right. Noise gives 107/116/119.
- **b12** (31 Dec 2026, 2:06): b09's forest (41.3) on the test weeks. Shuffle: hour +192, workday +56, humidity and temperature +14, weather +4, wind, month and day number 0. Remove and grow again: hour +123, **day
  number +56** (97 instead of 41): all test days are later than every question about the day, so shuffling them changes nothing. Shuffled on known hours, the day number has +50. Copy of the hour: 91 and 101
  instead of 192; copy of the temperature: 5 and 5 instead of 14, both together 17. For b13: small network and a language model on the same split; for b14 the sealed weeks from 6 Nov 2012.
- **b13** (31 Dec 2026, 2:27): NumPy network (2 x 32, 40 settings on the trial weeks; plain table 44, column for each hour 38). Test: **39.7**, the forest 41.3 (network better by 1.6, range -0.4 to 3.7: no clear
  winner); both averaged 39.1 (seen only after opening the test). Language models read the last 336 hours as text, 14 random test days: Sonnet 37.1 (29 to 47), Haiku 73.9; there network 39.7, forest 43.0, line 45.2,
  simple guess 59.8. All known bikes x1.7: same errors, so no stored numbers. Bank AUC on 600 customers: Sonnet 0.71, logistic 0.69, network 0.68, Haiku 0.67, no clear winner. Sonnet: 2.5 US cents and 6 s a day.
  For b14: fixed settings from here on, train on everything before 6 Nov 2012, open `bikes(sealed=True)` once. `network.py`, `forest.py`, `boost.py` can be used as they are; one sealed run for the language model.
- **b14** (31 Dec 2026, 2:37, finale): plan pushed as be8633a, then the closed weeks (6 Nov to 31 Dec 2012) opened once. Sonnet reading two weeks as text **35.2** (30 to 41), Haiku 53.0, boosting 56.7, forest 57.8, forest and
  network 58.1 (our bet), network 62.2, better line 68.2, tree 74.8, simple guess 108. Asked afterwards: three weeks (Thanksgiving, Christmas) make most of the gap; without month and day number Sonnet has 53.3 (holidays 44 ->
  112), with all bikes x1.7 36.4. A column "holiday time" brings the network to 51.3, the forest only to 56.8. We can't exclude that the model knows the public table. **Series complete.**

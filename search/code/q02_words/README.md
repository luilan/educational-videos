# Which words count?

Five ways to give points to a text. (Find It: Search and Recommendations, episode 2, 1 January 2027.)

- `../cranfield.py`: fetches the Cranfield test collection (1,400 texts about flight, 225 questions, judged by people in the 1960s) from the University of Glasgow. The texts are not in this repository. 112 questions, drawn by chance, are locked until episode 14.
- `rank.py`: the five ways on the 113 open questions. Writes `results.json`.

```
CRAN=~/cran python ../cranfield.py && CRAN=~/cran python rank.py      # a few seconds
```

| Points for each word of the question | First text is good (of 113) | Good texts in the first ten (95% range) |
|---|---|---|
| every time counts | 4 | 0.23 (0.12 to 0.35) |
| once | 41 | 1.70 (1.41 to 2.00) |
| once × weight, weight = log(all texts / texts with the word) | 54 | 2.40 (2.09 to 2.72) |
| times × weight | 46 | 2.08 (1.77 to 2.40) |
| (1 + log times) × weight | 59 | 2.54 (2.19 to 2.89) |

Differences on the same questions: once → weight +0.70 (0.50 to 0.90; 53 better, 5 worse). Weight → times × weight −0.32 (−0.55 to −0.10). Times → log +0.46 (0.31 to 0.62). Weight alone → log +0.14 (−0.04 to 0.33; 28 better, 17 worse): not clear.
By chance, 0.06 of ten texts would be good; there are 8.5 good texts for each question on average.

Notes:

- The judgements have levels 1 to 4, and one text for each question has the code −1. The note that comes with the collection doesn't explain this code. These texts are found best of all by our search (57% of them in the first ten, against 21 to 37% for the other levels), so we count them as good, like all
  listed texts.
- A text that isn't on the list counts as not good, also if nobody looked at it.
- "what" is in only 16 texts and gets a high weight (4.5), although it says nothing about the topic.
- The first text is long with simple counting: 577 words on average, against 161 for all texts. With the log way it's still 278. That's the topic of episode 3.
- Words are letters and digits in lower case. No word list is removed, and endings stay (episode 5). The example (question 3) is chosen, because it has two rare words.

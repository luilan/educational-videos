# Find It: Search and Recommendations, From Scratch

How does a search box find the right page among millions, in a moment? This series builds a search engine step by step, in plain Python: the index, which words count, typos, links, meaning, and at the end recommendations.
Every step has to beat the one before it on questions with known answers. Plan: [PLAN.md](PLAN.md).

| Episode | Title | What we found |
|---|---|---|
| q01 | Don't Read Everything | 20 novels, 10,964 pages, 2.7 million words. “White whale”: page by page 2,721,735 words, with an index at most 1,467 page numbers, the same 142 pages, about 180 times faster (300 other searches: about 50 times). Building pays from the 10th search on |
| q02 | Which Words Count? | 1,400 texts, 113 judged questions. Good texts in the first ten: count every time 0.2, every word once 1.7, rare words more 2.4, how often × how rare only 2.1, with a flatter curve 2.5 (the last step over “rare” isn't clear) |
| q03 | Long Texts Cheat | 100 giants (ten texts glued together) take 9.6 of the first ten places. Without them, the first ten have 266 words instead of 161; dividing by the length gives 85 and isn't better. BM25: 167 words, 3.0 good texts instead of 2.5 (44 questions better, 9 worse), 0.9 giants |
| q04 | Is It Any Good? | Two weaker searches: one wins by good texts in the first ten (2.5 against 2.3), the other by the first place (63 against 59 of 113). BM25 wins with all five measures. A perfect search would get 7.1 of ten. With one question, the better search looks better in 39% of the tries, with five in 80%, with twenty in 98% |
| q05 | One Word, Many Forms | Cutting off endings: “whales” is on 182 pages, with all its forms on 577. But evening becomes even, and knives stay apart from knife. On 113 whole questions: 3.0 → 3.1 good texts, could be luck; with only the rarest word of each question 0.9 → 1.1, clear. Keeping the first six letters does just as well |
| q06 | Did You Mean…? | 10,000 made-up typing mistakes: the most common near word repairs 84%, a near word by chance 62%. But names that the dictionary doesn't know get changed, too: Holmes → holes, 109 of 300. If one word in ten has a mistake, 79 of 100 changes are right and 12 hurt a word that was fine |
| q07 | Side by Side | 86 pages have “red” and “house”, none has a red house. With the place of each word, “white whale” goes from 142 pages to 84, but the index needs 2.9 times the memory. On 113 whole questions, pairs hardly help (2.98 → 3.03, could be luck), and with too much weight they hurt (2.52) |
| q08 | Who Links to You? | A toy web with 1,000 pages and a known truth: counting links finds 30 of the 50 best pages, PageRank only 23, because it splits the vote of a page. A farm of 100 new pages lifts a bad page to place 1. If the walker starts only from 20 checked pages, the farm is worth nothing, but one bought link still helps |
| q09 | Same Meaning, Other Words | Vectors from neighbours alone: nearest to “carriage” is “coach”. Invented twins find each other for 49 of 50 common words, but for 4 of 50 rare ones. Nearest to “laminar” is its opposite. Search by meaning alone is worse than words (2.5 against 3.0), but it finds 67 good texts that words miss |
| q10 | Almost the Nearest | 257,585 pieces of text in 500 groups: if we look only into the nearest group, we find 28% of the true ten nearest, with 20 groups 88%, about 16 times as fast as looking at all. What we get instead is nearly as similar. With random vectors, 20 groups find only 28% |
| q11 | Better Together | Search by words finds 3.0 good texts in the first ten. Our own meaning search doesn't help it (2.9), a trained one does (3.5). A language model that reads the first 20 texts gets 4.0, and even a perfect reader could only get 4.4 |
| q12 | People Like You | In a made-up world, people like 2.4 of ten popular films, but 5.8 of ten that similar people liked. For people with the rarest taste, popular films are worse than random ones. New films without likes are never shown, however good they are |

Each episode has a study guide (`study/qNN_study.pdf`) and code (`code/qNN_<topic>/`).

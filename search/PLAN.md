# Find It: Search and Recommendations, From Scratch (planned 1 Jan 2027)

You type two words, and out of millions of pages the right one comes first. How? This series builds a search engine step by step: first finding at all, then finding fast, then the right order, then meaning instead of words,
and at the end recommendations, where nobody types anything. Every step has to beat the one before it on questions with known answers.

About 2-2.5 minutes each, study guide and code as usual. Ids q01-q14, folder `search/`, code in `code/qNN_<topic>/`. Plain Python and NumPy. No background needed; Foundations (vectors) helps from q09 on.

## Episodes

| Id | Title | Idea | Test |
|---|---|---|---|
| q01 | Don't Read Everything | The index: for each word, the list of its pages. Read two short lists, not the library | 20 public-domain novels: words read and time, with and without an index; from which search on does building it pay? |
| q02 | Which Words Count? | Rare words say more than common ones; the tenth time says less than the second | Cranfield test collection (1,400 texts, 225 questions with judged answers): count words, then weigh them |
| q03 | Long Texts Cheat | A long text contains every word by chance. BM25 and the length | The same questions; long and short texts glued together on purpose |
| q04 | Is It Any Good? | Precision, recall, and the order of the first ten. How many questions do you need? | The same engines, different measures, different winners? Ranges from resampled questions |
| q05 | One Word, Many Forms | whale, whales, whaling: cutting off endings helps, and hurts | Our own small stemmer: questions that get better and worse |
| q06 | Did You Mean…? | Typos: edit distance, and which correction is likely | Made-up typos with a known truth; rare names that get "corrected" away |
| q07 | Side by Side | "white whale" is more than white and whale: positions and phrases | Novels again: pages with both words against the phrase; the price in memory |
| q08 | Who Links to You? | PageRank: a page is important if important pages link to it | A toy web with known good pages, then a link farm that cheats |
| q09 | Same Meaning, Other Words | Words that appear with the same neighbours get similar vectors | Questions that share no word with their answer; vectors from our own texts |
| q10 | Almost the Nearest | Searching a million vectors without looking at all of them | Speed against missed neighbours, measured |
| q11 | Better Together | Words and meaning in one list, and a slow, careful reader for the top ten | Cranfield: each part alone and together; a language model as the reader |
| q12 | People Like You | Recommendations from what others liked, without knowing why | A toy world with known tastes; new users and new things; "most popular" as the line to beat |
| q13 | The Loop | What is shown gets clicked, and what is clicked gets shown | A toy shop where all things are equally good; the repair: show by chance sometimes |
| q14 | The Whole Search Box | Finale: everything together, on questions that we didn't look at while building | Half of the questions stay locked until the end |

## Rules

- Every new part must beat the version before it, on the same questions; if it doesn't, the video says so.
- Questions used for choosing a setting are not used for the final number.
- Times are from our own server, in plain Python, and only compared with each other. What we count (words or entries read) is shown as well.
- Chosen examples are marked as chosen. Texts are public domain or open; we don't put other people's texts into the repository, only scripts that fetch them.
- Toy people only. Nothing about real users.

## Done

- **q01 Don't Read Everything** (1 Jan 2027, 2:13). Library of 20 Gutenberg novels (`books.py`, texts not in the repository). White whale 142 pages (140 Moby-Dick); scan 2,721,735 words, 0.026 s; index 1,467 entries, 0.00014 s; building 0.25 s. For q02-q05: Cranfield is at ir.dcs.gla.ac.uk (cran.tar.gz, 1,400 texts, 225 questions). 47 pages with "whales" only: open point for q05. "White whale" as a phrase: q07.
- **q02 Which Words Count?** (1 Jan 2027, 2:21). Shared `code/cranfield.py`; 112 questions locked (seed 14), never look at them before q14. Good in the first ten: 0.23, 1.70, 2.40, 2.08, 2.54. TF × IDF is worse than IDF alone (−0.32), the log repairs it, but the log against IDF alone isn't clear (+0.14, −0.04 to 0.33). First texts are still too long (278 words against 161): q03. "what" gets a high weight.
- **q03 Long Texts Cheat** (1 Jan 2027, 2:16). BM25 (k 1.5, b 0.75) 2.98 against 2.54 (+0.27 to +0.63), chosen by cross-validation 3.05; ÷ length 2.33. 100 giants: 9.6 of the first ten → 0.9. Good texts are as long as all texts (160 and 161): an idea in the draft ("long texts often say more") was wrong here and went out. BM25 with these values is the version to beat from now on.
- **q04 Is It Any Good?** (1 Jan 2027, 2:20). BM25: precision 0.298, recall 0.404, first place 78 of 113, nDCG 0.478; ceiling 7.1 of ten. Small groups of questions are drawn with repetition (without, large groups look too certain). From now on, report good texts in the first ten and nDCG, chosen before looking.
- **q05 One Word, Many Forms** (2 Jan 2027, 2:10). Own rules (`ours`), written before looking: 2.98 → 3.08 (−0.03 to +0.21), nDCG 0.478 → 0.490, unclear; only -s 3.10 (+0.01 to +0.23); first six letters 3.10 (best of nine lengths). Only the rarest word: 0.88 → 1.08, clear. BM25 with exact words stays the base; the endings can be an option in q11 and q14. For q06: the novels have rare names.
- **q06 Did You Mean…?** (2 Jan 2027, 2:13). Dictionary from 19 novels, test on the 20th. Repaired 84.1% (by chance 61.8%), wrong word 9.3%, hidden 3.5%; right words changed 1.5%, main names 109 of 300. Accents must be removed first (q01's words() cuts Rostóv into pieces). Base rate: one word in ten is an assumption. For q07: positions in the index.
- **q07 Side by Side** (2 Jan 2027, 2:14). Places in the index: white whale 142 → 84 pages, red house 86 → 0; memory 1.83 → 5.30 MB; 721,040 pairs. Cranfield with pairs: 2.98 → 3.03 (unclear), nDCG 0.478 → 0.485 (just clear), weight 2: 2.52. BM25 with words stays the base.
- **q08 Who Links to You?** (2 Jan 2027, 2:26). Surprise: counting links 29.9 of 50, PageRank 23.3 (worse in 20 of 20 webs), because of the split vote; with 10 links on every page 29.8 and 28.6. We kept the web as planned and explained it. Farm of 100: place 1; jumps to 20 checked pages: the farm is worth nothing (22.2 of 50); one bought link 630 → 289.
- **q09 Same Meaning, Other Words** (2 Jan 2027, 2:24). PPMI + SVD (100), window 5, no tuning. Twins 4 / 28 / 43 / 49 of 50. Cranfield by meaning 2.47 (BM25 2.98), only meaning 67, only words 125: for q11 (both together). `q09_meaning/meaning.py` has vectors(docs); for q10 use its vectors, or random ones, for a big search. A 2-D map of the words didn't work (ships and colours on one spot).
- **q10 Almost the Nearest** (2 Jan 2027, 2:10). Own k-means groups (500) over 257,585 pieces: 1 group 28%, 20 groups 88% (16x faster), 50 groups 96%; random vectors 28% with 20. Keep the pieces of a group together in memory, or the speed is gone. For q11: BM25 + meaning, and a slow reader for the top ten.
- **q11 Better Together** (2 Jan 2027, 2:15). Joined by 1/(60+place). Words 2.98, + own meaning 2.92, + MiniLM 3.45, + reader (Haiku, 20 texts) 3.96; perfect reader 4.44, perfect search 7.1. Reader on words alone: first text good most often (99 of 113). Second and third reader runs decided after the first. For q14: words + trained + reader is the candidate, on the locked questions.
- **q12 People Like You** (2 Jan 2027, 2:18). Toy world (8 kinds, 500 films, 3,000 people), cosine of likes, 50 people. Popular 2.40, similar 5.82, knows everything 8.53; rarest taste 1.18 / random 1.90 / 4.66. 20 good films without likes: shown 0 times; after 300 random tries each 363 instead of 1,580 per 1,000 people. For q13: a shop where all things are equally good, and showing by chance as the repair.

# Who links to you?

PageRank against simply counting links, on a toy web with a known truth, and a link farm that cheats. (Find It: Search and Recommendations, episode 8, 2 January 2027.)

`python links.py` (a few seconds) writes `results.json`. 1,000 made-up pages with a hidden quality from 0 to 1, each with 1 to 19 links. With a chance equal to its own quality, a page chooses the best of 5 pages for a link, otherwise any page. Mean of 20 webs, how many of the 50 best pages are in the top 50 (chance: 2.5):

| Web | Count links | PageRank |
|---|---|---|
| as above | 29.9 | 23.3 (worse in 20 of 20) |
| nobody is careful (links say nothing) | 2.4 | 2.4 |
| every page has 10 links * | 29.8 | 28.6 (3 better, 13 worse) |
| many more careless pages * | 23.3 | 18.8 (0 better, 19 worse) |
| both * | 23.4 | 24.8 (12 better, 5 worse) |

\* tried after seeing the first row, to find out why counting wins: PageRank splits the vote of a page between its links, and here the number of links says nothing about the quality.

A page from the worst tenth cheats. Its place among all pages, middle of 20 webs:

| | No cheat | 10 new pages | 30 | 100 | 1,000 | One link from the top page |
|---|---|---|---|---|---|---|
| count links | 624 | 180 | 3.5 | 1 | 1 | 520 |
| PageRank | 568 | 174 | 12 | 1 | 1 | 334 |
| PageRank, jumps only to 20 checked pages | 630 | 630 | 630 | 630 | 630 | 289 |

The 20 checked pages are drawn from the 100 best. With them, 22.2 of the 50 best are found instead of 23.3.

Limits: a toy. Real links aren't made like this, the real web is much bigger (so a farm needs more pages), and real search engines use many other signs. The idea with checked pages is known as TrustRank.

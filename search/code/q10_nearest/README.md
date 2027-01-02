# Almost the nearest

Find the nearest vectors without looking at all of them, and count what gets lost. (Find It: Search and Recommendations, episode 10, 2 January 2027.)

`OPENBLAS_NUM_THREADS=1 python nearest.py` (about 40 seconds, needs numpy and scipy; get the novels first with `../q01_index/books.py`) writes `results.json`. 19 novels in 257,585 pieces of 10 words, each one a vector of 100 numbers (`../q09_meaning`). 1,000 questions are pieces of the 20th novel, Dracula. k-means makes 500 groups.

| Groups opened | Found (of the true ten nearest) | Looked at (centres + pieces) | Time per question | Random vectors: found |
|---|---|---|---|---|
| 1 | 27.9% | 0.5% | | 3.3% |
| 2 | 41.8% | 0.8% | | 5.8% |
| 5 | 63.3% | 1.7% | | 11.1% |
| 10 | 77.4% | 3.1% | | 17.9% |
| 20 | 87.9% | 6.0% | 0.4 ms | 27.8% |
| 50 | 96.1% | 13.8% | | 47.4% |
| 100 | 98.8% | 25.5% | 2.0 ms | 67.0% |
| all | 100% | 100% | 6.5 ms | 100% |

The nearest piece is in the nearest group for 31% of the questions. Average similarity of the ten: 0.821 (true), 0.819 (with 20 groups).

Limits: plain numpy with one thread, times from our server. The speed depends on the order in memory: when the pieces of a group were scattered (an earlier run with four threads), 20 groups were only twice as fast. The number of groups (500, about the square root of the number of pieces) was fixed before, and not tuned. Other methods (graphs like HNSW, compressed vectors) weren't tested.

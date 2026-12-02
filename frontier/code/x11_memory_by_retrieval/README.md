# The Frontier, episode 11 · Memory by Retrieval

Episode 10's agent (Qwen2.5-0.5B-Instruct) and benchmark (`memory_bench.py`), with a retrieval memory: every feedback
line is embedded with all-MiniLM-L6-v2 (mean-pooled, normalized; loaded with plain transformers) and stored; before
each question the memory recalls the k most similar lines by cosine similarity, in time order. Variants: k = 3,
k = 8, and k = 3 with a recency bonus (similarity + 0.5 × position, 0 for the oldest line and 1 for the newest).

```bash
pip install -r requirements.txt
python retrieval.py 6      # ~2 h on a shared CPU → results.json, run_log.txt
```

Results (2026-12-02), with episode 10's numbers for comparison:

| Memory | Retention | Adaptation | Transfer | Overall | Prompt tokens | Hit | Stale (adaptation) |
|---|---|---|---|---|---|---|---|
| long context (ep. 10) | 34.9% | 25.0% | 8.2% | 27.5% | 1,373 | | |
| retrieve 3 | 90.4% | 38.9% | 8.2% | 62.9% | 140 | 77% | 94% |
| retrieve 8 | 78.1% | 30.6% | 10.2% | 55.0% | 285 | 86% | 100% |
| retrieve 3 + recency | 77.4% | 58.3% | 4.1% | 57.9% | 143 | 87% | 17% |
| oracle (ep. 10) | 91.1% | 100% | 6.1% | 75.0% | 63 | | |

- Hit: the recalled lines contain every rule the question needs at its current rate. Stale: on adaptation questions,
  the recalled lines contain an out-of-date rate.
- Task 151, "How many crinths is 7 crints?" (new rate 4, right 28): plain retrieval recalls the same question with
  the old answer (42) and answers 42; with the recency bonus it recalls new-rate lines and answers 28.
- More lines (k = 8) raise the hit rate but lower accuracy: more old lines, more to confuse a small model.

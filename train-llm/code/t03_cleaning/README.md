# Train Your Own LLM, episode 3 · Cleaning and Deduplication

How dirty is TinyStories, and does cleaning it make a better model? Five scripts:

```bash
python scan.py           # ~15 min: exact/normalised hashes, MinHash near-duplicates, quality flags, test overlap → scan.json, keep_ids.npy
python flags_check.py    # ~3 min: how many "unfinished" stories just end with "The End" → flags_check.json
python build.py          # pool of 300,000 stories → data/{raw,clean,dirty,dirty_heavy,valid}.bin (bytes)
./train_all.sh           # raw, clean, dirty, seed 0 (~11 min each with 8 threads)
./train_extra.sh         # dirty_heavy seed 0; raw, clean, dirty seed 1
python memo.py           # test loss on 2,000 fixed windows + recitation test → memo.json (~30 min)
```

Results (17 Dec 2026):

- 2,717,495 training stories: 1 exact (and normalised) duplicate; MinHash (64 hashes, 16×4 bands, word 5-grams) found
  12,126 candidate pairs, 1 with Jaccard ≥ 0.8; 0 stories also in the test set.
- Quality flags (15,937 stories, 0.59%): 10,463 not ending with . ! ? (of which 1,212 end with "The End": false
  positives; 9,250 really cut off), 5,359 repeat one sentence 3+ times, 339 odd characters, 58 under 40 words.
- Same model (d 128, 4 layers, 4 heads, bytes, ~0.86M parameters incl. embeddings), 7,000 steps × 16 × 256 = 28.7M
  bytes, lr 1e-3. Test loss (nats per byte, 2,000 windows of 256 bytes, ±0.008 95% interval each):

| data | seed 0 | seed 1 |
|---|---|---|
| as they are | 0.853 | 0.867 |
| cleaned (−0.59%) | 0.859 | 0.850 |
| dirty: 30% copies of 1,000 stories (~90× each) | 0.847 | 0.866 |
| heavy: 30% copies of 100 stories (~900× each) | 0.877 | – |

  Paired differences on the same windows: same data, seed 1 − seed 0: +0.013; cleaned − raw: +0.005 (seed 0),
  −0.017 (seed 1); dirty − raw: −0.006, −0.001; heavy − raw (seed 0): +0.024. Only heavy duplication is worse than all
  runs without duplication (one seed).
- Recitation: given the first 100 characters, greedy continuations match the real story for 3.1–4.1 characters on
  average for every model and every group (heavy model: 3.2 on its ~900× stories, 3.2 on ordinary ones); 0 of 300
  stories recited. The models are too small to memorise.

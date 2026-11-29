# The Frontier, episode 7 · Does It Understand Its Edits?

Episode 5's self-edited Qwen3.5-0.8B went from 34.8% to 42.4% on 1,000 fresh problems with six kept edits. This
episode takes those edits apart on the same 1,000 problems (add3, seed 3):

- **ask**: before anything is measured, the unedited model is shown each edit and asked whether it will make it
  better or worse at adding three 3-digit numbers, and why (greedy, one short answer).
- **alone**: each edit applied by itself to the original model.
- **leave-out**: the final model with one edit removed.

```bash
pip install -r requirements.txt
python ablate.py      # ~2.5 h on a CPU → ablate.json, ablate_log.txt
```

Results (2026-11-29):

| Round kept | Edit (stored w × factor) | Practice gain when kept | Alone (original 34.8%) | Final without it (final 42.4%) | Model's prediction |
|---|---|---|---|---|---|
| 2 | layer 1 post-attention × 0.9 | +2.1 | 35.0% | 42.4% | worse |
| 4 | layer 2 post-attention × 0.5 | +2.1 | 35.2% | 40.7% | worse |
| 6 | layer 2 post-attention × 0.5 | +2.1 | 35.2% | 40.7% | worse |
| 12 | layer 1 post-attention × 0.3 | +2.1 | 35.8% | 38.6% | worse |
| 16 | layer 6 post-attention × 1.5 | +2.1 | 36.1% | 40.1% | worse |
| 18 | layer 3 input × 1.1 | +2.1 | 35.8% | 42.5% | worse |

- The model predicted "worse" for all six, each time with the same textbook reason ("RMSNorm layers are designed to
  normalize the input distribution… scaling the weights… will distort the distribution").
- Alone, each edit adds 0.2–1.3 points (4.3 in total); together they add 7.6: the edits work together.
- Two of the six (rounds 2 and 18) can be removed at no cost; the most important (layer 1 × 0.3) costs 3.8 points.
- Every edit was kept for exactly one more practice problem (+2.1 points). The practice set could not tell a
  passenger edit from the most important one.

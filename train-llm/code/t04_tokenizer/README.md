# Train Your Own LLM, episode 4 · Training a Tokenizer

How big should the vocabulary be? `tok.py` trains byte-level BPE tokenizers (Hugging Face `tokenizers`) with 1,024,
4,096, 8,192 and 16,384 pieces on the 298,241 cleaned stories of episode 3 and encodes the data; `train_all.sh` trains
the same small model (width 128, 4 layers, 7,000 steps × 16 × 256 tokens) on each; `evaluate.py` scores loss per
character on 2,000 test windows (plus the byte model of episode 3); `equal_time.py` compares them at equal training
time.

```bash
pip install -r requirements.txt
python tok.py && ./train_all.sh && python evaluate.py && python equal_time.py     # ~2.5 hours with 8 threads
```

Results (17 Dec 2026):

| vocabulary | characters per piece | vocabulary table (width 128) | loss/char after 7,000 steps | bits/char | ms per step | loss/char after 750 s |
|---|---|---|---|---|---|---|
| 256 (bytes, episode 3) | 1.00 | 33K | 0.854 | 1.232 | 92 | 0.842 (finished) |
| 1,024 | 3.21 | 131K | 0.603 | 0.870 | 107 | 0.624 (finished) |
| 4,096 | 4.02 | 524K | 0.540 | 0.778 | 190 | **0.598** (step 3,500) |
| 8,192 | 4.14 | 1.05M | 0.537 | 0.774 | 291 | 0.630 (step 2,500) |
| 16,384 | 4.16 | 2.10M | 0.524 | 0.756 | 535 | 0.707 (step 1,000) |

(Characters per piece: tok.py measures 3.17/3.97/4.09/4.10 on the whole test set; evaluate.py's windows give
3.21/4.02/4.14/4.16. Loss after 750 s uses the 64-window validation log and each run's own learning-rate schedule, so
it is rougher.) The rest of the model has 0.79M parameters. Decision: 4,096 pieces for the big model.

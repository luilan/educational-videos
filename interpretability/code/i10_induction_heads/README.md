# Interpretability, Hands-On, episode 10 · Induction Heads, Hands-On

Induction heads (Olsson et al., "In-context Learning and Induction Heads", Anthropic, 2022) trained from scratch. A
2-layer, attention-only transformer (4 heads per layer, 64 dimensions, no MLPs) learns next-token prediction on
sequences of 48 random tokens (vocabulary 64) in which a segment of 16 tokens appears twice, the second copy 17–25
positions after the first. Inside the second copy the next token can be predicted by copying ([A][B] … [A] → [B]);
elsewhere it cannot.

```bash
pip install -r requirements.txt
python induction.py      # ~3 min on a CPU → induction.json
```

Results (2026-12-03, 4,000 steps, seed 0). Chance loss = ln 64 = 4.16.

| Step | Loss, predictable tokens | Loss, unpredictable tokens |
|---|---|---|
| 500 | 4.15 | 4.16 |
| 600 | 4.06 | 4.17 |
| 700 | 3.69 | 4.18 |
| 800 | **1.35** | 4.30 |
| 1,000 | 0.49 | 4.29 |
| 4,000 | **0.17** | 4.25 |

- **Two kinds of heads appear in the same window (steps 700–800).** Previous-token score (attention from i to i−1),
  layer 1, at the end: heads 3 and 4 0.48 and 0.46 (the others below 0.1). Induction score (attention from a position
  in the second copy to the token after the earlier copy of its token), layer 2: heads 2 and 3 0.95 and 0.94, head 4
  0.76, head 1 0.67.
- **Ablation** (zero one head's output), loss on predictable tokens, intact 0.17: L1H3 (previous-token) 2.17, L2H3
  1.98, L2H2 1.90, L2H4 1.05, L1H2 0.66, L1H1 0.28, L1H4 0.26, L2H1 0.20.
- **Control:** a 1-layer attention-only model trained the same way ends at 2.59 on predictable tokens (4.22 on the
  others). Induction needs two heads in two layers.
- **First version** (`log_fixed_offset.txt`): the copy always started at position 20. A 1-layer model then reached
  loss 0.00 on the copy by attending to a fixed position, and the 2-layer model needed no previous-token head. With a
  fixed distance the task does not need induction; random distances force it.

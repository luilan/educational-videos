# Math for Machine Learning, Properly · episode 16 · KL Divergence

KL(p ‖ q) = cross-entropy − entropy: the extra bits for predicting with q when the truth is p. `kl.py` computes it for
two coins (it is asymmetric), fits one Gaussian to a two-peaked distribution with each direction of KL (covering vs
mode-seeking), and compares GPT-2 small with a copy fine-tuned on Shakespeare, token by token.

```bash
pip install -r requirements.txt
python kl.py             # ~10 minutes on a CPU; writes results.json
```

`modern_text.txt` is the narration of this course's episodes 1–15, used as modern English the fine-tune never saw.

Results (11 Dec 2026, also in `run_2026-12-11.txt`):

- p = (0.5, 0.5), q = (0.9, 0.1): KL(p ‖ q) = 0.737 bits, KL(q ‖ p) = 0.531 bits; H(p) + KL(p ‖ q) = 1.737 =
  cross-entropy.
- p = equal mixture of N(−2, 0.5²) and N(2, 0.5²); best single Gaussian on a grid: forward KL(p ‖ q) → mean 0.0,
  std 2.06 (= p's own mean and std); reverse KL(q ‖ p) → mean 2.0 (or −2, equally good), std 0.50.
- Full fine-tune of GPT-2 on Shakespeare (150 steps of 8 × 128 tokens): loss on held-out Shakespeare 3.393 → 2.702
  nats; on modern English 3.684 → 4.262. Mean KL(fine-tuned ‖ GPT-2) per token on 1,023 tokens: Shakespeare 1.430
  bits (median 0.379; spikes of 20–21.5 bits just after line breaks), modern English 0.989 bits. The other direction,
  KL(GPT-2 ‖ fine-tuned): 0.884 and 1.024 bits.

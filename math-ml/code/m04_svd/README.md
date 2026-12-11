# Math for Machine Learning, Properly · episode 4 · The SVD

Every matrix is rotate, stretch, rotate, and keeping the top k singular values gives the best rank-k approximation.
`svd.py` works a 2×2 example, truncates one GPT-2 MLP matrix, compresses all of GPT-2's MLP weights and compares
Qwen2.5-0.5B with its Instruct version. `lora.py` fine-tunes GPT-2 on Shakespeare in full and with LoRA.

```bash
pip install -r requirements.txt
python svd.py            # a few minutes on a CPU; writes results.json
python lora.py           # ~20 minutes on a CPU (8 threads); writes lora_results.json
```

`eval_text.txt` is a 12,000-character Shakespeare excerpt; `tiny_shakespeare.txt` is the public-domain Tiny
Shakespeare corpus (first 90% for training, last 10% held out).

Results (11 Dec 2026, also in `run_2026-12-11.txt` and `run_lora_2026-12-11.txt`):

- [[3, 0], [4, 5]]: singular values 6.708 and 2.236.
- GPT-2 h.5 mlp.c_fc (768×3072), relative error of rank k (SVD vs k random directions): 64: 84% vs 96%;
  256: 58% vs 82%; 512: 31% vs 58%. The SVD error equals √(Σ dropped σ²) / ‖W‖ exactly.
- All 24 MLP matrices at rank k: perplexity 60.3 (full) → 7,379 (32), 3,671 (64), 3,691 (128), 2,240 (256, 42% of the
  parameters), 1,032 (384), 401 (512).
- Fine-tuning 150 steps × 8 × 128 tokens, held-out loss 4.289 → full 3.392 (124.4M trained); LoRA rank 1: 3.511
  (82,944 trained, 87% of the gain); rank 8: 3.461 (663,552, 0.53% of the parameters, 92%).
- The full fine-tune's change to h.5 mlp.c_fc: top 8 singular directions hold 23.6% of it (the weight: 8.0%); top 64:
  54.7% (29.6%).
- Qwen2.5-0.5B → Instruct: changes of 8–10% of each weight, and they are *not* concentrated: top 64 directions hold
  23% of the change on average vs 32% of the weight. A long, broad instruction tuning is not a low-rank change.

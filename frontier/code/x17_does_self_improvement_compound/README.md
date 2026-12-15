# The Frontier, episode 17 · Does Self-Improvement Compound?

Does a model that trains on its own correct answers keep getting better, round after round? The meta-analysis
"Recursive Self-Improvement of Large Language Models" (Garrido-Merchán, arXiv 2612.14864, 9 Dec 2026) pools 55 studies
and finds shrinking gains per round. `selftrain.py` runs the same kind of loop (rejection-sampling self-training, as in
STaR) on Qwen2.5-0.5B-Instruct with arithmetic word problems.

```bash
pip install -r requirements.txt
python selftrain.py      # ~4 hours on a CPU (8 threads); writes results.json and samples_round*.jsonl
```

Setup: 240 training problems and 150 held-out test problems (2-3 steps, generated, different seeds), one worked
example in the prompt, answers must end with "Answer: N" (max 128 new tokens). Each round: 4 samples per training
problem at temperature 0.8; keep those with the right final number; fine-tune a fresh LoRA (rank 8 on q, v, up, down;
2 epochs; lr 2e-4) on the base model with all answers kept so far; greedy accuracy on the test set.

Results (15 Dec 2026, `run_2026-12-15.txt`):

| round | held-out accuracy | sampled answers correct | training problems solved at least once | answers kept (total) | mean answer length |
|---|---|---|---|---|---|
| 0 (base) | 53.3% | | | | 92 chars |
| 1 | 81.3% (+28.0) | 29.5% | 68.8% | 283 | 166 chars |
| 2 | 90.0% (+8.7) | 57.6% | 93.3% | 836 | 198 chars |
| 3 | 87.3% (−2.7) | 71.0% | 98.8% | 1,518 | 206 chars |

With 150 test problems one standard error is about 2.5–4 points, so round 3's drop is within noise. Kept answers are
checked only on the final number; some contain muddled reasoning (e.g. `samples_round3.jsonl`, line 4: "pieces of
candy" for cards).

`first_attempt/`: the same loop without the worked example and with a 96-token limit. The base model scored 0% because
its long answers were cut off before "Answer:"; round 1 reached 59.5%, mostly by learning the format.

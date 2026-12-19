# Train Your Own LLM, episode 13 · Preference Tuning

Push the instruction-tuned model of episode 12 (attempt 2, `../t12_instruction_tuning/sft.pt`) towards the better of
two of its own answers with DPO (Rafailov et al., 2023).

```bash
pip install -r requirements.txt
# 1,000 new requests (data/prefs.jsonl: stories 2,100,000+, never used for instruction tuning), 8 stories each (~35 min)
python ../tinyllm/dpo.py pairs --sft ../t12_instruction_tuning/sft.pt --data ../t12_instruction_tuning/data/prefs.jsonl \
  --out pairs.jsonl --prompts 1000 --k 8 --threads 12
python ../tinyllm/dpo.py train --sft ../t12_instruction_tuning/sft.pt --pairs pairs.jsonl --out dpo.pt \
  --beta 0.1 --lr 5e-6 --epochs 1 --threads 12                                   # ~5 min
python ../t12_instruction_tuning/evaluate.py dpo.pt eval_dpo.json                # ~10 min
```

- **Pairs.** The SFT model writes 8 stories per request (temperature 1.0, top-50, batched with a KV cache, up to 200
  tokens). The judge is a rule: how many of the 3 requested words appear. Best and worst become (chosen, rejected) if
  their scores differ: 993 pairs from 1,000 requests (2 vs 0: 530, 1 vs 0: 209, 3 vs 0: 153, 2 vs 1: 52, 3 vs 1: 48,
  3 vs 2: 1).
- **DPO.** loss = −log σ(β [(log π(c) − log π_ref(c)) − (log π(r) − log π_ref(r))]), log-probabilities summed over the
  story tokens, π_ref = the frozen SFT model, β = 0.1, lr 5e-6, batch 8, one pass = 125 steps (280 s). The margin z
  (15-step average) rises from ~0.01 to ~0.12; the share of pairs with z > 0 from ~55% to ~72% (`dpo_log.json`).

Results on the 300 test requests of episode 12 (19 Dec 2026):

| model | requested words used | all three | mean length |
|---|---|---|---|
| instruction-tuned (episode 12, attempt 2) | 31.0% | 12 of 300 | 138 words |
| + DPO | 41.6% | 25 of 300 | 139 words |

- Per request: 113 better, 44 worse, 143 unchanged (sampling at temperature 0.8 makes single requests noisy).
- The judge and the evaluation measure the same thing, so this is the case where a model could learn to game the
  measure (e.g. list the words). Reading the samples shows ordinary stories of the same length.
- `dpo.pt` (90 MB) is not in the repository. The first pair run, on the instruction-tuning prompts with uncached
  generation (~39 s per request), was stopped and replaced by this one.

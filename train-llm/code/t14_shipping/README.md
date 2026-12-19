# Train Your Own LLM, episode 14 · Shipping It (series finale)

Make the final model (episode 13's DPO model) small and fast, check what that costs, and run it with a tiny script.

```bash
pip install -r requirements.txt
python ship.py ../t13_preference_tuning/dpo.pt ship.json        # ~25 minutes: sizes, quality, speed, int8 instruction following
python check_cache.py ../t13_preference_tuning/dpo.pt           # KV cache gives the same tokens (greedy)
python chat.py --model ../t13_preference_tuning/dpo.pt --words dragon cookie brave --seed 1
python chat.py --model ../t13_preference_tuning/dpo.pt --start "Once upon a time, a little robot"
```

Results (19 Dec 2026, `ship.json`, `run_ship.txt`):

| | float32 | int8 (dynamic quantisation of every linear layer) |
|---|---|---|
| file | 89.9 MB | 33.6 MB (embeddings stay float32, ~11 MB) |
| loss per character, 200 test stories | 0.359 | 0.369 (+2.7%) |
| requested words used, 300 test requests | 41.6% (`eval_dpo.json`) | 38.4% |
| all three words | 25 of 300 | 17 of 300 |
| tokens/s, 4 threads, no cache | 41 | 71 |
| tokens/s, 4 threads, KV cache | 162 | 554 |

- Speeds: 200 tokens from "Once upon a time", median of 3 runs. int8 + cache is 13.5× the plain float32 speed.
- `check_cache.txt`: greedy decoding, 200 tokens, with and without the cache: identical for both prompts.
- float16 would be 45 MB; `ship.json` reports 50.2 MB because `.half()` stores the tied embedding and output matrix as
  two copies.
- `chat_samples.txt`: three seeds for three word sets. Everyday words (dragon, cookie, brave) are used reliably;
  rarer requested words are much harder, as the test-set numbers show.
- `ship_sft.json`: the same measurements on the instruction-tuned model of episode 12, before DPO (run first).
- Model files are not in the repository; every episode's folder has the commands that rebuild them.

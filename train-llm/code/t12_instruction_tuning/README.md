# Train Your Own LLM, episode 12 · Instruction Tuning

Teach the one-day model of episode 9 to follow one kind of request: "Write a story that uses the words: W1, W2, W3."

```bash
pip install -r requirements.txt
python make_data.py                     # data/train.jsonl (20,000), data/test.jsonl (300)
# attempt 1
python ../tinyllm/finetune.py --base ../t09_big_run/model_big.pt --data data/train.jsonl --out sft1.pt --steps 1250 --lr 1e-4 --threads 12
# attempt 2 (used from here on)
python ../tinyllm/finetune.py --base ../t09_big_run/model_big.pt --data data/train.jsonl --out sft.pt --steps 3750 --lr 3e-4 --threads 12
python evaluate.py ../t09_big_run/model_big.pt eval_base.json    # ~10 minutes each
python evaluate.py sft1.pt eval_sft1.json
python evaluate.py sft.pt eval_sft2.json
```

- Format: `<eot>Instruction: {request}\nStory: {answer}<eot>`. The loss is averaged over the answer tokens only
  (mask 0 on the prompt, 1 on the answer). Batch 16, 50 warmup steps, cosine decay to 10%, clipping 1.0.
- Data: the three words are content words of the story itself (not among the 150 commonest words, not names), so every
  request can be met. Training examples come from training stories; test requests from the validation file.
- Evaluation: 300 test requests, up to 200 tokens (temperature 0.8, top-50). Score: share of requested words that
  appear as whole words; share of stories with all three.

Results (19 Dec 2026):

| model | requested words used | all three | mean length |
|---|---|---|---|
| base (episode 9), never shown the format | 14.4% | 1 of 300 | 105 words |
| attempt 1: 1,250 steps (one pass), lr 1e-4 (`run_sft1.txt`) | 20.6% | 1 of 300 | 140 words |
| attempt 2: 3,750 steps (three passes), lr 3e-4 (`run_sft2.txt`) | 31.0% | 12 of 300 | 138 words |

- Attempt 2's training loss falls from 1.36 to about 0.8 in the third pass: partly memorising the 20,000 training
  stories it sees again. The test requests are new, so the scores above are not inflated by this.
- A requested word is a token or two of an answer of ~173 tokens, so most of the loss is about storytelling and very
  little about obeying. Episode 13 targets the behaviour directly with preference tuning.
- On the 12.3M model of episode 6 (attempt-1 settings, 300 steps): 7.2% → 9.1% (`eval_t06_*.json`).
- `sft1.pt` and `sft.pt` (90 MB each) are not in the repository.

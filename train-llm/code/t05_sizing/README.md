# Train Your Own LLM, episode 5 · Sizing the Model

Three shapes with about the same number of parameters (vocabulary 4,096, context 256, head size 64): where the
parameters and the memory go, how fast each trains, and which learns most in 30 minutes. Data: the full cleaned
TinyStories encoded with the 4,096-piece tokenizer (`../tinyllm/encode.py`: 546,039,036 training tokens from
2,701,558 stories; 5,577,592 test tokens from 27,629 stories, 202 tokens per story on average).

```bash
python sizing.py         # ~3 minutes on an idle machine → sizing.json
./train_shapes.sh        # 3 × 30 minutes → run_<shape>.json
```

Results (17 Dec 2026):

| shape | width × layers | parameters | MLP | attention | vocabulary table | weights+grads+Adam | peak training memory | tokens/s | test loss after 30 min | after 400 steps |
|---|---|---|---|---|---|---|---|---|---|---|
| wide-shallow | 512 × 4 | 14.8M | 8.40M (57%) | 4.20M (28%) | 2.10M | 237 MB | 1.20 GB | 4,042 | **2.265** (1,776 steps) | 3.160 |
| balanced | 384 × 8 | 15.9M | 9.45M (59%) | 4.73M (30%) | 1.57M | 254 MB | 1.48 GB | 3,712 | 2.436 (1,630 steps) | 3.301 |
| narrow-deep | 256 × 16 | 13.8M | 8.41M (61%) | 4.21M (31%) | 1.05M | 220 MB | 1.74 GB | 3,380 | 2.677 (1,484 steps) | 3.509 |

All runs: batch 16 × 256, lr 6e-4, 100 warmup steps, cosine to 10%, 8 threads, seed 0 (one seed each; episode 3
measured seed noise of about 0.013). About 7M training tokens per run: deeper models may catch up with longer
training; episode 8 checks at scale.

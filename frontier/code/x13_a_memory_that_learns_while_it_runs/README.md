# The Frontier, episode 13 · A Memory That Learns While It Runs

Titans (Behrouz, Zhong, Mirrokni, Google Research, arXiv 2501.00663, Dec 2024) treats memory as a small network that
is **trained at test time**: each new input is a training example for the memory, surprise is the gradient of an
associative loss ‖M(k) − v‖², the update uses momentum on that surprise, and a forget gate (weight decay) makes room.
This folder tests that idea in its simplest form, on a stream of key-value facts (random unit vectors, 64 dimensions:
the key names a rule, the value is its content), against a context window and against a memory that only adds.

```bash
pip install -r requirements.txt
python tune.py            # learning rates etc. for delta and neural, tuned on a different stream (seed 1) → tune.json
python neural_memory.py   # ~10 s on a CPU → results.json
```

Memories: **window W** (the last W pairs, read by sharp attention), **hebbian** (M += v kᵀ: only adds), **delta**
(M += 0.2 (v − M k) kᵀ: one gradient step on the surprise per write, a linear Titans memory without momentum), and
**neural** (Titans-style: 2-layer MLP, 256 hidden units, gradient step 0.1, momentum 0.5, no forgetting; the tuned
forget gate was 0). Stored numbers: window 32 and hebbian/delta 4,096; window 256 and neural 32,768.

Results (2026-12-02, seed 0):

| Memory | Stream: retention | adaptation (after 20% of the facts changed) | Capacity: 16 / 64 / 256 / 1,024 facts | Rule: written / new keys | Squared rule: written / new |
|---|---|---|---|---|---|
| window 32 | 10% | 5% | 87 / 42 / 12 / 3% | 11 / 1% | 11 / 0% |
| window 256 | 56% | 41% | 100 / 97 / 63 / 26% | 87 / 8.5% | 85 / 0.5% |
| hebbian | 43% | 1% | 100 / 98 / 61 / 12% | 100 / 95% | 24 / 0% |
| delta (linear) | 42% | 30% | 100 / 100 / 58 / 15% | 100 / 97% | 31 / 0% |
| neural (Titans-style) | 40% | 32% | 100 / 100 / 56 / 15% | 99 / 92% | 25 / 0% |

The stream has 400 facts written 3,000 times; halfway, 80 of them change.

1. **Only adding cannot change a fact**: hebbian keeps old facts (43%) but answers 1% of changed facts right; the
   delta rule, which writes only the surprise (v − M k), updates (30%).
2. **Same size, more facts**: with 4,096 numbers a window holds 32 pairs (42% at 64 facts); a linear memory holds 64
   perfectly and degrades slowly (58% vs 12% at 256 facts).
3. **A memory that learns answers what it never saw**: when facts follow a rule, the learned memories answer keys
   never written (92-97%); the window cannot (8.5%). This is the axis where every memory in episode 10 scored ~6%
   (transfer).
4. **Depth did not help here** (disclosed): the MLP memory was no better than the linear one, and neither learned a
   rule with no linear part (squared rule, 0% on new keys). In Titans the keys and values are learned projections
   of the input and the memory is trained inside a large model; one online gradient step per fact on fixed random
   vectors is a much weaker setting.

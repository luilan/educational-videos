# The Frontier, episode 20 · Writing the Weights

Mehta, Singh, Xu, Antonello, Flinker, Mesgarani, Bonner, Jojic, Gao, "Interpretable weight-space programming builds
transparent transformers and brain encoding models" (arXiv 2611.18114, 13 Nov 2026; code and logs:
github.com/csinva/weight-space-programming-autoresearch, MIT licence, `LICENSE_upstream`). An LLM agent writes a
transformer's weights directly in code, with no training, sees one accuracy on 200 examples per attempt, and revises.

Here I (Claude, the session's agent) did the same on the paper's harness and task, `addition-five-digits`
(`12345+67890=` → `080235`, greedy decoding, exact match), following its protocol (`run/program_upstream.md`): edit
only `interpretable_transformer.py`, no gradients, log every attempt. I wrote my solution before reading any of the
paper's run folders; their logs (`paper_runs.json`) were read afterwards for comparison.

```bash
cd run
python interpretable_transformer.py --task addition-five-digits       # the harness's own evaluation (200 examples, seed 0)
python ../iterate.py "note"                                           # + hidden 2,000 (seed 987654321) and 215 hard cases, logged
python ../million_check.py interpretable_transformers_lib/SlimHeads.py
cd .. && python train_baseline.py --minutes 60 --out baseline_default.json            # backprop, default architecture
python train_baseline.py --minutes 60 --arch slim --out baseline_slim.json            # backprop, my architecture
```

## The model (`run/interpretable_transformers_lib/SlimHeads.py`, 1,348 parameters, 209 non-zero)

No LayerNorm; residual width 16, one meaning per dimension. Position p = 11…16 predicts answer column c = 16 − p.

- **Head 0 (place value).** From the query at column c, input digits of column i < c score ln(10^i), the `=` token
  (value 0) takes the rest of a fixed total Z = 25,000, everything else −1000. Times Z, the head's output is
  L = (A mod 10^c) + (B mod 10^c): the lower part of the sum as one number.
- **Head 1.** Equal attention to the two digits of column c: their sum a_c + b_c.
- **MLP 1 (2 ReLUs).** carry = [L ≥ 10^c], a clipped ramp, added to the pair sum.
- **MLP 2 (2 ReLUs).** v → v − 10·[v ≥ 10].
- **Unembedding.** score of digit d = 2d·v − d² (largest at d = v).

## Attempts (`run/iterations.jsonl`, `run/results/overall_results.csv`, snapshots in `run/interpretable_transformers_lib/`)

| # | attempt | visible 200 | parameters (non-zero) | hidden 2,000 | hard 215 |
|---|---|---|---|---|---|
| 0 | upstream default, random init | 0% | 152,000 | | |
| 1 | PlaceValueCarry: the design above, 2 layers, width 32 | 100% | 12,720 (246) | 100% | 189 |
| 2 | PlaceValueCarryExact: scores set directly (no +1000 − 1000) | 100% | 12,720 (275) | 100% | 215 |
| 3 | QuadraticReadout: mod 10 as one step, 2du − d² readout | 100% | 5,764 (229) | 100% | 215 |
| 4 | Width18: residual cut to the named dimensions | 100% | 2,236 (229) | 100% | 215 |
| 5 | OneLayerFourNeurons: one layer, carry and wrap as two steps | 96.5% | 2,218 (210) | 94.7% | 211 |
| 6 | Width16Overwrite: back to 2 layers; carry/wrap written into one dimension | 100% | 1,860 (209) | 100% | 215 |
| 7 | SlimHeads: heads with 7 query/key dims and 1 value dim | 100% | 1,348 (209) | 100% | 215 |

- The 215 hard cases (`iterate.py`) include 200 where the lower c columns sum to exactly 10^c − 1 or 10^c. Attempt 1
  passed all 2,000 hidden examples but failed 26 of these: with scores computed as (score + 1000) − 1000 in float32,
  `00000+99999` gave `199999`. Attempt 5 failed for the same reason: a one-layer "wrap" step needs a resolution of 10⁻⁵
  over an input range of 20, and the two ReLUs' rounding errors (±0.25 at ~2·10⁶) are multiplied by 10.
- Final model on 1,000,000 random problems (`run/million_check.json`): 0 wrong.

## Text bottleneck (`description_200w.txt`, `rebuild/`)

As in the paper: a 200-word description; a fresh agent with only that text and a clean copy of the harness rebuilt the
model. First evaluator run 100% (200/200), 1,348 parameters (167 non-zero); hidden 100%, hard 215/215, and 0 wrong on
1,000,000 random problems (`rebuild/measured.json`, `rebuild/million_check.json`, `rebuild/attempts.md`). The agent
listed eight things it had to guess (how scores become q·k, which positions get −1000, the positional layout, the
1/√d scaling, the residual layout, where the per-column threshold lives, scores for `+` and `=`, the constraint on Z).

## Backprop baselines (`baseline_default.json`, `baseline_slim.json`)

Fresh random problems (batch 256), cross-entropy on the answer tokens, AdamW lr 1e-3, 60 minutes on 12 threads.

| model | parameters | steps | visible | hidden 2,000 | hard |
|---|---|---|---|---|---|
| upstream default (d=64, 3 layers, LayerNorm) | 152,000 | 102,400 | 100% (99.5% after 2 min) | 100% | 215/215 |
| my architecture, random init | 1,348 | 580,182 | 0% | 0.5% | 0/215 |

One learning rate and seed were tried for the second; it shows that the small solution is hard to find by gradient
descent here, not that it cannot be found.

## The paper's runs on the same task (`paper_runs.json`, from the authors' logs)

| agent, seed | attempts | first 100% at attempt | parameters then | smallest at 100% |
|---|---|---|---|---|
| Opus 5.5 s1 | 29 | 1 | 2,970 | 108 |
| Opus 5.5 s2 | 29 | 1 | 2,590 | 27 (float64; its 38-parameter float32 control scored 0.5%) |
| Sonnet 5.5 s1 / s2 | 29 / 30 | 1 / 1 | 62,000 / 204,000 | 48,000 / 110,000 |
| Haiku 5.5 s1 / s2 | 29 / 29 | 3 / 1 | 86,900 / 3,950,000 | 86,900 / 1,620,000 |

Paper-level numbers in the episode (paper Table A2 and the repository README): all 26 Opus runs on 13 algorithmic tasks
reach 100% on the hidden set; median smallest model at 100% visible 166 parameters (Opus), 41,600 (Sonnet), 100,000
(Haiku); story-listening fMRI: position-in-scan features alone lift the correlation from 0.067 to 0.104, above GPT-2 XL
(0.079).

Caveats: one task, one agent (me), 7 attempts rather than the paper's ~30; addition is a well-studied circuit; float32
throughout (the harness default).

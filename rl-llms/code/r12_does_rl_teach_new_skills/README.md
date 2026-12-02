# Reinforcement Learning for LLMs, episode 12 · Does RL Teach New Skills?

The pass@k debate: does RL teach a model to solve problems it could not solve before, or only make it pick, more
often, answers it could already find? pass@k = the chance that at least one of k tries is right, estimated without
bias from n samples with c right: 1 − C(n−c, k) / C(n, k). pass@1 is ordinary (sampled) accuracy; pass@k at large k
measures what the model can solve at all.

```bash
pip install -r requirements.txt
python tiny_passk.py   # part 1, a few minutes: the tiny addition model of episodes 1-2 → tiny_passk.json
python passk.py        # part 2, ~8 h on a CPU: Qwen2.5-0.5B-Instruct and episode 10's models → passk.json
```

`tiny_passk.py` needs `../r01_learning_from_a_grade/base.pt` and `../r02_reinforce/reinforced.pt` (both committed).
`passk.py` needs episode 10's trained layers `../r10_partial_credit/final_outcome.pt` and `final_process.pt`
(written by `train.py` there, not committed: ~120 MB each).

## Part 1: the tiny addition model (2026-12-02)

1,000 held-out questions, 256 samples each at temperature 1.

| Model | pass@1 | @4 | @16 | @64 | @256 | never right in 256 | different answers per question |
|---|---|---|---|---|---|---|---|
| base (episode 1) | 13.6% | 20.7% | 27.5% | 34.6% | 43.0% | 570 | 6.3 |
| after REINFORCE (episode 2) | 71.0% | 77.6% | 80.9% | 83.1% | 85.0% | 150 | 2.7 |

452 questions that no base sample answered right are solvable after RL; 32 went the other way. Here RL taught new
solutions: the trained model is better at every k, and narrower (fewer different answers).

## Part 2: Qwen2.5-0.5B-Instruct (2026-12-01/02)

The same 32 hard problems (a·b − c + d·e, episode 9-10's held-out set), 32 samples each at temperature 0.8, up to 320
new tokens. Models: the original and the two trained in episode 10 (top 4 layers, 60 GRPO steps).

| Model | pass@1 | @2 | @4 | @8 | @16 | @32 | problems solved by any sample | new / lost vs original |
|---|---|---|---|---|---|---|---|---|
| original | 12.5% | 21.8% | 34.7% | 49.1% | 62.2% | 71.9% | 23 | – |
| outcome reward (episode 10) | 6.6% | 11.8% | 19.4% | 29.4% | 41.4% | 56.3% | 18 | 1 / 6 |
| process reward (episode 10) | 14.8% | 23.5% | 32.9% | 41.0% | 47.6% | 53.1% | 17 | 3 / 9 |

The process-reward model shows the pattern in Yue et al. (arXiv 2504.13837, April 2025): pass@1 up (12.5 → 14.8%),
pass@32 down (71.9 → 53.1%); the curves cross between 2 and 4 tries. It concentrates on fewer problems (up to 22 of
32 samples right on one problem, against 17 for the original). The outcome-reward model is below the original at every
k (that run also lost greedy accuracy in episode 10).

## Reading it

- Yue et al. (2504.13837, Apr 2025): RL with verifiable rewards raises pass@1 by sampling more efficiently on problems
  the base can already solve; at large k the base model scores higher, and the boundary often narrows as RL continues.
- ProRL (Liu et al., NVIDIA, 2505.24864, May 2025): prolonged RL with a KL penalty and periodic reference resets beats
  the base at every k, including problems the base never solves, most where the base model starts weak.
- Our two models sit on the two sides: the weak tiny model gained new solutions; Qwen, after a short run, traded
  breadth for a little pass@1. Caveats: one seed, 32 problems (each one is 3 points of pass@32), short RL runs.

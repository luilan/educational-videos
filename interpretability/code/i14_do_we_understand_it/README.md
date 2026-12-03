# Interpretability, Hands-On, episode 14 · Do We Understand It? (series finale)

Three tests of our explanation of the adder (episodes 1, 2, 11, 13): does it **predict** what the adder computes, does
it let us **control** the adder, how much does it **compress** it?

```bash
pip install -r requirements.txt
python understand.py      # ~1 min → understand.json (predict; control after layer 1)
python midlayer.py        # ~1 min → midlayer.json (control after layer 2's attention)
```

Results (2026-12-03). Test set: the 1,000 held-out sums; control uses the 293 test sums from 20 to 89 (both s and
s ± 10 have two digits).

## Predict

Linear regression from our variables to the residual stream at "=" (fitted on the 7,100 training sums), R² on the test
sums. Before layer 1 the activation at "=" is the same for every sum.

| Activation at "=" | the four input digits (one-hot) | + the carry | + the answer digits |
|---|---|---|---|
| after layer 1 | 92.0% | 92.4% | 97.9% |
| after layer 2 | 75.1% | 75.9% | 95.1% |

## Control

Goal: give a sum the opposite carry and see its first answer digit (the tens digit) move by exactly one.

**Interchange after layer 1** (copy part of the residual stream after layer 1 from a second sum with the same tens
digits and the opposite carry; carry directions found by iterative probing), share of sums whose tens digit moves as
predicted (random subspaces of the same size, mean of 20):

| Patched at | 1 direction | 2 | 3 | 4 | whole stream (64) |
|---|---|---|---|---|---|
| = | 0.0% (0.0%) | 0.0% (0.0%) | 0.0% (0.0%) | 0.0% (0.0%) | 0.3% |
| all positions | 0.0% (0.2%) | 0.0% (0.2%) | 2.0% (1.1%) | 1.4% (1.2%) | 100.0% |

Copying the whole activation at "=" after layer 1 changes almost nothing (0.3% moved, 96.2% unchanged): although
probes read the carry there at 99%, layer 2's heads read the digit positions again and recompute it.

**After layer 2's attention, at "="** (before the MLP that writes the first digit):

- interchange of the probe's carry directions, k = 1-4: 12.6% (0.0%) | 13.7% (0.0%) | 13.7% (0.0%) | 13.0% (0.1%)
- steering: add ± α × (mean activation of carry sums − mean of no-carry sums), moved / unchanged (random push of the
  same length, moved, mean of 20):

| Where | α = 0.5 | 1 | 1.5 | 2 |
|---|---|---|---|---|
| after layer 2 attention | 53.9% / 46.1% (0.5%) | 100.0% / 0.0% (8.5%) | 52.6% / 0.0% (14.9%) | 4.4% / 0.0% (16.5%) |
| after layer 1 | 0.0% / 100.0% (0.0%) | 0.0% / 100.0% (0.7%) | 0.0% / 100.0% (3.9%) | 0.0% / 92.8% (9.2%) |

At α = 1 every one of the 293 tens digits moves by exactly one (e.g. 23+45: 6 → 7, so 68 → 78); the same push after layer 1 does
nothing. The probe's direction is not the direction the model reads (interchange along it moves only ~13%).

## Compress

From episode 11 (`../i11_circuit_for_addition`): all 8 heads and 218 of 512 neurons (learned gates) keep 96.9% of the
test sums; random sets of 218 neurons keep 2.1%.

## Scoreboard

| Test | Verdict |
|---|---|
| Predict | yes: our variables explain 95-98% of the activations at "=" |
| Control | yes, once we found where the carry is used (100% after layer 2's attention, ~0% after layer 1) |
| Compress | partly: the heads are a clean circuit, the neurons are spread (218 of 512) |

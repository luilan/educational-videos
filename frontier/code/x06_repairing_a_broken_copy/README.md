# The Frontier, episode 6 · Repairing a Broken Copy

The self-rewriting preprint (arXiv 2611.21885, 16 Nov 2026) reports that a damaged copy of its 27B model that "solves
almost nothing" repairs itself to "over 80% of the original accuracy on image tasks it never saw". We tried it with
Qwen3.5-0.8B on our addition task.

- **Damage**: Gaussian noise with 3× the weights' spread added to layer 8's MLP output matrix
  (`model.layers.8.mlp.down_proj.weight`), outside the edit language, so it cannot simply be undone.
  `damage_test.py` chose it: the copy gets 0 of 48 practice problems; switching that MLP off (its post-attention norm
  w = −1, multiplier 0) brings practice back to 16.7% (intact: 22.9%), so a repair exists. Damage in layer 14 could
  not be repaired that way.
- **Repair loop**: episode 5's diagnose → probe → edit, 25 rounds × 4 proposals, plus one edit, `fill` (set a whole
  norm vector to one value; the prompt says V = −1 switches the channels off). The random baseline uses the same
  edit language.
- **Conditions**: the damaged copy repairs itself; an intact copy is the editor (reading the damaged copy's answers
  and probe); random edits; and a milder damage (noise 1×) that the copy repairs itself.

```bash
python damage_test.py                 # choose the damage
python self_rewrite.py diagnose 4     # the damaged copy repairs itself → run_diagnose.json
python self_rewrite.py external 4     # an intact copy is the editor → run_external.json
python self_rewrite.py random 4       # random edits → run_random.json
python self_rewrite.py mild 4         # noise 1x, the copy repairs itself → run_mild.json
python confirm.py                     # everything on 1,000 fresh problems → confirm.json
```

Results (2026-11-28), accuracy on 1,000 fresh problems (seed 3):

| | Fresh (1,000) | Edits kept | Valid proposals |
|---|---|---|---|
| Intact | 34.8% | | |
| Damaged (noise 3×) | 0.0% | | |
| … repaired by itself | 0.0% | 0 | 0 of 100 |
| … repaired by an intact copy | 0.0% | 0 | 89 of 100 |
| … random edits | 20.4% | 3 | 100 of 100 |
| Mildly damaged (noise 1×) | 21.4% | | |
| … repaired by itself | **35.2%** | 7 | 81 of 100 |

- The badly damaged copy could not write at all: its diagnosis was "I am now ready to start the conversation." in
  every round, and none of its 100 replies was an edit. Damaging the model damaged the editor.
- The intact editor wrote valid edits, but diagnosed "order of operations" mistakes; the probe ranked layer 8's
  post-attention norm third, and it proposed edits to that vector 6 times but never switched it off. Nothing helped.
- Random edits got lucky in round 20: `fill` layer 8's post-attention norm with −1.21 (multiplier −0.21), nearly
  switching the broken MLP off. Two later random edits raised practice to 25% and lowered held-out to 16%.
- The mildly damaged copy repaired itself fully on fresh problems (35.2% vs 34.8% intact). Its first kept edit was
  on layer 8's post-attention norm (`fill` −0.0138).
- One run per condition, one small model, one task.

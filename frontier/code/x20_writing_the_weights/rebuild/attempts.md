# Rebuild attempts: addition-five-digits

| Run | Change | Accuracy |
|-----|--------|----------|
| 1 | First build from the 200-word description: width 16, no LN; layer 1 = 2 heads (7 q/k dims, 1 v dim, no 1/sqrt(d) scaling) + 2-neuron ReLU MLP (carry); layer 2 = 2-neuron MLP (mod 10); unembed 2dv - d^2. q = [onehot(column c), 1], k_c = score table entry for query column c, k_6 = -1000 * flag('+' or answer position). | 1.0000 (200/200) |

Parameters: 1,348 (embeddings, padded zero entries included).
Extra check outside the evaluator (not an evaluator run): 10 hand-picked carry-chain cases and 5,000 carry-biased random cases, 0 errors.

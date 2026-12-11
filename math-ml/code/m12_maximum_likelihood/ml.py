"""Maximum likelihood: training = making the data as probable as possible.

    pip install -r requirements.txt
    python ml.py             # writes results.json (about a minute on a CPU)

1. A coin with 7 heads in 10 throws: likelihood p^7 (1-p)^3 and log-likelihood; the maximum is at p = 0.7.
2. A character bigram model of Tiny Shakespeare (first 90%): probabilities by counting, P(b | a) = count(ab) / count(a),
   and by gradient descent on a 65 x 65 table of logits with the cross-entropy loss. Same probabilities, same loss.
3. Counting gives probability 0 to pairs never seen: on the held-out 10%, how many pairs are unseen and what that does
   to the loss; add-one smoothing.
4. GPT-2's reported loss on a text is exactly the average of -log p(next token): checked by hand.
"""
import json

import numpy as np
import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

torch.set_num_threads(8)
res = {}

# 1. coin
p = np.linspace(0.01, 0.99, 99)
lik = p ** 7 * (1 - p) ** 3
ll = 7 * np.log(p) + 3 * np.log(1 - p)
res["coin"] = {"p": p.tolist(), "lik": lik.tolist(), "loglik": ll.tolist(), "argmax": float(p[lik.argmax()]),
               "lik_at_0.5": 0.5 ** 10, "lik_at_0.7": 0.7 ** 7 * 0.3 ** 3}
print(f"coin 7/10: likelihood max at p = {p[lik.argmax()]:.2f}; L(0.5) = {0.5 ** 10:.5f}, L(0.7) = {0.7 ** 7 * 0.3 ** 3:.5f}")

# 2. bigram by counting and by gradient descent
text = open("tiny_shakespeare.txt").read()
chars = sorted(set(text)); V = len(chars); idx = {c: i for i, c in enumerate(chars)}
data = np.array([idx[c] for c in text])
cut = int(0.9 * len(data))
tr, ho = data[:cut], data[cut:]
C = np.zeros((V, V))
np.add.at(C, (tr[:-1], tr[1:]), 1)
P_count = C / C.sum(1, keepdims=True)
nll = lambda P, s: float(-np.log(P[s[:-1], s[1:]]).mean())
loss_count = nll(P_count, tr)
print(f"{V} characters, {len(tr) - 1:,} training pairs; counting: training loss {loss_count:.4f} nats")

a = torch.tensor(tr[:-1]); b = torch.tensor(tr[1:])
counts = torch.tensor(C)
logits = torch.zeros(V, V, dtype=torch.float64, requires_grad=True)
opt = torch.optim.Adam([logits], lr=0.1)
curve = []
for step in range(3001):
    # the loss on all pairs, computed from pair counts (same value as averaging over every pair)
    logp = torch.log_softmax(logits, 1)
    loss = -(counts * logp).sum() / counts.sum()
    opt.zero_grad(); loss.backward(); opt.step()
    if step % 100 == 0:
        curve.append((step, float(loss.detach())))
P_gd = torch.softmax(logits, 1).detach().numpy()
seen = C.sum(1) > 0
diff = float(np.abs(P_gd[seen] - P_count[seen]).max())
res["bigram"] = {"vocab": V, "train_pairs": int(len(tr) - 1), "loss_count": loss_count, "loss_gd": curve[-1][1], "curve": curve,
                 "max_prob_diff": diff, "loss_uniform": float(np.log(V))}
ex = [("q", "u"), ("t", "h"), ("\n", "\n")]
res["bigram"]["examples"] = [{"a": x, "b": y, "count": float(P_count[idx[x], idx[y]]), "gd": float(P_gd[idx[x], idx[y]])} for x, y in ex]
row = idx["t"]
top = np.argsort(-P_count[row])[:8]
res["bigram"]["after_t"] = [{"char": chars[j], "count": float(P_count[row, j]), "gd": float(P_gd[row, j])} for j in top]
print(f"gradient descent (Adam, 3000 steps on the logits): loss {curve[-1][1]:.4f}; largest probability difference vs counting {diff:.1e}")
for e in res["bigram"]["examples"]:
    print(f"  P({e['b']!r} | {e['a']!r}): counting {e['count']:.4f}, gradient descent {e['gd']:.4f}")

# 3. held out
unseen = int((C[ho[:-1], ho[1:]] == 0).sum())
P_s = (C + 1) / (C + 1).sum(1, keepdims=True)
res["heldout"] = {"pairs": int(len(ho) - 1), "unseen": unseen, "loss_count": nll(P_count, ho) if unseen == 0 else None,
                  "loss_smoothed": nll(P_s, ho), "loss_smoothed_train": nll(P_s, tr), "unseen_types": int((C == 0).sum())}
print(f"held-out: {len(ho) - 1:,} pairs, {unseen} never seen in training (count model gives them probability 0: infinite loss); "
      f"add-one smoothing: held-out {res['heldout']['loss_smoothed']:.4f}, training {res['heldout']['loss_smoothed_train']:.4f}; "
      f"{(C == 0).sum()} of {V * V} pairs never seen")

# 4. GPT-2
tok = GPT2TokenizerFast.from_pretrained("openai-community/gpt2")
model = GPT2LMHeadModel.from_pretrained("openai-community/gpt2").eval()
ids = tok(open("eval_text.txt").read(), return_tensors="pt").input_ids[:, :512]
with torch.no_grad():
    out = model(ids, labels=ids)
    lp = torch.log_softmax(out.logits[0, :-1], -1)
    by_hand = float(-lp[torch.arange(ids.shape[1] - 1), ids[0, 1:]].mean())
res["gpt2"] = {"tokens": int(ids.shape[1]), "reported": float(out.loss), "by_hand": by_hand, "ppl": float(np.exp(by_hand))}
print(f"GPT-2 on 512 tokens: reported loss {float(out.loss):.6f}, average -log p(next token) by hand {by_hand:.6f} (perplexity {np.exp(by_hand):.1f})")
json.dump(res, open("results.json", "w"), indent=1)

"""Episode 1: opening the box. Record everything the adder computes while it adds, and read what we can.

1. One forward pass on "47+38=85." recorded in full: how many numbers it is, and of what kind.
2. Direct readout (the logit lens on a tiny model): apply the final layer norm and unembedding to the residual stream
   before layer 1, after layer 1 and after layer 2, at the positions that predict the answer's characters; the
   probability of the right character, averaged over the 1,000 test sums.
3. Attention: for every head, where it looks (average attention weight on each earlier position) when predicting the
   first and second answer digit, over the test sums.

    python opening.py      # seconds → opening.json (needs adder.pt from adder.py)
"""
import json

import torch

from adder import CHARS, Q_LEN, Adder, encode, split

POS_NAMES = ["a tens", "a units", "+", "b tens", "b units", "=", "answer 1", "answer 2", "answer 3"]


def main():
    torch.manual_seed(0)
    m = Adder()
    m.load_state_dict(torch.load("adder.pt"))
    m.eval()
    out = {}
    rec = {}
    with torch.no_grad():
        m(torch.tensor([encode("47+38=85.")]), rec)
    out["example"] = {"text": "47+38=85.", "recorded": {k: list(v.shape) for k, v in rec.items()},
                      "numbers": int(sum(v.numel() for v in rec.values())),
                      "parameters": int(sum(p.numel() for p in m.parameters())),
                      "neurons_active": {f"layer{i}": int((rec[f"layer{i}.neurons"][0] > 0.1).sum()) for i in (1, 2)},
                      "neurons_total": {f"layer{i}": int(rec[f"layer{i}.neurons"][0].numel()) for i in (1, 2)},
                      "sample_neurons": rec["layer2.neurons"][0, Q_LEN - 1, :8].tolist()}
    _, test = split()
    two = [(a, b) for a, b in test if a + b < 100]                      # answers with 2 digits: positions are aligned
    rows = torch.tensor([encode(f"{a}+{b}={a + b}.") for a, b in two])
    rec = {}
    with torch.no_grad():
        m(rows[:, :-1], rec)
    targets = rows[:, 1:]
    readout = {}
    for stage in ("resid.0", "resid.1", "resid.2"):
        probs = m.readout(rec[stage]).softmax(-1)
        per = []
        for p in (Q_LEN - 1, Q_LEN, Q_LEN + 1):                           # predicts answer digit 1, digit 2, "."
            per.append(probs[torch.arange(len(two)), p, targets[:, p]].mean().item())
        readout[stage] = per
    out["readout"] = {"questions": len(two), "positions": ["first digit", "second digit", "end"], "probability": readout}
    att = {}
    for layer in (1, 2):
        a = rec[f"layer{layer}.attn"].mean(0)                             # [heads, T, T]
        for h in range(a.shape[0]):
            att[f"L{layer}H{h}"] = {"first digit": a[h, Q_LEN - 1, :Q_LEN].tolist(),
                                   "second digit": a[h, Q_LEN, :Q_LEN + 1].tolist()}
    out["attention"] = {"positions": POS_NAMES, "heads": att}
    for k, v in readout.items():
        print(k, [round(x, 3) for x in v])
    for k, v in att.items():
        f, s = v["first digit"], v["second digit"]
        print(k, "first:", POS_NAMES[max(range(len(f)), key=f.__getitem__)], round(max(f), 2),
              "| second:", POS_NAMES[max(range(len(s)), key=s.__getitem__)], round(max(s), 2))
    print(out["example"]["numbers"], "numbers recorded;", out["example"]["neurons_active"])
    json.dump(out, open("opening.json", "w"), indent=1)


if __name__ == "__main__":
    main()

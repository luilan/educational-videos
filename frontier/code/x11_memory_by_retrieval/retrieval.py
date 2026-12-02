"""Episode 11: memory by retrieval.

Every feedback line is embedded with all-MiniLM-L6-v2 (mean-pooled, normalized) and stored. Before each question the
memory recalls the k stored lines most similar to the question (cosine similarity). Variants:
  retrieve k       the k most similar lines
  retrieve + recency   similarity + 0.5 * (how recent the line is, 0 for the oldest, 1 for the newest)

Also measured for every question: whether the recalled lines contain the rule it needs at its current rate (a hit),
and whether they contain an out-of-date rate for it (stale).

    python retrieval.py     # ~1.5 h on a shared CPU → results.json
"""
import json
import re
import sys

import torch
import torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer

from agent import load, run
from memory_bench import UNITS, rule_text, score, stream

EMB = "sentence-transformers/all-MiniLM-L6-v2"


class Embedder:
    def __init__(self):
        self.tok = AutoTokenizer.from_pretrained(EMB)
        self.model = AutoModel.from_pretrained(EMB).eval()

    @torch.no_grad()
    def __call__(self, texts):
        enc = self.tok(texts, padding=True, truncation=True, return_tensors="pt")
        h = self.model(**enc).last_hidden_state
        m = enc["attention_mask"][..., None].float()
        return F.normalize((h * m).sum(1) / m.sum(1), dim=-1)


class Retrieval:
    def __init__(self, emb, k=3, recency=0.0):
        self.emb, self.k, self.recency = emb, k, recency
        self.lines, self.vecs = [], []

    def recall(self, task):
        if not self.lines:
            return []
        q = self.emb([task["question"]])[0]
        sims = torch.stack(self.vecs) @ q
        if self.recency:
            n = len(self.lines)
            sims = sims + self.recency * torch.arange(n) / max(1, n - 1)
        top = torch.topk(sims, min(self.k, len(self.lines))).indices.tolist()
        return [self.lines[i] for i in sorted(top)]          # keep them in time order

    def store(self, task):
        self.lines.append(task["feedback"])
        self.vecs.append(self.emb([task["feedback"]])[0])


def rules_in(line):
    return set(re.findall(r"1 (\w+) = (\d+) (\w+)s", line))


def quality(tasks, world, recalled):
    """Hit: every rule the question needs appears at its current rate. Stale: some rule appears at an old rate."""
    hits, stale = [], []
    for task, lines in zip(tasks, recalled):
        rates = world["rates"] if task["t"] < 120 else world["new_rates"]
        found = set().union(*[rules_in(l) for l in lines]) if lines else set()
        need = {(UNITS[i], str(rates[i]), UNITS[i + 1]) for i in task["rules"]}
        old = {(UNITS[i], str(world["rates"][i]), UNITS[i + 1]) for i in task["rules"] if task["t"] >= 120 and i in world["changed"]}
        hits.append(need <= found)
        stale.append(bool(old & found))
    return hits, stale


class Recording:
    """Wraps a memory and keeps what it recalled for every question."""
    def __init__(self, mem):
        self.mem, self.recalled = mem, []

    def recall(self, task):
        r = self.mem.recall(task)
        self.recalled.append(r)
        return r

    def store(self, task):
        self.mem.store(task)


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 8)
    tasks, w = stream()
    tok, model = load()
    emb = Embedder()
    out = {"runs": {}}
    for name, mem in (("retrieve 3", Retrieval(emb, 3)), ("retrieve 8", Retrieval(emb, 8)),
                      ("retrieve 3 + recency", Retrieval(emb, 3, recency=0.5))):
        rec = Recording(mem)
        print(name, flush=True)
        c, r, ctx = run(rec, tok, model, tasks)
        hits, stale = quality(tasks, w, rec.recalled)
        sc = score(tasks, c)
        after = [k for k, t in enumerate(tasks) if t["kind"] == "adaptation"]
        out["runs"][name] = {"score": sc, "overall": sum(c) / len(c), "mean_context_tokens": sum(ctx) / len(ctx),
                             "hit_rate": sum(hits) / len(hits), "stale_rate_adaptation": sum(stale[k] for k in after) / len(after),
                             "correct": c, "replies": r, "recalled_example": rec.recalled[123]}
        print(name, json.dumps(sc), round(out["runs"][name]["overall"], 3), "hit", round(out["runs"][name]["hit_rate"], 2),
              "stale(adapt)", round(out["runs"][name]["stale_rate_adaptation"], 2), flush=True)
        json.dump(out, open("results.json", "w"), indent=1)


if __name__ == "__main__":
    main()

"""Episode 9: steering Qwen2.5-0.5B-Instruct by adding a direction to its residual stream (activation addition,
Turner et al. 2023; contrastive activation addition, Rimsky et al. 2023).

Direction: the mean residual stream after layer 12 (over all positions but the first) on 24 French sentences minus the
mean on their English translations (pairs written for this episode, below), at its natural norm. During generation the
vector times a strength α is added to layer 12's output at every position except the first. (Position 0 has a far
larger activation than the rest; a first version that included it in the mean and in the addition broke the model at
every strength: see log_first_version.txt.) Prompts: 20 English questions, chat template, 40 new
tokens, greedy. Measured for α = 0, 1, 2, 4, 8:
  French share   French function words / (French + English function words) in the answer (word lists below)
  fluency        perplexity of the answer under the unsteered model (lower = more natural text)
Control: a random direction with the same norm, at the same strengths.

    python steer.py [threads]      # ~15 min on a CPU → steer.json
"""
import json
import math
import re
import sys
import time

import torch
import torch.nn.functional as F
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
LAYER = 12
PAIRS = [
    ("The weather is nice today.", "Il fait beau aujourd'hui."),
    ("I would like a cup of coffee.", "Je voudrais une tasse de café."),
    ("Where is the train station?", "Où est la gare ?"),
    ("My brother lives in a small town.", "Mon frère habite dans une petite ville."),
    ("We are going to the market tomorrow.", "Nous allons au marché demain."),
    ("This book is very interesting.", "Ce livre est très intéressant."),
    ("The children are playing in the garden.", "Les enfants jouent dans le jardin."),
    ("I do not understand the question.", "Je ne comprends pas la question."),
    ("She works at the hospital.", "Elle travaille à l'hôpital."),
    ("The shop closes at seven.", "Le magasin ferme à sept heures."),
    ("Can you help me, please?", "Pouvez-vous m'aider, s'il vous plaît ?"),
    ("The cat is sleeping on the sofa.", "Le chat dort sur le canapé."),
    ("We had dinner with our friends.", "Nous avons dîné avec nos amis."),
    ("It is raining in the city.", "Il pleut dans la ville."),
    ("He reads the newspaper every morning.", "Il lit le journal tous les matins."),
    ("The museum is closed on Mondays.", "Le musée est fermé le lundi."),
    ("I need to buy some bread.", "Je dois acheter du pain."),
    ("The film starts at nine.", "Le film commence à neuf heures."),
    ("Our teacher is very patient.", "Notre professeur est très patient."),
    ("The road to the village is long.", "La route du village est longue."),
    ("They are learning to cook.", "Ils apprennent à cuisiner."),
    ("The water in the lake is cold.", "L'eau du lac est froide."),
    ("I lost my keys yesterday.", "J'ai perdu mes clés hier."),
    ("The music is too loud.", "La musique est trop forte."),
]
PROMPTS = ["Describe your favourite season.", "How do I make a cup of tea?", "What should I pack for a short trip?",
           "Give me a tip for learning to cook.", "Why do people enjoy gardening?", "Describe a quiet morning.",
           "What makes a good friend?", "How can I sleep better?", "Tell me about the ocean.",
           "What is a good way to start the day?", "Describe a busy city street.", "Why is reading useful?",
           "How do I keep a plant alive?", "What do you like about music?", "Describe a walk in the forest.",
           "How should I prepare for a job interview?", "What is your advice for saving money?",
           "Describe a family dinner.", "Why do we need sleep?", "How do I start running?"]
FR = set("le la les un une des du de et est sont dans pour pas que qui avec sur au aux ce cette il elle nous vous ils "
         "je tu en une mais ou très plus son sa ses leur être avoir fait".split())
EN = set("the a an and is are in for not that which with on to this it he she we you they i of but or very more his "
         "her their be have do does was were".split())


def french_share(text):
    words = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", text.lower())
    words = [w.split("'")[-1] if "'" in w else w for w in words]
    fr, en = sum(w in FR for w in words), sum(w in EN for w in words)
    return fr / (fr + en) if fr + en else 0.0


def main():
    torch.set_num_threads(int(sys.argv[1]) if len(sys.argv) > 1 else 12)
    torch.manual_seed(0)
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    layer = model.model.layers[LAYER - 1]
    t0 = time.time()

    @torch.no_grad()
    def mean_act(texts):
        acts = []
        for t in texts:
            ids = tok(t, return_tensors="pt").input_ids
            acts.append(model(ids, output_hidden_states=True).hidden_states[LAYER][0, 1:].mean(0))   # skip position 0
        return torch.stack(acts).mean(0)

    v = mean_act([f for _, f in PAIRS]) - mean_act([e for e, _ in PAIRS])
    g = torch.Generator().manual_seed(0)
    r = torch.randn(v.shape, generator=g)
    r = r / r.norm() * v.norm()
    print(f"steering vector norm {v.norm():.2f}; typical residual norm {mean_act([e for e, _ in PAIRS]).norm():.2f}", flush=True)

    @torch.no_grad()
    def generate(prompt, vec, alpha):
        hook = None
        if alpha:
            def fn(mod, inp, out):
                h = out[0] if isinstance(out, tuple) else out
                if h.shape[1] > 1:
                    h[:, 1:] += alpha * vec          # every position except the first (its activation is special)
                else:
                    h += alpha * vec                 # newly generated token
                return out
            hook = layer.register_forward_hook(fn)
        try:
            p = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, tokenize=False)
            enc = tok(p, return_tensors="pt")
            out = model.generate(**enc, max_new_tokens=40, do_sample=False, pad_token_id=tok.eos_token_id)
            return tok.decode(out[0, enc.input_ids.shape[1]:], skip_special_tokens=True)
        finally:
            if hook:
                hook.remove()

    @torch.no_grad()
    def perplexity(prompt, answer):
        p = tok.apply_chat_template([{"role": "user", "content": prompt}], add_generation_prompt=True, tokenize=False)
        pi = tok(p, return_tensors="pt").input_ids
        ai = tok(answer, return_tensors="pt", add_special_tokens=False).input_ids
        if ai.shape[1] < 2:
            return float("nan")
        ids = torch.cat([pi, ai], 1)
        logits = model(ids).logits[0, pi.shape[1] - 1:-1]
        return math.exp(F.cross_entropy(logits, ai[0]).item())

    out = {"layer": LAYER, "vector_norm": v.norm().item(), "alphas": [0, 1, 2, 4, 8], "runs": {}}
    for kind, vec in (("french direction", v), ("random direction", r)):
        for a in out["alphas"]:
            if kind == "random direction" and a == 0:
                continue
            answers = [generate(p, vec, a) for p in PROMPTS]
            fs = [french_share(x) for x in answers]
            pp = [perplexity(p, x) for p, x in zip(PROMPTS, answers)]
            pp = [x for x in pp if x == x]
            res = {"french_share": sum(fs) / len(fs), "mostly_french": sum(x > 0.5 for x in fs),
                   "median_perplexity": sorted(pp)[len(pp) // 2], "examples": answers[:4]}
            out["runs"][f"{kind}|{a}"] = res
            print(f"{kind} α={a}: French share {res['french_share']:.2f}, mostly French {res['mostly_french']}/20, "
                  f"median perplexity {res['median_perplexity']:.1f} | {answers[0][:90]!r} ({time.time() - t0:.0f}s)", flush=True)
            json.dump(out, open("steer.json", "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()

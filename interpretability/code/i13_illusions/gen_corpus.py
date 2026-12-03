"""Episode 13, illusion 3, data: a second corpus on everyday topics, written by Qwen2.5-0.5B-Instruct itself (sampled,
seed 0), so it differs from corpus.json (our own episode texts about AI) in topic, not in style of model.

    python gen_corpus.py      # ~10 min on a CPU → corpus_everyday.json
"""
import json

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
TOPICS = ["baking bread at home", "a football match", "growing tomatoes", "the history of ancient Rome", "a rainy day in autumn",
          "a train journey through the mountains", "how to care for a cat", "a wedding in a small village", "learning to swim",
          "the life of bees", "a visit to the dentist", "cooking pasta", "a fishing trip", "the planets of the solar system",
          "a jazz concert", "repairing a bicycle", "a winter holiday in the snow", "the ocean and its animals",
          "a market in a big city", "painting with watercolours", "a family dinner", "the first day at a new school",
          "a thunderstorm", "running a marathon", "the work of a nurse", "building a wooden table", "a picnic in the park",
          "the French Revolution", "making coffee", "a hike in the forest"]


def main():
    torch.set_num_threads(4)
    torch.manual_seed(0)
    tok = AutoTokenizer.from_pretrained(NAME)
    tok.padding_side = "left"
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    texts = []
    for i in range(0, len(TOPICS), 10):
        prompts = [tok.apply_chat_template([{"role": "user", "content": f"Write three paragraphs about {t}."}],
                                           tokenize=False, add_generation_prompt=True) for t in TOPICS[i:i + 10]]
        enc = tok(prompts, return_tensors="pt", padding=True)
        with torch.no_grad():
            g = model.generate(**enc, max_new_tokens=400, do_sample=True, temperature=0.8, top_p=0.95)
        for row in g[:, enc.input_ids.shape[1]:]:
            texts += [p.strip() for p in tok.decode(row, skip_special_tokens=True).split("\n") if len(p.strip()) > 80]
        print(i, len(texts), flush=True)
    json.dump(texts, open("corpus_everyday.json", "w"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()

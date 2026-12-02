"""The agent used through arc 2: Qwen2.5-0.5B-Instruct answering the memory benchmark, with a pluggable memory.

A memory object has two methods: recall(question) -> list of text lines put before the question, and
store(feedback) called after every task. Episode 10's memories:
  none      remembers nothing
  window    the last K feedback lines (the context window as the only memory)
  full      every feedback line so far, oldest dropped beyond a token cap (a long context)
  oracle    exactly the rule(s) the question needs, at their current rate (an upper bound, not a memory)
"""
import re
import time

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

from memory_bench import rule_text, score, stream

NAME = "Qwen/Qwen2.5-0.5B-Instruct"
SYSTEM = "You convert between made-up units. Use the facts you are given. Answer with just the number."


class NoMemory:
    def recall(self, task):
        return []

    def store(self, task):
        pass


class Window:
    def __init__(self, k):
        self.k, self.lines = k, []

    def recall(self, task):
        return self.lines[-self.k:]

    def store(self, task):
        self.lines.append(task["feedback"])


class Full(Window):
    def __init__(self, tok, cap_tokens=1500):
        super().__init__(10 ** 9)
        self.tok, self.cap = tok, cap_tokens

    def recall(self, task):
        out, n = [], 0
        for line in reversed(self.lines):
            n += len(self.tok(line)["input_ids"])
            if n > self.cap:
                break
            out.append(line)
        return out[::-1]


class Oracle:
    def __init__(self, world):
        self.w = world

    def recall(self, task):
        rates = self.w["rates"] if task["t"] < 120 else self.w["new_rates"]
        return [rule_text(i, rates[i]) + "." for i in task["rules"]]

    def store(self, task):
        pass


def prompt(tok, memory_lines, question):
    facts = ("Things you have been told so far:\n" + "\n".join(memory_lines) + "\n\n") if memory_lines else ""
    msgs = [{"role": "system", "content": SYSTEM}, {"role": "user", "content": facts + question}]
    return tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False)


def read_number(text):
    nums = re.findall(r"-?\d[\d,]*", text)
    if not nums:
        return None
    try:
        return int(nums[-1].replace(",", ""))
    except ValueError:
        return None


@torch.no_grad()
def run(memory, tok, model, tasks, limit=None, log_every=40):
    correct, replies, ctx_tokens = [], [], []
    t0 = time.time()
    for task in tasks[:limit]:
        p = prompt(tok, memory.recall(task), task["question"])
        enc = tok(p, return_tensors="pt")
        g = model.generate(**enc, max_new_tokens=16, do_sample=False, pad_token_id=tok.eos_token_id)
        reply = tok.decode(g[0, enc["input_ids"].shape[1]:], skip_special_tokens=True)
        correct.append(read_number(reply) == task["answer"])
        replies.append(reply.strip()[:60])
        ctx_tokens.append(enc["input_ids"].shape[1])
        memory.store(task)
        if log_every and (task["t"] + 1) % log_every == 0:
            print(f"  task {task['t'] + 1}: running accuracy {sum(correct) / len(correct):.2f} ({time.time() - t0:.0f}s)", flush=True)
    return correct, replies, ctx_tokens


def load():
    tok = AutoTokenizer.from_pretrained(NAME)
    model = AutoModelForCausalLM.from_pretrained(NAME, dtype=torch.float32).eval()
    return tok, model

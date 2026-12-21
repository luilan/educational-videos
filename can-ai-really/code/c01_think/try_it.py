"""Does the episode's "try it yourself" work on a current chatbot? Running calculations of 4, 8 and 16
operations, answered at once or worked out.

    python try_it.py haiku        # 120 short chats → try_it.json, run_try_it.txt
"""
import json, os, random, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

CLAUDE = os.environ.get("CLAUDE_BIN", "claude")
env = {k: v for k, v in os.environ.items() if not k.startswith(("ANTHROPIC_", "CLAUDE_CODE_"))}
tokf = os.path.expanduser("~/.config/claude-oauth/token")
if os.path.isfile(tokf):
    env["CLAUDE_CODE_OAUTH_TOKEN"] = open(tokf).read().strip()
env["MAX_THINKING_TOKENS"] = "0"      # meant to switch hidden working off; it did not (see README.md), so this test is not used
rng = random.Random(3)
LEVELS = (4, 8, 16)                    # how many operations in a row


def chain(n):
    """A running calculation: start number, then n operations (+, -, ×2, ×3), kept between 10 and 5,000."""
    v = rng.randint(20, 90); text = f"Start with {v}"
    for _ in range(n):
        ops = [("add", rng.randint(11, 99)), ("subtract", rng.randint(11, 99)), ("multiply by", rng.choice([2, 3]))]
        rng.shuffle(ops)
        for op, k in ops:
            w = v + k if op == "add" else v - k if op == "subtract" else v * k
            if 10 <= w <= 5000:
                v = w; text += f", {op} {k}"
                break
    return text + ". What do you get?", v


probs = {n: [chain(n) for _ in range(20)] for n in LEVELS}


def ask(job):
    (q, truth), tail = job
    for _ in range(3):
        p = subprocess.run([CLAUDE, "-p", f"{q} {tail}", "--model", sys.argv[1], "--output-format", "json", "--tools", "",
                            "--strict-mcp-config", "--no-session-persistence", "--setting-sources", "", "--system-prompt",
                            "You are a helpful assistant."], capture_output=True, text=True, timeout=300, env=env, cwd="/tmp")
        if p.returncode == 0:
            break
        time.sleep(5)
    r = json.loads(p.stdout)
    n = re.findall(r"\d[\d,]*", r["result"])
    return {"q": q, "truth": truth, "reply": r["result"], "models": sorted(r.get("modelUsage", {})),
            "output_tokens": r["usage"]["output_tokens"], "ok": bool(n) and int(n[-1].replace(",", "")) == truth}


out = {"date": time.strftime("%Y-%m-%d", time.gmtime())}
for n in LEVELS:
    out[n] = {}
    for way, tail in (("at_once", "Reply with only the final number."),
                      ("working", "Work it out step by step, and end with the final number.")):
        with ThreadPoolExecutor(4) as ex:
            out[n][way] = list(ex.map(ask, [(p, tail) for p in probs[n]]))
        rs = out[n][way]
        print(f"{n:2d} operations, {way:8s} {sum(r['ok'] for r in rs):2d} / 20   output tokens max {max(r['output_tokens'] for r in rs)}", flush=True)
json.dump(out, open("try_it.json", "w"), indent=1, ensure_ascii=False)

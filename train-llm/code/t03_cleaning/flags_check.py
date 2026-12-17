"""How good is the "unfinished" filter? Count flagged stories that actually end with "The End" (finished, just
without a full stop), and keep one example of each flag for the screen.

    python flags_check.py [DATA_DIR]   # writes flags_check.json (~3 minutes)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

D = Path(sys.argv[1] if len(sys.argv) > 1 else "/data/videos/datasets/tinystories")
SEP = "<|endoftext|>"
unfinished = the_end = 0
ending_words = Counter()
examples = {}
buf = []
with open(D / "TinyStoriesV2-GPT4-train.txt", encoding="utf-8") as f:
    for line in f:
        if line.strip() != SEP:
            buf.append(line)
            continue
        s = "".join(buf).strip(); buf = []
        if not s:
            continue
        if not re.search(r"[.!?][\"”’']?\s*$", s):
            unfinished += 1
            if re.search(r"the end\W*$", s, re.I):
                the_end += 1
            else:
                ending_words[" ".join(s.split()[-2:])] += 1
                if "unfinished_real" not in examples and len(s) < 700:
                    examples["unfinished_real"] = s
            if "unfinished_the_end" not in examples and re.search(r"the end\W*$", s, re.I) and len(s) < 700:
                examples["unfinished_the_end"] = s
        sents = [x.strip().lower() for x in re.split(r"[.!?]", s) if len(x.split()) >= 4]
        if "repeats" not in examples and sents and Counter(sents).most_common(1)[0][1] >= 3 and len(s) < 900:
            examples["repeats"] = s
res = {"unfinished": unfinished, "ending_the_end": the_end, "really_unfinished": unfinished - the_end,
       "top_other_endings": ending_words.most_common(10), "examples": examples}
json.dump(res, open("flags_check.json", "w"), indent=1, ensure_ascii=False)
print({k: v for k, v in res.items() if k != "examples"})
print(repr(examples.get("unfinished_real", "")[-200:]))

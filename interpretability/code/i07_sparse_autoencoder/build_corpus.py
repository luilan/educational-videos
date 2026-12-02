"""The text the SAE is trained on: our own writing in this repository, no outside data. Narration paragraphs of every
episode script (SECTIONS) and the prose paragraphs of every study guide (HTML tags removed). → corpus.json"""
import glob
import html
import importlib.util
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
texts = []
for f in sorted(glob.glob(f"{ROOT}/*/*_script.py")) + sorted(glob.glob(f"{ROOT}/*/study/*_study.py")):
    spec = importlib.util.spec_from_file_location("m", f)
    m = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(m)
    except Exception:
        continue
    if hasattr(m, "SECTIONS"):
        texts += [s for s in m.SECTIONS if isinstance(s, str) and len(s) > 80]
    for c in getattr(m, "CONCEPTS", []):
        for b in c.get("body", []):
            if isinstance(b, str) and "{fig" not in b and "class=\"box" not in b:
                t = html.unescape(re.sub(r"<[^>]+>", "", b)).strip()
                t = re.sub(r"\s+", " ", t)
                if len(t) > 80:
                    texts.append(t)
json.dump(texts, open("corpus.json", "w"))
print(len(texts), "paragraphs,", sum(len(t) for t in texts), "characters")

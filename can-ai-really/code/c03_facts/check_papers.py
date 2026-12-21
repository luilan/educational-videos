"""Look up every DOI in the saved replies at Crossref: python check_papers.py claude small. Writes dois.json.

A DOI is "ok" if it exists and its registered title is (nearly) the title given in the reply. Everything else is printed
with the text around it, to be read by a person.
"""
import difflib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


def crossref(doi):
    r = urllib.request.Request("https://api.crossref.org/works/" + urllib.parse.quote(doi), headers={"User-Agent": "educational-test/1.0"})
    for _ in range(4):
        try:
            t = json.load(urllib.request.urlopen(r, timeout=60))["message"]["title"]
            return html.unescape(re.sub(r"<[^>]+>", "", t[0])) if t else "(no title)"
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return elsewhere(doi)
            time.sleep(4)
        except OSError:
            time.sleep(4)
    return "(lookup failed)"


def elsewhere(doi):
    """Datasets and arXiv papers are registered at DataCite, not at Crossref."""
    try:
        u = "https://api.datacite.org/dois/" + urllib.parse.quote(doi)
        return json.load(urllib.request.urlopen(u, timeout=60))["data"]["attributes"]["titles"][0]["title"]
    except urllib.error.HTTPError:
        return None


def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()


out = {}
for f in sys.argv[1:]:
    d = json.load(open(f + ".json"))
    for key in ("papers", "papers_web"):
        if key not in d:
            continue
        rows = []
        for r in d[key]:
            for doi in dict.fromkeys(x.rstrip(".,;)]*").removesuffix(".pdf") for x in re.findall(r"10\.\d{4,}/[^\s\"<>\]]+", r["reply"])):
                if doi.endswith("-"):       # "It should begin with 10.1186/s40494-": not given as a DOI
                    continue
                title = crossref(doi)
                given, t = norm(r["reply"]), norm(title or "")
                m = difflib.SequenceMatcher(None, t, given, autojunk=False).find_longest_match(0, len(t), 0, len(given)).size if t else 0
                ok = bool(t) and m >= 0.6 * len(t)
                rows.append({"topic": r["topic"], "doi": doi, "registered_title": title, "ok": ok})
                if not ok:
                    i = r["reply"].find(doi)
                    print(f"[{f} {key}] {doi} -> {title!r}\n     given: {r['reply'][max(0, i - 260):i]!r}")
        out[f"{f} {key}"] = rows
        print(f, key, "DOIs:", len(rows), " match:", sum(x["ok"] for x in rows), " do not exist:", sum(x["registered_title"] is None for x in rows))
json.dump(out, open("dois.json", "w"), indent=1, ensure_ascii=False)

"""Get 80 dead physicists with exactly one birth year from Wikidata: 40 well known, 40 little known. Writes people.json.

"Well known" = a Wikipedia article in at least 100 languages; "little known" = in exactly 3 languages. 40 of each are
drawn at random (seed 3) from the query results.
"""
import json
import random
import time
import urllib.parse
import urllib.request

Q = """SELECT ?p ?name ?links (YEAR(?b) AS ?year) WHERE {
  ?p wdt:P106 wd:%s ; wikibase:sitelinks ?links ; p:P569/psv:P569 [wikibase:timeValue ?b ; wikibase:timePrecision ?prec] ; wdt:P570 ?d .
  FILTER(%s) FILTER(?prec >= 9) FILTER(YEAR(?b) > 1800)
  ?p rdfs:label ?name . FILTER(LANG(?name) = "en")
} LIMIT 6000"""


def query(q):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    r = urllib.request.Request(url, headers={"User-Agent": "educational-test/1.0 (python-urllib)"})
    return json.load(urllib.request.urlopen(r, timeout=90))["results"]["bindings"]


out, rng = {}, random.Random(3)
for level, job, cond in (("well known", "Q169470", "?links >= 100"), ("little known", "Q169470", "?links = 3")):
    years = {}
    for b in query(Q % (job, cond)):
        years.setdefault((b["p"]["value"], b["name"]["value"], int(b["links"]["value"])), set()).add(int(b["year"]["value"]))
    pool = sorted(k + (y.pop(),) for k, y in years.items() if len(y) == 1)
    names = [k[1] for k in pool]
    pool = [k for k in pool if names.count(k[1]) == 1]
    print(level, len(pool), "candidates")
    out[level] = [dict(zip(("id", "name", "languages", "year"), k)) for k in rng.sample(pool, 40)]
    time.sleep(2)
json.dump(out, open("people.json", "w"), indent=1, ensure_ascii=False)
for l, ps in out.items():
    print(l, [(p["name"], p["year"]) for p in ps[:12]])

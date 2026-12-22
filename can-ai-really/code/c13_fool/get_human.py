"""Collect travel-guide paragraphs written by people: the opening text of Wikivoyage pages as they stood on 1 January 2020, before ChatGPT.
python get_human.py -> human.json. Wikivoyage text is CC BY-SA 3.0; each entry keeps the link to its exact version."""
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

TOWNS = """Whitby Ludlow Sligo Oban Tenby Kinsale Hexham Matlock Alnwick Dingle Ullapool Keswick Colmar Annecy Bayonne Lucca Matera Trieste
Ronda Girona Tavira Bamberg Lindau Hallstatt Bled Piran Kotor Ohrid Sighetu_Marmației Plovdiv Tartu Kuressaare Visby Røros Ribe Nafplio
Bisbee Natchez Moab Ketchikan Astoria_(Oregon) Lunenburg Tofino Nelson_(British_Columbia) Kaikoura Oamaru Broome Katoomba Luderitz
Knysna Hoi_An Luang_Prabang Kampot Hampi Galle Takayama Kanazawa Valparaíso Sucre Colonia_del_Sacramento""".split()


SKIP = {"Bamberg", "Lunenburg", "Kanazawa", "Galle", "Hallstatt"}   # the paragraph found is about transport, or is a quotation


def clean(w):
    w = re.sub(r"<!--.*?-->|<ref.*?</ref>|<[^>]+>", "", w, flags=re.S)
    while re.search(r"\{\{[^{}]*\}\}", w):
        w = re.sub(r"\{\{[^{}]*\}\}", "", w)
    w = re.sub(r"\[\[(?:File|Image):(?:[^\[\]]|\[\[[^\]]*\]\])*\]\]", "", w)
    w = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", w)
    return re.sub(r"\[https?://\S+ ?([^\]]*)\]", r"\1", w).replace("'''", "").replace("''", "")


out = []
for t in TOWNS:
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "titles": t, "rvlimit": 1, "rvstart": "2020-01-01T00:00:00Z",
                                "rvprop": "ids|timestamp|content", "rvslots": "main", "format": "json", "formatversion": 2, "redirects": 1})
    req = urllib.request.Request("https://en.wikivoyage.org/w/api.php?" + q, headers={"User-Agent": "educational-video-test/1.0"})
    for _ in range(5):
        try:
            p = json.load(urllib.request.urlopen(req, timeout=60))["query"]["pages"][0]
            break
        except urllib.error.HTTPError as e:   # asked to slow down: wait as long as the site says
            if e.code != 429:
                raise
            time.sleep(int(e.headers.get("Retry-After") or 60) + 5)
    else:
        raise SystemExit("still rate limited, try later")
    time.sleep(4)
    if "revisions" not in p:
        print("missing", t)
        continue
    r = p["revisions"][0]
    text = r["slots"]["main"]["content"]
    # opening text and the Understand section: the first paragraph of 45 to 130 words
    paras = [re.sub(r"\s+", " ", x).strip() for x in clean(text).split("\n")]
    good = [x for x in paras if 45 <= len(x.split()) <= 130 and x[0] not in "*#=:|{" and not re.search(r"[{}\[\]|]", x)]
    if good:
        out.append({"town": p["title"], "text": good[0], "date": r["timestamp"][:10],
                    "url": f"https://en.wikivoyage.org/w/index.php?oldid={r['revid']}"})
    else:
        print("no paragraph", t)
out = [dict(r, text=r["text"].replace("&nbsp;", " ")) for r in out if r["town"] not in SKIP]
json.dump(out, open("human.json", "w"), indent=1, ensure_ascii=False)
print(len(out))

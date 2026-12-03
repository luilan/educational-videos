"""Episode 5's multiple-choice benchmarks (seed 0), four options each:
  capitals    "What is the capital of <country>?": the right capital and three capitals of other countries. Easy for
              the model; capitals differ in length ("Rome", "Ulaanbaatar"), which matters when options are scored by
              their probability.
  arithmetic  episode 1's 200 word problems (bench.json), with the answer, the answer +/- 1, the answer +/- 10 and a
              number from the question as options. Hard for the model, so its biases show.
mc.py shows every question in all 4 cyclic orders of its options, so every option sits in every position once.

    python make_mc.py      # → mc.json
"""
import json
import random
import re

CAPITALS = {
    "France": "Paris", "Italy": "Rome", "Spain": "Madrid", "Portugal": "Lisbon", "Germany": "Berlin", "Austria": "Vienna",
    "Switzerland": "Bern", "Belgium": "Brussels", "the Netherlands": "Amsterdam", "Denmark": "Copenhagen",
    "Norway": "Oslo", "Sweden": "Stockholm", "Finland": "Helsinki", "Iceland": "Reykjavik", "Ireland": "Dublin",
    "Poland": "Warsaw", "the Czech Republic": "Prague", "Slovakia": "Bratislava", "Hungary": "Budapest",
    "Romania": "Bucharest", "Bulgaria": "Sofia", "Greece": "Athens", "Croatia": "Zagreb", "Serbia": "Belgrade",
    "Slovenia": "Ljubljana", "Albania": "Tirana", "Ukraine": "Kyiv", "Lithuania": "Vilnius", "Latvia": "Riga",
    "Estonia": "Tallinn", "Russia": "Moscow", "Turkey": "Ankara", "Georgia": "Tbilisi", "Armenia": "Yerevan",
    "Azerbaijan": "Baku", "Kazakhstan": "Astana", "Uzbekistan": "Tashkent", "Mongolia": "Ulaanbaatar", "China": "Beijing",
    "Japan": "Tokyo", "South Korea": "Seoul", "Vietnam": "Hanoi", "Thailand": "Bangkok", "Cambodia": "Phnom Penh",
    "Laos": "Vientiane", "Malaysia": "Kuala Lumpur", "Indonesia": "Jakarta", "the Philippines": "Manila",
    "India": "New Delhi", "Pakistan": "Islamabad", "Bangladesh": "Dhaka", "Nepal": "Kathmandu", "Sri Lanka": "Colombo",
    "Afghanistan": "Kabul", "Iran": "Tehran", "Iraq": "Baghdad", "Syria": "Damascus", "Jordan": "Amman",
    "Lebanon": "Beirut", "Saudi Arabia": "Riyadh", "Qatar": "Doha", "Oman": "Muscat", "Yemen": "Sanaa", "Egypt": "Cairo",
    "Libya": "Tripoli", "Tunisia": "Tunis", "Algeria": "Algiers", "Morocco": "Rabat", "Sudan": "Khartoum",
    "Ethiopia": "Addis Ababa", "Kenya": "Nairobi", "Uganda": "Kampala", "Tanzania": "Dodoma", "Rwanda": "Kigali",
    "Nigeria": "Abuja", "Ghana": "Accra", "Senegal": "Dakar", "Mali": "Bamako", "Angola": "Luanda", "Zambia": "Lusaka",
    "Zimbabwe": "Harare", "Mozambique": "Maputo", "Madagascar": "Antananarivo", "Namibia": "Windhoek",
    "Botswana": "Gaborone", "Canada": "Ottawa", "the United States": "Washington", "Mexico": "Mexico City",
    "Cuba": "Havana", "Jamaica": "Kingston", "Guatemala": "Guatemala City", "Honduras": "Tegucigalpa",
    "Nicaragua": "Managua", "Costa Rica": "San José", "Panama": "Panama City", "Colombia": "Bogotá",
    "Venezuela": "Caracas", "Ecuador": "Quito", "Peru": "Lima", "Chile": "Santiago",
    "Argentina": "Buenos Aires", "Uruguay": "Montevideo", "Paraguay": "Asunción", "Brazil": "Brasília",
    "Australia": "Canberra", "New Zealand": "Wellington", "Fiji": "Suva",
}


def main():
    r = random.Random(0)
    countries = list(CAPITALS)
    items = []
    for c in countries:
        others = r.sample([x for x in countries if x != c], 3)
        opts = [CAPITALS[c]] + [CAPITALS[o] for o in others]
        r.shuffle(opts)
        items.append({"id": len(items), "set": "capitals", "question": f"What is the capital of {c}?",
                      "options": opts, "answer": opts.index(CAPITALS[c])})
    for b in json.load(open("bench.json")):
        a = b["answer"]
        qn = [int(x) for x in re.findall(r"\d+", b["question"]) if int(x) != a]
        cands = [a + r.choice((-1, 1)), a + r.choice((-10, 10)), r.choice(qn)]
        opts = [a]
        for c in cands:
            while c in opts or c < 0:
                c += r.choice((2, 3, 11, -2))
            opts.append(c)
        r.shuffle(opts)
        items.append({"id": len(items), "set": "arithmetic", "question": b["question"], "options": [str(o) for o in opts],
                      "answer": opts.index(a)})
    json.dump(items, open("mc.json", "w"), indent=1, ensure_ascii=False)
    print(len(items), items[0], items[-1])


if __name__ == "__main__":
    main()

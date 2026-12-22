# Could a lead of nine patients be luck?

In a study in Science (30 April 2026, doi 10.1126/science.adz4433), an AI model named the right illness, or one very close to it, for 51
of 76 emergency patients in the first round. The better of two doctors did so for 42. `luck.py` asks: how often would one of two
**equally good** doctors be ahead by nine or more, just by luck? Both are right for 60% of the patients, and we try it 100,000 times.

| Situation | Lead of 9 or more by luck |
|---|---|
| 76 patients, all equally hard | 16% (about 1 in 6) |
| 76 patients, some harder for both doctors | 8% |
| 76 patients, some much harder for both doctors | 5% |
| 760 patients, lead of 90 or more | almost never (1 of 100,000) |

This is a simple model, not a new analysis of the study: we don't have its data for each patient. The AI was also ahead of the second
doctor, and in other tests of the study. So luck alone is not a likely explanation, but the exact size of the lead is uncertain.

Run `python luck.py` (needs numpy).

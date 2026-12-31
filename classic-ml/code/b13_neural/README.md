# Tables against neural networks

A small neural network, and a language model that reads the table, against the forest. (Classic Machine Learning, episode 13, 31 December 2026.)

```
python network.py --test                          # needs only NumPy; writes network.json
python reader.py trial MODEL                      # a language model through the `claude` command line; costs money
python reader.py test MODEL "last two weeks"      # writes reader_test_MODEL.json
python compare.py                                 # all methods on the same rows; writes results.json, 2 minutes
```

**The network:** two hidden layers with 32 units, ReLU, Adam, 30 passes, average of five random starts. We tried 2 tables, 2 widths and 10 numbers of passes (40 settings) on the trial weeks (17 July to 10 September 2012):

| Trial weeks, best number of passes | 32 units | 128 units |
|---|---|---|
| plain table | 44.1 (still falling after 150 passes, the most we tried) | 48.3 |
| a column for each hour of a workday and of a free day (episode 3) | **37.8** | 38.4 |

**All test weeks** (11 September to 5 November 2012, opened once; wrong by, in bikes per hour):

| Method | Wrong by | Compared with the forest |
|---|---|---|
| **network** | **39.7** | 1.6 better (0.4 worse to 3.7 better): no clear winner |
| forest | 41.3 | |
| boosting | 44.9 | 3.6 worse (1.6 to 5.7) |
| line, better columns | 47.7 | 6.3 worse (3.0 to 9.6) |
| simple guess | 57.9 | 16.6 worse (10.7 to 22.6) |

The average of network and forest is wrong by 39.1, better than the forest alone by 2.3 (1.2 to 3.4). We looked at this mix only after opening the test, so don't trust it too much.

**The language models** (Claude Haiku 5.5 as the small one, Claude Sonnet 5.6 as the bigger one, no tools): they get the last 336 known hours as text, then a new day without the bikes, and answer with 24 numbers. On six trial days, the last two
weeks worked better than 336 random past hours (Haiku 47 against 116, Sonnet 33 against 55). Tested on 14 of the whole test days, chosen at random; average of three answers for each day:

| Method, on the same 14 days | Wrong by (95% range over days) |
|---|---|
| **bigger language model** | **37.1** (29 to 47); one answer alone: 38.0 |
| network | 39.7 (33 to 49) |
| forest | 43.0 (35 to 54) |
| boosting | 43.0 (36 to 53) |
| line, better columns | 45.2 (38 to 53) |
| simple guess from the last two weeks | 57.8 (42 to 75) |
| simple guess | 59.8 (46 to 75) |
| small language model | 73.9 (58 to 92); one answer alone: 76.4 |

The bigger model is better than the forest by 5.8, but the range goes from 1.3 worse to 12.7 better.

**Does it remember the public table?** We multiplied all known bikes in the text by 1.7, and divided the answers by 1.7. The bigger model is wrong by 37.0, the small one by 77.3: no change. So the model isn't just repeating stored
numbers. It may still know from its training how such a city behaves.

**Bank** (600 of the later customers, 193 said yes): how often does a customer who said yes get a higher guess than one who said no (AUC)?

| Method | AUC (95% range) |
|---|---|
| bigger language model, reads 300 known customers | 0.71 (0.66 to 0.75) |
| logistic regression (episode 5) | 0.69 (0.65 to 0.74) |
| network | 0.68 (0.63 to 0.73) |
| small language model | 0.67 (0.62 to 0.72) |

No difference to the logistic regression is clear. On the trial part, the network's result jumps between 0.57 and 0.63, so the choice of its settings was partly luck.

**Price:** the network learns in 0.7 seconds, the forest in one to two minutes (our simple Python code, 6 processes). The bigger language model needs 6 seconds and 2.5 US cents for each day of bikes, every time.

Limits: only 14 days and 600 customers for the language models, one way to write the prompt, and the network got columns that we had made by hand. As in the whole series, all methods get the real weather of each hour, not a forecast. The last eight
weeks (from 6 November 2012) stay closed until episode 14.

Data: Bike Sharing (H. Fanaee-T), UCI 275, and Bank Marketing (Moro, Rita, Cortez), UCI 222, both CC BY 4.0.

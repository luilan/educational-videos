# Why? Cause and Effect, From Scratch (planned 31 Dec 2026)

A machine learning method finds what goes together. It doesn't tell you what happens if you change something. This series is about that second question: did the medicine help, did the
new button bring more buyers, or was it chance, a third thing, or the way we looked? In each episode we build a small world where **we know the true answer**, run into the trap, and
measure how far off the wrong method is. Then the repair. Where a famous real case exists, we use its published numbers, or real public data.

About 2-2.5 minutes each, study guide and code as usual. Ids w01-w14, folder `cause-effect/`, code in `code/wNN_<topic>/`. NumPy only. No background needed; Classic Machine Learning
(b01, b04, b12) and Foundations (statistics) help.

## Episodes

| Id | Title | Idea | Test |
|---|---|---|---|
| w01 | Two Lines Go Up | Lines that add up chance look related. More data doesn't help. If you search long enough, you find a twin for everything | Pairs of chance walks; the best of 1,000 for the real bike rentals of 2011, checked on 2012 |
| w02 | The Hidden Third | A third thing moves both (a confounder): warm days sell ice cream and fill the pools | Our own town with a known truth; compare days that are alike; what if the third thing isn't in the table? |
| w03 | When the Groups Disagree | Simpson's paradox: better in every group, worse in total | Penguins (longer bills are less deep, but not within a species); the published kidney stone numbers of 1986 |
| w04 | Flip a Coin | A randomised experiment makes the groups alike, also in things that nobody measured | Our town again: choose people, let them choose, or flip a coin; how far off is each? |
| w05 | How Many People? | A real effect can hide in noise; a small study that finds something finds too much | Power: share of studies that see a true effect, and how much the "winners" overstate it |
| w06 | Don't Stop at the Good Moment | Looking every day and stopping when it looks good | Two equal buttons: false winners with 1, 10 and 100 looks; a rule that allows looking |
| w07 | The Best of Twenty | Many questions, one lucky answer | Jelly beans of 20 colours without any effect; corrections, and a second test |
| w08 | Back to Normal | Regression to the mean: after the worst comes better, without any medicine | Worst weeks, best shops, speed cameras in a toy world; the control group shows it |
| w09 | Only the Survivors | You see only what is left: a filter can make a relation, or turn it around | The planes of the Second World War as a toy world; talent and luck in a school with an entrance exam |
| w10 | Don't Control for Everything | Holding the wrong thing constant takes the effect away, or invents one | Small graphs with a known truth: confounder, middle step, common result; which columns belong in the table? |
| w11 | Nature Flips the Coin | A natural experiment: London 1854, two water companies in the same streets | John Snow's published counts, with ranges; when is "as good as random" believable? |
| w12 | Before and After, With a Twin | Before-after is fooled by everything else that changed; compare the change with the change of a neighbour | Toy towns with a known effect: before-after, side by side, and difference in differences; when the twins drift apart |
| w13 | Can an AI Tell Cause from Chance? | Do language models see these traps, or do they repeat the claim? | Made-up news stories with and without each trap, new names, Claude Haiku and Sonnet; false alarms count as well |
| w14 | The Whole Detective | Finale: cases with a hidden truth, methods chosen before looking | Made-up worlds from a program; the plan goes online before the truth is opened |

## Rules

- The truth of every toy world is written in the code, and the video shows it at the end.
- Chosen examples are marked as chosen. "The first twelve" means the first twelve.
- Shares come from many repeated worlds, not from one lucky picture.
- Published numbers are checked at the source (or a second one) before they go on screen. Nothing about real, named private people.
- No medical or financial advice. Health examples are made up or historical.

## Done

- **w01 Two Lines Go Up** (31 Dec 2026, 2:18). 40% of pairs of chance walks are over 0.5, with 50, 100 or 1,000 steps (noise: under 0.1% at 50). The best of 1,000 chance lines fits the bikes of 2011 with 0.96 and those of 2012 with 0.02 (middle of 1,000 hunts). Temperature holds: 0.93 and 0.91. With only 12 points, the changes still fool you in 12% of the pairs.
- **w02 The Hidden Third** (31 Dec 2026, 2:13). Made-up town: 54 extra swimmers per 100 ice creams, truth 0; temperature held equal: 0. A real effect of 20 survives (simple line: 74). Limits: a thermometer that's wrong by 2 °C leaves 25; school holidays that aren't in the table leave 50.
- **w03 When the Groups Disagree** (31 Dec 2026, 2:21). Penguins: −0.24 in total, +0.39 to +0.65 in each species. Kidney stones of 1986: ahead in both groups, behind in total. New: two toy worlds with exactly this table and opposite right answers (83/78 and 78/83). Lesson for the voice: letters as names ("A") are hard to hear, colors are clear.
- **w04 Flip a Coin** (31 Dec 2026, 1:54). Made-up school with a hidden drive, truth 3 points: they choose 12, with three things held equal 8, coin 3. The coin breaks with 20 pupils (25% below 0) and when only the users count (9 instead of 1.5 as the coin said).
- **w05 How Many People?** (31 Dec 2026, 2:07). The school of w04. 40 pupils: 14% find the 3 points and report 7.7; 400 pupils: 82% and 3.3. Half the effect: four times the pupils. Last year's score: 200 pupils go from 52% to 88%.
- **w06 Don't Stop at the Good Moment** (31 Dec 2026, 1:58). Two equal buttons: false winners 5% with 1 look, 14% with 5, 25% with 20, 37% with 100; 86% of the last ones are gone at the end. Ten looks with a stricter limit (2.55): 5%, typically half of the visitors, but 14% instead of 7% missed.
- **w07 The Best of Twenty** (1 Jan 2027, 2:01). Twenty useless teas instead of the jelly beans of the plan (those are a well-known comic): 65% of the labs find one; 43% with one tea and twenty groups of people. Stricter limit: 5%, but it finds a real tea in only 70% of the labs; testing every find again: 89%.
- **w08 Back to Normal** (1 Jan 2027, 2:10). Useless tea on a very bad day: 34 → 50 points, 91% feel better; with a coin +16 and +16. Shops with a coach and a prize: 75 → 86 and 127 → 114. Real bikes: worst day 2,026 → 4,366 a week later, best day 6,011 → 4,805 (average 4,523). "24 of 24 months" was removed: it's partly automatic. Speed cameras only as an example in the study guide.
- **w09 Only the Survivors** (1 Jan 2027, 2:15). Toy planes after Wald's question of 1943: engine holes 29 at home and 61 in the lost ones; armor on the wings 63%, on the engine 74% (without 61%). Shops: best 100 all bold, 77% of the bold ones closed, average 48 against 99. The four areas of the drawn plane are equally large, so that the density of the holes is honest. The school with an entrance exam moved to w10.
- **w10 Don't Control for Everything** (1 Jan 2027, 2:33). Entrance exam: 0.02 in the town, −0.62 in the school. Course with a truth of 10: nothing 18, drive 10, drive + words 2, drive + club 4, everything −1 with the best fit (83%); with a coin, nothing 10 and everything 0. Exception shown honestly: an earlier column that is a common result of two hidden things gives 5 (M-bias).
- **w11 Nature Flips the Coin** (1 Jan 2027, 2:41). Snow's numbers read in the 1855 book and the 1856 paper. Table IX (315 and 37) counts all houses, not only the shared streets; so we added the 15 sub-districts with both companies (Table I of 1856): 15 of 15, ratio 6.3 (4.7 to 8.6). Snow's 59 for the rest of London is a slip (his numbers give 55). Toy town with a choice: 26 and 50, true effect 0. For w12: in 1849, both waters were dirty, and the areas with Lambeth water were hit rather harder, in his words.
- **w12 Before and After, With a Twin** (1 Jan 2027, 2:38). Libraries with Sundays (truth 15): before and after 52, side by side 75, twin 15 (2,000 worlds). Drift of 3 a year: the twin finds 18 on average (15 on screen) instead of 0; the check of the gap finds 82%, false alarms 5%. Snow 1855, Table XII: 2,261 → 2,458 and 3,905 → 2,547, 40% fewer than expected (38% with numbers instead of percent); share of blue water and change −0.80. Only one epidemic before, so no check for drift there.
- **w13 Can an AI Tell Cause from Chance?** (1 Jan 2027, 2:24). 8 traps x 12 places with clean twins; Haiku 5.5 and Sonnet 5.6; a third model as a judge that doesn't know the case. Direct question 96/96 for both, news item 69 and 96, headline 23 and 74, with the instruction to check first 96 and 96 (added afterwards). Best of twenty and the middle step are the ones that Haiku prints as true (8 and 12 of 12).
- **w14 The Whole Detective** (1 Jan 2027, 2:28). Series complete. Order in the history: plan, data and SHA-256 of the truth (ddb7b4e), answers (e93f404), then the truth. Ours: tea −8 (−8), course and app no clear effect (0), coach 6 (8), free bus and vitamin can't tell (15 and 0). Quick verdicts 5 of 6, range 2 of 6. 12,000 new worlds: 50% against 95%, can't tell 24%. Weakest: the free bus, 80% coverage, because the check of the years before misses some false twins.

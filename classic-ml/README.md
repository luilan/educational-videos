# Classic Machine Learning, From Scratch

Most machine learning in companies works on tables, not on text. This series builds the classic methods with NumPy only, and tests them on real public
data. Every method has to beat the simpler one before it. Plan and data sources: [PLAN.md](PLAN.md).

| Episode | Title | What we found |
|---|---|---|
| b01 | Beat the Average | Bike rentals per hour: the average of the whole past is wrong by 199 bikes, an average per hour and kind of day from the last eight weeks by 58 |
| b02 | The Best Straight Line | Linear regression with all columns is wrong by 155: it loses to the simple average, because the hour is only a number to it |
| b03 | Give It Better Columns | The same method with a column for each hour, its growth and the weather by time of day is wrong by 48, and beats the simple average (58) |
| b04 | Too Good to Be True | Three leaks: a column with the answer (48 → 0), a random split (38, but 229 on later weeks), and the length of a call that nobody knows before the call |
| b05 | Yes or No | Logistic regression on a bank's customers: "12%" really means 12% for new customers from the same months, but later it is far too low (13% → 37%); the order still works (623 yes instead of 286) |
| b06 | 88% Right, and Useless | "Always no" is right for 88% and finds nobody. With a limit of 50% our method is right for 89%, with 10% only for 62%, but then it earns more than twice as much |
| b07 | Ask Your Neighbours | k nearest neighbours on 5,320 wines: scaling the columns brings the error from 0.63 to 0.55 grades (always the average: 0.69), 100 random columns bring it back to 0.63 |
| b08 | Twenty Questions | A decision tree on the plain bike table: the deepest tree has error 0 on known hours and 58 on new weeks, ten questions give 54. Better than the simple average (58), not than the line with better columns (48) |
| b09 | Ask a Crowd | A random forest: one of its trees is wrong by 66 bikes, 200 together by 41. The first method on the plain table that beats the line with better columns (48) |
| b10 | Learn from the Mistakes | Gradient boosting: on the trial weeks it looked better than the forest (39 against 43), on the test weeks it is worse (45 against 41). The forest stays first |
| b11 | Groups Without Names | k-means puts 313 of 342 penguins into the group of their species without seeing a name; one in four random starts gets stuck, and pure noise also gives three "groups" |
| b12 | Which Column Matters? | Shuffling the hour makes the forest worse by 192 bikes, shuffling the day number by exactly 0. But a forest without the day number is wrong by 97 instead of 41. A copy of a column halves its importance |
| b13 | Tables Against Neural Networks | A small neural network is wrong by 40 bikes, the forest by 41: no clear winner. A language model that only reads two weeks as text gets 37 on 14 test days (forest there: 43), a smaller one 74, worse than the simple guess |
| b14 | The Whole Scoreboard | Eight closed weeks, opened once after the plan was online: boosting 57, forest 58 (before: 45 and 41). A language model that reads two weeks as text wins with 35, mostly because of Thanksgiving and Christmas; without the date it has 53 |

Each episode has a study guide (`study/bNN_study.pdf`) and code (`code/bNN_<topic>/`). `code/data.py` downloads the tables.

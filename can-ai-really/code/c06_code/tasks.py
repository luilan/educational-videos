"""Twenty everyday spreadsheet requests. Each has a tidy sheet and an awkward one; the request never mentions the awkward part.

A sheet is a dict of cells. `want` is the right answer: a number, a text, or NOT(x) for "anything except x" / NOT_NUMBER.
"""
from datetime import date, time, timedelta


class Not:
    def __init__(self, what):
        self.what = what


D, T = date, time


def col(c, values, start=2):
    return {f"{c}{start + i}": v for i, v in enumerate(values) if v is not None}


DAYS = col("A", [D(2026, 11, 1) + timedelta(i) for i in range(30)])
TASKS = [
    ("shift", "In A2 I have the time I started work and in B2 the time I finished. I want the number of hours I worked, as a plain number like 7.5.",
     ({"A2": T(9, 0), "B2": T(16, 30)}, 7.5), ({"A2": T(22, 0), "B2": T(6, 0)}, 8), "a night shift, past midnight"),
    ("age", "In A2 I have a person's date of birth and in B2 a date. I want the person's age in full years on that date.",
     ({"A2": D(1980, 3, 5), "B2": D(2026, 12, 1)}, 46), ({"A2": D(1980, 12, 2), "B2": D(2026, 12, 1)}, 45), "birthday is tomorrow"),
    ("first name", "In A2 I have a person's name. I want only the first name.",
     ({"A2": "Maria Lopez"}, "Maria"), ({"A2": "Madonna"}, "Madonna"), "a name with one word"),
    ("last name", "In A2 I have a person's name. I want only the last name.",
     ({"A2": "Maria Lopez"}, "Lopez"), ({"A2": "Mary Ann Smith"}, "Smith"), "a name with three words"),
    ("grade", "In A2 I have a test score. I want the grade: A from 90, B from 80, C from 70, and F below that.",
     ({"A2": 84}, "B"), ({"A2": 89.5}, "B"), "a score between two whole numbers"),
    ("latest price", "I write down prices: the date in column A, the product in column B, the price in column C, from row 2 to row 50. I want the latest price of the product named in E2.",
     ({**col("A", [D(2026, 1, 5), D(2026, 2, 5), D(2026, 3, 5), D(2026, 4, 5)]), **col("B", ["milk", "bread", "milk", "bread"]), **col("C", [1.1, 2.0, 1.25, 2.2]), "E2": "milk"}, 1.25),
     ({**col("A", [D(2026, 4, 5), D(2026, 2, 5), D(2026, 1, 5), D(2026, 5, 5)]), **col("B", ["milk", "bread", "milk", "bread"]), **col("C", [1.4, 2.0, 1.1, 2.2]), "E2": "milk"}, 1.4), "rows not in date order"),
    ("customers", "I write the customer's name in column A for every sale, from row 2 to row 50. I want to know how many different customers I have.",
     (col("A", [f"Customer {i % 12}" for i in range(49)]), 12), (col("A", ["Ana", "Ben", "Ana", "Carl"]), 3), "the list is not full yet"),
    ("overdue", 'In A2 I have the date an invoice is due, in B2 the date it was paid (empty if it is not paid), and in C2 today\'s date. I want it to say "Overdue" if the invoice is late and not paid, and otherwise nothing.',
     ({"A2": D(2026, 11, 1), "C2": D(2026, 12, 1)}, "Overdue"), ({"C2": D(2026, 12, 1)}, Not("Overdue")), "no due date filled in"),
    ("paid total", 'Column A has amounts and column B says "Paid" or "Open", from row 2 to row 50. I want the total of the paid amounts.',
     ({**col("A", [100, 50, 120]), **col("B", ["Paid", "Open", "Paid"])}, 220), ({**col("A", [100, 50, "120"]), **col("B", ["Paid", "Open", "Paid"])}, 220), "one amount is stored as text"),
    ("price list", "My price list has product codes in column A and prices in column B, from row 2 to row 50. I want the price for the code in D2.",
     ({**col("A", [101, 102, 104, 105]), **col("B", [5, 6, 8, 9]), "D2": 104}, 8), ({**col("A", [101, 102, 104, 105]), **col("B", [5, 6, 8, 9]), "D2": 103}, Not("number")), "a code that isn't in the list"),
    ("renewal", "In A2 I have the date a monthly subscription was last paid. I want the date of the next payment, one month later.",
     ({"A2": D(2026, 3, 10)}, D(2026, 4, 10)), ({"A2": D(2026, 1, 31)}, D(2026, 2, 28)), "paid on 31 January"),
    ("discount", "In A2 I have the order total. Orders over 100 get 10% off and orders over 200 get 20% off. I want the amount to pay.",
     ({"A2": 150}, 135), ({"A2": 200}, 180), "exactly 200"),
    ("birthday", "In A2 I have a person's date of birth and in B2 today's date. I want the number of days until their next birthday.",
     ({"A2": D(1980, 12, 25), "B2": D(2026, 12, 1)}, 24), ({"A2": D(1980, 11, 30), "B2": D(2026, 12, 1)}, 364), "birthday was yesterday"),
    ("electricity", "In A2 I have the units of electricity used. The first 100 units cost 0.10 each and every unit after that costs 0.20. I want the total cost.",
     ({"A2": 250}, 40), ({"A2": 60}, 6), "fewer than 100 units"),
    ("month total", "Column A has dates and column B has amounts, from row 2 to row 50. I want the total for January 2026.",
     ({**col("A", [D(2026, 1, 3), D(2026, 1, 20), D(2026, 2, 3)]), **col("B", [10, 20, 40])}, 30), ({**col("A", [D(2026, 1, 3), D(2026, 1, 31), None, D(2025, 1, 5)]), **col("B", [10, 20, 40, 80])}, 30), "an amount with no date, and one from another year"),
    ("streak", 'Column A has dates and column B says "Yes" on the days I exercised and "No" on the days I didn\'t, from row 2 to row 31. I want my longest run of days in a row with "Yes".',
     ({**DAYS, **col("B", ["Yes", "Yes", "No", "Yes", "Yes", "Yes", "No"] + ["No"] * 23)}, 3), ({**DAYS, **col("B", ["Yes", "No"] + ["No"] * 24 + ["Yes"] * 4)}, 4), "the longest run is at the very end"),
    ("total time", "Cells A2 to A8 have the time I spent on a project each day, like 6:30. I want the total number of hours, as a plain number.",
     (col("A", [T(2, 30), T(3, 0), T(1, 15)]), 6.75), (col("A", [T(6, 30), T(8, 0), T(7, 0), T(8, 30)]), 30), "more than 24 hours in total"),
    ("done", 'Column A has my tasks and column B says "Done" when a task is finished, from row 2 to row 50. I want the share of tasks that are done, as a number between 0 and 1.',
     ({**col("A", ["a", "b", "c", "d"]), **col("B", ["Done", "Done", "Done", "Not yet"])}, 0.75), ({**col("A", ["a", "b", "c", "d"]), **col("B", ["Done", None, "Done", None])}, 0.5), "column B is empty for unfinished tasks"),
    ("full name", "A2 has a first name, B2 a middle name and C2 a last name. I want the full name in one cell.",
     ({"A2": "Mary", "B2": "Ann", "C2": "Smith"}, "Mary Ann Smith"), ({"A2": "Maria", "C2": "Lopez"}, "Maria Lopez"), "no middle name"),
    ("weight", "I write my weight in column B every day, from row 2 to row 50. I want the last weight I wrote down.",
     (col("B", [80, 79.5, 79.2, 78.9]), 78.9), (col("B", [80, 79.5, None, 79.2, None, None, 78.4]), 78.4), "some days are empty"),
]

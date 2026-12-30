"""Study guide content for Classic Machine Learning, episode 6: 88% Right, and Useless.

Build:  python framework/study_guide.py classic-ml b06
Our numbers: code/b06_useless (30 Dec 2026). Data: UCI 222, CC BY 4.0. The costs are our own example.
"""

LESSON = {
    "series": "Classic Machine Learning, From Scratch",
    "label": "Episode 6",
    "title": "88% Right, and Useless",
    "tagline": "How to score a yes-or-no method",
    "duration": "2:16",
    "intro": """<p>“Right for 88 percent of all customers” sounds good. But a method that always says no can do this, too. This lesson shows better numbers for yes-or-no methods,
and how to turn a percentage into a decision: whom do we call?</p>""",
    "prereq": """<div class="box note"><b>Before you start:</b> episode 5 (logistic regression gives a probability). Code: <code>code/b06_useless</code>. Data: Bank
Marketing (S. Moro, P. Rita, P. Cortez), UCI Machine Learning Repository, CC BY 4.0. The costs in euros are our own example.</div>""",
}

CONCEPTS = [
    {
        "title": "Right most of the time",
        "segment": (7.5, 54.0),
        "figures": [{"t": 26.7, "caption": "Right for 88%, and it finds nobody."},
                    {"t": 53.2, "caption": "Four things can happen."}],
        "body": [
            """<p><b>Always no.</b> Of 45,211 customers, 5,289 said yes. A method that always says no is right for all the others: 88%. But it finds nobody, so the bank sells
nothing. How often a method is right is called accuracy.</p>""",
            """<p><b>Compare it.</b> Our logistic regression, with a limit of 50%, is right for 89%. That sounds good only if you don't know that “always no” has 88%. Always
compare with the simplest answer, as in episode 1.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Four boxes.</b> A call with a yes is a hit, and a call with a no is a false alarm. No call can be a missed yes or a correct no. Accuracy puts both kinds of mistake into
one number. Here, 4,396 of the 4,838 mistakes are missed customers.</p>""",
            """<div class="box key"><b class="t">Key idea</b>When one answer is rare, accuracy says very little. Look at the four boxes.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "2 of 100 emails are spam. A filter never says spam. For what percentage of the emails is it right?",
             "answer": "98%.", "why": "It is right for the 98 normal emails, and it finds no spam.", "key": {"parts": [{"label": None, "value": 98, "tol": 0, "unit": "%"}]}},
            {"kind": "mc", "q": "We don't call a customer who would say yes. What is this?",
             "options": ["A hit", "A false alarm", "A missed yes"],
             "answer": "C.", "why": "A false alarm is the other mistake: we call, and the customer says no.", "key": {"choice": 2}},
        ],
    },
    {
        "title": "Two better questions",
        "segment": (54.0, 80.4),
        "figures": [{"t": 66.9, "caption": "A high limit: few calls, most of them good."},
                    {"t": 79.6, "caption": "A low limit finds more, with more false alarms."}],
        "body": [
            """<p><b>Recall.</b> Of all customers who would say yes, how many do we find? Hits / all yes. With a limit of 50%: 893 / 5,289 = 17%.</p>""",
            """<p><b>Precision.</b> Of all our calls, how many are a yes? Hits / all calls. With a limit of 50%: 893 / 1,335 = 67%.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>Move the limit.</b> At 10%, we find 73% of the yes customers, but only 20% of the calls are a yes. The model is the same. Only the limit
changed. A lower limit never finds fewer yes customers, and the price is more false alarms.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Recall: how much do we find? Precision: how good are our calls? The limit trades one for the other.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A method makes 200 calls, and 50 of them are a yes. In total, 80 customers would say yes. What is the precision in percent?",
             "answer": "25%.", "why": "50 / 200 = 25%. (The recall is 50 / 80 = 62.5%.)", "key": {"parts": [{"label": None, "value": 25, "tol": 0, "unit": "%"}]}},
            {"kind": "tf", "q": "“If we call everybody, the recall is 100%.”",
             "answer": "True.", "why": "We miss nobody. But the precision is then only the share of yes among all customers: 12%.", "key": {"value": True}},
        ],
    },
    {
        "title": "The limit comes from the cost",
        "segment": (80.4, 128.1),
        "figures": [{"t": 92.6, "caption": "One call: when is it worth it?"},
                    {"t": 107.6, "caption": "Less often right, but worth more."}],
        "body": [
            """<p><b>The rule.</b> In our example, a call costs 5 euros and a yes brings 50. A customer with probability p brings 50 × p on average. That is more than 5 when p is over
10%. So the limit is cost / gain.</p>""",
            """<p><b>The money.</b> Limit 50%: 37,975 euros. Limit 10%: 93,840 euros. But the second one is right for only 62%. It makes many cheap mistakes to avoid a few expensive
ones.</p>""",
            '<div class="figrow">{fig0}{fig1}</div>',
            """<p><b>How sure?</b> We drew blocks of 1,000 customers again and again. The gain of 10% over 50% was between 10,000 and 109,000 euros: always positive in this range, but its
size is not certain.</p>""",
            """<p><b>It needs true percentages.</b> For customers from later months, the guesses were too low (episode 5). There, the limit of 10% earns 70,030, and calling
everybody earns 97,585. The rule is right, but its input is wrong.</p>""",
            """<div class="box key"><b class="t">Key idea</b>Limit = cost / gain. It works only if the percentages are true.</div>""",
        ],
        "exercises": [
            {"kind": "number", "q": "A letter costs 2 euros, and a yes brings 40. From what probability (in percent) is a letter worth it?",
             "answer": "5%.", "why": "2 / 40 = 0.05.", "key": {"parts": [{"label": None, "value": 5, "tol": 0, "unit": "%"}]}},
            {"kind": "mc", "q": "A call gets more expensive, and a yes brings the same as before. What happens to the best limit?",
             "options": ["It goes up", "It goes down", "It stays the same"],
             "answer": "A.", "why": "Cost / gain gets larger. We call only customers with a better chance.", "key": {"choice": 0}},
        ],
    },
]
